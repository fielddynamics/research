"""Replay the independent numerical tests and compare with the published tables."""
import json
import os
from pathlib import Path
from subprocess import check_output
import sys
import numpy as np

root = Path(__file__).resolve().parent
os.environ['OPENBLAS_NUM_THREADS'] = '1'


def run(name, *options):
    return check_output([sys.executable, '-B', name+'.py', *options], cwd=root)


def compare(a, b, path):
    if isinstance(a, list):
        assert len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)):
            compare(x, y, f'{path}/{i}')
    elif isinstance(a, dict):
        assert a.keys() == b.keys(), path
        for k in a:
            # The chosen partial isometry depends on arbitrary SVD basis rotations.
            if k == 'extraRDefect':
                assert min(a[k], b[k]) > 1
            else:
                compare(a[k], b[k], f'{path}/{k}')
    elif isinstance(a, float):
        np.testing.assert_allclose(a, b, rtol=2e-7, atol=2e-10, err_msg=path)
    else:
        assert a == b, path


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    for table, program, opts in [('pascal','pascal35',()),('synthesis','synthesis35',()),('hybrid','hybrid35',()),('schur','schur35',()),('depth','depth35',()),
                                 ('aqual','aqual35',()),('aqual147','aqual35',('--depth','5')),
                                 ('native','aqual35',('--native',))]:
        data = json.loads(run(program, *opts))
        compare(data, json.loads((root/'data35'/f'{table}.json').read_text()), table)
        print('PASS', table, flush=True)
    run('tangent35')
    print('PASS independent acceleration and interaction')
