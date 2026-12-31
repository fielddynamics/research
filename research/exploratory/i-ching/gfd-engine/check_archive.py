"""Validate the archive, replay the original trees and optionally restore raw data."""
import argparse
import gzip
from hashlib import sha256
from pathlib import Path
import json
import re
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parent
history = root / 'history'
raw = root / 'measurements/emit'

def check_index():
    """Keep the I Ching front page, brief and archive aligned with the engine."""
    brief = root.parent/'DDEE'/'README.md'
    overview = root.parent/'README.md'
    if not brief.parent.exists() and not overview.is_file():
        print('Standalone engine folder, skipping the parent I Ching index')
        return
    title = (root/'README.md').read_text(encoding='utf-8').splitlines()[0]
    version = int(re.search(r'\bv(\d+)\b', title).group(1))
    revision = (history/'trees.txt').read_text().splitlines()[-1].split()[0]
    summary = brief.read_text(encoding='utf-8')
    intro = overview.read_text(encoding='utf-8').split('\n###', 1)[0]
    numbers = [int(n) for n in re.findall(r'^\| \[(\d+) ·', summary, re.M)]
    if not numbers or numbers[0] != version or numbers != sorted(set(numbers), reverse=True):
        raise ValueError('List the latest study first in DDEE/README.md')
    if f'Latest — Study {version} ·' not in summary or f'`{revision[:7]}`' not in summary:
        raise ValueError('Update the DDEE brief with the latest study and source revision')
    if '(DDEE/README.md)' not in intro or f'Study {version} ·' not in intro:
        raise ValueError('Refresh the latest result at the top of the I Ching overview')
    count = 0
    for path, text in [(overview, intro), (brief, summary),
                       (root/'ARCHIVE.md', (root/'ARCHIVE.md').read_text(encoding='utf-8'))]:
        for link in re.findall(r'\]\(([^)]+)\)', text):
            if '://' in link or link.startswith('#'):
                continue
            if not (path.parent/link.split('#')[0]).exists():
                raise ValueError(f'Broken research link in {path.name} to {link}')
            count += 1
    print(f'Verified Study {version}, engine {revision[:7]} and {count} research links', flush=True)


def check_files():
    rows = (root / 'SHA256SUMS').read_text().splitlines()
    for line in rows:
        digest, name = line.split('  ', 1)
        if sha256((root/name).read_bytes()).hexdigest() != digest:
            raise ValueError('File mismatch ' + name)
    print('Verified', len(rows), 'archive files', flush=True)

def trajectory(dest):
    info = json.loads((raw/'trajectory.json').read_text())
    digest = sha256()
    size = 0
    with tempfile.TemporaryFile() as f:
        for part in info['parts']:
            data = gzip.decompress((raw/part).read_bytes())
            digest.update(data)
            size += len(data)
            f.write(data)
        if digest.hexdigest() != info['sha256'] or size != info['bytes']:
            raise ValueError('Incomplete trajectory')
        if dest:
            f.seek(0)
            with dest.open('xb') as out:
                shutil.copyfileobj(f, out)
    print('Verified', size, 'trajectory bytes', flush=True)

def replay():
    trees = [line.split()[1] for line in (history/'trees.txt').read_text().splitlines()]
    with tempfile.TemporaryDirectory() as temp:
        def git(*args, data=None):
            return subprocess.check_output(['git',*args],cwd=temp,input=data).decode().strip()
        git('init','-q')
        for name in (history/'files.txt').read_text().splitlines():
            path = Path(temp)/name
            path.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(root/name,path)
        git('-c','core.autocrlf=false','add','--force','.')
        for i in range(len(trees),0,-1):
            if git('write-tree') != trees[i-1]:
                raise ValueError('Engine tree mismatch at revision ' + str(i))
            if i>1:
                path = history/('%02d-to-%02d.patch.gz' % (i,i-1))
                git('apply','--cached','--whitespace=nowarn','-',data=gzip.decompress(path.read_bytes()))
    print('Verified',len(trees),'engine source trees')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--trajectory',type=Path,help='Also write z.npy to a new file at this path')
    parser.add_argument('--index-only', action='store_true', help='Check the current research links and version only')
    args = parser.parse_args()
    if args.index_only and args.trajectory:
        parser.error('Choose either the index check or trajectory export')
    check_index()
    if args.index_only:
        raise SystemExit(0)
    check_files()
    trajectory(args.trajectory)
    replay()
