"""Test 69. Close the rotating quadratic probe orbit in integer arithmetic."""
from pathlib import Path
from fractions import Fraction as F
import sys
import unittest
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB/'test-67-quadratic-mixing'))
from functools import lru_cache
from test_quadratic import (C, H, roots, blocks, expand, rep, diagonal, flat, norm, h,
                            labels, den, scale, target, stored, Y, carbons, oxygens,
                            M36, check, save, table)

# The order is the Test 67 rotation quotient, with the singleton first.
masks = np.concatenate((diagonal[:,rep],-diagonal[:,rep])).astype(np.int8)
raw = np.concatenate((Y,stored))
packed = np.stack([raw[:,b].sum(axis=1) for b in blocks]).astype(np.int32)
seed = (8*roots[:,rep]).astype(np.int8)
powers = 1 << np.arange(22)


@lru_cache(None)
def restrict(support):
    """Return pivot cells and one mask for every attainable sign on this support."""
    present = np.flatnonzero(support & powers)
    pivots = []
    index = np.zeros(len(masks),dtype=int)
    for i in present:
        trial = index + ((masks[:,i]<0).astype(int) << len(pivots))
        if np.bincount(trial).size == 2**(len(pivots)+1) and np.bincount(trial).min()>0:
            pivots.append(i)
            index = trial
        if len(pivots)==10:
            break
    last = np.zeros(2**len(pivots),dtype=int)
    last[index] = np.arange(len(masks))
    subset = masks[last]
    assert np.array_equal(subset[index][:,present], masks[:,present])
    # Bitwise complement of pivot signs is a global reversal on this support.
    assert np.array_equal(subset[:,present],-subset[::-1,present])
    return np.array(pivots),subset


def swap_if_greater(a,b):
    i = (abs(a)!=abs(b)).argmax(axis=1)
    k = np.arange(len(i))
    change = (abs(a[k,i])>abs(b[k,i]))[:,None]
    return np.where(change,b,a),np.where(change,a,b)


def reduce_pairs(batch):
    # The three pairs of roots ±a, ±b, ±(a-b) describe the same probe plane.
    # Reorder by absolute values. Ties may keep redundant representatives.
    a,b = swap_if_greater(batch[:,0],batch[:,1])
    b,_ = swap_if_greater(b,a-b)
    a,b = swap_if_greater(a,b)
    batch = np.stack((a,b),axis=1)
    first = np.where(a,a,b)
    support = (first!=0)@powers
    order = np.argsort(support)
    cuts = np.r_[0,np.flatnonzero(np.diff(support[order]))+1,len(batch)]
    out = set()
    for start,end in zip(cuts,cuts[1:]):
        ids = order[start:end]
        code = int(support[ids[0]])
        pivots,signs = restrict(code)
        idx = (first[ids][:,pivots]<0)@powers[:len(pivots)]
        out.update((code,bytes(row)) for row in batch[ids]*signs[idx,None,:])
    return out


def unpack(item):
    return np.frombuffer(item[1],np.int8).reshape(2,22)


def images(item):
    signs = restrict(item[0])[1]
    return unpack(item)*signs[:len(signs)//2,None,:]


def scan():
    # All 40 columns use the same family. Retain maxima and nearest grid levels.
    units = [1/(9*(8*k)**2*d) for k in (1,30) for d in den]
    goals = [target/q for q in units]
    # Compare the integer powers to floor and ceiling separately, without floats.
    floors = np.array([int(g) for g in goals])
    ceilings = floors+1
    hi = np.full(len(units),-1)
    lower = hi.copy()
    upper = np.full(len(units),10**12,dtype=np.int64)
    witness = [None]*len(units)
    layers = []
    seen = set()
    frontier = reduce_pairs(seed[None,:,:])
    while frontier:
        seen.update(frontier)
        current = sorted(frontier)
        count = 0
        nxt = set()
        for start in range(0,len(current),64):
            batch = np.concatenate([images(item) for item in current[start:start+64]])
            count += len(batch)
            overlaps = batch.astype(np.int32)@packed
            a,b = overlaps.astype(np.int64).transpose(1,0,2)
            values = norm(a,b)
            best = values.max(axis=0)
            for i in np.flatnonzero(best>hi):
                witness[i] = batch[values[:,i].argmax()].copy()
            hi = np.maximum(hi,best)
            lower = np.maximum(lower,np.where(values<=floors,values,-1).max(axis=0))
            upper = np.minimum(upper,np.where(values>=ceilings,values,10**12).min(axis=0))
            transformed = batch.astype(np.int16)@C.T.astype(np.int16)
            assert not np.any(transformed%8) and abs(transformed).max() <= 8*27
            nxt.update(reduce_pairs((transformed//8).astype(np.int8)))
        frontier = nxt-seen
        layers.append(dict(round=len(layers),representatives=len(current),
                           signed_pairs=count,unseen=len(frontier)))
    rows = []
    for i,unit in enumerate(units):
        p,j = labels[i%20]
        best = int(hi[i])*unit
        near = min([int(k) for k in (lower[i],upper[i]) if 0<=k<10**12],
                   key=lambda k:abs(k*unit-target))*unit
        rows.append(dict(parent=p,omit=j,preparation='raw' if i<20 else 'stored',
                         maximum=str(best),max_keV=float(scale*best),nearest=str(near),
                         distance_eV=float(1000*scale*abs(near-target)),
                         probe=' '.join(map(str,witness[i].ravel()))))
    return rows,layers,seen


@lru_cache(None)
def result():
    return scan()


class Rotating(unittest.TestCase):
    def test_01_quotient_intertwines_full_walsh(self):
        lift = np.eye(22,dtype=int)[expand]
        np.testing.assert_array_equal(H@lift,lift@C)
        np.testing.assert_array_equal(C@C,64*np.eye(22))

    def test_02_packed_overlaps_match_full_register(self):
        np.testing.assert_array_equal(seed@packed,8*roots@raw.T)
        np.testing.assert_array_equal(seed@C.T@packed,8*roots@H@raw.T)

    def test_03_diagonal_coverage_all_280(self):
        self.assertTrue(set(map(bytes,flat[:,rep].astype(np.int8)))<=set(map(bytes,masks)))
        np.testing.assert_array_equal(flat[:,rep][:,expand],flat)

    def test_04_sign_reduction_recovers_entire_seed_fiber(self):
        item, = reduce_pairs(seed[None,:,:])
        def both(batch):
            return {bytes(q) for row in batch for q in (row,-row)}
        self.assertEqual(both(images(item)),both(unpack(item)*masks[:,None,:]))

    def test_05_root_relabeling_preserves_power(self):
        a,b = seed.astype(int)
        for x,y in ((a,b),(b,a),(a,a-b),(a-b,a),(b,b-a),(b-a,b)):
            np.testing.assert_array_equal(norm(x@packed,y@packed),norm(a@packed,b@packed))

    def test_06_orbit_closes_with_no_depth_cutoff(self):
        _,layers,seen = result()
        self.assertEqual(layers[-1]['unseen'],0)
        self.assertEqual(sum(r['representatives'] for r in layers),len(seen))
        self.assertGreater(len(seen),1)

    def test_07_no_change_of_probe_geometry(self):
        pairs = np.stack([unpack(t) for t in result()[2]]).astype(np.int32)
        G = (pairs*np.array(list(map(len,blocks))))@pairs.transpose(0,2,1)
        self.assertTrue((G==64*(roots@roots.T)).all())

    def test_08_full_dimension_witnesses(self):
        for i,row in enumerate(result()[0]):
            pair = np.fromstring(row['probe'],sep=' ',dtype=int).reshape(2,22)[:,expand]
            a,b = pair@raw[i]
            k = 1 if i<20 else 30
            self.assertEqual(F(int(norm(a,b)),9*(8*k)**2)/den[i%20],F(row['maximum']))

    def test_09_rotation_bound(self):
        for i,row in enumerate(result()[0]):
            x = raw[i]
            k = 1 if i<20 else 30
            norm3 = sum(F(int(sum(x[list(g)]))**2,len(g)) for g in blocks)
            self.assertLessEqual(F(row['maximum'])*den[i%20],norm3/(k*k))

    def test_10_contains_all_four_mask_extrema(self):
        prior = table(LAB/'test-68-four-mask-orbit/orbit.csv')
        self.assertEqual(len(prior),40)
        for r,old in zip(result()[0],prior,strict=True):
            self.assertEqual((r['parent'],r['omit'],r['preparation']),
                             (int(old['parent']),int(old['omit']),old['preparation']))
            self.assertGreaterEqual(F(r['maximum']),F(old['peak']))


if __name__=='__main__':
    check(Rotating)
    data, rounds, _ = result()
    save(HERE/'bounds.csv',data)
    save(HERE/'closure.csv',rounds)
