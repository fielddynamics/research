"""Each test validates a stated algebraic identity or numerical experiment, not GFD as physics."""
import numpy as np
import sympy as sp
import pytest
from scipy.linalg import eigh
from scipy.optimize import minimize
import twelve_direction as t
import continuation as native


def test_exact_second_neighbour_moments_and_symbol():
    """Four labels give four returns and twelve distinct FCC steps; exact moments."""
    assert len(set(map(tuple,t.Q)))==12
    assert np.all(np.sum(t.Q**2,axis=1)==8)
    assert np.array_equal(t.Q.T@t.Q,32*np.eye(3))
    x,y,z=sp.symbols('x y z'); k=sp.Matrix([x,y,z]); quart=sp.expand(sum((sp.Matrix(q).dot(k))**4 for q in t.Q)/24)
    assert sp.expand(quart-sp.Rational(16,3)*(x**4+y**4+z**4)-16*(x*x*y*y+x*x*z*z+y*y*z*z))==0
    for k in [[.2,.5,.7],[.1,-.3,.8]]:
        assert np.isclose(t.lap_symbol(k),16-abs(np.sum(np.exp(1j*t.S@k)))**2)


def test_quartic_continuum_error_has_sixth_order():
    """Independent trigonometric evaluation verifies the controlled Taylor expansion."""
    n=np.array([1,2,-3])/np.sqrt(14); a=.73
    e=[abs(t.lap_symbol(h*n,a)-t.lap_quartic(h*n,a)) for h in [.2,.1,.05]]
    assert np.allclose(np.array(e[:-1])/e[1:],64,rtol=.015)


@pytest.mark.parametrize('filtered',[True,False])
def test_scalar_edge_is_staggered_and_dispersion_is_quadratic(filtered):
    """Compare Schur root, native H66 eigenvectors, and independent finite-k eigenvalues."""
    e=t.scalar_edge(filtered); w=e['omega']; H=native.background_bloch(np.zeros(3),1,filtered)
    ev,U=eigh(H); v=U[:,np.argmin(abs(ev-w))]
    assert abs(ev[np.argmin(abs(ev-w))]-w)<2e-12
    assert abs(v[32]+v[65])<1e-11 and abs(v[32])>.1
    K=native.background_origin_schur(np.zeros(3),w,1,filtered)
    assert np.linalg.norm(K@np.array([1,-1]))<2e-12
    for n in [np.array([1.,0,0]),np.ones(3)/np.sqrt(3)]:
        k=.005*n; E=eigh(native.background_bloch(k,1,filtered),eigvals_only=True)
        v=E[np.argmin(abs(E-w))]
        assert np.isclose((w-v)/(.005**2),e['D'],rtol=1e-4)
    if filtered: assert abs(e['upper']-w)<2e-12
    else: assert e['upper']-w>.05


def test_full_interface_has_origin_dark_flat_upper_bands():
    """The scalar edge is not the full upper spectral edge; verify difference-sector modes."""
    for k in [np.zeros(3),[.17,.31,-.23],[.9,-.6,.2]]:
        E,U=eigh(native.background_bloch(k,1,False)); mask=np.isclose(E,11/9,atol=1e-11,rtol=0)
        assert mask.sum()==8
        assert np.linalg.norm(U[[32,65]][:,mask])<1e-11
        assert np.isclose(E[-1],11/9,atol=1e-11)


@pytest.mark.parametrize('filtered',[True,False])
def test_screening_length_has_band_edge_square_root_scaling(filtered):
    """Analytic coefficient predicts divergence of the formal screening length."""
    e=t.scalar_edge(filtered)
    for delta,tol in [(1e-4,.003),(1e-5,.0004)]:
        assert np.isclose(t.scalar_length(e['omega']+delta,filtered)*np.sqrt(delta),np.sqrt(e['D']),rtol=tol)
    h=1e-5; d=(np.array(native.unloaded_scalar_response(e['omega']+h,1,filtered))-np.array(native.unloaded_scalar_response(e['omega']-h,1,filtered)))/(2*h)
    assert np.allclose(t.response_derivative(e['omega'],1,filtered),d,atol=1e-9)


def test_massless_projected_source_is_staggered_not_uniform():
    """Exact eliminated source sum at the scalar edge on a periodic lattice."""
    N=3; ix=t.star_indices(N); rng=np.random.default_rng(10); A=rng.normal(size=N**3); B=rng.normal(size=N**3)
    T=np.zeros((N**3,N**3));
    for j,star in enumerate(ix):T[star,j]=1
    e=t.scalar_edge(True); d,b=e['d'],e['b']; f=d*A+b*T@B
    assert np.isclose(f.sum(),d*(A.sum()-B.sum()))
    assert np.allclose(d*np.ones(N**3)+b*T@np.ones(N**3),0,atol=1e-12)
    L=16*np.eye(N**3)-T@T.T
    assert np.allclose(L.sum(1),0)


def test_monopole_norm_diverges_dipole_norm_stays_bounded():
    """Reciprocal-grid refinement, not a fit: unit delta and zero-sum nearest-pair source."""
    k=[.08,.04,.02]; v=t.fft_norms(k,160); w=t.fft_norms(k,192)
    assert np.allclose(v,w,rtol=.002)
    assert np.isclose(w[-1,0]*w[-1,1],1/(128*np.pi),rtol=.04)
    assert w[-1,1]/w[-2,1]>1.9
    assert w[-1,2]/w[-2,2]<1.03


def test_affine_tetra_gradient_and_shared_capacity():
    """Proof 27's face contrast and six-edge norm coincide, with physical lattice scaling."""
    a=.4; a0=.7; g=np.array([1.,-2,3]); y=4-a*t.S@g
    assert np.allclose(t.tetra_gradient(y,a),g)
    R=np.linalg.norm(g)/a0; z=t.S@g/(2*a0)
    assert np.allclose(z,-t.P@y/(2*a*a0))
    assert np.isclose(R**2,sum((y[i]-y[j])**2 for i in range(4) for j in range(i+1,4))/(16*a*a*a0*a0))


def test_star_energy_flux_and_hessian_independent_finite_differences():
    """Differentiate imported vacancy energy; check common-mode null and tangent anisotropy."""
    y=np.array([.3,-.2,.8,-.6]); a=.7;a0=.4; h=1e-5; I=np.eye(4)
    f=np.array([(t.star_energy(y+h*v,a,a0)-t.star_energy(y-h*v,a,a0))/(2*h) for v in I])
    K=np.column_stack([(t.star_flux(y+h*v,a,a0)-t.star_flux(y-h*v,a,a0))/(2*h) for v in I])
    assert np.allclose(f,t.star_flux(y,a,a0),atol=2e-10)
    assert np.allclose(K,t.star_hessian(y,a,a0),atol=2e-10)
    R=np.linalg.norm(t.tetra_gradient(y,a))/a0; mu=R/(1+R)
    assert np.allclose(np.linalg.eigvalsh(K),[0,mu/(4*a*a),mu/(4*a*a),(mu+R/(1+R)**2)/(4*a*a)],atol=2e-10)


def test_global_flux_exact_conservation_and_linear_limit():
    """Each unordered FCC edge occurs once; assembled Newtonian limit equals L12."""
    N=4; stars=t.star_indices(N); rng=np.random.default_rng(17); y=rng.normal(size=N**3); a=.6
    T=np.zeros((N**3,N**3));
    for j,ix in enumerate(stars):T[ix,j]=1
    L=16*np.eye(N**3)-T@T.T
    assert np.all(np.diag(L)==12) and np.all((L-np.diag(np.diag(L))==0)|(L-np.diag(np.diag(L))==-1))
    f=t.lattice_flux(y,stars,a,1e-8)
    assert np.allclose(f,L@y/(16*a*a),atol=1e-7)
    f=t.lattice_flux(y,stars,a,.9); assert abs(f.sum())<1e-12
    assert np.allclose(f,t.lattice_flux(y+3,stars,a,.9),atol=1e-12)
    cut=set(range(13)); flux=0.
    for ix in stars:
        yy=y[ix]; R=np.linalg.norm(t.tetra_gradient(yy,a))/.9
        for i in range(4):
            for j in range(4):
                if ix[i] in cut and ix[j] not in cut:flux+=R/(1+R)*(yy[i]-yy[j])/(16*a*a)
    assert np.isclose(f[list(cut)].sum(),flux)


def test_low_acceleration_is_collective_not_independent_edge_cubic():
    """Small-field limit scales quadratically in flux, cubically in energy; shape counterexample."""
    y=np.array([1.,-1,0,0]); z=np.array([1.,1.,-1.,-1.])/np.sqrt(2)
    assert np.isclose(t.star_energy(y),t.star_energy(z))
    def independent(v):return sum(abs(v[i]-v[j])**3 for i in range(4) for j in range(i+1,4))
    assert not np.isclose(independent(y),independent(z))
    assert np.isclose(t.star_energy(1e-4*y)/t.star_energy(5e-5*y),8,rtol=1e-4)
    assert np.allclose(t.star_flux(1e-4*y),4*t.star_flux(5e-5*y),rtol=1e-4,atol=1e-15)


def test_nonlinear_periodic_variational_solution():
    """Manufactured zero-mean potential reconstructed by minimizing the nonlinear energy."""
    stars=t.star_indices(3); rng=np.random.default_rng(1); y=rng.normal(size=27); y-=y.mean(); a0=.7
    f=t.lattice_flux(y,stars,a0=a0)
    def obj(p):return t.lattice_energy(p,stars,a0=a0)-f@p, t.lattice_flux(p,stars,a0=a0)-f
    sol=minimize(obj,np.zeros_like(y),jac=True,method='BFGS',options={'gtol':1e-9,'maxiter':300})
    p=sol.x-sol.x.mean(); assert np.linalg.norm(t.lattice_flux(p,stars,a0=a0)-f)<1e-7
    assert np.linalg.norm(p-y)<1e-6

@pytest.mark.parametrize('filtered',[True,False])
def test_schur_derivative_encodes_native_origin_spectral_weight(filtered):
    """Boundary norm identity: slope of scalar Schur complement is reciprocal Origin weight."""
    e=t.scalar_edge(filtered); H=native.background_bloch(np.zeros(3),1,filtered); E,U=eigh(H)
    p=U[:,np.argmin(abs(E-e['omega']))]; assert np.isclose(np.linalg.norm(p[[32,65]])**2,1/e['Z'],atol=1e-11)
    O=[32,65]; I=[i for i in range(66) if i not in O]; u=np.array([1.,-1.])/np.sqrt(2)
    v=np.linalg.solve(e['omega']*np.eye(64)-H[np.ix_(I,I)],H[np.ix_(I,O)]@u)
    assert np.isclose(1+np.vdot(v,v).real,e['Z'],atol=1e-11)


def test_exact_native_scalar_edge_polynomials():
    """Symbolic elimination with original rational weights; no numeric fit to band edges."""
    w=sp.symbols('w'); Z=w*sp.eye(2)-sp.Matrix([[-2,-2*sp.sqrt(3)],[-2*sp.sqrt(3),-sp.Rational(99,10)]])
    c=sp.Matrix([0,-1]); h=sp.Matrix([sp.sqrt(3),6]);
    for f,W,num,den in [
        (True,h*h.T/54,1800*w**5+41540*w**4+252118*w**3+117671*w**2-334130*w-213600,(10*w*w+119*w+78)*(180*w*w+2012*w+1305)),
        (False,sp.Matrix([[4,sp.sqrt(3)],[sp.sqrt(3),6]])/9,2700*w**5+61260*w**4+355987*w**3+61346*w**2-479656*w-210080,(10*w*w+119*w+78)*(270*w*w+2913*w+988))]:
        r=w-4*(c.T*Z.inv()*c)[0]-4*(c.T*(Z-W).inv()*c)[0]
        assert sp.simplify(r-num/den)==0
        assert abs(float((num/den).subs(w,t.scalar_edge(f)['omega'])))<1e-12
