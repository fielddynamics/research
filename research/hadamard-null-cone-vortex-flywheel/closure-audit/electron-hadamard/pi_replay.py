"""Actual first pi coverage cycle, replayed on a retained coherent output."""
import csv
from pathlib import Path
import numpy as np
import cube_read as c

HERE = Path(__file__).resolve().parent


def replay():
    start,octal = (HERE/'pi_octal.txt').read_text().strip().split('.')
    with (HERE/'pi_ledger.csv').open() as f:
        ledger = list(csv.DictReader(f))
    if len(ledger)!=len(octal) or int(start)!=3:
        raise ArithmeticError('Unexpected prefix')
    v = int(start)
    seen,groups,order = set(),{},[]
    for t,(ch,row) in enumerate(zip(octal,ledger),1):
        a,v = v,(v+int(ch))%8
        pair = (a,v)
        if pair not in seen:
            seen.add(pair)
            # Interleave two trigrams, with the same bit convention as the previous study.
            order.append(c.index(f'{a:03b}/{v:03b}'))
            if pair!=(0,0):
                key = min(pair,(v,a^v),(a^v,a))
                groups[key] = groups.get(key,0)+1
        banks = tuple(sum(n>=j for n in groups.values()) for j in (1,2,3))
        measured = (t,int(ch),a,v,len(seen),*banks)
        fields = ['step','digit','a','b','distinct','bank1','bank2','bank3']
        if measured!=tuple(int(row[k]) for k in fields):
            raise ArithmeticError(t)
        if t in (104,156,192,331,332):
            print('transition, digit, pair, distinct, banks',t,t+1,pair,len(seen),banks)
        if len(seen)==64:
            if t!=332 or pair!=(3,2):
                raise ArithmeticError('Unexpected first completion')
            break
    if sorted(order)!=list(range(64)):
        raise ArithmeticError('Missing address')
    # The visit order indexes one fixed snapshot. No physical time per digit assumed.
    sample = c.read(c.hamiltonian(),np.eye(64))[order]
    inverse = c.decode(sample[np.argsort(order)])
    _,L = c.ledger()
    print('Retained full-output rank',np.linalg.matrix_rank(sample))
    print('Contrast rank',np.linalg.matrix_rank(L@c.base.H64@inverse))
    print('Worst recovery error',np.max(abs(inverse-np.eye(64))))
    np.testing.assert_allclose(inverse,np.eye(64),atol=1.e-12,rtol=0.)


if __name__=='__main__':
    replay()
