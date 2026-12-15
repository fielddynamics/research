"""Study 15. Binary controls, real masks and independent 64-address checks."""
from itertools import combinations
import unittest
import numpy as np
import sympy as sp
import control as c
from control import (I,M,F,G,R,E,H,HREV,T,C,ENC,SAME,BACK,DECODE,FEEDBACK,rank)

equal = np.testing.assert_array_equal
eye = np.eye(17,dtype=np.int64)
P = E@E.T
U = 2*P-I


def fourth_power(A):
    return np.linalg.matrix_power(A,4)%2


def phi(t):
    return {(i+t)%21 for i in M}


def recipes(A):
    # All linear combinations of columns as bit-packed integers.
    out = np.zeros(1,dtype=np.int64)
    for z in c.pack_columns(A):
        out = np.r_[out,out^z]
    return out


class Algebra(unittest.TestCase):
    def test_01_actual_address_projection(self):
        # E is formed in characteristic zero before retaining the coordinate labels.
        o = c.prev.o
        W = c.prev.address_walsh()
        X = np.array(o.TRIPLES[:,c.prev.ORDER],int)
        J = np.ones((4,4),int)
        eight_U = 8*np.eye(64,dtype=int)-np.kron(np.eye(4,dtype=int),np.kron(4*np.eye(4,dtype=int)-J,J))
        equal((8*np.eye(64,dtype=int)+eight_U)@W@X,16*W@X@P)
        equal(X.T@W.T@W@X,192*I)

    def test_02_shift_convention(self):
        equal(T,c.cyclic(M))
        equal(R@T@R,T.T)
        equal(R@C@R,C.T)
        for i in range(21):
            J = np.roll(I,i,axis=0)
            equal(1-2*T[:,i],np.diag(J@U@J.T))

    def test_03_parity_checks(self):
        self.assertEqual((rank(T,2),rank(H,2)),(17,4))
        self.assertFalse((H@T%2).any())
        self.assertFalse((T@HREV.T%2).any())
        self.assertEqual((rank(H[:,M],2),rank(HREV[:,M],2)),(3,4))

    def test_04_polynomial_dimension(self):
        x = sp.symbols('x')
        m = sp.Poly(sum(x**i for i in M),x,modulus=2)
        g = sp.gcd(m,sp.Poly(x**21-1,x,modulus=2))
        self.assertEqual(g.degree(),4)
        self.assertEqual(g.as_expr(),x**4+x**2+x+1)

    def test_05_binary_cube_is_projector(self):
        equal(fourth_power(T),T)
        Q = np.linalg.matrix_power(T,3)%2
        equal(Q@Q%2,Q)
        self.assertEqual(rank(Q,2),17)
        self.assertFalse(np.array_equal(T@T%2,T))
        self.assertFalse(np.array_equal(Q,T))

    def test_06_three_cycle_on_reachable_signs(self):
        code = recipes(ENC)
        fixed = recipes((T+I)@ENC%2)
        self.assertEqual(len(np.unique(code)),2**17)
        self.assertEqual(np.count_nonzero(fixed==0),2**11)
        equal(np.linalg.matrix_power(T,3)@ENC%2,ENC)

    def test_07_all_words_and_unique_lift(self):
        # Independent BFS over all 21 shifted reflections from Study 14.
        self.assertEqual(set(recipes(ENC)),set(c.prev.shortest()))
        equal(DECODE@ENC%2,eye)
        equal(ENC@DECODE@T%2,T)


class Readout(unittest.TestCase):
    def test_08_single_bit_loss(self):
        self.assertEqual(rank(SAME,2),16)
        equal(ENC[:,0],1-np.diag(P))
        self.assertFalse(SAME[:,0].any())
        self.assertEqual(len(np.unique(recipes(SAME))),2**16)

    def test_09_all_four_repairs(self):
        for i in M:
            extra = ENC[i:i+1]
            self.assertEqual(rank(np.vstack([SAME,extra]),2),17)
        for i in F:
            self.assertEqual(rank(np.vstack([SAME,ENC[i]]),2),16)

    def test_10_reverse_completion(self):
        equal(E.T@R@c.FILL%2,eye)
        self.assertFalse((H@c.FILL%2).any())
        equal(c.FILL@BACK%2,ENC)
        equal(DECODE@c.FILL%2,c.inverse(BACK))

    def test_11_integer_certificate(self):
        equal(BACK,BACK.T)
        self.assertEqual(sp.Matrix(BACK).det(),175)
        self.assertEqual(sp.Matrix(SAME).det(),0)
        self.assertEqual(sp.Matrix(SAME).to_DM().rank(),16)
        self.assertEqual(sp.Matrix(T).det(),76832)

    def test_12_finest_alone(self):
        A = T[np.ix_(G,G)]
        self.assertEqual(abs(sp.Matrix(A).det()),114)
        self.assertEqual(rank(A,2),15)
        equal(A.sum(axis=0),np.full(16,3))

    def test_13_reflection_is_reindexing(self):
        # Every other offset of the same sense remains singular. Reversals work.
        for j in range(21):
            J = np.roll(I,j,axis=0)
            self.assertEqual(rank(E.T@J@ENC,2),16)
            self.assertEqual(rank(E.T@J@R@ENC,2),17)
        # Inversion of positions need not be implementable by linear address wiring.
        lines = [{(i+k)%21 for i in c.LINE} for k in range(21)]
        self.assertNotIn({-i%21 for i in c.LINE},lines)


class Routing(unittest.TestCase):
    def test_14_five_anchor_census(self):
        rows = list(c.charts())
        self.assertEqual([d for d,_,stable,*_ in rows if stable],[0,14])
        self.assertEqual([row[3] for row in rows],[17,20,20,17,20])
        for d,_,stable,dim,retained,same,rev,det in rows:
            self.assertEqual((retained,same,rev),(17,16,17))
            self.assertEqual(det,175 if stable else -1)

    def test_15_second_anchor_squares_the_first(self):
        alt = [(i-14)%21 for i in c.LINE if i!=14]
        equal(c.cyclic(alt),T@T%2)
        self.assertEqual(set(recipes(c.cyclic(alt)[:,[i for i in range(21) if i not in alt]])),
                         set(recipes(ENC)))

    def test_16_feedback_intertwines_the_cycle(self):
        equal(ENC@FEEDBACK%2,C@ENC)
        equal(np.linalg.matrix_power(FEEDBACK,21)%2,eye)
        for d in [3,7]:
            self.assertFalse(np.array_equal(np.linalg.matrix_power(FEEDBACK,d)%2,eye))

    def test_17_orbit_counts(self):
        orbits = c.cycles()
        self.assertEqual(orbits,{1:1,3:1,7:1,21:6241})
        for d in orbits:
            fixed = 2**(17-rank((np.linalg.matrix_power(FEEDBACK,d)-eye)%2,2))
            self.assertEqual(fixed,sum(k*v for k,v in orbits.items() if d%k==0))

    def test_18_four_indirect_controls(self):
        weights = FEEDBACK.sum(axis=0)
        self.assertEqual([F[i] for i in np.flatnonzero(weights>1)],[0,3,13,15])
        self.assertEqual(sorted(weights),[1]*13+[8]*3+[11])
        self.assertEqual(rank(E.T@C@E,2),13)

    def test_19_all_stride_classes(self):
        steps = list(c.steps())
        disjoint = set(M)|{-i%21 for i in M}
        self.assertEqual({k for k,_,n,*_ in steps if n==13},disjoint)
        self.assertEqual(sum(n==14 for _,_,n,*_ in steps),12)
        for k,overlap,direct,n8,n11,*sizes in steps:
            self.assertEqual(direct,13+overlap)
            self.assertEqual(direct+n8+n11,17)
            self.assertEqual(sizes[:3],[21,17,direct])
            self.assertEqual(direct,len(set(F)&{(i+k)%21 for i in F}))

    def test_20_hard_gate_jordan_chains(self):
        # Independent computation via the gaps between blocked positions.
        gaps = [(M[(j+1)%4]-M[j])%21 for j in range(4)]
        self.assertEqual(sorted(gaps),[2,3,6,10])
        for n in range(12):
            A = np.linalg.matrix_power(P@C,n)
            self.assertEqual(rank(A,2),sum(max(0,d-n) for d in gaps))
        self.assertNotEqual(list(c.steps())[7][-1],0)


class Response(unittest.TestCase):
    def test_21_projector_identity_every_stride(self):
        for k in range(21):
            J = np.roll(I,k,axis=0)
            Pk = J@P@J.T
            equal(2*P@Pk,U+J@U@J.T+2*(I-P)@(I-Pk))
            self.assertEqual(np.trace(P@Pk),13+len(set(M)&phi(k)))

    def test_22_polynomial_occupancy(self):
        # Pointwise validation, independent of the code-space computations.
        o = c.prev.o
        zeros = [j for j,(_,b,z) in enumerate(c.prev.LABELS) if z==0 and b]
        self.assertEqual(tuple(zeros),M)
        active = set(range(21))
        sizes = [len(active)]
        for k in range(3):
            active -= phi(k)
            sizes.append(len(active))
        self.assertEqual(sizes[:3],[1+4*s+16 for s in (1,0,-1)])
        self.assertEqual(sizes[3],10)

    def test_23_equal_slope_distinct_curvature(self):
        e = sp.symbols('e')
        overlap = P@C@P@C.T
        def response(A):
            return sp.prod(1+int(i)*e for i in A.diagonal())
        a,b = response(U),response(overlap)
        self.assertEqual(sp.expand(a-(1-e**2)**4*b),0)
        self.assertEqual(sp.diff(a-b,e).subs(e,0),0)
        self.assertEqual(sp.diff(a-b,e,2).subs(e,0),-8)
        self.assertEqual(sp.diff(response(P),e).subs(e,0)/sp.diff(b,e).subs(e,0),sp.Rational(17,13))

    def test_24_nonuniform_power_control(self):
        q = P@C@P@C.T
        measures = []
        for p in (np.ones(21,int),1+I[1],1+I[2]):
            measures.append((int(P.diagonal()@p),int(q.diagonal()@p),int(U.diagonal()@p)))
        self.assertEqual(measures,[(17,13,13),(17,13,12),(18,13,14)])


class Implementation(unittest.TestCase):
    def test_25_all_previous_settings(self):
        controls = c.control_rows(c.prev.CHOICE)
        equal(1-2*(controls@ENC.T%2),c.prev.schedule())
        self.assertEqual((controls.sum(axis=1).max(),controls.sum()),(11,164))

    def test_26_optimized_schedule(self):
        choice,peak,total,hits = c.best_tagging()
        self.assertEqual((choice,peak,total,hits),((0,5,0,0,1,2,1),9,144,186))
        bits = c.control_rows(choice)
        S = 1-2*(bits@ENC.T%2)
        equal(S,c.prev.schedule(choice))
        equal(S.T@S,24*I)
        self.assertEqual((bits.sum(axis=1).max(),bits.sum()),(peak,total))

    def test_27_independent_replay_on_addresses(self):
        o = c.prev.o
        X = c.prev.address_walsh()@np.array(o.TRIPLES[:,c.prev.ORDER],int)
        J = np.ones((4,4),int)
        Op = 8*np.eye(64,dtype=int)-np.kron(np.eye(4,dtype=int),np.kron(4*np.eye(4,dtype=int)-J,J))
        def pull(v):
            a,b,d = v
            return b,d,o.mul(2,a)^b^d
        Q = np.eye(64,dtype=int)[[o.WORDS.index(pull(v)) for v in o.WORDS]]
        ops = {}
        for j in range(21):
            if j in F:
                ops[j] = Op
            Op = Q@Op@Q.T
        choice = (0,5,0,0,1,2,1)
        for z,expected in zip(c.control_rows(choice),c.prev.schedule(choice)):
            y = X
            for i in np.flatnonzero(z):
                t = ops[F[i]]@y
                self.assertFalse((t%8).any())
                y = t//8
            equal(y,X*expected)

    def test_28_neighbor_reconstruction(self):
        import ring
        from demo import example
        choice = (0,5,0,0,1,2,1)
        S = (1-2*((c.control_rows(choice)@ENC.T)%2))[:,np.argsort(c.prev.ORDER)]
        for unit in (1,2):
            A = ring.from_bloch(unit,np.pi/2,21)
            V = abs(ring.samples(unit,np.pi/2,21))**2
            observed = []
            for x in example():
                mean = np.mean(abs(A@(S*x).T)**2,axis=1)
                p = np.linalg.solve(V,mean)
                np.testing.assert_allclose(p,abs(x)**2,rtol=0,atol=1e-8)
                observed.append(p)
            self.assertAlmostEqual(np.prod(observed[0]/observed[1]),5/9,places=8)


class Geometry(unittest.TestCase):
    def test_29_count_every_four_erasures(self):
        # Four distinct labels are dependent exactly when they form an affine plane.
        from collections import Counter
        census = Counter()
        for deleted in combinations(range(21),4):
            census[rank(H[:,deleted],2)==4,rank(HREV[:,deleted],2)==4] += 1
        self.assertEqual(sum(census.values()),5985)
        self.assertEqual(sum(n for (a,b),n in census.items() if a),28*3**4)
        self.assertEqual(sum(n for (a,b),n in census.items() if b),28*3**4)

    def test_30_all_point_line_flags(self):
        # Generate the lines by direct field incidence, independent of the cyclic list.
        from collections import Counter
        o = c.prev.o
        seen = Counter()
        for x,y,z in c.prev.LABELS:
            line = [i for i,(a,b,d) in enumerate(c.prev.LABELS)
                    if (o.mul(x,a)^o.mul(y,b)^o.mul(z,d))==0]
            self.assertEqual(len(line),5)
            for anchor in line:
                mask = sorted((i-anchor)%21 for i in line if i!=anchor)
                stable = sorted((4*i)%21 for i in mask)==mask
                K = c.cyclic(mask)
                f = [i for i in range(21) if i not in mask]
                seen[stable,rank(K,2),rank(K[:,f],2)] += 1
        self.assertEqual(seen,{(True,17,17):42,(False,20,17):63})
