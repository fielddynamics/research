"""Study 08. Use exact arithmetic except for the continuous-time cross-checks."""
from itertools import permutations, product
from unittest import TestCase
import sympy as s
import paired as p


def equal(A,B):
    return (A-B).applyfunc(s.expand).is_zero_matrix is True


def block_basis():
    T = s.zeros(15,4)
    T[0,0] = 1
    T[1:7,1] = s.ones(6,1)/s.sqrt(6)
    T[7:11,2] = T[11:15,3] = s.ones(4,1)/2
    V = s.zeros(15,9)
    V[1:7,0:3] = p.AXES/s.sqrt(2)
    V[7:11,3:6] = V[11:15,6:9] = p.S/2
    return T,V,s.eye(15)-T*T.T-V*V.T


class Geometry(TestCase):
    def test_opposite_edges(self):
        for i,j in p.EDGES:
            k,l = sorted(set(p.F)-{i,j})
            self.assertEqual(p.midpoint(k,l),(p.midpoint(i,j)+3)%6)
            self.assertEqual(i^j,k^l)

    def test_three_partitions(self):
        parts = p.invariant_partitions()
        expected = {frozenset(frozenset((x,y) for x,y in p.PAIRS if f(x,y)==k)
                              for k in p.F)
                    for f in (lambda a,b:a,lambda a,b:b,lambda a,b:a^b)}
        self.assertEqual(parts,expected)

    def test_swap_selects_matching(self):
        good = [z for z in p.invariant_partitions()
                if z==frozenset(frozenset((y,x) for x,y in g) for g in z)]
        self.assertEqual(len(good),1)
        self.assertTrue(all(len({a^b for a,b in block})==1 for block in good[0]))

    def test_split(self):
        Q = s.Matrix.vstack(*p.unpack())
        self.assertEqual(Q*Q.T,s.eye(16))
        swap = p.perm(p.PAIRS,lambda v:v[::-1])
        self.assertEqual(Q*swap*Q.T,s.diag(s.eye(10),-s.eye(6)))

    def test_gradient(self):
        self.assertEqual(p.B*p.B.T,4*(p.I-p.P))
        self.assertEqual(p.B.rank(),3)

    def test_cycles(self):
        self.assertEqual(p.B*p.CYC,s.zeros(4,3))
        self.assertEqual(p.CYC.T*p.CYC,s.eye(3))
        self.assertEqual(p.B.T*p.B/4+p.CYC*p.CYC.T,s.eye(6))

    def test_dot_label_geometry(self):
        # Every simultaneous permutation of the two indices has a physical
        # permutation on the cell, plus a signed axial action on the three lines.
        E = p.encoder()
        A = p.graph(*s.symbols('u v w'))
        for pi in permutations(p.F):
            Q = p.perm(p.F,lambda i:pi[i])
            F = s.zeros(6)
            for i,j in p.EDGES:
                F[p.midpoint(pi[i],pi[j]),p.midpoint(i,j)]=1
            Y = s.diag(1,F,Q,Q)
            D = Q.det()*p.S.T*Q*p.S/4
            self.assertEqual(Y*A,A*Y)
            self.assertEqual(s.diag(Y,D)*E,E*p.kron(Q,Q))


class Cell(TestCase):
    def test_all_time_invariant_blocks(self):
        T,V,C = block_basis()
        A = p.graph(*s.symbols('u v w'))
        self.assertTrue(equal(T.T*A*V,s.zeros(4,9)))
        self.assertTrue(equal(A*C,2*C))
        b = s.sqrt(6)/2
        L = s.Matrix([[1,-b,b],[-b,0,0],[b,0,2]])
        self.assertTrue(equal(A*V,V*p.kron(L,s.eye(3))))
        self.assertEqual(L.eigenvals(),{-1:1,1:1,3:1})

    def test_origin_cannot_choose_corner(self):
        # Cayley-Hamilton extends the powers 0..14. Work in the 4D scalar block.
        T,V,C = block_basis()
        self.assertEqual(T*T.T+V*V.T+C,s.eye(15))
        self.assertEqual(T[:,0],s.eye(15)[:,0])
        for off in (7,11):
            self.assertEqual((p.I-p.P)*T[off:off+4,:],s.zeros(4))
            for q in range(3):
                self.assertEqual(V[off:off+4,3*q:3*q+3]*p.S.T/2,
                                 p.I-p.P if off==7+4*(q-1) else s.zeros(4))

    def test_full_return_from_three_blocks(self):
        T,V,C = block_basis()
        self.assertEqual(T*T.T-V*V.T+C,p.RETURN)

    def test_scalar_spectrum_no_dark_mode(self):
        # The four even target roots are disjoint from the spectrum of the
        # corner/core principal minor. Its determinant is the resolvent numerator.
        z = s.Symbol('z')
        a = -3/s.sqrt(2)
        B0 = s.Matrix([[-1,a,a],[a,0,0],[a,0,2]])
        minor = B0.charpoly(z).as_expr()
        target = (z+4)*z*(z-2)*(z-4)
        self.assertEqual(s.gcd(minor,target),1)
        self.assertTrue(all(minor.subs(z,r)/s.diff(target,z).subs(z,r)>0
                            for r in (-4,0,2,4)))

    def test_scalar_projection_of_code(self):
        T,_,_ = block_basis()
        Q = T.T*p.encoder()[:15,:]
        self.assertEqual(Q.rank(),2)
        self.assertEqual(Q[0,:],s.zeros(1,16))
        self.assertEqual(Q[2,:],Q[3,:])
        self.assertEqual(Q*p.unpack()[2].T,s.zeros(4,6))

    def test_site_phase_multiplicities(self):
        self.assertEqual((s.eye(15)-p.RETURN).rank(),9)
        self.assertEqual((s.eye(16)-p.paired_return()).rank(),12)
        self.assertEqual((s.eye(18)-p.TURN).rank(),12)


class Paired(TestCase):
    def test_isometry(self):
        E = p.encoder()
        self.assertEqual(E.T*E,s.eye(16))

    def test_no_leakage(self):
        E = p.encoder()
        self.assertEqual(p.TURN*E,E*p.paired_return())

    def test_six_line_cross_check(self):
        E = p.simple_encoder()
        self.assertEqual(E.T*E,s.eye(16))
        self.assertEqual(s.diag(p.RETURN,-s.eye(6))*E,E*p.paired_return())

    def test_fibers(self):
        for d in p.F:
            idx = [4*a+(a^d) for a in p.F]
            self.assertEqual(p.paired_return().extract(idx,idx),p.R)
            self.assertEqual(p.paired_return().extract(idx,sorted(set(range(16))-set(idx))),
                             s.zeros(4,12))

    def test_klein_average(self):
        Q = p.simultaneous()
        self.assertEqual(Q*Q,Q)
        self.assertEqual(Q.rank(),4)
        self.assertEqual(p.paired_return(),2*Q-s.eye(16))

    def test_edge_example(self):
        e = s.eye(16)
        self.assertEqual(2*p.paired_return()[:,1],-e[:,1]+e[:,4]+e[:,11]+e[:,14])

    def test_wrong_phase_and_dropped_lines(self):
        E = p.encoder()
        wrong = E.T*s.diag(p.RETURN,s.eye(3))*E
        self.assertEqual((wrong-p.paired_return()).rank(),3)
        self.assertEqual((E[:15,:].T*p.RETURN*E[:15,:]).rank(),13)

    def test_no_antipodal_exchange(self):
        E = p.encoder()
        wrong = E.T*s.diag(1,s.eye(6),p.R,p.R,-s.eye(3))*E
        self.assertEqual((wrong-p.paired_return()).rank(),3)


class Route(TestCase):
    def test_equality_phase(self):
        self.assertEqual(p.character_sign(),s.diag(*[1 if a==b else -1 for a,b in p.PAIRS]))

    def test_four_reference_equivalence(self):
        # Independently reconstruct the four translated phases of study 07.
        Z = s.diag(*[-1 if a and not b else 1 for a,b in p.PAIRS])
        D = s.eye(16)
        for r in p.F:
            T = p.perm(p.PAIRS,lambda v:(v[0]^r,v[1]^r))
            D = D*T*Z*T.T
        self.assertEqual(D,p.character_sign())

    def test_add(self):
        self.assertEqual(p.add(),p.perm(p.PAIRS,lambda v:(v[0]^v[1],v[1])))

    def test_fan(self):
        self.assertEqual(p.fan(),p.perm(p.TRIPLES,lambda v:(v[0]^v[2],v[1]^v[2],v[2])))

    def test_relative_coordinate_interchange(self):
        Q = p.perm(p.TRIPLES,lambda v:(v[0]^v[1],v[1],v[1]^v[2]))
        S = p.perm(p.TRIPLES,lambda v:(v[0],v[2],v[1]))
        self.assertEqual(Q*Q,s.eye(64))
        self.assertEqual(Q*S*Q,p.fan())
        self.assertEqual((s.eye(64)-p.fan()).rank(),24)

    def test_individual_steps(self):
        for k in (1,2,3):
            self.assertEqual(p.route(k),p.perm(p.TRIPLES,
                lambda v:(p.MUL[k][v[2]],v[0]^v[2],v[1]^v[2])))

    def test_grade_detector(self):
        d = s.diag(*[int(b!=0 and c==0) for a,b,c in p.TRIPLES])
        pre = s.diag(*[int(a!=b and b==c) for a,b,c in p.TRIPLES])
        for k in (1,2,3):
            self.assertEqual(p.route(k).T*d*p.route(k),pre)
        self.assertEqual(pre.trace(),12)

    def test_cycle_and_positions(self):
        for k in (2,3):
            A = p.route(k)
            v = s.eye(64)[:,16]
            seq = []
            for _ in range(21):
                seq.append(p.point(p.TRIPLES[list(v).index(1)]))
                v = A*v
            self.assertEqual(len(set(seq)),21)
            self.assertEqual([i for i,(_,b,c) in enumerate(seq) if b and not c],[1,4,14,16])
            self.assertEqual(v,s.eye(64)[:,16*k])

    def test_twist_remains_a_choice(self):
        A = p.route(1)
        self.assertEqual(A**4,s.eye(64))
        self.assertNotEqual(A**2,s.eye(64))


class Clock(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = p.numerical()

    def test_independent_exponential(self):
        self.assertLess(self.rows[16][3],1e-12)
        self.assertLess(self.rows[-1][4],1e-12)

    def test_intermediate_origin(self):
        self.assertTrue(0.60<self.rows[4][1]<0.61)
        self.assertLess(self.rows[16][1],1e-24)
        self.assertLess(self.rows[16][2],1e-24)
        self.assertGreater(self.rows[4][2],0.9)
