"""Task 10/11 independent mathematical checks. Assert integrity, not physical selection."""
import itertools
import numpy as np
import sympy as sp
import pytest
from numpy.testing import assert_allclose as close
from scipy.linalg import expm
from collective_algebra import *

def orientations():
    rng=np.random.default_rng(482)
    for _ in range(20):
        z=rng.normal(size=3)+1j*rng.normal(size=3);yield z/np.linalg.norm(z)

def test_elliptic_orientation_capacity():
    """All ellipticities: rank-two real density, axial null vector, exact adjugate and eigenvalues."""
    for z in orientations():
        Q,C,I=quadratures(z);close(Q@C,0,atol=1e-14)
        adj=np.column_stack([np.cross(Q[:,1],Q[:,2]),np.cross(Q[:,2],Q[:,0]),np.cross(Q[:,0],Q[:,1])])
        close(adj,np.outer(C,C)/4,atol=1e-14)
        d=np.sqrt(max(0,1-C@C));close(np.linalg.eigvalsh(Q),[0,(1-d)/2,(1+d)/2],atol=1e-14)

def test_joint_read_recovers_density():
    """Intensity and current jointly reconstruct generic pure triplets, including phase."""
    for z in orientations():
        Q,C,I=quadratures(z);rho0=np.outer(z,z.conj());close(reconstruct_generic(I,C),rho0,atol=1e-14)
        close(offdiagonal_read(I,C),rho0[[1,2,0],[2,0,1]],atol=1e-14)
        close(reconstruct_generic(I,-C),rho0.conj(),atol=1e-14)

def test_joint_read_exceptional_support():
    """A constructive ambiguity: equal trace and coherences do not resolve two-component populations."""
    a=np.array([np.sqrt(.8),1j*np.sqrt(.2),0]);b=np.array([np.sqrt(.2),1j*np.sqrt(.8),0]);
    close(quadratures(a)[1],quadratures(b)[1]);close(quadratures(a)[2],quadratures(b)[2]);assert np.linalg.norm(np.outer(a,a.conj())-np.outer(b,b.conj()))>.5

def test_circular_anisotropy_invariant():
    """Compare measured intensity variance to cubic-axis invariant; check distinct limiting axes."""
    for n in [[1,0,0],[1,1,0],[1,1,1],[1,2,3]]:
        z=circular(n);_,C,I=quadratures(z);p=C*C
        close(np.sum((I-1)**2),4*(p[0]*p[1]+p[1]*p[2]+p[2]*p[0]),atol=1e-14)
    close(quadratures(circular([1,0,0]))[2],1);close(np.sum((quadratures(circular([1,1,1]))[2]-1)**2),4/3)

def test_exact_collective_read_and_ode():
    """No permanent hidden amplitude in this restricted collective filtered read; exact Cayley–Hamilton."""
    assert Oread.det()==3376 and M**3-7*M+2*sp.eye(3)==sp.zeros(3)
    assert Gm*M==M.T*Gm
    assert Oread.inv()*Oread==sp.eye(3)

def test_dynamic_read_reconstructs_amplitudes():
    """Recover m,v,w from three exact time derivatives, independently differentiate exp(-itM)."""
    A=np.array(M,float);row=np.array(h,float);a=np.array([.4+.3j,.8-.1j,-.6j]);y=np.array([row@a,row@A@a,row@A@A@a]).ravel();close(np.array(Oread.inv(),float)@y,a)
    f=lambda t:(row@expm(-1j*A*t)@a)[0];dt=1e-4
    close((f(dt)-f(-dt))/(2*dt),-1j*y[1],atol=1e-7);close((f(dt)-2*f(0)+f(-dt))/dt**2,-y[2],atol=2e-7)

def test_maximum_initial_delay():
    """Unique doubly-dark line; cannot also cancel second derivative. Verify native release."""
    assert h*late==sp.zeros(1,1) and h*M*late==sp.zeros(1,1) and (h*M*M*late)[0]==-sp.Rational(422,7)
    x=prep(late);B=bonds(True)
    for p in [0,1]:close([np.linalg.norm(b.T@np.linalg.matrix_power(H,p)@x) for b in B],0,atol=1e-13)
    assert sum(np.linalg.norm(b.T@H@H@x)**2 for b in B)>1

def test_sharp_filtered_brightness():
    """Metric Cauchy–Schwarz bound 104, with attainable normalized preparation."""
    assert (h*Gm.inv()*h.T)[0]==104
    v=np.array(Gm.inv()*h.T,float).ravel()/np.sqrt(104);close(np.array(h,float)@v,np.sqrt(104));close(np.vdot(v,np.array(Gm,float)@v),1)
    for z in orientations():
        x=prep(v,z);actual=sum(np.linalg.norm(b.T@x)**2 for b in bonds(True));close(actual,4*rho**2*39/54**2*104)

def test_all_twenty_four_transits():
    """For both sublattices, each distinct-port block first appears at H², rank two, identical filtered gain."""
    for a in [0,4]:
        for i,j in itertools.permutations(range(4),2):
            A,B=F[a+i],F[a+j];close(B.T@A,0);close(B.T@H@A,0)
            K=B.T@H@H@A;assert np.linalg.matrix_rank(K)==2;assert Hvec@K@Hvec==98

def test_response_laurent_matches_native_moments():
    """The earlier boundary resolvent independently encodes the first two transit coefficients."""
    u=sp.symbols('u');f=sp.series(((s-r)/4).subs(spectral_z,1/u),u,0,5).removeO();assert f==sp.Rational(49,27)*u**3-sp.Rational(385,27)*u**4
    a,b=F[0]@Hvec,F[1]@Hvec;assert sp.Rational(b@H@H@a,54)==sp.Rational(49,27);assert sp.Rational(b@H@H@H@a,54)==-sp.Rational(385,27)

@pytest.fixture(scope='module',params=[False,True],ids=['full','filtered'])
def network(request):
    fil=request.param;return fil,*patch(4,fil)

def test_multishell_arrivals_and_path_reduction(network):
    """Inspect every shell coefficient before and at the first arrival, compare independent shortest-path recursion."""
    fil,A,keys,dist=network
    for a,delay in [([0,1,-4/15],0),([0,1,0],int(fil)),(late,2 if fil else 0)]:
        x=prep(a);got=first_arrivals(A,dist,x,12);assert [got[d][0] for d in range(1,5)]==[3*d-2+delay for d in range(1,5)];assert max(check_path(A,keys,dist,x,fil,delay))<1e-12

def test_shortest_paths_factorize_geometrically():
    """Factor all paths through five shells into integer counts and one native transfer coefficient."""
    A,keys,dist=patch(5,True);C=path_counts(keys,dist)
    for a,delay in [([0,1,-4/15],0),([0,1,0],1),(late,2)]:
        x=prep(a);p=shortest_amplitudes(keys,dist,x,True,delay);q=filtered_path_lift(C,x,delay)
        for d in p:
            for k in p[d]:close(p[d][k],q[d][k],atol=5e-13)

def test_path_gram_symmetry_and_interference():
    """Independent integer path Gram: scalar and contrast split, and distinguish coherent from incoherent sums."""
    A,keys,dist=patch(5,True);C=path_counts(keys,dist)
    for d,records in C.items():
        T=np.array(list(records.values()));G=T.T@T;close(G,(G[0,0]-G[0,1])*np.eye(4)+G[0,1]*np.ones((4,4)))
        if d==4:close(G,17*np.eye(4)+4*np.ones((4,4)))
        if d==5:close(G,61*np.eye(4)+14*np.ones((4,4)))

def test_second_shell_coefficient_formula():
    """Twelve directed routes, exact gain and Taylor factorial, no fitted shell parameter."""
    A,keys,dist=patch(2,True);x=prep([0,1,-4/15]);got=first_arrivals(A,dist,x,4)
    close(got[2][1],3*(98/54)**2*got[1][1]/24**2)

def test_real_time_second_shell_convergence():
    """Sparse exponential verifies the leading t^8/t^10/t^12 powers without subtracting two large norms."""
    A,keys,dist=patch(2,True)
    for a,delay in [([0,1,-4/15],0),([0,1,0],1),(late,2)]:
        x=prep(a);p=4+delay;coef=first_arrivals(A,dist,x,p)[2][1];errs=[]
        for t in [.025,.0125,.00625]:
            v=expm_multiply(-1j*t*A,initial(A,x)).reshape(-1,36);got=np.linalg.norm(v[dist==2])**2/t**(2*p);errs.append(abs(got/coef-1))
        assert errs[-1]<.003 and errs[-1]<errs[0]/2,errs

def test_nonlinear_branch_reversal_and_stationarity():
    """Continue actual inherited self-consistent Stage VII branch; compare analytic slope with native ports."""
    from scipy.optimize import brentq
    import stage_vii as v7
    from flywheel_recruitment import source_power
    g=brentq(branch_recruitment,1.2,1.5,xtol=1e-14)
    for t in [g-.02,g,g+.02]:
        a=v7.branch(t);assert a['n']>0;close(v7.rhs(a['p']),-1j*a['omega']*a['p'],atol=1e-12)
        u,v,w=a['x'];m=u-v/3;zz=circular([1,1,1]);x=collective(zz,u,v,w)
        powers=np.array([np.linalg.norm(b.T@x)**2 for b in bonds(False)])
        close(powers,source_power(zz,m,v,w,False),atol=1e-14)
        close(powers[1]-powers[0],rho**2/81*4/3*branch_recruitment(t),atol=1e-14)
    assert branch_recruitment(g-.02)<0<branch_recruitment(g+.02);assert abs(branch_recruitment(g))<1e-12

def test_exact_rank_two_transit_and_full_singular_values():
    """The two complementary labels generate the rank-two block; full overlap transmits both."""
    from spatial_algebra import W
    for a in [0,4]:
        for i,j in itertools.permutations(range(4),2):
            U=np.eye(4,dtype=int);ii=[k for k in range(4) if k!=i];jj=[k for k in range(4) if k!=j]
            K=sum(np.outer(U[:,jj.index(k)]+U[:,3],U[:,ii.index(k)]+U[:,3]) for k in range(4) if k not in [i,j])
            close(K,F[a+j].T@H@H@F[a+i]);close(np.linalg.svd(W@K@W,compute_uv=False),[44/27,4/81,0,0],atol=1e-14)
