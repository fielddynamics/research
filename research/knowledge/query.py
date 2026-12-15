"""Look up one claim, formal declaration or proof and its sources."""
import argparse
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def lookup(key):
    claims = json.loads((ROOT/'GFD_THEOREMS.json').read_text())['entries']
    formal = {r['name']:r for r in map(json.loads,(HERE/'formal.jsonl').read_text().splitlines())}
    for claim in claims:
        if claim['id']==key:
            return dict(claim=claim,witnesses=[formal[n] for n in claim['lean_witnesses']])
    if key in formal:
        return dict(formal[key],downstream=[n for n,r in formal.items() if key in r['dependencies']])
    for pkg in map(json.loads,(HERE/'coverage.jsonl').read_text().splitlines()):
        if key in (pkg['node'],pkg['node'].split('_')[0]):
            checks = [r for r in map(json.loads,(HERE/'checks.jsonl').read_text().splitlines())
                      if r['suite'].split('-')[0]==pkg['node'].split('_')[0]]
            return dict(pkg,checks=checks,results=[c for c in claims if c['source_node']==pkg['node']])
    raise SystemExit('Use a claim ID, fully qualified Lean name or package number such as P26')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('key')
    print(json.dumps(lookup(parser.parse_args().key),ensure_ascii=False,indent=2))
