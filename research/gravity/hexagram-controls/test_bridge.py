"""Two field constructions, direct enumeration, and normalized real orbit matrices."""
from collections import Counter
from itertools import product
import csv
from io import StringIO
from hashlib import sha256
import unittest

import numpy as np
import sympy as sp
import bridge as h
from bridge import PAIRS, T, W, power, mul, c, M, MATE, SWAP, TURN

equal = np.testing.assert_array_equal
o = c.prev.o
triples = np.array([[int(h.index(a,b)==i) for i in range(21)] for a,b in PAIRS],int)
X = np.column_stack((triples,np.eye(64,dtype=int)[:,0]))
walsh = np.array([[(-1)**(h.dot(a,d)^h.dot(b,e)) for e,d in PAIRS] for a,b in PAIRS],int)


def seed(f):
    # Walsh coordinates on the register uses zero last, each nonzero orbit has size three.
    return sp.diag(*[int(f(*p)) for p in h.REP],int(f(0,0)))


def table_hash(rows):
    data = StringIO()
    csv.writer(data,lineterminator='\n').writerows(rows)
    return sha256(data.getvalue().encode()).hexdigest()


def word(a,b):
    return tuple(2*int(bool(a&k))+int(bool(b&k)) for k in (4,2,1))


def string(v):
    return ''.join(map(str,v))


def xor(a,b):
    return b,a^b


def direct(i):
    # Construct coordinates independently in the cubic extension of F4.
    a,b,d = 1,0,0
    for _ in range(i%63):
        a,b,d = o.mul(2,d),a^d,b^d
    return a,b,d


def convert(a,b):
    z = np.zeros(3,int)
    for k,m in zip((4,2,1),(27,54,108)):
        if k&a:
            z ^= direct(m)
        if k&b:
            z ^= direct(m+21)
    return tuple(z)


class Register(unittest.TestCase):
    def test_01_original_address_table(self):
        rows = [['lines_bottom_to_top','lower','upper','word','height','face_first_layer','in_first_48','orbit']]
        for a,b in sorted(PAIRS,key=lambda p:word(*p)):
            v = (word(a,b),word(*xor(a,b)),word(*xor(*xor(a,b))))
            rows.append([f'{a:03b}{b:03b}',h.TRIG[a],h.TRIG[b],string(v[0]),a|b,8-(a|b),int(a|b>=4),string(min(v))])
        self.assertEqual(table_hash(rows),'e24a41990d8054b5c8a97e938cf390239d3498b0b494351e68e81bd616a85076')

    def test_02_original_gates_and_walsh_convention(self):
        rows = [['coefficients','middle_power','matches_height','walsh_orbit']]
        # Raw digit 2 is the field unit in the atlas. Study 15 encodes 1 as the unit.
        swap = (0,2,1,3)
        for q in product(range(4),repeat=3):
            if next((k for k in q if k),0)!=2:
                continue
            x,y,z = [swap[k] for k in q]
            w = np.array([int(bool(o.mul(x,swap[u])^o.mul(y,swap[v])^o.mul(z,swap[r])))
                          for u,v,r in (word(*p) for p in PAIRS)])
            coeff = walsh@(4*w-3)
            self.assertEqual(Counter(coeff),{0:61,-64:3})
            labels = sorted(string(word(*PAIRS[i])) for i in np.flatnonzero(coeff))
            rows.append([string(q),12.0 if y and not z else 0.0,int(all(w[i]==int(a|b>=4)
                         for i,(a,b) in enumerate(PAIRS))),' '.join(labels)])
        self.assertEqual(table_hash(rows),'bb06ef8d191f86e3c89cfc7522c92de4eeaa76b39cb20e635ae57ba877d9cee5')

    def test_03_two_rotations(self):
        self.assertEqual(sum(xor(a,b)==(a,b) for a,b in PAIRS),1)
        self.assertEqual(sum((h.rotate(a),h.rotate(b))==(a,b) for a,b in PAIRS),4)
        for a,b in PAIRS:
            x = h.field(a,b)
            self.assertEqual(h.field(*xor(a,b)),mul(W,x))
            self.assertEqual(h.field(h.rotate(a),h.rotate(b)),power(x,16))
            self.assertEqual(h.field(b,a),mul(W,power(x,8)))

    def test_04_direct_height_classes(self):
        heights = np.array([sum(k for k,x in zip((4,2,1),v) if x) for v in c.prev.LABELS])
        self.assertEqual(Counter(heights),{1:1,2:1,3:3,4:1,5:3,6:3,7:9})
        self.assertEqual(set(np.flatnonzero(np.isin(heights,[2,6]))),M)
        self.assertEqual(set(np.flatnonzero(np.isin(heights,[1,3]))),{i+1 for i in M})
        self.assertEqual(sum(heights>=4),16)

    def test_05_first_step_and_third_mask(self):
        A = c.prev.LABELS
        turn = [A.index(o.normalize((z,x,y))) for x,y,z in A]
        self.assertTrue(all(turn[i]==i+1 for i in M))
        self.assertFalse(all(turn[turn[i]]==(i+2)%21 for i in M))
        for step,total in [(turn,9),([(i+1)%21 for i in range(21)],10)]:
            self.assertEqual(21-len(M|{step[i] for i in M}|{step[step[i]] for i in M}),total)


class Field(unittest.TestCase):
    def test_06_self_dual_normal_bases(self):
        valid = []
        for b in range(1,8):
            v = [power(b,k) for k in (1,2,4)]
            if all(h.trace(mul(x,y))==int(i==j) for i,x in enumerate(v) for j,y in enumerate(v)):
                valid.append(b)
        self.assertEqual(set(valid),{power(2,i) for i in (1,2,4)})

    def test_07_cubic_and_norm(self):
        self.assertEqual(set(h.ROOTS),{power(T,k) for k in (1,4,16)})
        for t in h.ROOTS:
            self.assertEqual(power(t,21),W)
            self.assertEqual(len({power(t,i) for i in range(63)}),63)
        self.assertEqual([h.trace(power(T,k)) for k in (9,27)],[0,1])

    def test_08_independent_power_basis(self):
        for i in range(63):
            self.assertEqual(o.normalize(direct(i)),c.prev.LABELS[i%21])
        for a,b in PAIRS[1:]:
            self.assertEqual(convert(a,b),direct(h.LOG[h.field(a,b)]))

    def test_09_symplectic_walsh(self):
        # Relative trace x*y^8 into GF(4), followed by its binary trace.
        def char(a,b,e,d):
            z = mul(h.field(a,b),power(h.field(e,d),8))
            v = z^power(z,4)^power(z,16)
            return (-1)**(v^power(v,2))
        equal(walsh,np.array([[char(a,b,e,d) for e,d in PAIRS] for a,b in PAIRS]))
        equal(walsh@walsh,64*np.eye(64,dtype=int))

    def test_10_projective_actions(self):
        for j,orbit in h.ORBIT.items():
            self.assertEqual(len(orbit),3)
            for a,b in orbit:
                self.assertEqual(h.index(b,a),SWAP[j])
                self.assertEqual(h.index(h.rotate(a),h.rotate(b)),TURN[j])
        equal(np.flatnonzero(SWAP==np.arange(21)),np.arange(0,21,3))
        equal(np.flatnonzero(TURN==np.arange(21)),[0,7,14])

    def test_11_two_coordinate_systems(self):
        raw = {h.raw_index(a,b) for a,b in PAIRS if not h.shared(a,b)}
        self.assertEqual(raw,{4,5,8,9,11,16,17,18})
        self.assertNotEqual(raw,M|MATE)
        self.assertEqual((h.raw_index(7,0),h.index(7,0)),(20,0))

    def test_12_nine_compatible_choices(self):
        for t in h.ROOTS:
            log = {power(t,i):i%21 for i in range(63)}
            for seed0 in (2,power(2,2),power(2,4)):
                marked = {log[h.field(a,b,seed0)] for a,b in PAIRS if not h.shared(a,b)}
                self.assertEqual(marked,M|MATE)


class Geometry(unittest.TestCase):
    def test_13_shared_zone_by_membership(self):
        self.assertEqual(sum(h.shared(a,b) for a,b in PAIRS),40)
        self.assertEqual({h.index(a,b) for a,b in PAIRS if not h.shared(a,b)},M|MATE)
        self.assertEqual(MATE,{2*i%21 for i in M})
        self.assertFalse(M&MATE)

    def test_14_binary_normal_formula(self):
        for a,b in PAIRS:
            n = h.normal(a,b)
            if n:
                x = h.field(a,b)
                self.assertEqual(power(x,27),h.trigram(n))
                self.assertEqual(n,(next(k for k in range(8) if h.trigram(k)==c.prev.label(h.index(a,b)))))

    def test_15_linearized_plane(self):
        for a,b in PAIRS:
            if not h.normal(a,b):
                continue
            A,B = h.trigram(a),h.trigram(b)
            N = power(h.field(a,b),9)
            self.assertEqual(N,power(A,2)^mul(A,B)^power(B,2))
            roots = {t for t in range(8) if power(t,4)^mul(N,power(t,2))^mul(mul(A,B),mul(A^B,t))==0}
            self.assertEqual(roots,{0,A,B,A^B})

    def test_16_heaven_trace(self):
        self.assertEqual({i for i in range(21) if i%3 and h.trace(c.prev.label(i))},M|MATE)
        self.assertEqual({i%7 for i in M},{0,1,2,4})
        self.assertEqual({i%7 for i in MATE},{0,1,2,4})

    def test_17_one_normal_per_arm(self):
        self.assertEqual(sorted(h.NORMAL[j] for j in h.ARM),list(range(1,8)))
        self.assertEqual({int(TURN[j]) for j in h.ARM},h.ARM)
        for j in h.ARM:
            self.assertNotIn(SWAP[j],h.ARM)
            self.assertEqual(h.NORMAL[j],h.NORMAL[SWAP[j]])

    def test_18_all_28_incident_pairs(self):
        found = set()
        for u in range(1,8):
            z = h.mask(u)
            self.assertEqual(z.sum(),4)
            found.update((u,h.NORMAL[j]) for j in np.flatnonzero(z))
            for j,(a,b) in enumerate(h.REP):
                self.assertEqual(z[j]+z[SWAP[j]],int(not h.shared(a,b,u)))
        self.assertEqual(found,{(u,n) for u in range(1,8) for n in range(1,8) if h.dot(u,n)})
        self.assertEqual(len(found),28)


class Controls(unittest.TestCase):
    def test_19_all_arms_reachable(self):
        # Flip the representative choice independently for each normal.
        for bits in range(128):
            arm = {int(SWAP[i]) if bits>>(h.NORMAL[i]-1)&1 else i for i in h.ARM}
            for u in range(1,8):
                z = h.mask(u,arm)
                equal(c.ENC@(c.DECODE@z%2)%2,z)

    def test_20_single_and_all(self):
        equal(c.ENC[:,0],h.mask(7))
        equal(c.ENC.sum(axis=1)%2,h.mask(7)[SWAP])
        outside = np.array([int(not h.shared(a,b)) for a,b in PAIRS])
        equal(triples@(c.ENC[:,1:].sum(axis=1)%2),outside)
        self.assertEqual(h.recipe(h.mask(7)[SWAP]),list(c.F))

    def test_21_code_square_and_native_swap(self):
        m = h.mask(7)
        equal(c.T@m%2,m[SWAP])
        equal(c.T@c.T%2,c.cyclic(MATE))
        self.assertFalse(any(np.array_equal(np.roll(m,i),m[SWAP]) for i in range(21)))

    def test_22_trigram_swap_is_not_reversed_read(self):
        self.assertEqual(c.rank(c.E.T@c.ENC[SWAP,:],2),16)
        self.assertEqual(c.rank(c.BACK,2),17)
        self.assertNotEqual(set(MATE),set(c.REV[list(M)]))

    def test_23_axis_group_law(self):
        for u,v in product(range(8),repeat=2):
            equal(h.mask(u)^h.mask(v),h.mask(u^v))
            equal(c.DECODE@(h.mask(u)^h.mask(v))%2,
                  (c.DECODE@h.mask(u)%2)^(c.DECODE@h.mask(v)%2))

    def test_24_different_thirteens(self):
        # Direct heights and field coordinates are compared on the same physical labels.
        direct = {p for p in PAIRS[1:] if h.raw_index(*p) not in M|{i+1 for i in M}}
        marked = {p for p in PAIRS[1:] if h.shared(*p)}
        self.assertEqual((len(direct),len(marked),len(direct&marked)),(39,39,27))
        self.assertEqual(len((M|MATE)^(M|{i+1 for i in M})),6)


class RealOperators(unittest.TestCase):
    def test_25_common_line(self):
        f = np.array([int(a==0)+int(b==0)+int(a==b) for a,b in PAIRS])
        equal(walsh@f,8*f)
        self.assertEqual(f@f,30)
        self.assertTrue(all(h.shared(a,b,u) for u in range(1,8) for a,b in PAIRS if f[8*a+b]))

    def test_26_householder(self):
        A,Y,F,Q,P,S,J = h.operators(7)
        self.assertEqual((A*A).applyfunc(sp.simplify),sp.eye(22))
        self.assertEqual((A[:,21]*A[:,21].T).applyfunc(sp.simplify),F)
        self.assertEqual(Y.T*Y,sp.eye(22))
        self.assertEqual(A*Y,Y*A)

    def test_27_full_action_all_axes(self):
        for u in range(1,8):
            A,Y,F,Q,P,S,J = h.operators(u)
            Z = sp.diag(*[1-2*int(v) for v in h.mask(u)],1)
            self.assertEqual(Y*Z*Y.T,S)
            self.assertEqual(A*S,S*A)
            self.assertEqual(sp.trace(S-F),13)
            self.assertEqual(sp.trace(P-F),17)
            self.assertEqual(sp.trace(Q-F),13)

    def test_28_nested_filters_after_common_removal(self):
        A,Y,F,Q,P,S,J = h.operators(7)
        L = (A*Y)[:,:21]
        E = sp.Matrix(c.E@c.E.T)
        mate = sp.Matrix(c.I[SWAP])
        self.assertEqual((L*E*L.T).applyfunc(sp.simplify),P-F)
        s = sp.Symbol('s')
        pencil = (L*(E+s*(sp.eye(21)-E))*L.T).applyfunc(sp.simplify)
        self.assertEqual(pencil,P-F+s*(sp.eye(22)-P))
        self.assertEqual(sp.trace(pencil),17+4*s)
        self.assertEqual((L*E*mate*E*mate*L.T).applyfunc(sp.simplify),Q-F)

    def test_29_raw_swap_and_odd_basis(self):
        A,Y,F,Q,P,S,J = h.operators(7)
        # Swapping raw labels and swapping signed modal slots are different operations.
        self.assertNotEqual(Y*J*Y.T,J)
        self.assertEqual(Y.T*J*Y,sp.diag(*[-1 if i in h.ARM else 1 for i in range(21)],1))

    def test_30_lift_from_64_records(self):
        order = [8*b+a for a,b in PAIRS]
        A,Y,F,Q,P,S,J = h.operators(7)
        equal(X[order],X@np.array(J,int))
        equal(np.array([h.shared(a,b) for a,b in PAIRS],int)[:,None]*X,X@np.array(Q,int))
        self.assertEqual(seed(h.shared),Q)
        equal(X.T@X,np.diag([3]*21+[1]))
