"""Exact tests on the matrices, label orbits, detector and lower-bound identities."""
import unittest
from itertools import product, permutations, combinations
from collections import Counter
import sympy as s

from bridge import (F,M,I,P,J,H,W,R,V,POINTS,point,kron,wire,anchored,phase,
                    shift,turn,permutation,add_pair,fan,circuit,step,cycles,
                    schedules,overlaps)

PAIR = tuple(product(F,repeat=2))
MASK = (1,4,14,16)
OTHER = (1,6,8,18)


def sig(x,y):
    return 1 if x == 0 or y == 0 or x == y else -1


def supports(v):
    return tuple(bool(x) for x in v)


def profile_matrix():
    return s.Matrix([[int(supports(v)==z) for z in product((0,1),repeat=3)] for v in V])


def projective_basis():
    return s.Matrix([[int(any(v) and point(v)==u) for u in POINTS] for v in V])


class Resources(unittest.TestCase):
    def test_local_walsh(self):
        self.assertEqual(2*H,s.Matrix(4,4,sig))
        self.assertEqual(W,H.extract([0,1,3,2],F))
        self.assertEqual(H*H,I)
        self.assertEqual(W*W,I)

    def test_gather_scatter(self):
        gather = kron(I,s.ones(1,4)/2)
        self.assertEqual(wire(),s.eye(16)+gather.T*(R-I)*gather)
        self.assertEqual(wire()**2,s.eye(16))

    def test_support_classes(self):
        D = profile_matrix()
        self.assertEqual(D.rank(),8)
        self.assertEqual(sorted(Counter(map(supports,POINTS)).values()),[1,1,1,3,3,3,9])

    def test_single_slot_generators(self):
        local = s.Matrix([[1,0],[0,1],[0,1],[0,1]])
        fixes = [permutation(F,lambda x:p[x]) for p in permutations(F) if not p[0]]
        for A in [H,W,R,J,P]+fixes:
            self.assertEqual(local.row_join(A*local).rank(),2)

    def test_return_preserves_profiles(self):
        D = kron(s.Matrix([[1,0],[0,1],[0,1],[0,1]]),s.Matrix([[1,0],[0,1],[0,1],[0,1]]))
        for A in (wire(),anchored(0)):
            self.assertEqual(D.row_join(A*D).rank(),4)
        self.assertGreater(D.row_join(anchored(1)*D).rank(),4)

    def test_address_shift_and_frequency_shift(self):
        for r in F:
            S = s.diag(*[(-1)**(M[r][x] >> 1) for x in F])
            self.assertEqual(W*S*W,shift(r))
            self.assertEqual(W*shift(r)*W,S)
        self.assertEqual(turn(2)*shift(1)*turn(2).T,shift(2))

    def test_single_point_cost_model(self):
        C = kron(I,J)*anchored(0)
        self.assertEqual(C,s.eye(16)-2*s.diag(1,*([0]*15)))
        self.assertEqual((kron(C,I)-s.eye(64)).rank(),4)


class Construction(unittest.TestCase):
    def test_anchor_signs(self):
        for r in F:
            self.assertEqual(anchored(r),s.diag(*[(-1)**int(t!=r and c==r) for t,c in PAIR]))

    def test_phase(self):
        self.assertEqual(phase(),s.diag(*[sig(t,c) for t,c in PAIR]))

    def test_reference_order(self):
        gates = [anchored(r) for r in F]
        for a,b in combinations(gates,2):
            self.assertEqual(a*b,b*a)
        raw = s.prod(gates)
        for p in permutations(F):
            g = permutation(F,lambda x:p[x])
            self.assertEqual(kron(g,g)*raw*kron(g,g).T,raw)

    def test_one_addition(self):
        self.assertEqual(add_pair(),permutation(PAIR,lambda v:(v[0]^v[1],v[1])))

    def test_two_additions(self):
        self.assertEqual(fan(),permutation(V,lambda v:(v[0]^v[2],v[1]^v[2],v[2])))

    def test_full_operator(self):
        for k in (1,2,3):
            self.assertEqual(circuit(k),permutation(V,lambda v:step(v,k)))

    def test_pullback_on_addresses(self):
        # C takes a frequency label to Lv. On functions it pulls back by L^T.
        X = kron(W,W,W)
        A = permutation(V, lambda v:(v[1],v[2],M[2][v[0]]^v[1]^v[2]))
        self.assertEqual(X*circuit(2)*X,A.T)

    def test_contrast_action(self):
        B = projective_basis()
        self.assertEqual(B.T*B,3*s.eye(21))
        for k in (2,3):
            C = permutation(POINTS,lambda v:point(step(v,k)))
            self.assertEqual(circuit(k)*B,B*C)
            self.assertEqual(C**21,s.eye(21))
            self.assertEqual(circuit(k)**21,kron(turn(k),turn(k),turn(k)))

    def test_collective_turn(self):
        Q = kron(turn(2),turn(2),turn(2))
        A = fan()
        self.assertEqual(A*Q,Q*A)
        T = kron(turn(2),I,I)
        self.assertNotEqual(A*T,T*A)

    def test_loss_of_independent_invariance(self):
        Z = profile_matrix()
        self.assertGreater(Z.row_join(fan()*Z).rank(),8)


class Measurement(unittest.TestCase):
    def test_all_schedules(self):
        data = list(schedules())
        self.assertEqual(len(data),27)
        self.assertEqual(Counter(r[-1] for r in data),Counter({():15,MASK:6,OTHER:6}))

    def test_coefficient_rule(self):
        for i,j,k,_,mask in schedules():
            self.assertEqual(mask==MASK,M[i][j]==1 and k!=1)
            self.assertEqual(mask==OTHER,M[i][j]!=1 and k==M[M[i][j]][M[i][j]])

    def test_grade_flag(self):
        for i,j,k,_,mask in schedules():
            flag = all((step(v,k,i,j)[2]==0)==(v[1]==v[2]) and
                       (step(v,k,i,j)[1:]==(0,0))==(v[0]==v[1]==v[2]) for v in V)
            self.assertEqual(flag,i==j==1)
            if flag and mask:
                self.assertEqual(mask,MASK)

    def test_no_extra_twist(self):
        self.assertEqual(sorted(map(len,cycles(lambda v:step(v,1)))), [1,2,2,4,4,4,4])

    def test_two_lags(self):
        for i,j,k,_,mask in schedules():
            self.assertEqual(overlaps(i,j,k)[3:]==(0,0),mask==MASK)

    def test_earlier_lags_insufficient(self):
        self.assertEqual(overlaps(1,1,2)[:4],overlaps(1,2,1)[:4])
        self.assertEqual(overlaps(1,1,2)[4],0)
        self.assertEqual(overlaps(1,2,1)[4],4)
        for lag in range(5):
            self.assertTrue(any(mask!=MASK and overlaps(i,j,k)[lag]==overlaps(1,1,2)[lag]
                                for i,j,k,_,mask in schedules()))

    def test_lower_pair_at_step_three(self):
        found = set()
        for i,j,k,_,mask in schedules():
            v = (1,0,0)
            for _ in range(3):
                v = step(v,k,i,j)
            self.assertEqual(v,(k,i,j))
            if overlaps(i,j,k)[3:]==(0,0) and v[1]==v[2]:
                found.add((i,j,k))
        self.assertEqual(found,{(1,1,2),(1,1,3)})

    def test_three_observations_reject_reversal(self):
        for i,j,k,_,mask in schedules():
            def reverse(v):
                return step(tuple(M[x][x] for x in v),k,i,j)
            base = {v for v in POINTS if v[1] and not v[2]}
            group = base
            for _ in range(4):
                group = {point(reverse(v)) for v in group}
            next_group = {point(reverse(v)) for v in group}
            if i==j and not (base & group or base & next_group):
                self.fail(f'reversing counterexample {(i,j,k)}')

    def test_each_observation_needed(self):
        cases = Counter((i==j,m==0,n==0) for rev in (True,False)
                        for i,j,k,_,_ in schedules()
                        for m,n in [overlaps(i,j,k,reverse=rev)[3:]])
        self.assertEqual(cases[True,True,True],2)
        for control in [(False,True,True),(True,False,True),(True,True,False)]:
            self.assertGreater(cases[control],0)

    def test_signed_trace(self):
        U = s.diag(*[1-2*int(b!=0 and c==0) for a,b,c in POINTS])
        self.assertEqual(U.trace(),13)
        for i,j,k,_,mask in schedules():
            C = permutation(POINTS,lambda v:point(step(v,k,i,j)))
            D = U
            for overlap in overlaps(i,j,k):
                D = C*D*C.T
                self.assertEqual((U*D).trace(),5+4*overlap)


class Bounds(unittest.TestCase):
    def test_diagonal_model(self):
        h = kron(H,H,I)
        self.assertEqual(h*fan()*h,s.diag(*[sig(a^b,c) for a,b,c in V]))

    def test_cut_structure(self):
        for index in range(3):
            groups = [(lambda x,y:y),(lambda x,y:y),(lambda x,y:x^y)]
            q = groups[index]
            sizes = Counter(q(x,y) for x,y in PAIR)
            self.assertEqual(set(sizes.values()),{4})
            for v in V:
                p = v[:index]+v[index+1:]
                local_phase = sig(*p) if index < 2 else 1
                self.assertEqual(local_phase*sig(v[index],q(*p)),sig(v[0]^v[1],v[2]))

    def test_saturated_sign_patterns(self):
        # Signs giving maximal overlap with the 4x4 character table.
        S = 2*H
        count = 0
        for a,b in product(product((-1,1),repeat=4),repeat=2):
            A = s.diag(*a)*S*s.diag(*b)
            if sum(A) == 8:
                count += 1
                self.assertEqual(A*s.ones(4,1),2*s.ones(4,1))
                self.assertEqual(s.ones(1,4)*A,2*s.ones(1,4))
        self.assertEqual(count,8)

    def test_subspace_intersections(self):
        for j in F:
            for w in (s.eye(4)[:,0],s.ones(4,1)):
                axis = s.diag(*[int(y==j) for x,y in PAIR])
                parity = s.diag(*[int(x^y==j) for x,y in PAIR])
                for Q, W0 in [(axis,kron(w,I)),(parity,kron(w,I)),(parity,kron(I,w))]:
                    self.assertGreaterEqual(((s.eye(16)-Q)*W0).rank(),3)

    def test_gate_counts(self):
        # Every putative circuit of length <=7 has a saturated cut. If an
        # incident pair uses the wrong slot, the complement needs >=6 gates.
        for ab,ac,bc in product(range(8),repeat=3):
            if ab+ac+bc>7:
                continue
            if min(ab+ac,ab+bc,ac+bc)<4:
                continue
            self.assertIn(4,(ab+ac,ab+bc,ac+bc))
            if ac+bc==4:
                self.assertLess(ab,6)
            elif ab+ac==4:
                self.assertGreater(ab,0)
                self.assertLess(bc,6)
            else:
                self.assertGreater(ab,0)
                self.assertLess(ac,6)
