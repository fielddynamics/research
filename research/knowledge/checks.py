"""Run primary suites and the separate P26 appendix. Without --run, validate saved counts."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent


def labels(code, output):
    if code in ('P19','P27'):
        return re.findall(r'^.*?\.py::(.+?) PASSED',output,re.M)
    passed = re.findall(r'^[ \t]*\[?PASS\]? +(.+)$',output,re.M)
    if code=='P01':
        # This verifier prints an identical summary after the individual checks.
        half = len(passed)//2
        if passed[:half]!=passed[half:]:
            raise ValueError('P01 summary differs')
        return passed[:half]
    return passed


def suites():
    manifest = json.loads(Path('proofs/dag_manifest.json').read_text())
    nodes = {n['id']:n for n in manifest['nodes']}
    for line in (HERE/'coverage.jsonl').read_text().splitlines():
        n = nodes[json.loads(line)['node']]
        code = n['id'][:3]
        folder = Path('proofs')/n['folder']
        primary, = [f for f in folder.glob('*.py')
                    if f.name.startswith(('verify_','test_')) and 'pencil' not in f.name]
        yield code,primary,n['checks']
        if n.get('appendix_checks'):
            yield code+'-appendix',folder/'verify_projective_pencil.py',n['appendix_checks']


def run():
    for code,path,count in suites():
        print(code,path,flush=True)
        cmd = [sys.executable]
        if code in ('P19','P27'):
            cmd.extend(['-m','pytest','-v'])
        output = subprocess.check_output(cmd+[path.name],cwd=path.parent,text=True)
        if re.search(r'(?m)^\s*\[?FAIL\b',output):
            raise ValueError(code)
        yield dict(suite=code,source=str(path),passed=labels(code,output))


def validate(records):
    primary = appendix = 0
    for row,(code,path,count) in zip(records,suites(),strict=True):
        if (row['suite'],row['source'],len(row['passed']))!=(code,str(path),count):
            raise ValueError((code,path,count,len(row['passed'])))
        if code.endswith('-appendix'):
            appendix += count
        else:
            primary += count
    print(primary,'primary and',appendix,'appendix checks')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run',action='store_true')
    args = parser.parse_args()
    log = HERE/'checks.jsonl'
    if args.run:
        records = list(run())
        validate(records)
        log.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records))
    else:
        validate(map(json.loads,log.read_text().splitlines()))
