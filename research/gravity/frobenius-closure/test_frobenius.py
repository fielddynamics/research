"""Exact tests of coordinates, exchange symmetry, group orbits and scans."""
from collections import Counter
from itertools import combinations, product
from math import comb
import unittest

import sympy as sp

from frobenius import (
    FIX, GRADES, IDX, J, L, LINES, N, OPS, P, PAIRS, POS, SINGER, V, WORDS,
    D, census, dot, exchange, flag_traces, geometry, group, mask, mul, parts,
    preserving, scale, sigma,
)

BINARY = tuple(product(range(2), repeat=3))
Q = (1,7,14,20)


def trace(a):
    return a ^ mul(a,a)


def field_point(v):
    return next(scale(k,v) for k in (1,2,3) if scale(k,v) in BINARY)


class Planes(unittest.TestCase):
    def test_cycle(self):
        self.assertEqual(set(V),set(WORDS)-{(0,0,0)})
        self.assertEqual(L(V[-1]),V[0])
        self.assertTrue(all(scale(2,v)==V[(i+21)%63] for i,v in enumerate(V)))

    def test_fixed_by_coordinate_squaring(self):
        self.assertEqual(FIX,{0,1,2,7,14,15,20})
        self.assertEqual([field_point(P[i]) for i in sorted(FIX)],
                         [(1,0,0),(0,1,0),(0,0,1),(1,0,1),(1,1,0),(0,1,1),(1,1,1)])
        self.assertEqual(FIX,{POS[v] for v in BINARY[1:]})

    def test_all_four_fano_planes(self):
        self.assertEqual(len(LINES),21)
        for plane in (FIX,)+SINGER:
            cuts = [plane&line for line in LINES]
            self.assertEqual(Counter(map(len,cuts)),{3:7,1:14})
            triples = [c for c in cuts if len(c)==3]
            self.assertTrue(all(sum({i,j}<=c for c in triples)==1 for i,j in combinations(plane,2)))
            self.assertTrue(all(len(x&y)==1 for x,y in combinations(triples,2)))

    def test_intersections(self):
        self.assertEqual([FIX&r for r in SINGER],[{0,15},{1,7},{2,14,20}])
        self.assertIn(frozenset(i for i,v in enumerate(P) if v[0]==v[1]),LINES)
        self.assertEqual({i for i in FIX if P[i][0]==P[i][1]},FIX&SINGER[2])
        self.assertEqual([r for r in SINGER if {J[i] for i in r}==r],[SINGER[2]])

    def test_field_power_eight(self):
        # Multiply in F4[t] modulo t^3=t^2+t+omega independently of indices.
        def times(u,v):
            w = [0]*5
            for i,a in enumerate(u):
                for j,b in enumerate(v):
                    w[i+j] ^= mul(a,b)
            for i in (4,3):
                w[i-1] ^= w[i]
                w[i-2] ^= w[i]
                w[i-3] ^= mul(2,w[i])
            return tuple(w[:3])
        for i,v in enumerate(V):
            w = v
            for _ in range(3):
                w = times(w,w)
            self.assertEqual(w,V[8*i%63])
        self.assertEqual({i for i in IDX if 8*i%21==i},SINGER[0])
        self.assertNotEqual(SINGER[0],FIX)

    def test_not_a_shift_or_reversal(self):
        self.assertTrue(all(any(J[i]!=(h*i+b)%N for i in IDX)
                            for h,b in product(IDX,repeat=2)))

    def test_conjugated_step(self):
        for v in WORDS:
            x,y,z = L(v)
            self.assertEqual(sigma(L(sigma(v))),(mul(2,x),y,z))


class WalshExchange(unittest.TestCase):
    def test_trigram_rotation_and_swap(self):
        for v in WORDS:
            a = tuple(x&1 for x in v)
            b = tuple(x>>1 for x in v)
            r = tuple(y+2*(x^y) for x,y in zip(a,b))
            self.assertEqual(scale(2,v),r)
            self.assertEqual(exchange(v),scale(2,sigma(v)))
            self.assertEqual(exchange(scale(2,exchange(v))),scale(3,v))
        self.assertTrue(all(POS[exchange(v)]==POS[sigma(v)] for v in V))

    def test_pairs_are_seven_oriented_binary_lines(self):
        def line(i):
            a,b = (tuple((x>>k)&1 for x in P[i]) for k in (0,1))
            return frozenset((a,b,tuple(x^y for x,y in zip(a,b))))
        self.assertTrue(all(line(i)==line(j) for i,j in PAIRS))
        self.assertEqual({line(i) for i,j in PAIRS},
                         {frozenset(x for x in BINARY[1:] if dot(x,n)==0) for n in BINARY[1:]})

    def test_pairing_and_orbit_sums(self):
        for v,x in product(WORDS,repeat=2):
            self.assertEqual(trace(dot(sigma(v),x)),trace(dot(v,sigma(x))))
            self.assertEqual(sum((-1)**trace(dot(scale(a,v),x)) for a in (1,2,3)),
                             4*int(dot(v,x)==0)-1)

    def test_fixed_binary_walsh_reconstruction(self):
        raw = sp.Matrix([[(-1)**trace(dot(v,x)) for x in BINARY] for v in BINARY])
        self.assertEqual(raw,sp.ones(8))
        sums = sp.Matrix([[4*int(dot(v,x)==0)-1 for x in BINARY] for v in BINARY])
        H = (sums-sp.ones(8))/2
        self.assertEqual(H,sp.Matrix([[(-1)**dot(v,x) for x in BINARY] for v in BINARY]))
        self.assertEqual(H*H.T,8*sp.eye(8))

    def test_grades_and_traces(self):
        self.assertTrue(all({J[i] for i in g}==g for g in GRADES))
        self.assertEqual([len(g&FIX) for g in GRADES],[1,2,4])
        self.assertEqual([sum(i in g for i,j in PAIRS) for g in GRADES],[0,1,6])
        self.assertEqual(flag_traces(),[(-1,3,5,8,13),(0,5,6,11,17),(1,7,7,14,21)])

    def test_symmetry_dimensions(self):
        A = sp.eye(N)[:,list(J)]
        self.assertEqual(A*A,sp.eye(N))
        self.assertEqual(((sp.eye(N)+A).rank(),(sp.eye(N)-A).rank()),(14,7))
        # Both fixed points and pair sums are even.
        self.assertNotEqual(len(FIX),(sp.eye(N)+A).rank())

    def test_exchange_reverses_turn_preserves_chambers(self):
        H,U,S,X = geometry()
        self.assertEqual(H,H.T)
        self.assertEqual(sum(H[i,j]!=0 for i,j in combinations(range(15),2)),50)
        self.assertEqual(S[7:11,7:11],sp.eye(4)[:,[0,1,3,2]])
        self.assertEqual(S[7:11,11:15],sp.zeros(4))
        self.assertEqual(X[7:11,11:15],sp.eye(4))
        self.assertEqual(S*H,H*S)
        self.assertNotEqual(X*H,H*X)
        self.assertEqual(S*U,U*S)
        self.assertEqual(X*U,U*X)
        turn = sp.eye(4)[:,[0,2,3,1]]
        s = S[7:11,7:11]
        self.assertEqual(s*turn*s,turn.T)

    def test_spatial_inversion_commutes_with_turn(self):
        _,_,S,X = geometry()
        turn = sp.diag(1,*[sp.eye(3)[:,[1,2,0]]]*2,*[sp.eye(4)[:,[0,2,3,1]]]*2)
        self.assertEqual(X*turn*X,turn)
        self.assertEqual(S*turn*S,turn.T)
        self.assertNotEqual(turn.T,turn)


class PlacedSwaps(unittest.TestCase):
    def test_projective_line_preservation(self):
        for p in OPS:
            self.assertEqual([p[p[i]] for i in IDX],list(IDX))
            self.assertEqual({frozenset(p[i] for i in line) for line in LINES},LINES)

    def test_all_subsets_through_five(self):
        for k,t,f in [(1,0,0),(2,0,0),(3,126,0),(4,4725,252),(5,19530,168)]:
            counts,flags = census(k)
            self.assertEqual(sum(counts.values()),comb(N,k))
            self.assertEqual(counts[21,],t)
            self.assertEqual(counts[1,4,16],f)
            self.assertEqual(sum(map(len,flags.values())),f)

    def test_labelled_quartet_unique(self):
        flags = census(4)[1]
        self.assertEqual(len(flags),84)
        self.assertEqual(flags[0,D],[Q])
        self.assertEqual(parts(Q),GRADES)
        self.assertEqual(preserving(0,D),(0,1,7,14,20))
        self.assertEqual(census(5)[1][0,D],[(0,1,7,14,20)])

    def test_fifth_placement_counts(self):
        sizes = Counter(tuple(map(len,parts(Q+(i,)))) for i in IDX if i not in Q)
        self.assertEqual(sizes,{(1,4,16):1,(1,20):2,(5,16):2,(21,):12})

    def test_group_orders(self):
        self.assertEqual([group(range(n)).order() for n in range(1,6)],[2,6,72,1152,120960])
        full = 2*(64-1)*(64-4)*(64-16)//3
        self.assertEqual(group(Q).order(),full//(21*5))
        self.assertEqual(group(range(5)).transitivity_degree,2)

    def test_independent_orbit_implementation(self):
        for keys in (Q,range(4),range(5),(0,2,5)):
            self.assertEqual({frozenset(o) for o in group(keys).orbits()},set(parts(keys)))

    def test_energy_line_is_not_published_grade_line(self):
        single,middle,_ = parts(range(4))
        self.assertEqual(single,{2})
        self.assertEqual(middle,{1,5,15,17})
        self.assertEqual(single|middle,{i for i,v in enumerate(P) if v[0]==0})
        self.assertNotEqual(single|middle,D)
        self.assertNotEqual(single,{15})

    def test_uniformity_only_if_diagonal_and_equivariant(self):
        # Five placements still allow mixing on the amplitude space.
        A = sp.eye(N)/2+sp.ones(N)/(2*N)
        for k in range(5):
            U = sp.eye(N)[:,list(OPS[k])]
            self.assertEqual(A*U,U*A)
        self.assertNotEqual(A.det()**2,prod_sym(A.T*A))

    def test_nonuniform_grade_intensities(self):
        p = [sp.Rational(1,128),sp.Rational(1,4),sp.Rational(1,8)]
        vals = sp.Matrix([next(p[k] for k,g in enumerate(GRADES) if i in g) for i in IDX])
        self.assertTrue(all(vals[list(OPS[k]),:]==vals for k in Q))
        self.assertEqual(prod_sym(sp.diag(*vals)),sp.Rational(1,8)**21)
        self.assertNotEqual(vals[list(OPS[3]),:],vals)
        self.assertNotEqual(mask(D-{0})*vals,sp.ones(N,1)/2)

    def test_four_and_five_stability(self):
        # Independent edge matrix, with each disjoint transposition counted once.
        x = sp.Symbol('x')
        I = sp.eye(N)
        for ks,dim,lower in [(Q,3,sp.S.Half),(tuple(range(4)),3,sp.S.Half),
                             (tuple(range(5)),1,sp.Rational(1,3))]:
            edges = sp.Matrix.vstack(*(I[i,:]-I[j,:] for k in ks
                                       for i,j in enumerate(OPS[k]) if i<j))
            lap = edges.T*edges
            self.assertEqual(lap,sum((I-I[:,list(OPS[k])] for k in ks),sp.zeros(N)))
            self.assertEqual(N-edges.rank(),dim)
            nonzero = sp.Poly(sp.cancel(lap.charpoly(x).as_expr()/x**dim),x)
            self.assertEqual(nonzero.count_roots(0,lower),0)

    def test_grade_quartet_breaks_singer_residue_ambiguity(self):
        # A profile constant on both partitions must be constant everywhere.
        G = sp.Matrix([[int(i in g) for g in GRADES] for i in IDX])
        R = sp.Matrix([[int(i in r) for r in SINGER] for i in IDX])
        self.assertEqual(G.row_join(R).rank(),5)
        self.assertEqual(G.rank()+R.rank()-G.row_join(R).rank(),1)

    def test_four_consecutive_always_select_an_incident_flag(self):
        for start in IDX:
            ks = tuple((start+t)%N for t in range(4))
            point,middle,outside = parts(ks)
            self.assertEqual(point,{(start+2)%N})
            self.assertEqual(point|middle,{(i+start+1)%N for i in D})
            self.assertEqual(len(outside),16)
            self.assertNotEqual(parts(ks),GRADES)

    def test_two_scan_ranks(self):
        self.assertEqual(mask(FIX).rank(),21)
        self.assertTrue(all(mask(r).rank()==3 for r in SINGER))

    def test_gram_polynomial(self):
        A = mask(FIX)
        x = sp.Symbol('x')
        poly = (x-49)*(x-1)**2*(x**3-28*x**2+84*x-56)**2*(x**3-10*x**2+24*x-8)**4
        self.assertEqual((A.T*A).charpoly(x).as_expr(),sp.expand(poly))

    def test_same_singer_scan_different_fixed_scan(self):
        a = sp.ones(N,1)/4
        b = a.copy()
        b[0],b[3] = sp.Rational(1,8),sp.Rational(3,8)
        self.assertEqual(mask(SINGER[0])*a,mask(SINGER[0])*b)
        self.assertNotEqual(mask(FIX)*a,mask(FIX)*b)


def prod_sym(A):
    return sp.prod(A.diagonal())


if __name__ == '__main__':
    unittest.main(verbosity=2)
