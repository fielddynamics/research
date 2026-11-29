"""Continuation tests: source structure, derivatives, stability and nonlinear spatial closure.
Acceptance criteria check the mathematics and numerical convergence, not physical truth.
"""
import numpy as np
import pytest
from numpy.testing import assert_allclose as close
from scipy.linalg import eigvals
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
import continuation as c
from flywheel_recruitment import circular
import stage_vii as v7
GROOT=1.346462889394

def test_stage7_native_tile_dictionary():
    """Compare unweighted 33-site adjacency to Stage IX, keeping all tile bonds and scalar origin."""
    from spatial_algebra import F,H
    U=sum(F[i]@c.P[i].T for i in range(8));U[0,32]=1
    h=-((v7.H!=0)&(~np.eye(33,dtype=bool))).astype(int)
    close(U.T@U,np.eye(33));close((U@h@U.T)[:33,:33],H[:33,:33])

def test_collective_invariant_subspace_both_operators():
    """Show H0,V separately preserve the nine-coordinate orientation sector, not just H(g)."""
    B=np.column_stack([v7.embed(z)@v7.Ri for z in np.eye(3)]).real
    close(B.T@B,np.eye(9),atol=1e-14)
    for H,M in [(v7.H0,v7.A),(v7.V,v7.C)]:
        close(H@B,B@np.kron(np.eye(3),v7.R@M@v7.Ri),atol=1e-13)

def test_full_jacobian_against_rhs():
    """Finite differences at an arbitrary complex perturbation, and Hamiltonian Hessian structure."""
    b=v7.branch(1.1);p=b['p'];w=b['omega'];L,K=c.full_jacobian(p,w)
    rng=np.random.default_rng(41);v=rng.normal(size=33)+1j*rng.normal(size=33);v/=np.linalg.norm(v)
    f=lambda x:v7.rhs(x)+1j*w*x
    for e in [1e-4,1e-5]:
        y=(f(p+e*v)-f(p-e*v))/(2*e);close(np.r_[y.real,y.imag],L@np.r_[v.real,v.imag],atol=1e-7)
    close(K,K.T);close(L.T@c.J+c.J@L,0,atol=1e-13)

def test_norm_derivative_and_susceptibility():
    """Compare Hellmann–Feynman first/second derivatives and branch slope to centered differences."""
    for g in [.75,.9,1.2,1.6]:
        a=c.branch_geometry(g);h=1e-5;b=c.branch_geometry(g+h);d=c.branch_geometry(g-h)
        close((b['omega']-d['omega'])/(2*h),2*a['h'],rtol=1e-8)
        close((b['h']-d['h'])/(2*h),a['hp'],rtol=1e-7)
        close((b['n']-d['n'])/(2*h),a['nprime'],rtol=1e-7)

def test_rank_one_criterion_and_full_spectrum():
    """Turning point and spectral growth on both sides; full coordinates compared with restricted branch."""
    g=brentq(lambda x:c.branch_geometry(x)['criterion']-1,.8,.9)
    close(c.branch_geometry(g)['nprime'],0,atol=1e-10)
    for h in [g-.04,g+.04,1.346462889394]:
        a=c.full_branch(h);expected=np.sqrt(max(0,v7.branch(h)['growth_sq']))
        close(a['max_growth'],expected,atol=2e-6)
        assert (a['criterion']>1)==(a['max_growth']>1e-4)

def test_orientation_independence_full_jacobian():
    """The U(3) symmetry of the invariant triplet makes the linearized spectrum orientation independent."""
    z=np.array([.2+.1j,.3-.4j,.8j]);z/=np.linalg.norm(z)
    for g in [.8,1.1]:
        a=c.full_branch(g);b=c.full_branch(g,z);d=c.full_branch(g,np.array([1.,0,0]));
        for other in [b,d]:
            close(np.sort(a['eigenvalues'].real),np.sort(other['eigenvalues'].real),atol=2e-6)
            close(np.sort(a['eigenvalues'].imag),np.sort(other['eigenvalues'].imag),atol=2e-6)

def test_equal_norm_different_branches():
    """Locate a second norm-one solution, then check stationarity and contrasting linear response."""
    g=brentq(lambda x:c.branch_geometry(x)['n']-1,.65,.7)
    for h in [g,1.]:
        b=v7.branch(h);close(np.vdot(b['p'],b['p']),1,atol=1e-12);close(v7.rhs(b['p']),-1j*b['omega']*b['p'],atol=1e-12)
    assert c.full_branch(g)['max_growth']>1 and c.full_branch(1)['max_growth']<1e-6

def test_time_domain_growth_rate():
    """Perturb the exact isolated state along its unstable real Jacobian eigenvector; compare nonlinear integration."""
    b=c.full_branch(.8);p=b['p'];e,U=np.linalg.eig(b['jac']);i=np.argmax(e.real);v=U[:,i].real;v/=np.linalg.norm(v);d=v[:33]+1j*v[33:];t=.35
    errors=[]
    for eps in [1e-5,1e-6,1e-7]:
        f=lambda t,x:v7.rhs(x)+1j*b['omega']*x
        end=solve_ivp(f,[0,t],p+eps*d,rtol=1e-12,atol=1e-14).y[:,-1]
        errors.append(abs(np.linalg.norm(end-p)/eps/np.exp(e[i].real*t)-1))
    assert errors[-1]<2e-5 and errors[-1]<errors[0]

@pytest.mark.parametrize('filtered',[True,False])
def test_exact_background_upper_edge(filtered):
    """The absolute-interface local bound is attained at k=0 and bounds random Bloch spectra."""
    rng=np.random.default_rng(4)
    for eta in [.1,.5,1.]:
        top=c.background_edge(eta,filtered);close(np.linalg.eigvalsh(c.background_bloch(np.zeros(3),eta,filtered))[-1],top,atol=1e-13)
        for k in rng.uniform(-3,3,(8,3)):assert np.linalg.eigvalsh(c.background_bloch(k,eta,filtered))[-1]<=top+1e-12

@pytest.mark.parametrize('filtered',[True,False])
def test_small_coupling_coefficients(filtered):
    """Independent isolated-resolvent prediction compared with all-cell nonlinear stationary states."""
    b=v7.branch(GROOT);shift,tail=c.perturbative_coefficients(GROOT,filtered);errs=[]
    for eta in [.02,.01]:
        a=c.solve_network(2,eta,GROOT,filtered);ex=np.linalg.norm(a['p'][33:])**2/a['norm'];errs.append(abs((a['omega']-b['omega'])/eta**2/shift-1)+abs(ex/eta**2/tail-1))
    assert errs[-1]<.001 and errs[-1]<errs[0]

@pytest.fixture(scope='module',params=[True,False],ids=['filtered','full'])
def continued(request):
    p=None
    for eta in np.linspace(.1,1,10):p=c.solve_network(2,eta,GROOT,request.param,previous=p)
    return p

def test_self_consistency_and_schur(continued):
    """All cells, not only root, satisfy stationary equation; independently eliminate exterior."""
    a=continued;close(c.gain_vector(a['p']),a['g'],atol=1e-12)
    assert a['residual']<2e-10 and a['iteration_error']<2e-11
    assert a['omega']>c.background_edge(a['eta'],a['filtered'])
    e1,e2,S=c.schur_residual(a);assert max(e1,e2)<2e-9;close(S,S.T,atol=1e-10)

def test_domain_refinement(continued):
    """Extend finite state by one shell and test residual outside the solved domain."""
    a=continued;b=c.solve_network(3,1,GROOT,a['filtered'],previous=a);d=c.solve_network(4,1,GROOT,a['filtered'],previous=b)
    res=[c.padded_residual(x)[1] for x in [a,b,d]]
    assert res[2]<res[1]<res[0];assert abs(d['omega']-b['omega'])<1e-7;assert res[2]<5e-6

def test_conservative_network_action(continued):
    """Differentiate energy independently; verify norm and energy rates vanish for a perturbed state."""
    a=continued;rng=np.random.default_rng(11);p=a['p']+.01*(rng.normal(size=len(a['p']))+1j*rng.normal(size=len(a['p'])));d=rng.normal(size=len(p))+1j*rng.normal(size=len(p));d/=np.linalg.norm(d)
    rhs=c.network_rhs(p,a['H0'],a['E'],1);grad=1j*rhs;h=1e-5
    close((c.network_energy(p+h*d,a['E'],1)-c.network_energy(p-h*d,a['E'],1))/(2*h),2*np.vdot(d,grad).real,atol=1e-8)
    close(np.vdot(p,rhs).real,0,atol=1e-12);close(np.vdot(grad,rhs).real,0,atol=1e-12)

def test_network_full_jacobian_small_domain():
    """Check full-network derivative including local gain feedback, not frozen effective matrix."""
    a=c.solve_network(1,.5,GROOT,False);p=a['p'];L=c.network_jacobian(a);rng=np.random.default_rng(9);d=rng.normal(size=len(p))+1j*rng.normal(size=len(p));d/=np.linalg.norm(d);e=1e-5
    f=lambda x:c.network_rhs(x,a['H0'],a['E'],a['eta'])+1j*a['omega']*x
    q=(f(p+e*d)-f(p-e*d))/(2*e);close(np.r_[q.real,q.imag],L@np.r_[d.real,d.imag],atol=1e-7)
    ev=eigvals(L);assert np.max(ev.real)<2e-6

@pytest.mark.parametrize('filtered',[True,False])
def test_background_scalar_decimation(filtered):
    """Eliminate every unloaded ring/dimer analytically; compare two-origin Schur of full Bloch H66."""
    rng=np.random.default_rng(7)
    for eta in [.2,1.]:
        for omega in [1.31,1.7,2.3]:
            d,b=c.unloaded_scalar_response(omega,eta,filtered)
            for k in rng.uniform(-1,1,(4,3)):
                f=np.exp(1j*v7.S@k).sum();expected=np.array([[d,-b*f],[-b*f.conjugate(),d]])
                close(c.background_origin_schur(k,omega,eta,filtered),expected,atol=1e-12)

def test_symbolic_background_transmission_zeros():
    """Exact numerator of the exterior Origin transfer for both interface models, arbitrary η."""
    import sympy as s
    z,e=s.symbols('z eta');t=s.sqrt(3);Z=s.Matrix([[z+2,2*t],[2*t,z+s.Rational(99,10)]]);u=s.Matrix([0,-1]);h=s.Matrix([t,6]);
    assert s.simplify((h.T*Z.inv()*u)[0]*Z.det()+6*(z+1))==0
    for W,target in [(h*h.T/54,-2*e*(z+1)**2/3),(s.Matrix([[4,t],[t,6]])/9,-2*e*(81*z*z+162*z+648-14*e*e)/243)]:
        p=(u.T*(Z+e*W).inv()*u)[0];m=(u.T*(Z-e*W).inv()*u)[0]
        assert s.simplify((p-m)/2*(Z+e*W).det()*(Z-e*W).det()-target)==0
