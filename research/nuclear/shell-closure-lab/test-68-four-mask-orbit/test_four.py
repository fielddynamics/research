"""Test 68. Exact orbit under the four sign masks in both bases."""
from pathlib import Path
from fractions import Fraction as F
import sys
import unittest
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB/'test-67-quadratic-mixing'))
from test_quadratic import (H, I, four, u, w, roots, K30, M36, check, save, den,
                            Y, stored, labels, scale, target, carbons, oxygens, norm, h)

ops = {f'{s}{i}': t for i,d in enumerate(four)
       for s,t in [('A',64*I*d), ('W',(H*d)@H)]}
seed = 8*roots


def advance(pair, op):
    nxt = pair@op
    assert not np.any(nxt%64)
    return nxt//64


def key(pair):
    return tuple(pair.ravel()*np.sign(pair.ravel()[np.flatnonzero(pair)[0]]))


def close():
    paths = {key(seed): ()}
    queue = [seed]
    for pair in queue:
        path = paths[key(pair)]
        for tag,op in ops.items():
            nxt = advance(pair,op)
            k = key(nxt)
            if k not in paths:
                paths[k] = path+(tag,)
                queue.append(nxt)
    return np.stack(queue), list(paths.values())


def scores(pairs):
    rows = []
    for kind,Z,k in [('raw',Y,1),('stored',stored,30)]:
        a,b = (pairs@Z.T).transpose(1,0,2)
        values = norm(a,b)
        for i,(parent,j) in enumerate(labels):
            col = values[:,i]
            win = int(col.argmax())
            ratio = F(int(col[win]),9*(8*k)**2)/den[i]
            rows.append(dict(parent=parent,omit=j,preparation=kind,levels=len(set(col)),
                             peak=str(ratio),keV=float(scale*ratio),path=' '.join(paths[win])))
    return rows


def replay(path):
    pair = seed
    for tag in path.split():
        pair = advance(pair,ops[tag])
    return pair


orbit, paths = close()
rows = scores(orbit)


class Four(unittest.TestCase):
    def test_01_eight_orthogonal_involutions(self):
        self.assertEqual(len({op.tobytes() for op in ops.values()}),8)
        for op in ops.values():
            np.testing.assert_array_equal(op.T@op,4096*I)
            np.testing.assert_array_equal(op@op,4096*I)

    def test_02_address_and_walsh_order_matters(self):
        self.assertTrue(any(np.any(a@b!=b@a) for a in ops.values() for b in ops.values()))

    def test_03_closed_under_every_generator(self):
        keys = set(map(key,orbit))
        self.assertEqual(len(keys),len(paths))
        for op in ops.values():
            self.assertEqual(set(map(key,advance(orbit,op))),keys)

    def test_04_roots_preserve_gram(self):
        self.assertTrue(np.all(orbit@orbit.transpose(0,2,1)==seed@seed.T))

    def test_05_every_probe_remains_exchange_odd(self):
        j = np.array(h.J,dtype=int)
        np.testing.assert_array_equal(orbit@j,-orbit)

    def test_06_every_probe_remains_rotation_invariant(self):
        np.testing.assert_array_equal(orbit@np.array(h.R,dtype=int),orbit)

    def test_07_replay_all_raw_and_stored_maxima(self):
        for r in rows:
            i = labels.index((r['parent'],r['omit']))
            y,k = (Y[i],1) if r['preparation']=='raw' else (stored[i],30)
            for tag in r['path'].split():
                y = ops[tag]@y/64
            result = y@M36@y/(36*k*k*float(den[i]))
            self.assertAlmostEqual(result,float(F(r['peak'])),places=12)

    def test_08_completed_controls_stay_dark(self):
        self.assertEqual([r['peak'] for r in rows if r['omit']==4],['0']*8)

    def test_09_respect_test49_bound(self):
        for r in rows:
            bound = F(10 if r['preparation']=='raw' else 5,47)
            self.assertLessEqual(F(r['peak']),bound)
            self.assertLess(bound,target)

    def test_10_six_carbon_placements_can_respond(self):
        for name in ['raw','stored']:
            active = {(r['parent'],r['omit']) for r in rows if r['preparation']==name and r['keV']}
            self.assertEqual(active,{(i,j) for i in (1,2,3) for j in (1,2,3) if i!=j})


if __name__=='__main__':
    check(Four)
    save(HERE/'orbit.csv',rows)
    print(len(orbit),max(map(len,paths)),max(r['keV'] for r in rows))
