"""Tests of new derivations, not physical identifications. Independent full-state comparisons."""
import numpy as np
import pytest
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from scipy.sparse.linalg import norm
import next_algebra as a
import stage_vii as v
import continuation as c

def test_general_collective_gram_and_embedding():
    """Full rank collective amplitudes intertwine with native nonlinear dynamics; Gram conserved."""
    B=a.collective_embedding();assert np.allclose(B.T@B,np.eye(9));rng=np.random.default_rng(613);X=(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)))/5
    p=B@X.ravel(order='F');assert np.allclose(v.rhs(p),B@a.collective_rhs(X).ravel(order='F'))
    def rhs(t,x):return a.collective_rhs(x.reshape(3,3)).ravel()
    z=solve_ivp(rhs,(0,3),X.ravel(),rtol=1e-11,atol=1e-13).y[:,-1].reshape(3,3)
    assert np.allclose(z.conj().T@z,X.conj().T@X,atol=2e-10)
    assert abs(v.energy(B@z.ravel(order='F'))-v.energy(p))<1e-9

def test_energy_landscape_and_derivative():
    """Energy on eigenvector family must match native energy and independently differentiated slope."""
    for N in [.96,1.,1.34]:
        for g in [.7,.85,1.,1.3]:
            _,U=a.eigbranch(g);p=v.B@(v.Ri@U[:,-1])*np.sqrt(N)
            assert abs(a.effective_energy(N,g)-v.energy(p))<1e-13
            e=1e-5;fd=(a.effective_energy(N,g+e)-a.effective_energy(N,g-e))/(2*e)
            assert abs(fd-a.energy_slope(N,g))<2e-9

def test_collective_constrained_energy_extremum_and_full_counterexample():
    """Rank-one collective Hessian gives strict local maximum, but native complement has higher energy directions."""
    lo,hi=a.two_branches(1.);L,K,_=a.constrained_blocks(hi);assert np.linalg.eigvalsh(K).max()<0 and np.linalg.eigvalsh(L).max()<0
    assert np.linalg.eigvalsh(a.constrained_blocks(lo)[1]).max()>0
    H=v.H0+hi*v.V;B=a.collective_embedding();u=np.linalg.eigh(H)[1][:,-1];assert np.linalg.norm(B.T@u)<1e-12
    p=v.branch(hi)['p'];q=np.sqrt(1-1e-6)*p+1e-3*u;assert v.energy(q)>v.energy(p)

def test_fold_scaling_and_energy_barrier():
    """Taylor-predicted exponents and coefficients checked at progressively smaller inventories above fold."""
    f=a.fold_constants();errors=[]
    for delta in [1e-3,1e-4,1e-5,1e-6]:
        N=f['N']+delta;lo,hi=a.two_branches(N);bar=a.effective_energy(N,hi)-a.effective_energy(N,lo);rate=np.sqrt(np.linalg.eigvalsh(a.constrained_blocks(lo)[2])[-1]);errors.append([abs((hi-lo)/(2*np.sqrt(delta))/f['branch_coefficient']-1),abs(bar/delta**1.5/f['barrier_coefficient']-1),abs(rate/delta**.25/f['rate_coefficient']-1)])
    assert np.max(errors[-1])<.006 and np.all(np.array(errors[-1])<np.array(errors[0]))

def test_second_neighbour_screened_symbol():
    """Independent elimination of two-sublattice Origin block gives exact 12-direction symbol and second-order limit."""
    for fil in [True,False]:
        w=a.load_state(fil)['omega'];d,b=c.unloaded_scalar_response(w,1,fil)
        for k in [np.array([.2,-.31,.42]),np.array([.1,.2,-.3])]:
            sch=c.background_origin_schur(k,w,1,fil);assert abs(np.linalg.det(sch)-a.second_neighbour_symbol(k,w,1,fil))<2e-14
        k=np.array([.2,-.31,.42]);t=1e-3;assert abs((a.second_neighbour_symbol(t*k,w,1,fil).real-(d*d-16*b*b))/t**2-16*b*b*(k@k))<1e-8

@pytest.mark.parametrize('fil',[True,False])
def test_effective_scalar_source_and_dipole(fil):
    """Recompute nonlinear source from saved native state and independent padded Schur elimination."""
    s=a.effective_source(a.load_state(fil));assert s['residual']<1e-12 and s['bulk_residual']<1e-12
    assert s['monopole']<1e-12 and np.linalg.norm(s['dipole'])>1e-3
    assert abs(s['dipole'].sum())<1e-12 and abs(s['dipole']@s['dipole'])<1e-12
    k=np.array([.3,-.1,.2]);e=1e-5;F=lambda t:np.exp(-1j*t*s['coords']@k)@s['f'];assert abs((F(e)-F(-e))/(2*e)+1j*k@s['dipole'])<1e-10

@pytest.mark.parametrize('fil',[True,False])
def test_disjoint_port_weighted_exterior_bound(fil):
    """Verify gap lower bound and weighted conjugation using the actual frozen exterior operator."""
    sol=a.load_state(fil);b=a.exterior_bound(sol);assert b['gap']>0 and np.all(b['actual']<=b['bound'])
    d=sol['dist'];g=sol['g'];D=c.network_matrix(sol['H0'],sol['E'],g,1)[33:,33:];weights=np.exp(b['alpha']*np.repeat(d[1:]-1,33));
    from scipy.sparse import diags
    diff=diags(weights)@D@diags(1/weights)-D
    from scipy.sparse.linalg import svds
    assert svds(diff,k=1,return_singular_vectors=False)[0]<=b['gap']/2+1e-10

@pytest.mark.parametrize('fil',[True,False])
def test_equal_norm_saved_states(fil):
    """Independently re-evaluate norm, gain and full eigen-equation, without using continuation iteration residual."""
    f='filtered' if fil else 'full';p=np.load(a.ROOT/'results'/f'equal-norm-{f}.npz');keys,dist,H0,E=c.lattice(3,fil);x=p['state'];g=c.gain_vector(x);K=c.network_matrix(H0,E,g,1)
    assert abs(np.vdot(x,x).real-1.340901454)<1e-9;assert np.max(abs(g-p['gains']))<1e-10;assert np.linalg.norm(K@x-p['omega']*x)/np.linalg.norm(x)<1e-9
    assert p['omega']>c.background_edge(1,fil)
    other=np.load(a.ROOT/'results'/f'equal-norm-{"full" if fil else "filtered"}.npz')['state'];frac=lambda x:1-np.linalg.norm(x[:33])**2/np.linalg.norm(x)**2
    assert (frac(x)<frac(other))==fil

@pytest.mark.parametrize('fil',[True,False])
def test_fixed_norm_weak_coupling(fil):
    """Analytic eigenvector/resolvent derivative predicts actual small-coupling fixed-inventory branch."""
    from scipy.optimize import brentq
    g=1.346462889394;b=c.branch_geometry(g);q=a.fixed_norm_weak_coefficients(g,fil);e=1e-5
    fd=(c.perturbative_coefficients(g+e,fil)[0]-c.perturbative_coefficients(g-e,fil)[0])/(2*e)
    assert abs(q['kappa_prime']-fd)<1e-8
    eta=.01
    p=c.solve_network(2,eta,g,fil);assert abs((p['norm']-b['n'])/eta**2-q['norm_shift'])<6e-5
    root=brentq(lambda gg:c.solve_network(2,eta,gg,fil)['norm']-b['n'],g-.001,g+.001,xtol=1e-13);s=c.solve_network(2,eta,root,fil)
    assert abs((root-g)/eta**2-q['gain_shift'])<5e-5 and abs((s['omega']-b['omega'])/eta**2-q['frequency_shift'])<5e-5
