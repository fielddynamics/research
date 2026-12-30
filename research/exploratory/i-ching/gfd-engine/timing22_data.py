"""Compare or refresh the pulse and phase controls for the standalone viewer."""
from pathlib import Path
from importlib import import_module
import json
from tree21_data import options
from square22_data import compare

if __name__=='__main__':
    args=options()
    d={}
    for name in ('event22','tolerance22'):
        if args.from_runs:d[name]=json.loads((args.from_runs/(name+'.json')).read_text())
        else:d[name]=import_module(name).metadata()
    path=Path(__file__).with_suffix('.js')
    prefix='const TimingData22='
    if args.write:path.write_text(prefix+json.dumps(d,allow_nan=False)+'\n')
    compare(d,json.loads(path.read_text()[len(prefix):]))
    print('PASS first pulse and phase data')
