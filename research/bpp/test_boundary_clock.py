"""Thirty independent checks of Flower propagation, scattering and clock compatibility."""
from functools import lru_cache
import hashlib
from itertools import permutations
import unittest

import numpy as np
from scipy.linalg import expm
import sympy as sp

import boundary as b
import clock
import scattering as sc

MAT,SCALE=b.network()
POLS=b.polar_indices()
ALL_POL=np.array([36*i+k for i in range(1,54,2) for k in (33,34,35)])
TEMPLATES=sc.templates()
X=b.compact()
EMBED=b.chain_embedding(X)
G=b.G
ONE=np.ones((4,4))
REFLECT=ONE/2-np.eye(4)
SIGNS=np.diag([-1,1,1,1])
WALSH=np.column_stack([np.ones(4),b.S])/2
HALF=sp.Rational(1,2)


def equal(x,y):
    np.testing.assert_array_equal(x,y)


def near(x,y,tol=2e-11):
    np.testing.assert_allclose(x,y,atol=tol,rtol=0)


def injection():
    v=np.zeros((1944,10),np.int64)
    v[:12,:5]=b.D
    v[16:28,5:]=b.TAU@b.D
    return v


def moments(mat,initial,degree):
    """Integer powers through degree four, checked before every multiplication."""
    v=initial
    limit=int(np.max(abs(mat).sum(axis=1)))
    yield v
    for _ in range(degree):
        if limit*int(np.max(abs(v))) >= 2**63:
            raise ArithmeticError("Possible overflow")
        v=mat@v
        yield v


def arbitrary():
    gen=np.random.default_rng(718)
    x,y=(b.D@(gen.normal(size=5)+1j*gen.normal(size=5)) for _ in range(2))
    return x,y


class Boundary(unittest.TestCase):
    def test_01_original_stage_ix_fingerprints(self):
        # Original verify_coupled_origins.py and verify_unified_flower.py,
        # reordered as in boundary.py. 9H is integer on all 54 cells.
        def digest(matrix):
            self.assertLessEqual(np.max(abs(matrix)),127)
            return hashlib.sha256(matrix.astype("int8").tobytes()).hexdigest()
        self.assertEqual(digest(b.H),"11dae13e050f452c47dc85418e549439bca0cd0089763e14ead36735bb2ddb35")
        self.assertEqual(digest(MAT.toarray()),"00325ac0625d30b739de216c8729e25f58b30c708d7f0ba40acd0d2394cf9f3e")
        self.assertEqual((MAT-MAT.T).nnz,0)
        self.assertEqual(MAT.nnz,16632)

    def test_02_local_darkness_and_filtered_interface(self):
        v=injection()
        swap=np.r_[5:10,0:5]
        central,s=b.network(central=True)
        equal(b.H@v[:36],(v-v[:,swap])[:36])
        equal(central@v,s*(v-v[:,swap]))
        self.assertEqual(np.linalg.matrix_rank(v),10)
        self.assertGreater(np.linalg.norm((MAT@v)[36:]),0)

    def test_03_third_and_fourth_powers_separate_all_ten_inputs(self):
        target=b.LIFT@b.D
        for k in (1,2,-1):
            mat,s=b.network(coupling=k)
            m=[v[POLS] for v in moments(mat,injection(),4)]
            equal(np.stack(m[:3]),0)
            equal(m[3],2*k*s**2*np.column_stack([target,0*target]))
            equal(m[4],-2*k*s**3*np.column_stack([0*target,target]))
            self.assertEqual(sp.Matrix(np.vstack(m[3:])).rank(),10)

    def test_04_inverse_and_why_spatial_resolution_matters(self):
        # The four resolved polar triplets have a left inverse. Summing first erases them.
        equal(b.LIFT.T@b.LIFT@b.D,4*b.D)
        equal((b.LIFT@b.D).reshape(4,3,5).sum(axis=0),0)
        x,y=arbitrary()
        v=b.prepare(x,y)
        q=MAT@(MAT@(MAT@v))/SCALE**3
        near(b.LIFT.T@q[POLS]/(4*G),x)
        near(-b.LIFT.T@(MAT@q)[POLS]/(4*G*SCALE),y)

    def test_05_phase_free_power_matches_signed_flux(self):
        x,y=arbitrary()
        v=b.prepare(x,y)
        m=b.power_terms(MAT,SCALE,v,POLS,7)
        near(m[:6],0)
        near(m[6],G**2*np.vdot(x,x).real/9)
        near(m[7],-G**2*np.vdot(x,y).imag/18)
        ext=b.power_terms(MAT,SCALE,v,slice(36,None),3)
        near(ext[2],9*m[6])
        near(ext[3],18*m[7])
        power=np.vdot(v,v).real/2-18*m[7]/G**2
        near(power,np.linalg.norm(x-1j*y)**2/2)

    def test_06_carrier_shift_changes_amplitude_but_not_power(self):
        x,y=arbitrary()
        v=b.prepare(x,y)
        shifted=MAT+2*SCALE*b.sparse.eye(MAT.shape[0],format="csr")
        def calc(h):
            w=v
            for _ in range(4):
                w=h@w/SCALE
            return w[POLS],b.power_terms(h,SCALE,v,POLS,7)
        raw,p=calc(MAT)
        moved,q=calc(shifted)
        near(p,q)
        near(moved-raw,8*G*b.LIFT@x)
        self.assertGreater(np.linalg.norm(moved-raw),1.)

    def test_07_single_site_time_extrapolation(self):
        # No derivatives are supplied to expm_multiply.
        x=b.D[:,0]/np.linalg.norm(b.D[:,0])
        t=np.array([.04,.02,.01])
        def read(sign):
            v=b.prepare(x,sign*1j*x)
            return np.sum(abs(b.evolution(MAT,SCALE,v,t)[:,POLS])**2,axis=1)
        est=(read(1)-read(-1))/(2*t**7)
        error=abs(est+G**2/18)
        self.assertTrue(np.all(error[1:]<.30*error[:-1]))
        self.assertLess(error[-1],1e-6)


class Compact(unittest.TestCase):
    def test_08_intertwining_on_two_compact_launches(self):
        for other,support in [(False,4),(True,6)]:
            x=b.compact(second=other)
            y=b.route(x)
            self.assertEqual(np.count_nonzero(np.linalg.norm(x,axis=1)),support)
            for rows in [x,y]:
                equal(rows@b.R.T,0)
                equal(rows@b.TAU@b.R.T,0)
            e=b.chain_embedding(x)
            equal(e.T@e,24*np.eye(4))
            equal(MAT@e,e@np.rint(9*b.chain()).astype(int))

    def test_09_fixed_four_site_shape_is_unique(self):
        # Five independent profiles per site. Only one combination closes on arrival.
        cols=[]
        for shift in b.SHIFTS:
            for x in b.D.T:
                v=np.zeros_like(X)
                v[b.index(shift)//2]=x
                cols.append((b.route(v)@b.TAU@b.R.T).ravel())
        self.assertEqual(sp.Matrix(np.array(cols)).rank(),19)
        equal(b.route(X)@b.TAU@b.R.T,0)

    def test_10_unfitted_tetrahedral_gram_from_actual_polar_power(self):
        m=list(moments(MAT,TEMPLATES,3))
        equal(np.stack([v[ALL_POL] for v in m[:3]]),0)
        r=m[3][ALL_POL]
        lap=4*np.eye(4,dtype=int)-np.ones((4,4),int)
        equal(r.T@r,32*9**4*lap)
        equal(TEMPLATES.T@TEMPLATES,6*np.eye(4))
        # The Gram gives the projection, distinct from implementing the reflection.
        equal(np.eye(4)-lap/2,REFLECT)
        equal(-SIGNS@REFLECT@SIGNS,WALSH)

    def test_11_reversing_a_single_template_activates_origins(self):
        u=TEMPLATES@np.ones(4,dtype=int)
        v=TEMPLATES@np.array([1,1,1,-1])
        eq3=lambda x:list(moments(MAT,x,3))[-1][ALL_POL]
        equal(eq3(u),0)
        self.assertGreater(np.linalg.norm(eq3(v)),0)
        result=b.evolution(MAT,SCALE,u,[.7,2.3]).reshape(2,54,36)
        near(result[:,:,32:],0)
        self.assertEqual(np.count_nonzero(np.linalg.norm(result[1],axis=1)>1e-9),10)

    def test_12_reduced_propagator_has_the_predicted_two_paths(self):
        for g in (G,.06,.9,2.):
            for t in (.12,.95,1.83,2.37):
                x,y=b.read_coefficients(t,g)
                row=expm(-1j*t*b.chain(g))[2,:2]*np.exp(1j*t)
                near(row,[x,-1j*y])

    def test_13_two_crossings_select_opposite_directions(self):
        for g in (G,.06,.9,2.):
            first,node,last=b.calibrate(g)
            self.assertTrue(0<first<node<last<np.pi/np.hypot(1,g/2))
            near(b.read_coefficients(node,g)[1],0)
            for t,sign in [(first,1),(last,-1)]:
                x,y=b.read_coefficients(t,g)
                near(y,sign*x)
                self.assertGreater(x,0.)

    def test_14_dark_in_one_channel_does_not_imply_absent(self):
        first,_,last=b.calibrate()
        cols=EMBED[:,:2]/np.sqrt(24)
        data=b.evolution(MAT,SCALE,cols@np.array([[-1j,1j],[1,1]])/np.sqrt(2),[first,last])
        result=data.reshape(2,27,2,36,2)
        power=np.sum(abs(result[:,:,1,16:32,:])**2,axis=(1,2))
        near(power[0,1],0)
        near(power[1,0],0)
        self.assertGreater(min(power[0,0],power[1,1]),.03)
        self.assertGreater(np.sum(abs(result[1,:,1,:16,0])**2),.09)
        near(np.sum(abs(data)**2,axis=1),np.ones((2,2)))

    def test_15_full_graph_source_perturbation_recovers_response(self):
        last=b.calibrate()[-1]
        E=EMBED/np.sqrt(24)
        # Explore the actual propagated fields, then compute power on B1 only.
        v=b.evolution(MAT,SCALE,E[:,:2],[last])[0].reshape(27,2,36,2)
        read=v[:,1,16:32,:].reshape(-1,2)
        for theta in np.linspace(0,np.pi,19):
            a,t=np.cos(theta/2),np.sin(theta/2)
            def power(e):
                return np.linalg.norm(read@np.array([1j*t,a*(1+e)]))**2
            f=(power(.5)-power(-.5))/power(0)
            near(f,2*a/(a+t))
            y=1-a/(1+t)
            near(f*4/(1+(1-y)**2),(4-2*y**3-y**4-y**5)/(1-y**8/16))

    def test_16_no_exact_free_return_of_the_uniform_input(self):
        k=sp.Matrix(np.rint(9*(b.chain()-np.eye(4))).astype(int))
        e=sp.eye(4)[:,1]
        self.assertEqual(sp.Matrix.hstack(*(k**j*e for j in range(4))).rank(),4)
        self.assertEqual(set(k.eigenvals()),{s+t*sp.sqrt(82) for s in [-1,1] for t in [-1,1]})
        self.assertFalse(sp.sqrt(82).is_rational)


@lru_cache(maxsize=3)
def witness(gamma):
    f=sc.search(gamma)
    return f,sc.scatter(f,gamma)


class Scattering(unittest.TestCase):
    def test_17_all_tetrahedral_permutations_on_full_network(self):
        for perm in permutations(range(4)):
            action=sc.symmetry(perm)
            self.assertEqual((action@MAT-MAT@action).nnz,0)
            equal(action@TEMPLATES,int(sp.LeviCivita(*perm))*TEMPLATES[:,perm])
            self.assertEqual((action.T@action-b.sparse.eye(1944)).nnz,0)

    def test_18_exact_contrast_inertia(self):
        minors=sc.contrast_certificate()
        signs=[(v>0)-(v<0) for v in minors]
        self.assertEqual(signs,[-1,1,-1,1,1,-1,1,1])
        pivots=[x*y for x,y in zip([1]+signs,signs)]
        self.assertEqual(pivots.count(1),2)
        self.assertEqual(pivots.count(-1),6)

    def test_19_uniform_resolvent_and_spectral_threshold(self):
        f=sp.Symbol("f")
        reduced=sp.Matrix(np.rint(9*b.chain()).astype(int))/9
        self.assertTrue(10+sp.sqrt(82)<20)
        z=f-1
        r=z*(z*z-1)/((z*z-1)**2-sp.Rational(4,81)*z*z)
        self.assertEqual(sp.cancel((f*sp.eye(4)-reduced).inv()[1,1]-r),0)
        for value in [2.27,2.99,4.3]:
            near(sc.mean_resolvent(value),float(r.subs(f,value)))

    def test_20_cayley_condition_is_necessary_and_sufficient(self):
        x,y,g=sp.symbols("x y g",real=True)
        a=lambda t:(1-sp.I*g*t)/(1+sp.I*g*t)
        self.assertEqual(sp.cancel((a(x)+a(y))*(1+sp.I*g*x)*(1+sp.I*g*y)
                                   -2*(1+g*g*x*y)),0)
        self.assertEqual(sp.cancel(a(x)*sp.conjugate(a(x))-1),0)

    def test_21_direct_scattering_solve_and_arbitrary_input(self):
        f,mat=witness(1.)
        self.assertGreater(f,20/9)
        self.assertGreater(min(abs(sc.spectrum()[0]-f)),1e-7)
        near(mat.T,mat)
        near(mat.conj().T@mat,np.eye(4))
        observed=-SIGNS@sc.phase_normalize(mat)@SIGNS
        near(observed,WALSH)
        x=np.array([2-3j,.8+.4j,-4j,1.3])
        near(observed@(observed@x),x,tol=1e-10)

    def test_22_coupling_change_moves_the_frequency(self):
        f0=witness(1.)[0]
        for gamma in (.5,2.):
            f,m=witness(gamma)
            self.assertGreater(abs(f-f0),1e-6)
            near(sc.phase_normalize(m),REFLECT,1e-9)

    def test_23_off_resonance_falsification(self):
        f,_=witness(1.)
        shift=.2*min(abs(sc.spectrum()[0]-f))
        m=sc.scatter(f+shift)
        near(m.conj().T@m,np.eye(4))
        self.assertGreater(np.max(abs(sc.phase_normalize(m)-REFLECT)),.01)


class Clock(unittest.TestCase):
    def test_24_projective_period_from_original_stationary_spectrum(self):
        # Stage VII frequencies in units of 1/10. Verify the common phase, including minimality.
        for m in range(1,13):
            phases=[n for n in range(1,20*m+1) if len({(n*i)%(40*m) for i in (5,11,15)})==1]
            self.assertEqual(phases,[clock.projective_period(m)])
            self.assertEqual(phases,[20*m])

    def test_25_derive_normalized_slot_periods_from_rational_functions(self):
        for visibility,period in [(1,8),(HALF,24)]:
            self.assertEqual(clock.shortest_period(visibility),period)
            seq=clock.normalized(visibility,3*period)
            self.assertEqual(seq[:-period],seq[period:])
            self.assertFalse(any(seq[:-k]==seq[k:] for k in range(1,period)))
            if visibility==HALF:
                self.assertEqual(seq[:12],[-v for v in seq[12:24]])

    def test_26_conjugate_root_constraint_without_rational_coefficients(self):
        # u and 1/u are the two roots of the amplitude-ratio quadratic.
        u=sp.Symbol("u",nonzero=True)
        y=clock.Z
        factor=lambda t:y*y-2*(1+t)*y+2*t
        k=-(u+1/u)/2
        a,d=2*(1-y),y*(2-y)
        self.assertEqual(sp.cancel(factor(u)*factor(1/u)-(a*a+d*d+2*k*a*d)),0)
        # For the two roots y1,y2 of a factor, normalize by sqrt(2).
        # Squaring (zeta+xi) yields the rational Laurent identity for conjugation.
        total=sp.sqrt(2)*(1+u)
        self.assertEqual(sp.cancel((total**2-2*u)/u-(2+2*(u+1/u))),0)
        # A primitive root of order n>=5 has a conjugate with positive real part.
        self.assertTrue(sp.cos(2*sp.pi/5)>0)
        self.assertEqual([-sp.cos(2*sp.pi/n) for n in [1,2,3,4]],[-1,1,HALF,0])

    def test_27_harmonics_and_minimum_sampling_burden(self):
        for k,expected,m0,degree in [(1,(-1,0,1,4),2,4),(HALF,(-7,-3,-1,1,3,7),6,7)]:
            n=clock.shortest_period(k)
            active=clock.harmonics(k)
            self.assertEqual(active,expected)
            self.assertEqual(clock.first_subdivision(n),m0)
            self.assertEqual(max(map(abs,active))*4*m0//n,degree)
            for m in range(1,37):
                self.assertEqual(clock.projective_period(m)%n==0,m%m0==0)

    def test_28_minimum_degree_by_exact_frequency_support(self):
        # Frequencies of all phase-neutral quadratic observables in units of 1/5.
        available={i-j for i in (0,3,5) for j in (0,3,5)}
        for m,period,degree in [(2,8,4),(6,24,7)]:
            targets={(20*m//period)*j%(20*m) for j in clock.harmonics(1 if m==2 else HALF)}
            current={0}
            for _ in range(degree):
                self.assertFalse(targets<=current)
                current={(x+y)%(20*m) for x in current for y in available}
            self.assertTrue(targets<=current)

    def test_29_measured_contrast_polynomial_is_exact(self):
        # Discover the quartic by interpolation from the first five distinct contrasts.
        seq=clock.normalized(1,40)
        z=sp.Symbol("Z")
        samples=[sp.cos(sp.pi*j/4) for j in range(40)]
        polynomial=sp.interpolate(list(zip(samples[:5],seq[:5])),z).expand()
        self.assertEqual(sp.simplify(polynomial-4*z+8*sp.sqrt(2)*z*z*(1-z*z)),0)
        for x,y in zip(samples,seq):
            self.assertEqual(sp.simplify(polynomial.subs(z,x)-y),0)

    def test_30_subdivision_alone_does_not_generate_the_slots(self):
        # At every half tick Z and signed current already know phase. A linear read still fails.
        theta=np.arange(40)*np.pi/4
        # Evolve the Stage VII two-chamber signal in transpose-aligned coordinates.
        h=np.array([[1.,-.5],[-.5,1.]])
        samples=np.array([expm(-1j*t*h)[:,0] for t in theta])
        contrast=abs(samples[:,0])**2-abs(samples[:,1])**2
        current=2*np.imag(samples[:,0].conj()*samples[:,1])
        target=np.array(clock.normalized(1,40),float)
        linear=np.column_stack([np.ones_like(theta),contrast,current])
        fit=np.linalg.lstsq(linear,target,rcond=None)[0]
        self.assertGreater(np.linalg.norm(target-linear@fit),1.)
        near(4*contrast-8*np.sqrt(2)*contrast**2*current**2,target)
        # A feed-forward read that is periodic cannot supply a geometric decay on its own.
        self.assertNotEqual(target[0],target[8]/16)


if __name__ == "__main__":
    unittest.main(verbosity=2)
