"""Focused mathematical studies, second pass; assertions check the derived models.
No assumptions about photographic provenance or physical access to hidden registers.
"""
from chapter_algebra_advanced import *
import pytest
from scipy.linalg import expm

@pytest.mark.parametrize('b',[4,5])
def test_01_nested_polygon_root_jacobi(b):
    """Independent full network resolvent vs one radial coordinate per level; norm derivative."""
    A,J,words=radial_tree(b,3);z=2.4;v=np.linalg.solve(z*np.eye(len(A))-A,np.eye(len(A))[:,0]);u=np.linalg.solve(z*np.eye(len(J))-J,np.eye(len(J))[:,0]);np.testing.assert_allclose(v[0],u[0]);np.testing.assert_allclose(v@v,u@u)
    for d in range(4):np.testing.assert_allclose([v[i] for i,p in enumerate(words) if len(p)==d],u[d]/np.sqrt(b**d))

@pytest.mark.parametrize('filtered',[True,False])
def test_01_native_tree_loop_moments(filtered):
    """Exact modular nonzero witness, then independent real matrix comparison."""
    A,k,l=patch_operator(3,False,filtered);B,j,m=patch_operator(3,True,filtered);assert (len(k),len(j),len(l),len(m))==(41,53,52,52)
    x=modular_moments(A);y=modular_moments(B);np.testing.assert_array_equal(x[:16],y[:16]);assert np.any(x[16]!=y[16]);assert np.trace(x[16]-y[16])==0
    x=root_moments(A,18,scale=1);y=root_moments(B,18,scale=1);assert np.linalg.norm(x[16]-y[16])>1


def test_02_disk_small_separation_spectrum():
    """Lens derivative gives nonzero contrast eigenvalues linear in radial separation."""
    d=2*np.sin(np.arange(6)*np.pi/6);slope=-2*np.fft.fft(d).real
    for r in [1e-3,5e-4]:
        e=np.fft.fft(disk_gram(r)[0]).real;np.testing.assert_allclose((e[1:]/r),slope[1:],atol=3e-6)
    assert min(slope[1:])>0


def test_02_signed_transfer_dilation():
    """Positive Gram plus reflection reconstructs native W; dilation preserves total norm."""
    P,J,U=signed_dilation();np.testing.assert_allclose(P@J,W,atol=1e-14);np.testing.assert_allclose(J@J,np.eye(4),atol=1e-14);np.testing.assert_allclose(U.T@U,np.eye(8),atol=1e-14);np.testing.assert_allclose(U[:4,:4],W);assert np.linalg.eigvalsh(P).min()>0
    rng=np.random.default_rng(5);v=rng.normal(size=4)+1j*rng.normal(size=4);out=U@np.r_[v,np.zeros(4)];np.testing.assert_allclose(np.linalg.norm(out)**2,np.linalg.norm(v)**2);np.testing.assert_allclose(np.linalg.norm(out[4:])**2,np.vdot(v,(np.eye(4)-W@W)@v).real)

@pytest.mark.parametrize('t',[0,np.pi/8,np.pi/4,np.pi/2])
def test_03_finite_time_observability(t):
    """Full 8x8 cube evolution vs exact finite-time read-conditioning equation."""
    A,h,P0=projected_cube();U=expm(-1j*t*A);amp=.75*np.exp(-1j*t)+.25*np.exp(3j*t);np.testing.assert_allclose(h@U@h,amp,atol=1e-14);np.testing.assert_allclose(np.linalg.eigvalsh(finite_read_gram(t)),[1-abs(amp),1+abs(amp)]+[2]*6,atol=1e-14)

@pytest.mark.parametrize('n',[2,3,4,5,6,7,8])
def test_04_pole_modes(n):
    """Every omitted Schur pole, with explicit internal states and full eigenvalue counts."""
    for k in range(1,n):
        z,X,A=pole_modes(n,k);assert X.shape[1]==5;np.testing.assert_allclose(A@X,z*X,atol=1e-12);assert sum(abs(np.linalg.eigvalsh(A)-z)<1e-8)==5+int(2*k==n)
        if 2*k==n:
            _,edges=subdivided(n);v,Ac=cube();x=np.zeros(len(A));x[:8]=np.prod(v,axis=1)**(k%2)
            for j,(a,b) in enumerate(edges):x[8+j*(n-1):8+(j+1)*(n-1)]=x[a]*np.cos(np.pi*np.arange(1,n)/2)
            np.testing.assert_allclose(A@x,0,atol=1e-13)


def test_04_static_laplacian_decimation():
    """Static graph stiffness is 1/n, distinct from frequency-dependent adjacency."""
    _,C=cube()
    for n in [2,3,5,8]:
        A,_=subdivided(n);L=np.diag(A.sum(1))-A;K=L[:8,:8]-L[:8,8:]@np.linalg.solve(L[8:,8:],L[8:,:8]);np.testing.assert_allclose(K,(3*np.eye(8)-C)/n,atol=1e-13)


def test_05_native_cycle_local_metric_and_nonlinear_perimeter():
    """Local norm equals incident edge load; destructive overlap makes exact 10-cell stationary perimeter."""
    keys,edges,B,f,g,w,X=lifted_pair(); assert abs(f@g-1)<1e-12
    for th in [0,.7,np.pi]:
        h=f+np.exp(1j*th)*g;Y=X[0]+np.exp(1j*th)*X[1];Y/=np.linalg.norm(Y);p=np.sum(abs(Y)**2,axis=1);np.testing.assert_allclose(p,cycle_load(B,h)/(2*np.vdot(h,h).real),atol=1e-12)
        c=np.cos(th);np.testing.assert_allclose(p@p,(c*c+4*c+8)/(2*(c+6)**2));assert native_residual(dict(zip(keys,Y)),w)<1e-10
    assert sum(p>1e-10)==10;np.testing.assert_allclose(p[p>1e-10],.1);assert projected_nonlinear_residual(keys,Y,1.7,w+.17)<1e-10


def test_05_overlap_not_stationary_kerr():
    """Constructed phase circulation state has unequal load; full nonlinear residual detects deformation."""
    keys,edges,B,f,g,w,X=lifted_pair();Y=X[0]+1j*X[1];Y/=np.linalg.norm(Y);p=np.sum(abs(Y)**2,axis=1);assert projected_nonlinear_residual(keys,Y,1,w+p@p)>1e-3


@pytest.mark.parametrize('d',[1,2,3,4])
def test_06_rotation_reflection_split(d):
    """Simultaneous address action, independent projectors and Burnside counts."""
    R,M,point=address_representations(d);I=np.eye(len(point));Q=(I+R+R@R)/3;plus=Q@(I+M)/2;minus=Q@(I-M)/2
    np.testing.assert_allclose(R@R@R,I);np.testing.assert_allclose(M@R@M,R.T);np.testing.assert_allclose(plus@minus,0,atol=1e-13);np.testing.assert_allclose(plus@plus,plus);np.testing.assert_allclose(minus@minus,minus)
    np.testing.assert_allclose(np.trace(plus),(4**d+3*2**d+2)/6);np.testing.assert_allclose(np.trace(minus),(4**d-3*2**d+2)/6)
    np.testing.assert_allclose(Q@np.diag(point),np.diag(point)@Q)
    if d==3:np.testing.assert_allclose([np.trace(plus@np.diag(point)),np.trace(minus@np.diag(point))],[3,3])


def test_06_pointing_not_tensor_transpose():
    """At fixed face, transposition character separates equal-dimensional 10/6 constructions."""
    R,M,point=address_representations(3);M=M[:16,:16];p=point[:16];perm=np.eye(4)[:,[0,2,1,3]];K=np.kron(perm,perm);swap=np.eye(16)[:,[j*4+i for i,j in it.product(range(4),repeat=2)]]
    np.testing.assert_allclose([np.sum(p==1),np.sum(p==-1)],[10,6]);np.testing.assert_allclose([np.trace(M@np.diag((1+p)/2)),np.trace(M@np.diag((1-p)/2))],[2,2]);np.testing.assert_allclose([np.trace(K@(np.eye(16)+swap)/2),np.trace(K@(np.eye(16)-swap)/2)],[4,0])


def test_07_tangent_and_symbol():
    """Proof 27 tangent checked independently by directional finite differences, then lattice symbol."""
    g=np.array([.4,-.3,.7]);M=tangent(g);e=1e-5;J=np.column_stack([(flux(g+e*v)-flux(g-e*v))/(2*e) for v in np.eye(3)]);np.testing.assert_allclose(J,M,atol=1e-10)
    for k in [np.array([.3,-.5,.7]),np.array([1.,0,0]),np.array([1.,1.,1.])/np.sqrt(3)]:
        for t in [.02,.01]:
            D=gradient_symbol(t*k);exact=np.vdot(D,M@D).real;approx=t*t*k@M@k+t**4*quartic_symbol(k,M);assert abs(exact-approx)<3*t**6
        D=gradient_symbol(k);s=16-abs(np.exp(1j*S@k).sum())**2;np.testing.assert_allclose(np.vdot(D,D).real,s/16)


def test_07_external_field_green_function():
    """Anisotropic continuum Green function solves homogeneous tangent equation away from source."""
    M=tangent(np.array([0,0,.4]));Q=np.linalg.inv(M);r=np.array([.5,1.2,-.8]);q=r@Q@r
    Hess=3*np.outer(Q@r,Q@r)/q**2.5-Q/q**1.5;assert abs(np.trace(M@Hess))<1e-12
    R=.4;np.testing.assert_allclose(np.linalg.eigvalsh(M),[R/(1+R)]*2+[R*(R+2)/(1+R)**2])


def test_08_basis_independent_current_optimum():
    """Actual native degenerate pair: all real-bond currents share one antisymmetric coherence."""
    keys,edges,B,f,g,w,X=lifted_pair();V=X.reshape(2,-1).T;U,_=np.linalg.qr(V);best=(0,None,None)
    for a in range(len(keys)):
        for j,k in zip(*np.nonzero(np.triu(H,1))):
            j+=a*36;k+=a*36;score=abs(H[j%36,k%36]*np.linalg.det(U[[j,k]]));
            if score>best[0]:best=(score,j,k)
    score,j,k=best;assert score>1e-5;U,C=current_optimum(X,j,k);e,Y=eigh(C);np.testing.assert_allclose(e,[-score,score]);p=U@Y[:,-1];np.testing.assert_allclose(-2*H[j%36,k%36]*np.imag(p[j].conjugate()*p[k]),score)
    # Same optimum with a different real basis for the two-dimensional subspace.
    Y0=np.array([[1.,2.],[3.,-1.]])@X.reshape(2,-1);_,C2=current_optimum(Y0,j,k);np.testing.assert_allclose(np.linalg.eigvalsh(C2),e)


@pytest.mark.parametrize('a',[np.array([.6,-.2,.1]),np.exp(2j*np.pi*np.arange(3)/3),np.array([1,2j,-1-2j])])
def test_09_trefoil_quartic_geometry(a):
    """Independent geometric integration vs exact occupancy formula, including complex amplitudes."""
    np.testing.assert_allclose(trefoil_quadrature(a),trefoil_energy(a),rtol=2e-8,atol=1e-7)
    x=a-a.mean();s=np.vdot(x,x).real;p=x@x;np.testing.assert_allclose(trefoil_energy(x),(np.pi-lens(1))*(2*s*s+abs(p)**2)/6,atol=1e-12)


def test_09_common_contrast_mixed_term():
    """Three-way geometry appears with common amplitude, cancels in zero-sum sector."""
    single,pair,triple=disk_occupancies();x=np.array([2,-1,-1])/np.sqrt(6);t=.3;E=(3*single+48*pair+81*triple)*t**4+(6*single+24*pair)*t*t*(x@x)+(4*single-8*pair)*t*np.sum(x**3)+(single+pair)*np.sum(x**4);np.testing.assert_allclose(trefoil_energy(t+x),E);assert abs(trefoil_energy(t+x)-trefoil_energy(t-x))>.01

@pytest.mark.parametrize('filtered',[True,False])
def test_01_explicit_loop_coefficient(filtered):
    """24 oriented hexagon paths reproduce the first loop correction exactly modulo two primes."""
    A,*_=patch_operator(3,False,filtered);B,*_=patch_operator(3,True,filtered)
    bs=np.rint(54*bonds(filtered)).astype(np.int64);h2=(54*H)@(54*H);O=[0,33,34,35]
    for p in [1000003,1000033]:
        x=modular_moments(A,18,p);y=modular_moments(B,18,p);M=np.zeros((36,36),np.int64)
        for i,j,k in it.permutations(range(4),3):
            v=bs[i].T
            for b in [bs[j],bs[k].T,bs[i],bs[j].T,bs[k]]:v=(b@((h2@v)%p))%p
            M=(M+v)%p
        np.testing.assert_array_equal(M,(x[16]-y[16])%p)
        np.testing.assert_array_equal(x[:18][:,O][:,:,O],y[:18][:,O][:,:,O]);assert np.any((x[18]-y[18])[np.ix_(O,O)])


def test_06_signed_compression_matches_proof26():
    """Separate reflection-even/odd physical pointing spectra after deleting constant."""
    R,M,p=address_representations(3);I=np.eye(64);Q=(I+R+R@R)/3;mean=np.ones((64,64))/64
    for P,expected in [(Q@(I+M)/2-mean,[-1]*5+[-.25]+[1]*8),(Q@(I-M)/2,[-1]*2+[1]*5)]:
        e,U=eigh(P);V=U[:,e>.5];np.testing.assert_allclose(np.linalg.eigvalsh(V.T@np.diag(p)@V),expected,atol=1e-12)


def test_05_local_metric_all_contrast_frequencies():
    """Local, rather than only global, metric on a general complex cycle across all 14 roots."""
    keys,edges,B=layer_patch(2);V=null_space(B);rng=np.random.default_rng(9);f=V@(rng.normal(size=V.shape[1])+1j*rng.normal(size=V.shape[1]));target=cycle_load(B,f)/(2*np.vdot(f,f).real)
    for eps in [-1,1]:
        for w in polynomial_roots(D_r-eps*N_r).real:
            X=np.array(list(lift_layer(keys,edges,f,eps,w).values()));p=np.sum(abs(X)**2,axis=1);np.testing.assert_allclose(p/p.sum(),target,atol=1e-12)


def test_01_filtered_loop_common_contrast():
    """Rank-one native path product reduces to an exact four-port correction."""
    from spatial_algebra import P,Q
    bs=bonds(True);D=H@H;K=sum((bs[k]@D@bs[j].T@D@bs[i]@D@bs[k].T@D@bs[j]@D@bs[i].T for i,j,k in it.permutations(range(4),3)),np.zeros((36,36)))
    np.testing.assert_allclose((P.T@D@P)[~np.eye(4,dtype=bool)],49/27);np.testing.assert_allclose((Q.T@D@Q)[~np.eye(4,dtype=bool)],49/27)
    np.testing.assert_allclose(K,2*(49/27)**5*P@(np.ones((4,4))-np.eye(4))@P.T,atol=1e-12)
    c=2*(49/27)**5*13/18;np.testing.assert_allclose(np.linalg.eigvalsh(K),[-c]*3+[0]*32+[3*c],atol=1e-12)


def test_03_multiple_read_bound():
    """Equally distributed sample phases attain the finite-read conditioning bound."""
    A,h,P=projected_cube()
    for m in [2,3,5]:
        times=np.arange(m)*np.pi/(2*m);G=sum((expm(1j*t*A)@P@expm(-1j*t*A) for t in times),np.zeros((8,8),complex));np.testing.assert_allclose(np.linalg.eigvalsh(G),[m/4,3*m/4]+[m]*6,atol=1e-12)


def test_07_periodic_variational_tangent():
    """Direct FCC real-space discrete Hessian vs symbol, then nonlinear flux finite difference."""
    n=5;N=n**3;a=.8;g=np.array([.4,-.3,.7]);M=tangent(g);dims=(n,n,n);idx=lambda x:np.ravel_multi_index(tuple(np.array(x)%n),dims);G=np.zeros((3*N,N));base=S[1:]-S[0]
    for x in it.product(range(n),repeat=3):
        i=idx(x)
        for j,s in enumerate(S):G[3*i:3*i+3,idx(np.array(x)+(np.eye(3,dtype=int)[j-1] if j else 0))]+=s/(4*a)
    K=G.T@np.kron(np.eye(N),M)@G;kk=np.linalg.solve(a*base,2*np.pi*np.array([1,2,1])/n);wave=np.exp(1j*np.array(list(it.product(range(n),repeat=3)))@(a*base@kk));D=gradient_symbol(kk,a);np.testing.assert_allclose(K@wave,np.vdot(D,M@D).real*wave,atol=1e-12)
    rng=np.random.default_rng(7);v=rng.normal(size=N);eps=1e-6;ds=(G@v).reshape(N,3);fd=G.T@np.array([(flux(g+eps*u)-flux(g-eps*u))/(2*eps) for u in ds]).ravel();np.testing.assert_allclose(fd,K@v,atol=1e-9)
