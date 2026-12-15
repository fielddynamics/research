"""Generate or verify the source inventory and handbook. Run from repository root."""
import argparse
from collections import Counter
from graphlib import TopologicalSorter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DISPLAY = re.compile(
    r'\\begin\{(equation\*?|align\*?|gather\*?|multline\*?)\}.*?\\end\{\1\}'
    r'|\\\[.*?\\\]|\$\$.*?\$\$', re.S)
CLAIM = re.compile(
    r'(?im)^[ \t]*(?:\\(?:begin\{|paragraph\*?\{|textbf\{|(?:sub)*section\*?\{)|\*\*|#+ +)?'
    r'(theorem|lemma|proposition|definition|corollary|premise|remark|assumption|appendix)\b')
LEAN = re.compile(r"(?m)^(?:@\[.*?\] +)?(?:(?:private|protected|noncomputable) +)*"
                  r"(theorem|lemma|def|abbrev|structure|inductive) +([^\s(:]+)")
HEAD = re.compile(r'(?m)^(?:#+ +|\\(?:(?:sub)*section|sub|titleline)\*?\{)(.+?)\}?$')


def inventory(folder):
    paths = subprocess.check_output(['git','ls-files','-z','--',str(folder)]).decode()
    for filename in filter(None, paths.split('\0')):
        p = Path(filename)
        raw = p.read_bytes()
        item = {'path': str(p.relative_to(folder)), 'sha256': sha256(raw).hexdigest()}
        if p.suffix in {'.md','.tex','.lean','.py','.txt'}:
            text = raw.decode()
            patterns = {'section': HEAD, 'display': DISPLAY, 'claim': CLAIM}
            if p.suffix == '.lean':
                patterns = {'declaration': LEAN}
            elif p.suffix == '.py':
                patterns = {'function': re.compile(r'(?m)^def (\w+)')}
            elif p.suffix == '.txt':
                patterns = {}
            for kind, pattern in patterns.items():
                refs = []
                for match in pattern.finditer(text):
                    first = text.count('\n',0,match.start())+1
                    if kind == 'display':
                        refs.append([first,first+match[0].count('\n')])
                    else:
                        refs.append([first,match.groups()[-1]])
                if refs:
                    item[kind] = refs
        yield item


def handbook(entries, formal):
    lines = ['# GFD algebra by result','',
             'Generated from [the claim registry](GFD_THEOREMS.json). Edit the registry and run '
             '`python research/knowledge/index.py --write`. '
             '[T] identifies mathematics and [D] marks conditional physical deductions. '
             'Test links open package suites. See each Lean audit for the precise subset formalised.',
             '', 'J denotes the all-ones matrix unless redefined. M has the four sign vectors as columns '
             'in the frame entries. All counts and normalised shares are dimensionless.', '']
    for e in entries:
        links = ' · '.join(f'[test {j}]({p})' for j,p in enumerate(e['verification'],1))
        lines += [f"## {e['id']} · {e['name']} [{e['status']}]",'',
                  '`'+e['expression']+'`','', ' '.join(e['assumptions'])+'. '+e['scope'],'',
                  f"[{e['source_node']} · {e['section']}]({e['source']}) · {links}",'',
                  'Inputs · '+(', '.join(e['dependencies']) or 'stated premises only'),
                  '', 'Used by · '+(', '.join(e['downstream_results']) or 'no further indexed step'),'']
        if e['lean_witnesses']:
            references = []
            for name in e['lean_witnesses']:
                row = formal[name]
                if row['kind'] != 'theorem' or Path(row['source']).parents[1] != Path(e['source']).parent:
                    raise ValueError(name)
                references.append(f"[`{name.split('.')[-1]}`]({row['source']}#L{row['line']})")
            lines += ['Lean · '+' · '.join(references), '']
            if 'lean_scope' in e:
                lines += ['Formal scope · '+e['lean_scope'], '']
        if e['id']=='ALG-001':
            lines += ['| Sector | s | f(4,s) |','|---|---:|---:|','| TetA | +1 | 21 |',
                      '| Field Origin | 0 | 17 |','| TetB | −1 | 13 |','',
                      'Write A = 1+K². The two outer values A±K have difference 2K, sum 2A '
                      'and product A²−K² = 1+K²+K⁴. At K=4 the product is 273 and the '
                      'origin-to-TetB ratio is 17/13. The product counts block matrix entries '
                      'for sizes 1, 4 and 16. It does not count the nonzeros of the subset matrix.','']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    if Path.cwd() != ROOT:
        parser.error('run from the repository root')
    manifest = json.loads(Path('proofs/dag_manifest.json').read_text())
    nodes = {n['id']:n for n in manifest['nodes']}
    entries = json.loads(Path('GFD_THEOREMS.json').read_text())['entries']
    graph = {e['id']:e['dependencies'] for e in entries}
    if len(graph)!=len(entries) or set(TopologicalSorter(graph).static_order())!=set(graph):
        raise ValueError('Duplicate or unresolved claim')
    for e in entries:
        if e['source_node'] not in nodes or not all(Path(f).is_file() for f in [e['source'],*e['verification']]):
            raise ValueError(e['id'])
        if e['downstream_results'] != [k for k,v in graph.items() if e['id'] in v]:
            raise ValueError('Reverse links stale for '+e['id'])
    counts = Counter()
    packages = []
    order = list(TopologicalSorter({i:n['depends_on'] for i,n in nodes.items()}).static_order())
    for key in sorted(order,key=lambda i:nodes[i]['tier']):
        n = nodes[key]
        if n['kind']!='proof':
            continue
        files = list(inventory(Path('proofs')/n['folder']))
        ids = [e['id'] for e in entries if e['source_node']==key]
        if not files or not ids:
            raise ValueError(key)
        for f in files:
            counts.update({k:len(v) for k,v in f.items() if isinstance(v,list)})
        counts['files'] += len(files)
        packages.append(dict(node=key, folder=n['folder'], claims=ids, files=files))
    print(len(packages),'packages,',len(graph),'claims,',dict(counts))
    formal = {r['name']:r for r in map(json.loads,(HERE/'formal.jsonl').read_text().splitlines())}
    outputs = {HERE/'coverage.jsonl': ''.join(json.dumps(p,ensure_ascii=False)+'\n' for p in packages),
               ROOT/'GFD_ALGEBRA.md':handbook(entries, formal)}
    for path,text in outputs.items():
        if args.write:
            path.write_text(text)
        elif path.read_text()!=text:
            raise ValueError(f'Review source drift in {path.name} before regenerating')


if __name__=='__main__':
    main()
