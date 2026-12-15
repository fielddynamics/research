"""Retrieve manuscript passages with local line numbers and their mathematical notation."""
import argparse
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MATH = re.compile(
    r'\\begin\{(equation\*?|align\*?|gather\*?|multline\*?)\}.*?\\end\{\1\}'
    r'|\\\[.*?\\\]|\$\$.*?\$\$|\\\(.*?\\\)|(?<!\\)\$(?!\$).*?(?<!\\)\$',re.S)


def passages(package):
    folder = Path('proofs')/package['folder']
    for f in package['files']:
        path = folder/f['path']
        if path.suffix not in ('.tex','.md'):
            continue
        lines = (ROOT/path).read_text().splitlines()
        if not lines:
            continue
        bounds = sorted({1,len(lines)+1} | {n for kind in ('section','claim')
                                             for n,_ in f.get(kind,[])})
        section = ''
        headings = dict(f.get('section',[]))
        for first,stop in zip(bounds,bounds[1:]):
            section = headings.get(first,section)
            text = '\n'.join(lines[first-1:stop-1])
            if text.strip():
                yield dict(node=package['node'],source=str(path),first=first,last=stop-1,
                           section=section,math=[m[0] for m in MATH.finditer(text)],text=text)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package',help='P03, P26 or all')
    parser.add_argument('--contains',default='',help='case-insensitive literal in the passage')
    args = parser.parse_args()
    packages = list(map(json.loads,(HERE/'coverage.jsonl').read_text().splitlines()))
    selected = [p for p in packages if args.package in ('all',p['node'].split('_')[0])]
    if not selected:
        parser.error('unknown package')
    for p in selected:
        for row in passages(p):
            if args.contains.casefold() in row['text'].casefold():
                print(json.dumps(row,ensure_ascii=False))
