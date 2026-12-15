"""Convert Lean Export.lean JSONL to a graph of declarations with source locations."""
from collections import Counter
from graphlib import TopologicalSorter
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ALLOWED = {'propext','Quot.sound','Classical.choice'}


def check(rows):
    graph = {r['name']:r['dependencies'] for r in rows}
    if len(graph)!=len(rows) or set(TopologicalSorter(graph).static_order())!=graph.keys():
        raise ValueError('Duplicate or unresolved Lean symbol')
    expected = set()
    for line in (HERE/'coverage.jsonl').read_text().splitlines():
        package = json.loads(line)
        for f in package['files']:
            for number,name in f.get('declaration',[]):
                expected.add((f"proofs/{package['folder']}/{f['path']}",number,name))
    actual = set()
    for r in rows:
        if not set(r['axioms']) <= ALLOWED:
            raise ValueError(r['name'])
        actual.add((r['source'],r['line'],r['name'].split('.')[-1]))
    if expected != actual:
        raise ValueError(sorted(expected ^ actual)[:10])
    print(Counter(r['kind'] for r in rows),sum(len(r['dependencies']) for r in rows),'edges')


def convert(raw):
    modules = {p.stem:str(p) for p in Path('proofs').glob('*/lean/*.lean')}
    symbols = {row['name']:row for row in raw}
    for item in symbols.values():
        if set(item['axioms']) - ALLOWED:
            raise ValueError(item['name'])
        if not item['line']:
            continue
        # Follow compiler-generated auxiliaries only to the first named source
        # declaration on each path. A recursive helper can reference itself.
        pending = list(item['dependencies'])
        seen = set()
        deps = set()
        while pending:
            name = pending.pop()
            if name in seen:
                continue
            seen.add(name)
            target = symbols[name]
            if target['line']:
                deps.add(name)
            else:
                pending.extend(target['dependencies'])
        yield dict(name=item['name'],kind=item['kind'],source=modules[item['module']],
                   line=item['line'],signature=item['signature'],
                   dependencies=sorted(deps),axioms=sorted(item['axioms']))


if __name__=='__main__':
    output = HERE/'formal.jsonl'
    if len(sys.argv)==2:
        raw = [json.loads(line) for line in Path(sys.argv[1]).read_text().splitlines()]
        rows = sorted(convert(raw),key=lambda r:(r['source'],r['line']))
        check(rows)
        output.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
    else:
        check([json.loads(line) for line in output.read_text().splitlines()])
