"""Generate or compare the Study 25 Field Lab records."""
from pathlib import Path
import argparse
import json
import numpy as np
from field25 import run
from throat25 import seed
from state24 import state, POWER
from reference.gfd64.model import chi
from team24_data import check


def study(name, cache):
    if cache:
        return json.loads((cache/(name+'25.json')).read_text())
    return __import__(name+'25').metadata()


def trial(key, initial, depth, end, cache):
    if cache:
        return json.loads((cache/f'{key}-{depth}-{end}.json').read_text())
    return run(depth, initial, end=end)


def generate(cache):
    s = seed()
    signed = np.r_[np.zeros(64), np.sqrt(POWER/24)*chi, np.zeros(4)]
    main = {str(d):trial('native',s,d,72,cache) for d in (3,5)}
    controls = {key:trial(key,x,3,12,cache) for key,x in
                [('reverse',s.conj()), ('quarter',1j*s), ('oscillator',state()[1]), ('signed',signed)]}
    for q in [*main.values(),*controls.values()]:
        assert q['error'] < 1e-6
        np.testing.assert_allclose(np.asarray(q['power'])[:,0], POWER, atol=1e-12)
    return dict(x=s.real.tolist(), y=s.imag.tolist(), main=main, controls=controls,
                throat=study('throat',cache), probe=study('probe',cache))


def build(name, file, generator):
    parser = argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--from-runs',type=Path,help='Assemble previously generated study outputs')
    args = parser.parse_args()
    data = json.dumps(generator(args.from_runs),separators=(',',':'),allow_nan=False)
    path = Path(file)
    header = 'const '+name+'='
    if args.write:
        path.write_text(header+data+"\nif(typeof module!=='undefined')module.exports="+name+"\n")
    else:
        check(json.loads(data),json.loads(path.read_text().splitlines()[0][len(header):]))
    print('Checked',name)


if __name__ == '__main__':
    build('CoreData25','core25_data.js',generate)
