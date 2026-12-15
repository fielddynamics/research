import unittest
from itertools import product, combinations
import sympy as s
import experiment as e
import dynamics as a


class Origin(unittest.TestCase):
    def test_hamiltonian(self):
        self.assertEqual(e.H.T,e.H)
        self.assertEqual(e.H.rank(),31)
        self.assertEqual(sum(c!=0 for c in e.H),256)
        self.assertEqual(e.W.T*e.W,8*s.eye(8))

    def test_field_origin_and_cayley_hamilton(self):
        self.assertEqual(e.E.T*e.H*e.O,-e.W[:,e.W4])
        v = e.O
        for _ in range(36):
            read=e.modes.T*v
            self.assertEqual(read[[3,5,6,7],:],s.zeros(4))
            v=e.H*v

    def test_parity(self):
        v=e.modes[:,7]
        self.assertEqual(e.H*v,3*v)
        self.assertEqual(e.O.T*v,s.zeros(4,1))
        self.assertEqual(e.W[:,7],s.Matrix([1]*4+[-1]*4))

    def test_core_spectra(self):
        x=e.x
        polys=(x**3+6*x*x-11*x-24,x**4+2*x**3-19*x*x-4*x+32,
               x**3-7*x+2,x-3)
        for k in range(8):
            self.assertEqual(e.poly(k).as_expr(),polys[k.bit_count()])
        for p,q in combinations(polys,2):
            self.assertEqual(s.gcd(p,q),1)

    def test_even_odd_beats(self):
        f,g=a.beat_polynomials()
        self.assertEqual((f.degree(),g.degree()),(54,60))
        self.assertEqual(s.gcd(f,g).degree(),0)
        self.assertEqual(f.eval(0),0)
        self.assertNotEqual(g.eval(0),0)

    def test_label_flip(self):
        for d,k,g in e.LABELS:
            self.assertEqual(e.parity(d&k),-1)
            A=s.Matrix(8,8,lambda i,j: int(e.vertices[i]==(e.vertices[j]^d))*
                       e.parity(k&e.vertices[j]))
            self.assertEqual(A.T,-A)
            self.assertEqual(A**2,-s.eye(8))
            B=e.W.T*A*e.W/8
            self.assertEqual({(i,j) for i,j in product(range(8),repeat=2) if B[i,j]},
                             {(j^k,j) for j in range(8)})

    def test_inversion_and_character(self):
        self.assertEqual(e.H.extract(e.cell.base,e.cell.base),s.Matrix(8,8,lambda i,j:
            -int((e.vertices[i]^e.vertices[j]).bit_count()==1)))
        for i,j in product(range(8),repeat=2):
            self.assertEqual((i^j).bit_count()%2,(i.bit_count()+j.bit_count())%2)


class Measurements(unittest.TestCase):
    def test_frobenius_incidence(self):
        self.assertEqual(len(set(e.LABELS)),28)
        self.assertEqual(e.incidence.T*e.incidence,2*s.eye(7)+2*s.ones(7))
        self.assertEqual(e.incidence*s.ones(7,1),4*s.ones(7,1))

    def test_all_origin_sources(self):
        vec=s.symbols('a:4',real=True)
        imag=s.symbols('b:4',real=True)
        z=e.core(dict(zip(e.W4,[a+s.I*b for a,b in zip(vec,imag)])))
        pairs={i^j:(m,n) for (m,i),(n,j) in combinations(enumerate(e.W4),2)}
        self.assertEqual(set(pairs),set(range(1,7)))
        for val,(d,k,_) in zip(e.skew(z),e.LABELS):
            if k==7:
                self.assertEqual(val,0)
            else:
                i,j=pairs[k]
                self.assertEqual(s.expand(val**2-256*(vec[i]*imag[j]-vec[j]*imag[i])**2),0)

    def test_plucker(self):
        u=s.symbols('p:4')
        v=s.symbols('q:4')
        a,b,c,d,f,g=[u[i]*v[j]-u[j]*v[i] for i,j in combinations(range(4),2)]
        self.assertEqual(s.expand(a*g-b*f+c*d),0)

    def test_sharp_bound_identity(self):
        u,v=s.symbols('u:3'),s.symbols('v:3')
        f=sum(((i+j)/2)**4+((i-j)/2)**4 for i,j in zip(u,v))
        self.assertEqual(s.expand(8*f-sum(i**4+j**4+6*i*i*j*j for i,j in zip(u,v))),0)
        t,p,q=s.symbols('t p q')
        # Transfer probability t between two overlapping coordinates, keeping their sums fixed.
        self.assertEqual(s.diff(6*((p+t)*(q-t)+(1-p-t)*(1-q+t))
                                 +(p+t)**2+(q-t)**2+(1-p-t)**2+(1-q+t)**2,t,2),-16)
        self.assertEqual(s.expand(p**2+q**2+(1-p)**2+(1-q)**2+6*p*q
                                  -s.Rational(3,2)-2*(p+q-s.Rational(1,2))**2-2*p*q),0)

    def test_sharp_state(self):
        w=e.weights(e.sharp)
        self.assertEqual(sum(c!=0 for c in w),24)
        self.assertEqual(e.cost(w),(s.Rational(3,64),s.Rational(19,512)))
        self.assertEqual(e.loads(w),e.incidence*e.subpowers(w)/4)

    def test_time_or_ensemble_bound(self):
        self.assertEqual(e.subpowers(e.mixed),s.Matrix([1]*6+[0])/6)
        self.assertEqual(e.cost(e.mixed),(s.Rational(1,24),s.Rational(7,192)))

    def test_pure_scalar_has_no_normalization(self):
        with self.assertRaises(ValueError):
            e.weights(e.core({0:1}))

    def test_one_more_mode(self):
        w=e.weights(e.flat)
        self.assertEqual(e.cost(e.weights(e.seed)),(s.Rational(1,12),s.Rational(1,24)))
        self.assertEqual(w,s.ones(28,1)/28)
        self.assertEqual(e.loads(w),s.ones(7,1)/7)
        self.assertEqual(e.flat,e.seed+(1+s.I)*e.W[:,7])

    def test_leaves_equality(self):
        dr=e.slopes(e.flat)
        self.assertEqual(sum(dr),0)
        self.assertEqual(dr.dot(dr),s.Rational(552,343))

    def test_currents(self):
        flows=e.currents(e.flat)
        self.assertEqual(len(flows),12)
        self.assertEqual({ij:y for ij,y in flows.items() if y!=0},
                         {(3,7):16,(5,7):16,(6,7):16})

    def test_signal_does_not_fix_charge(self):
        self.assertEqual(e.weights(2*e.flat),e.weights(e.flat))
        self.assertEqual(e.skew(2*e.flat),4*e.skew(e.flat))
        self.assertEqual(e.skew(e.flat.conjugate()),-e.skew(e.flat))


class Action(unittest.TestCase):
    def test_unit_curvature(self):
        self.assertEqual(s.diff(a.C(a.r),a.r,2),1+2*a.b*a.r)

    def test_parallel_closure(self):
        r,b=a.r,a.b
        self.assertEqual(s.expand(s.diff(a.constrained_energy(),r,2)
                         -137-s.Rational(1,28)-2*b*r*(137+s.Rational(1,784))),0)

    def test_relaxation_sign(self):
        self.assertEqual(s.diff(a.signed_probe(),a.r,2),137-s.Rational(1,28))

    def test_maxwell_source_scaling(self):
        Z,g,c=s.symbols('Z g c',positive=True)
        alpha=lambda z,q:q*q/(4*s.pi*z)
        self.assertEqual(s.cancel(alpha(Z/c**2,g/c)-alpha(Z,g)),0)
        self.assertEqual(alpha(Z,2*g),4*alpha(Z,g))


if __name__ == '__main__':
    unittest.main()
