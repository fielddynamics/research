"""Validate the archive, replay the original trees and optionally restore raw data."""
import argparse
import gzip
from hashlib import sha256
from pathlib import Path
import json
import shutil
import subprocess
import tempfile

root = Path(__file__).resolve().parent
history = root / 'history'
raw = root / 'measurements/emit'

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
    args = parser.parse_args()
    check_files()
    trajectory(args.trajectory)
    replay()
