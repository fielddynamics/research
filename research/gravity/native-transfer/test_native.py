"""Thirty independent checks on Study 19. Exact integers unless stated."""
import sys
import unittest
from itertools import permutations, combinations
import numpy as np
import sympy as sp
from scipy.linalg import expm
import native as m
from native import H,C,O,E,A,B,ROW,COL,REV,V,VB,VA,v,w,D,PAIRS,AB,TILES
from refine import mesh,trial

sys.path.insert(0,str(m.ROOT.parent/'tetb-transfer'))
import transfer as old

eq = np.testing.assert_array_equal
near = np.testing.assert_allclose
eye = sp.eye(36)
h = sp.Matrix(H)
X = m.EXCHANGE
frame = np.column_stack([old.orbit(old.label(k)) for k in old.REPS])
moves = [frame.T@p@frame//3 for p in (old.B,old.J,old.P)]
perm4 = list(permutations(D))


def loaders():
    a = sp.Matrix(V)
    proj = a*(a.T*a).inv()*a.T
    prefix = sp.Matrix(B.T@old.L)
    # Common factor 24 clears denominators without changing the image.
    for sign in [1,-1]:
        mat = 12*sp.Matrix(m.I+sign*REV)*proj*prefix
        assert all(x.is_Integer for x in mat)
        yield np.array(mat,dtype=int)


class Native(unittest.TestCase):
    def test_01_necessity(self):
        eq(C[:4,AB[1]]@C[:4,AB[1]].T,36*np.eye(4))
        eq(C[4:]@B,ROW)
        eq(C[:4]@H@B,-7*COL)
        self.assertEqual(sp.Matrix(m.CONSTRAINT).rank(),7)

    def test_02_sufficiency(self):
        eq(H@VB,VB+VA)
        eq(H@VA,VB+VA)
        both = np.column_stack([VB,VA])
        eq(C@both,0)
        eq(both[O],0)
        self.assertEqual(sp.Matrix(both).rank(),10)

    def test_03_spectral_exhaustion(self):
        for sign in [-1,1]:
            eq(H@(VB+sign*VA),(1+sign)*(VB+sign*VA))
            self.assertEqual((h-(1+sign)*eye).to_DM().rank(),31)

    def test_04_independent_preparation(self):
        eq(old.L@old.Y,2*v)
        eq([v@v,w@w,v@w],[6,6,0])
        near(expm(-1j*H*np.pi/2)@VB,-VA,atol=1e-13)

    def test_05_scalar_taylor(self):
        eq((H@B)[0],0)
        eq((H@H@B)[0],2)
        self.assertGreater(v.max(),0)
        self.assertLess(v.min(),0)

    def test_06_all_powers(self):
        row = E[0].astype(object)
        for _ in range(36):
            eq(row@B,(row@B)[0])
            eq(row@VB,0)
            row = row@H

    def test_07_exchange_charge(self):
        eq(X.T,X)
        eq(X@X,E)
        eq(X@H,H@X)
        self.assertTrue(np.any(H@A@A.T!=A@A.T@H))
        eq(X@v,w)

    def test_08_continuity(self):
        a,b = [np.diag(E[idx].sum(axis=0)) for idx in AB]
        self.assertTrue(np.any((a-b)@H!=H@(a-b)))
        eq(VA.T@H@VB,V.T@V)
        psi = 3*v-4j*w
        j = 2*H*np.imag(np.outer(psi.conj(),psi))
        eq(j,-j.T)
        eq(j[O],0)
        eq(j[np.ix_(*AB)].sum(),24*6)
        bonds = {(i,k):j[k,i] for i in AB[1] for k in AB[0] if j[k,i]}
        self.assertEqual(bonds,dict.fromkeys([(19,12),(20,8),(23,11),(24,4),(27,7),(28,3)],24))
        eq(j.sum(axis=1),2*np.real(psi.conj()*(-1j*H@psi)))


class Registration(unittest.TestCase):
    def test_09_gradients(self):
        for p,t in zip((old.B,old.J,old.P),moves):
            eq(p@frame,frame@t)
            eq(t,t.T)
            eq((np.eye(8)+t)@(np.eye(8)+t),2*(np.eye(8)+t))
            self.assertEqual(np.trace(t),0)
        self.assertEqual(len({t.tobytes() for t in moves}),3)

    def test_10_work_metric(self):
        eq(old.E.T@old.L.T@old.L@old.E,old.J24+old.E.T@old.B@old.E)
        z = np.arange(1,9)
        for t in moves:
            a = np.outer((np.eye(8)+t)@z,z)
            self.assertTrue(np.any(a!=a.T))

    def test_11_rank_one(self):
        u = np.ones((12,64),int)
        self.assertEqual(sp.Matrix(u).rank(),1)
        self.assertTrue(np.any(A.T@H@B@u))
        self.assertTrue(np.any(C@B@u))
        eq((B@u)@old.Y,0)

    def test_12_minimality(self):
        for sign,dim in [(1,2),(-1,3)]:
            basis = sp.Matrix((m.I+sign*REV)@V).columnspace()
            self.assertEqual(len(basis),dim)
            q = sp.Matrix.hstack(*basis)
            left = (q.T*q).inv()*q.T
            total = 0
            for p in perm4:
                a = sp.Matrix(m.permutation(p))*q
                eq(q*left*a,a)
                total += sp.trace(left*a)**2
            self.assertEqual(total,24)

    def test_13_equivariance(self):
        for u,r in zip(loaders(),[2,3]):
            self.assertEqual(sp.Matrix(u).rank(),r)
            eq(m.CONSTRAINT@u,0)
            for p in perm4:
                act = old.perm(old.WORDS,lambda z:old.relabel(p,z))
                eq(m.permutation(p)@u,u@act)
                tiles = np.column_stack([m.cell.F[p[i%4]+4*(i//4)][:,3]
                                         for i in range(8)])
                perm = m.permutation(p)
                g = A@perm@A.T+B@perm@B.T+tiles@E[m.cell.base]
                g[0,0] = 1
                g[33:,33:] = m.cell.A[list(p)].T@m.cell.A//4
                eq(g@g.T,E)
                eq(g@H,H@g)

    def test_14_oriented_loader(self):
        s,a = loaders()
        eq(s@old.Y,0)
        eq(B@a@old.Y,48*v)
        eq(REV@a,-a)


class Refinement(unittest.TestCase):
    def test_15_compression(self):
        for d in range(4):
            n = 2**d
            f,e,i,j = mesh(d,n**7)
            eq([*f.shape,i,j],[32*n*n+4]*2+[48*n*(n-1),96*n])
            eq((e.T@e).toarray(),E)
            eq((e.T@f@e).toarray(),H)

    def test_16_detail_growth(self):
        for d in range(5):
            f,e,_,_ = mesh(d)
            err = f@(e@VB)-e@(H@VB)
            eq(err.T@err,5*(2**d-1)*(V.T@V))
            if d==1:
                self.assertEqual(sp.Matrix(((f@e-e@H)*2).astype(int)).to_DM().rank(),32)

    def test_17_fixed_coupling(self):
        for d,ref in enumerate([1,.6078480184,.1084558707,.02679802414]):
            self.assertAlmostEqual(trial(d)[6],ref,places=9)

    def test_18_stiff_control(self):
        f,e,_,_ = mesh(1,128)
        out = expm(-1j*f.toarray()*np.pi/2)@(e@v)
        self.assertGreater(np.linalg.norm(out[:64])**2/6,.99)


class Response(unittest.TestCase):
    def test_19_native_cubic(self):
        t = H[np.ix_(TILES,TILES)]
        a = m.origin_vectors()
        q = a[:,1:]
        for j,val in enumerate([8,-8,72]):
            z = np.linalg.matrix_power(t,j)@q
            eq(q.T@z,val*np.eye(3))
            eq(a[:,0]@z,0)
        eq((t@t@t+2*t@t-11*t+4*np.eye(32))@q,0)

    def test_20_schur(self):
        t = sp.Matrix(H[np.ix_(TILES,TILES)])
        q = sp.Matrix(m.origin_vectors()[:,1:])
        self.assertEqual(abs(H).sum(1).max(),13)
        for lam in map(sp.Integer,[14,16]):
            z = lam*sp.eye(3)-q.T*(lam*sp.eye(32)-t).inv()*q
            self.assertEqual(z,m.polar_stiffness(lam)*sp.eye(3))

    def test_21_penalty(self):
        u,k = sp.symbols('u k',positive=True)
        r,b,t,l = m.soft(u,k)
        self.assertEqual(sp.factor(sp.diff(b,u)/sp.diff(r,u)-l),0)
        self.assertEqual(sp.factor(k*(b-u)-u**2/(1-u)),0)
        self.assertEqual(sp.cancel(sp.limit(t,u,1,dir='-')-1/(1+k)),0)
        self.assertEqual(m.soft(sp.Rational(1,2),2),tuple(map(sp.Rational,
                          ['5/4','3/4','3/5','5/11'])))

    def test_22_hard_limit(self):
        u,k = sp.symbols('u k',positive=True)
        r,b,t,l = m.soft(u,k)
        for expr in [b-r/(1+r),t-1/(1+r),l-1/(1+r)**2]:
            self.assertEqual(sp.limit(sp.cancel(expr),k,sp.oo),0)
        a = sp.Matrix(m.cell.A)/2
        self.assertEqual(a*a.T,sp.eye(4)-sp.ones(4)/4)

    def test_23_average(self):
        t,x = sp.symbols('t x',real=True)
        avg = sp.integrate(sp.sin(t)**2,(t,0,sp.pi))/sp.pi
        self.assertEqual(avg,sp.Rational(1,2))
        self.assertEqual(sp.solve(avg-1/(1+x),x),[1])
        self.assertEqual(sp.cancel((1-(x-1)/(x+1))/2-1/(1+x)),0)


class Connection(unittest.TestCase):
    def test_24_decode(self):
        zero = np.zeros(12,int)
        columns = []
        for x,y in [(a,zero) for a in V.T]+[(zero,a) for a in V.T]:
            z = m.torsion(x,y)
            eq(z,-z.swapaxes(1,2))
            eq([z[i,i,j] for i,j in PAIRS],x)
            eq([sum(z[i,j,k] for k in D if k!=i and k!=j)
                for i,j in PAIRS],3*y)
            eq((z*z).sum(),2*(x@x+3*y@y))
            columns.append(z.flatten())
        self.assertEqual(sp.Matrix(np.stack(columns)).rank(),10)

    def test_25_leg_action(self):
        x,y = V[:,0],V[:,2]
        z = m.torsion(x,y)
        for p in perm4:
            g = m.permutation(p)
            eq(m.torsion(g@x,g@y)[np.ix_(p,p,p)],z)
        swap = (1,0,2,3)
        eq([2*np.trace(m.permutation(swap)),np.trace(old.tensor_action(swap))],[4,0])

    def test_26_metric(self):
        for b in V.T:
            for x,y in [(b,0*b),(0*b,-REV@b)]:
                z = m.torsion(x,y)
                k = m.contorsion2(z)
                eq(k,-k.transpose(2,1,0))
                eq(k-k.swapaxes(1,2),2*m.ETA[:,None,None]*z)

    def test_27_edges(self):
        eta = np.diag(m.ETA)
        k = m.contorsion2(m.torsion(3*m.TRI,-4*REV@m.TRI))
        for vertices in [m.cell.A,-m.cell.A]:
            for p,q in combinations(vertices,2):
                g = eta@np.einsum('abc,b->ac',k,np.r_[0,p-q])
                eq(g.T@eta+eta@g,0)
                u = expm(-g/10)
                near(u.T@eta@u,eta,atol=1e-12)


class Source(unittest.TestCase):
    def test_28_first_terms(self):
        a = m.source_terms(3)
        self.assertEqual(a[1][0],-sp.I)
        self.assertEqual(sp.Matrix(C)*a[1],sp.zeros(8,1))
        self.assertEqual(sp.Matrix(C)*a[2],3*sp.ones(8,1))
        for g in (A,B):
            for j in [1,2]:
                self.assertEqual(sp.Matrix(g.T)*a[j],sp.zeros(12,1))
            self.assertEqual(sp.Matrix(g.T)*a[3],sp.I*sp.ones(12,1)/3)

    def test_29_bond_current(self):
        t,e = sp.symbols('t e',real=True)
        a = m.source_terms(3)
        eq([v[23],v[30],H[23,30]],[1,0,-1])
        def psi(i):
            return v[i]+e*sum(a[j][i]*t**j for j in range(1,4))
        j = 2*H[23,30]*sp.im(sp.conjugate(psi(23))*psi(30))
        self.assertEqual(sp.expand(j).coeff(e,1),-2*t**3/3)
        eq((H@H@B)[0],(H@H@A)[0])

    def test_30_controls(self):
        eq(np.outer(E[0],E[0])@np.column_stack([VB,VA]),0)
        z = E[0].astype(object)
        for _ in range(36):
            eq(z@VA,0)
            eq(z@VB,0)
            z = H@z
