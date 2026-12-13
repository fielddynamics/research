import csv
import unittest
from itertools import product
from shells import *
import constitutive as model

def zero(A):
    return A.applyfunc(s.expand)==s.zeros(*A.shape)

class Chamber(unittest.TestCase):
    def test_rows(self):
        for i,j in product(range(8),repeat=2):
            labels=[2*a+b for a,b in zip(cube[i],cube[j])]
            self.assertEqual(2*H.extract(labels,[1,2,3]),
                X[i,:].T.row_join(X[j,:].T).row_join(X[i,:].multiply_elementwise(X[j,:]).T))

    def test_dual(self):
        self.assertEqual((D*X).T*X,s.zeros(3))
        self.assertEqual(K,D*X*N*X.T*D/8)
        self.assertEqual(dual*X,X*N)
        self.assertEqual(K*dual,s.zeros(8))
        self.assertEqual(K*flip,K)
        self.assertEqual(flip*dual,-dual)
        for k in range(8):
            self.assertEqual(D*mask(k),mask(7-k))

    def test_chamber_tensor(self):
        ids=[0,2,4,3,5,1]
        for a,sign in [(K,1),(dual,-1)]:
            block=s.Matrix([[1,sign],[sign,1]])/2
            self.assertEqual(a.extract(ids,ids),s.kronecker_product(block,N))
        self.assertEqual(K[6:,:],s.zeros(2,8))

    def test_modes(self):
        for m in range(6):
            u=angular(m)[1:7,0].col_join(s.zeros(2,1))
            for k,j in [(dual,1),(K,2)]:
                self.assertTrue(zero(k**2*u+(3*u if m in (j,6-j) else 0*u)))

    def test_brackets(self):
        self.assertEqual(P.rank(),4)
        self.assertEqual(P*P,P)
        gen=[Z,T1,T2,T3]
        self.assertEqual(s.Matrix.hstack(*(a.reshape(64,1) for a in gen)).rank(),4)
        for a,b,c in [(T1,T2,T3),(T2,T3,T1),(T3,T1,T2)]:
            self.assertEqual(comm(a,b),c)
            self.assertEqual(comm(Z,a),s.zeros(8))
            self.assertEqual(a.T,-a)
            self.assertEqual(4*a*a,-P)

    def test_flows(self):
        # a right-angle rotation of the transverse vector accompanies the swap
        self.assertEqual(2*T1,flip*Z)
        self.assertNotEqual(2*T1,flip*P)
        self.assertEqual((2*T1)**2,-P)
        for a in [K,dual]:
            self.assertEqual(a**3,-3*a)
            u=s.symbols('u',real=True)
            F=I+s.sin(u)*a/R+(1-s.cos(u))*a**2/3
            self.assertTrue((F.diff(u)-a*F/R).applyfunc(s.simplify).is_zero_matrix)

    def test_directional_weights(self):
        e=s.eye(3)
        for i in range(3):
            for sign in [-1,1]:
                for j in range(3):
                    d=sign*(e[:,i]-e[:,j]) if j!=i else sign*e[:,i]
                    pairs=[(a,b) for a,b in product(range(8),repeat=2)
                           if delta(cube[a],cube[b])==tuple(d)]
                    if j==i:
                        m=sum((K[a,b]*X[a,:].T for a,b in pairs),s.zeros(3,1))
                        self.assertEqual(m,N*d)
                    else:
                        self.assertEqual(sum(D[a,a]*K[a,b] for a,b in pairs),sign*N[i,j])

    def test_support(self):
        def support(a):
            return {length2(project(delta(x,y))) for i,x in enumerate(cube)
                    for j,y in enumerate(cube) if a[i,j]}
        self.assertEqual([support(a) for a in [Z,T1,T2,T3]],[{3},{1},{3},{1,4}])
        self.assertEqual(aggregate(D*K),s.Matrix([0]*7+[1,-1]*3+[0]*6))
        for k in range(8):
            self.assertTrue(aggregate(mask(k)*K)[13:,:].is_zero_matrix)

    def test_profiles(self):
        self.assertEqual(aggregate(K),s.zeros(19,1))
        self.assertEqual(aggregate(mid),s.Matrix([-6]+[0]*6+[1]*6+[0]*6))
        self.assertEqual(aggregate(jump),s.Matrix([0]+[-1]*6+[0]*6+[1]*6))
        self.assertEqual(aggregate(mid).dot(aggregate(jump)),0)
        self.assertEqual(3*D*comm(T1,T2),jump)

class Complex(unittest.TestCase):
    def test_chain(self):
        self.assertEqual((len(sites),len(edges),len(faces)),(19,42,24))
        self.assertTrue((d1*d0).is_zero_matrix)
        self.assertEqual([m.to_DM().rank() for m in [d0,d1,dirac]],[18,24,84])
        self.assertEqual(dirac**2,s.diag(lap,d0*d0.T+d1.T*d1,d1*d1.T))

    def test_reduction(self):
        for m in [1,2,-1,-2]:
            U=angular(m)
            self.assertTrue(zero(U.H*U-6*s.eye(3)))
            self.assertTrue(zero(lap*U-U*block(m)))

    def test_spectra(self):
        x=s.symbols('x')
        a,b=[block(m).charpoly(x).as_expr() for m in [1,2]]
        self.assertEqual(a,x**3-12*x**2+40*x-26)
        self.assertEqual(b,s.expand((x-2)*(x**2-12*x+34)))
        self.assertEqual(s.gcd(a,b),1)

    def test_weighted(self):
        w,L=weighted()
        self.assertEqual(len(w),7)
        tr=[s.expand((angular(m).H*L*angular(m)).trace()/6) for m in [1,2]]
        self.assertEqual(tr[1]-tr[0],2*w[1,2])

class Sextic(unittest.TestCase):
    def setUp(self):
        x,y=s.symbols('x y',real=True)
        self.v=s.Matrix([x,y,-x-y])
        self.w=N*self.v
        self.r=self.v.dot(self.v)
        self.disc=s.prod(self.w)**2

    def test_frame(self):
        self.assertEqual(H[:,1:]*self.v,s.Matrix([0,*self.v]))
        self.assertEqual(H[:,1:]*self.w,s.Matrix([0,*self.w]))
        self.assertEqual(s.expand(self.w.dot(self.w)-3*self.r),0)

    def test_discriminant(self):
        self.assertEqual(s.expand(self.disc+27*s.prod(self.v)**2-self.r**3/2),0)
        for u in [self.v,self.w]:
            self.assertEqual(s.expand(sum(t**4 for t in u)-u.dot(u)**2/2),0)
        self.assertEqual(s.expand(sum(t**6 for t in self.w)-27*self.r**3/4-3*self.disc),0)

    def test_convexity(self):
        a,b,c=s.symbols('a b c')
        f=a-b*c
        det=30*f*(6*f+36*b*c)-900*b**2*(1-c*c)
        self.assertEqual(s.expand(det-180*(a*a-5*b*b+4*a*b*c)),0)
        lam=s.symbols('lambda')
        self.assertEqual(s.simplify(det.subs({a:1+lam/4,b:lam/4,c:-1})),s.expand(180*(1-lam)*(1+lam/2)))
        self.assertEqual(s.simplify(det.subs({a:1+lam/4,b:lam/4,c:1})),180*(1+3*lam/2))
        self.assertEqual(27*(1+s.Rational(74,27)/2),64)
        self.assertGreater(model.sextic(model.np.pi/12,model.FIT),model.hexagon(model.np.pi/12))

    def test_channel_product(self):
        t=s.symbols('t')
        product_=s.prod(1-t*t*x*x for x in self.w)
        self.assertEqual(s.expand(product_-(1-3*t*t*self.r/2)**2+t**6*self.disc),0)

    def test_contours(self):
        import numpy as np
        for h in [.25,.5,.75,.9,.99,.999]:
            for a in np.linspace(0,np.pi/6,31):
                r=model.channel(a,h)
                u=np.array([2.,-1,-1])/np.sqrt(6)
                n=np.array(N,float)
                w=n@(r*(np.cos(a)*u+np.sin(a)*n@u/np.sqrt(3)))
                z=h*w/np.sqrt(6)
                self.assertLess(max(abs(z)),1)
                self.assertAlmostEqual(np.prod(1-z*z),(1-h*h)**2,places=11)
                self.assertTrue(model.hexagon(a)-1e-12<=r<=2+1e-12)

    def test_angular_gap(self):
        c4,c6=s.symbols('c4 c6')
        main=s.Matrix([2,-1,-1])/s.sqrt(6)
        midpoint=s.Matrix([0,1,-1])/s.sqrt(2)
        def field(v):
            h4=sum(x**4 for x in v)-s.Rational(3,5)
            return c4*h4+c6*(s.prod(v)**2+h4/22-s.Rational(1,105))
        self.assertEqual(field(main)-field(midpoint),c6/54)

    def test_aqual(self):
        with (HERE.parent/'03-aqual-mev/responses.csv').open() as f:
            old=list(csv.DictReader(f))
        for row in old:
            out=model.gap(int(row['branch']),float(row['share']))
            self.assertAlmostEqual(out['gap'],float(row['H6'])/54,places=12)
            G=out['gap']
            gap=float(row['d_difference'])
            for field,t in [('f_singlet',-7*gap/11+720*G/1573),
                            ('f_axial',28*gap/55+480*G/1573)]:
                self.assertAlmostEqual(float(row[field])-float(row['f_other']),t,places=12)

if __name__=='__main__':
    unittest.main(verbosity=2)
