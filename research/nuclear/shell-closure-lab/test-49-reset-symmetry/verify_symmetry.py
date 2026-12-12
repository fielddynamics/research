"""Passive symmetry-preserving reset bounds on the P register."""
import csv
import json
from pathlib import Path
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB / 'test-45-hexagram-return'))
import verify_return as h
from verify_return import save

if not __debug__:
    raise RuntimeError('Run without -O to check identities.')


def table(path):
    with path.open() as file:
        return list(csv.DictReader(file))


def budget():
    rows = table(LAB / 'test-44-oxygen-screening/drives.csv')
    q3 = 1000 * sp.Rational(next(r['Q'] for r in rows if r['n']=='3'))
    data = json.loads((LAB / 'test-44-oxygen-screening/results.json').read_text())
    target = sp.Rational(data['ideal_weight'])
    assert q3*target/64 == sp.Rational(str(data['shortfall']))*1000
    return q3/64, target


def loads():
    for i in range(4):
        base = h.base(i)
        for omitted in range(5):
            yield i, omitted, base * sp.Matrix([int(j!=omitted) for j in range(4)])


def odd():
    B = h.T * (h.I-h.J)/2
    K, M = h.projections()['P']
    assert B == B.T == B*B and B.trace()==7
    assert M == B*M == M*B and K*B==B*K
    assert (K*B).trace()==3
    return K, M, B


def run():
    K,M,B = odd()
    scale,target = budget()
    rows = []
    for i,j,y in loads():
        x = K*y
        den = x.dot(x)
        assert den > 0 and B*x==M*y
        measured = y.dot(M*y)
        accessible = y.dot(B*y)
        assert accessible==2*measured
        active = (i!=0 and j not in (0,i,4))
        if active:
            assert (den,measured,accessible)==(sp.Rational(47,15),sp.Rational(1,3),sp.Rational(2,3))
        else:
            assert accessible==0
        assert accessible/den < target
        rows.append(dict(parent=i,omitted='none' if j==4 else j,n=4-int(j<4),
                         raw_norm2=int(y.dot(y)),fixed_den=str(den),odd_norm2=str(accessible),
                         stored_bound=str(measured/den),full_bound=str(accessible/den),
                         raw_bound=str(accessible/y.dot(y)),
                         stored_keV=float(scale*measured/den),full_keV=float(scale*accessible/den)))
    assert sum(r['odd_norm2']!='0' for r in rows)==6
    save(HERE/'bounds.csv',rows)
    print('Storage only, full ledger and target (keV):',
          max(r['stored_keV'] for r in rows),max(r['full_keV'] for r in rows),float(scale*target))


if __name__=='__main__':
    run()
