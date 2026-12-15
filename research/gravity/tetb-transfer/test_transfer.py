"""Study 18. Exact identities plus one independent continuous-time calculation."""
from itertools import permutations
import unittest
import numpy as np
import sympy as sp
from scipy.linalg import expm

import transfer as t
from transfer import (E, M, U, W, K, P, J, B, R, I, Z, ODD, H, L, PORT, X, Y, cell,
                      WORDS, INNER, DIGITS, GATES, A_TILES, B_TILES, LATERAL, BASE)

eq = np.testing.assert_array_equal


def native_action(p):
    # Label both chambers by the same permutation. Transform the three polar
    # origin coordinates by the orthogonal lift from the tetrahedral rows.
    action = np.zeros_like(H)
    for offset in (0,4):
        def col(a,b):
            return cell.F[a+offset][:,([j for j in DIGITS if j!=a]+[a]).index(b)]
        for a in DIGITS:
            for b in DIGITS:
                action += np.outer(col(p[a],p[b]),col(a,b))
    frame = np.column_stack([np.ones(4,int),cell.A])
    action[np.ix_(cell.O,cell.O)] = frame[list(p)].T@frame//4
    return action


class Geometry(unittest.TestCase):
    def test_01_radii_and_shared_membership(self):
        counts = {}
        for w in WORDS:
            a,b,c = cell.A[list(w)]
            z = 4*a+2*b+c
            counts[z@z] = counts.get(z@z,0)+1
            self.assertEqual(z@z==35,w in INNER)
            self.assertEqual(t.r.h.shared(*divmod(t.address(w),8)),w not in INNER)
        self.assertEqual(sum(counts.values()),64)
        self.assertEqual((len(counts),min(counts),counts[35]),(5,35,24))

    def test_02_reconstruct_all_interior_junctions(self):
        vertices = {}
        for w in WORDS:
            for v in DIGITS:
                q = tuple(np.bincount([*([w[0]]*4),w[1],w[1],w[2],v],minlength=4))
                vertices.setdefault(q,[]).append(w)
        self.assertEqual(sum(len(ws)>1 for ws in vertices.values()),126)
        buried = [ws for q,ws in vertices.items() if min(q)>0]
        self.assertEqual(len(buried),12)
        for a,b in buried:
            self.assertEqual(t.contact(a),b)
            self.assertEqual(t.contact(b),a)

    def test_03_isometric_seed(self):
        eq(M.T@M,2*t.J24)
        eq(M@M.T,2*t.J24)
        eq(U.T@U,2*t.J24)
        eq(U@U.T,I-t.perm(WORDS,lambda w:(w[0],w[2],w[1])))
        self.assertEqual(sp.Matrix(E.T@U).rank(),12)

    def test_04_equivariance_and_frame_sign(self):
        sign = []
        for p in permutations(DIGITS):
            G = t.perm(INNER,lambda w:t.relabel(p,w))
            T = t.tensor_action(p)
            eq(M@G,T@M)
            eq(U@T,t.perm(WORDS,lambda w:t.relabel(p,w))@U)
            self.assertEqual(np.trace(T),24*int(p==tuple(DIGITS)))
            sign.append((-1)**sum(p[a]>p[b] for a,b in t.combinations(DIGITS,2)))
        # Signed sum cancels the incident columns of the seed.
        out = M@np.array(sign)
        eq(abs(out),[2*int(a!=b and a!=c) for a,b,c in t.BASIS])

    def test_05_all_twelve_contact_hadamards(self):
        incident = np.diag([1 if a==b or a==c else -1 for a,b,c in t.BASIS])
        eq(M@E.T@B@E,incident@M)
        for a,b,c in INNER:
            d = 6-a-b-c
            x = M[:,INNER.index((a,b,c))]
            y = M[:,INNER.index((a,b,d))]
            eq(x+y,2*t.tensor(a,a,b))
            eq(x-y,2*t.tensor(a,c,d))

    def test_06_marked_time_parity(self):
        for u in DIGITS:
            phase = np.diag([1 if b==u else -1 for a,b,c in INNER])
            eq(t.torsion_map(u)@M,M@E.T@B@E@phase)
        self.assertFalse(np.array_equal(P@E,B@E))
        eq(P@P,I)
        eq(P@R,R@P)


class Reads(unittest.TestCase):
    def test_07_full_walsh_factorization(self):
        h = np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
        eq(W,np.kron(h,np.kron(h,h)))
        eq(W@W,64*I)
        eq(W@J,J@W)
        eq(W@R,R@W)

    def test_08_compression_loss(self):
        self.assertEqual(sp.Matrix(K).eigenvals(),{8:1,-8:3,4:15,-4:5})
        leakage = (I-E@E.T)@W@E
        self.assertEqual(sp.Matrix(leakage).rank(),20)
        eq(leakage.T@leakage,64*t.J24-K@K)

    def test_09_wedge_read_closed_and_inequivalent(self):
        eq(2*W@U,U@U.T@W@U)
        q = U.T@W@U
        eq(q@q,256*t.J24)
        self.assertEqual((np.trace(q),np.trace(K)),(0,24))
        self.assertEqual(sp.Matrix(K@(E.T@B@E)-(E.T@B@E)@K).rank(),16)

    def test_10_three_four_dimensional_splits(self):
        for T in [B,J,P]:
            eq(T@Z,Z@T)
            eq(T@T,I)
            for s in [-1,1]:
                self.assertEqual(sp.Matrix(E.T@Z@(I+s*T)@E).rank(),4)
        eq(GATES[7]@E,J@E)
        self.assertEqual(np.trace((I-E@E.T)@Z),42)

    def test_11_joint_retained_counts(self):
        for a,b,count in [(B,J,16),(B,P,14),(J,P,15)]:
            eq(a@b,b@a)
            self.assertEqual(sp.Matrix(E.T@Z@(I+a)@(I+b)@E).rank()+13,count)

    def test_12_discriminating_probes(self):
        eq(J@X,X)
        eq(B@X,-X)
        eq(P@X,X)
        eq(J@Y,-Y)
        eq(B@Y,Y)
        eq(P@Y,-Y)
        for v in (X,Y):
            eq(R@v,v)
            self.assertEqual((sum(v),v@v),(0,12))


class Dynamics(unittest.TestCase):
    def test_13_full_native_symmetry(self):
        for p in permutations(DIGITS):
            D = native_action(p)
            eq(D.T@D,np.eye(36,dtype=int))
            eq(D@H,H@D)
            eq(PORT[list(p)]@D,PORT)
            eq(D[0],np.eye(36,dtype=int)[0])
            eq(D@L,L@t.perm(WORDS,lambda w:t.relabel(p,w)))

    def test_14_conditional_prefix_and_first_moment(self):
        self.assertEqual(len(LATERAL),12)
        eq(L[A_TILES],0)
        eq(L[BASE],0)
        eq(L[cell.O],0)
        eq(L@B,L)
        eq(PORT@L,0)
        eq(PORT@H@L,[[-7*int(i!=j and j==b) for i,j,k in WORDS] for b in DIGITS])
        eq((H@H@L@E)[0],2*np.ones(24,int))

    def test_15_whole_odd_space_is_protected(self):
        self.assertEqual(sp.Matrix(ODD).rank(),7)
        for T in [*GATES,W,B,P]:
            eq(ODD@T@ODD,6*T@ODD)
        eq(ODD@ODD,6*ODD)
        # The seven differences transform by sign under any reordering of the nonzero labels.
        for p in permutations((1,2,3)):
            perm = t.perm(WORDS,lambda w:t.relabel((0,*p),w))
            sign = (-1)**sum(p[i]>p[j] for i,j in t.combinations(range(3),2))
            eq(perm@ODD,sign*ODD)

    def test_16_odd_optical_null_all_six_loads(self):
        for a,b in permutations(range(3),2):
            z = t.load(a,b)@ODD
            self.assertEqual(sp.Matrix(z).rank(),1)
            eq(H@H@z,2*H@z)
            for v in [z,H@z]:
                eq(cell.C@v,0)
                eq(v[BASE],0)
                eq(v[cell.O],0)

    def test_17_even_vs_odd_before_and_after_walsh(self):
        eq(L@X,0)
        eq(L@W@Y,8*L@Y)
        eq(PORT@H@L@W@X,8*np.array([21,-7,-7,-7]))
        eq(PORT@H@L@W@Y,0)
        self.assertEqual(np.sum((L@W@X)**2),64*12)
        self.assertEqual(np.sum((L@Y)**2),24)

    def test_18_transfer_inside_a_dark_pair(self):
        v = L@Y
        w = H@v-v
        eq(v[A_TILES],0)
        eq(w[B_TILES],0)
        eq(H@w,w+v)
        self.assertEqual((v@w,v@v,w@w),(0,24,24))

    def test_19_direct_time_integration(self):
        v = L@Y
        w = H@v-v
        for time in [0.13,np.pi/4,np.pi/2,2.71,np.pi]:
            psi = expm(-1j*time*H)@v
            target = np.exp(-1j*time)*(np.cos(time)*v-1j*np.sin(time)*w)
            np.testing.assert_allclose(psi,target,atol=3e-14,rtol=0)
            np.testing.assert_allclose(cell.C@psi,0,atol=4e-14,rtol=0)

    def test_20_full_overlap_control(self):
        G = np.array([[0,2,2,1],[2,0,2,1],[2,2,0,1],[1,1,1,6]])
        for f in cell.F:
            u = f.T@L@Y
            eq(G@u,-2*u)
        self.assertGreater(sum(np.sum((G@f.T@L@Y)**2) for f in cell.F),0)

    def test_21_equal_binary_load_and_different_a_response(self):
        for name,coeff,port in [('012',12,[0,-7,-7,-7]),('102',6,[-21,0,0,0])]:
            u = t.orbit(name)
            z = L@u
            self.assertEqual((u.sum(),z@z),(3,3))
            eq(z[A_TILES],0)
            eq(PORT@H@z,port)
            self.assertEqual(np.sum((H@z)[A_TILES]**2),coeff)

    def test_22_same_filtered_read_opposite_inventory_contrast(self):
        v = L@np.maximum(Y,0)
        w = L@np.maximum(-Y,0)
        self.assertEqual((v@v,w@w),(12,12))
        eq(v-w,L@Y)
        eq(PORT@H@v,PORT@H@w)
        self.assertGreater(np.sum((H@(v-w))[A_TILES]**2),0)

    def test_23_scalar_origin_depends_on_total_only(self):
        # All 12 B lateral columns have identical scalar response. Use powers
        # over the rationals through degree 35, then Cayley-Hamilton.
        row = np.eye(36,dtype=object)[0]
        for _ in range(36):
            self.assertEqual(len(set(row[LATERAL])),1)
            row = row@H

    def test_24_changing_only_inventory(self):
        for u in [t.orbit('012'),t.orbit('012')+t.orbit('102')]:
            self.assertEqual((H@H@L@u)[0],2*u.sum())
            self.assertEqual((H@L@u)[0],0)
            self.assertEqual((L@u)@(L@u),u.sum())


class Recovery(unittest.TestCase):
    def test_25_recovery_certificate(self):
        z = np.column_stack([t.orbit(t.label(w)) for w in t.REPS])
        sums = np.array([[1,1,0,0,0,0,0,0],[0,0,1,1,0,0,0,0],
                         [0,0,0,0,1,0,1,0],[0,0,0,0,0,1,0,1]])
        data = np.vstack([PORT[:2]@H@L,PORT[:1]@H@H@L,PORT[:1]@H@L@W])@z
        reduced = np.array([[0,-21,0,0],[-7,0,-7,-7],[0,54,42,42],[0,0,84,0]])
        eq(data,reduced@sums)
        self.assertNotEqual(sp.Matrix(reduced).det(),0)
        eq(z@sums.T@sums,(I+J)@z)
        self.assertFalse(np.array_equal((I+B)@z,(I+J)@z))

    def test_26_all_digit_choices(self):
        z = np.column_stack([t.orbit(t.label(w)) for w in t.REPS])
        opt = np.vstack([PORT@H,PORT@H@H])
        for a,b in permutations(range(3),2):
            d = opt@t.load(a,b)
            read = np.vstack([d,d@W])
            eq(read@(I-J)@z,0)
            self.assertEqual(sp.Matrix(read@z).rank(),4)
            self.assertEqual(sp.Matrix(d@z).rank(),3)
            self.assertEqual(sp.Matrix(d@W@z).rank(),1)

    def test_27_direct_read_alone_loses_fourth_sum(self):
        eq(L@X,0)
        self.assertGreater(np.sum((PORT@H@L@W@X)**2),0)
        eq(L@W@t.orbit('123'),0)
        self.assertGreater(np.sum((PORT@H@L@t.orbit('123'))**2),0)

    def test_28_no_gain_from_longer_words(self):
        for G in GATES:
            eq(G@t.EVEN,t.EVEN)
        eq(W@t.EVEN,t.EVEN@W)
        eq(W@W@t.EVEN,64*t.EVEN)
        # On the full R-invariant space the odd block remains odd (test 15).
        eq(t.EVEN+ODD,2*Z)

    def test_29_scalar_rejects_walsh_first_inner_input(self):
        eq(np.sum(L@W@E,axis=0),0)
        eq(np.sum(L@E,axis=0),1)

    def test_30_two_equal_loads_different_detectability(self):
        for v in [X,Y]:
            a,b = np.maximum(v,0),np.maximum(-v,0)
            self.assertEqual((a.sum(),b.sum(),a@b),(6,6,0))
            eq(PORT@H@L@a,PORT@H@L@b)
        eq(PORT@H@L@W@np.maximum(Y,0),PORT@H@L@W@np.maximum(-Y,0))
        eq(PORT@H@L@W@np.maximum(-X,0),0)
        eq(PORT@H@L@W@np.maximum(X,0),8*np.array([21,-7,-7,-7]))


if __name__=='__main__':
    unittest.main()
