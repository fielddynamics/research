"""Tests verify exact equations and computational integrity, not photographic or physical claims."""
import numpy as np
import sympy as sp
from scipy.linalg import eigvalsh
from atlas_algebra import *
from geometry import layer_patch,lift_layer,current_residual,polynomial_roots,D_r,N_r,plane,roots,second_neighbour,line_graph,ring_mode
from spatial_algebra import r,z

def test_01_fivefold_cycle_and_hub():
    """Fivefold motif admits golden-ratio cycle eigenvalues; hub sees only common mode."""
    n=5; expected=np.sort([2]+[(np.sqrt(5)-1)/2]*2+[(-np.sqrt(5)-1)/2]*2)
    assert np.allclose(eigvalsh(cycle_h(n)),expected)
    assert np.allclose(eigvalsh(ring_hub(n)),np.sort([1-np.sqrt(6),1+np.sqrt(6)]+list(expected[:4])))

def test_02_star_overlap_and_lens():
    """Exact inner hexagon from intersecting opposite equilateral triangles."""
    v=star_vertices();t=np.pi/6+np.arange(6)*np.pi/3;h=np.column_stack([np.cos(t),np.sin(t)])/np.sqrt(3)
    assert np.isclose(area(h),2*area(v[::2])/3)
    # Each candidate intersection vertex lies on the boundary of both triangles.
    for tri in [v[::2],v[1::2]]:
        for p in h:
            signed=np.array([np.linalg.det(np.stack([b-a,p-a])) for a,b in zip(tri,np.roll(tri,-1,axis=0))]); assert signed.min()>-1e-12 and abs(signed.min())<1e-12
    assert np.isclose(lens(1,1),2*np.pi/3-np.sqrt(3)/2)

def test_03_cube_projection_area_and_hidden_coordinate():
    """Eight cube vertices project to seven positions; three visible rhombi cover the hexagon."""
    v,edges,H=cube_graph();xy=v@plane
    assert len(np.unique(np.round(xy,10),axis=0))==7
    assert np.allclose(np.sort(eigvalsh(H)),[-3,-1,-1,-1,1,1,1,3])
    areas=[]
    for i in range(3):
        j,k=[a for a in range(3) if a!=i];a=2*np.eye(3)[j]@plane;b=2*np.eye(3)[k]@plane
        assert np.isclose(a@b/(np.linalg.norm(a)*np.linalg.norm(b)),-.5)
        areas.append(abs(np.linalg.det(np.stack([a,b]))))
    assert np.allclose(areas,4/np.sqrt(3)) and np.isclose(sum(areas),4*np.sqrt(3))

def test_04_trisection_spectral_decimation():
    """Compare full integer characteristic polynomial to eliminated two-interior-node formula."""
    _,_,H=cube_graph();_,K=subdivided_cube();x=sp.symbols('x')
    actual=sp.Matrix(K).charpoly(x).as_expr(); expected=(x*x-1)**4*sp.Matrix(H).charpoly(x).as_expr().subs(x,x**3-4*x)
    assert sp.expand(actual-expected)==0

def test_05_axial_quotient_schur():
    """Merged axial node is not the actual cube; omitted odd channel restores resolvent."""
    for H in [cube_graph()[2],subdivided_cube()[1]]:
        h,v,e,K=axial_quotient(H);assert np.isclose(v@v,3) and e==0
        for x in [4.2,-4.3,1.7+.2j]:
            R=K.T@np.linalg.inv(x*np.eye(len(H))-H)@K
            assert np.allclose(R,np.linalg.inv(x*np.eye(len(h))-h-np.outer(v,v)/x))
            assert np.linalg.norm(R-np.linalg.inv(x*np.eye(len(h))-h))>1e-4

def test_06_sixfold_hub_dark_windings():
    """Nonzero Fourier windings have no common hub source in illustrative ring model."""
    H=ring_hub(6); j=np.arange(6)
    for m in range(1,6):
        v=np.r_[0,np.exp(2j*np.pi*m*j/6)/np.sqrt(6)];assert np.allclose(H@v,2*np.cos(np.pi*m/3)*v)
    assert np.allclose(eigvalsh(H),np.sort([1-np.sqrt(7),1+np.sqrt(7),1,1,-1,-1,-2]))

def test_07_triforce_versus_triangular_rows():
    """Do not equate ten visible motifs to sixteen elementary triangles in a four-segment grid."""
    assert triangular_counts(4)==(10,6,16)
    for d in range(1,5):assert triangular_counts(2**d)[2]==4**d

def test_08_tetra_edge_polar_axial_isometry():
    """Full orthogonal identification of the tetrahedral edge space, stronger than counting."""
    assert np.array_equal(B@B.T,4*np.eye(4)-np.ones((4,4)))
    assert np.array_equal(D.T@D,16*np.eye(3)) and np.array_equal(A.T@A,16*np.eye(3))
    assert np.array_equal(D.T@A,np.zeros((3,3))) and np.array_equal(B@A,np.zeros((4,3)))
    assert np.array_equal(U.T@U,np.eye(6))
    assert np.array_equal(star@star,-np.eye(6))
    assert np.array_equal(U[:,:3]@U[:,:3].T,B.T@B/4)

def test_09_polar_axial_symmetry_all_24():
    """Signed edge action distinguishes polar and axial representations under reflections."""
    for p in it.permutations(range(4)):
        E=oriented_edge_action(p);R=rotation(p);d=round(np.linalg.det(R))
        assert np.array_equal(U.T@E@U,sp.diag(sp.Matrix(R),sp.Matrix(d*R)).__array__().astype(float))
        assert np.array_equal(E@star,d*star@E)

def test_10_edge_maxwell_comparator():
    """Construct Maxwell principal symbol in edge basis; transverse wave eigenvalues and constraints."""
    for k in np.random.default_rng(31).normal(size=(12,3)):
        M=edge_wave(k);q=np.linalg.norm(k);P=np.eye(3)-np.outer(k,k)/q**2
        assert np.allclose(M,M.T) and np.allclose(M@M,q*q*U@np.kron(np.eye(2),P)@U.T)
        assert np.allclose(eigvalsh(M),[-q,-q,0,0,q,q])
        assert np.allclose(M@star,star@M)

def test_11_twelve_spokes_sixth_order():
    """Exact sixth moment; unequal radial shells retain a sixth-order angular anisotropy."""
    for t in np.linspace(0,2*np.pi,25):
        assert np.isclose(angular_moment(t),sixth_formula(t))
        assert np.isclose(angular_moment(t,2),32) and np.isclose(angular_moment(t,4),160)
    assert not np.isclose(angular_moment(0),angular_moment(np.pi/6))

def test_12_twelve_direction_structure_factor():
    for k in np.random.default_rng(50).normal(size=(12,3)):
        assert np.isclose(abs(np.exp(1j*S@k).mean())**2,(1+3*second_neighbour(k))/4)

def test_13_trefoil_common_intersection():
    """Numerically integrate three equal-radius disks at equilateral separation R."""
    from scipy.integrate import quad
    c=np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]])
    def height(x):
        h=np.sqrt(np.maximum(0,1-(x-c[:,0])**2));return max(0,min(c[:,1]+h)-max(c[:,1]-h))
    assert np.isclose(quad(height,0,1,points=[.5],epsabs=1e-10)[0],(np.pi-np.sqrt(3))/2)

def test_14_cycle_lift_metric_and_exterior():
    """Rerun complete layer cycle lift over all fourteen filtered contrast roots."""
    keys,edges,B=layer_patch();Z=null_space(B);assert Z.shape==(75,16)
    for eps in [-1,1]:
        for w in polynomial_roots(D_r-eps*N_r).real:
            L=np.column_stack([np.concatenate(list(lift_layer(keys,edges,f,eps,w).values())) for f in Z.T]);scale=-2*float(sp.diff(r,z).subs(z,w))
            assert scale>0 and np.allclose(L.T@L,scale*np.eye(16),rtol=1e-7,atol=1e-7)
            for f in Z.T:assert current_residual(lift_layer(keys,edges,f,eps,w),w)<1e-8

def test_15_line_graph_cycle_bands():
    for k in np.random.default_rng(90).normal(size=(12,3)):
        for inds in [(0,1,2,3),(1,2,3)]:
            m=len(inds);s=abs(np.exp(1j*S[list(inds)]@k).sum());assert np.allclose(eigvalsh(line_graph(k,inds)),np.sort([-2]*(m-2)+[m-2-s,m-2+s]))

def test_16_cube_axial_cycle_count():
    """The projected graph is a quotient with one extra cycle, not a topological equivalence."""
    coords,H=subdivided_cube();xy=coords@plane;_,idx=np.unique(np.round(xy,9),axis=0,return_inverse=True)
    edges={(min(idx[i],idx[j]),max(idx[i],idx[j])) for i,j in zip(*np.nonzero(np.triu(H,1)))}
    assert len(set(idx))==31 and len(edges)==36 and 36-31+1==6 and 36-32+1==5


def test_17_sixfold_anisotropy_in_structure_factor():
    """Refinement verifies the sixth-order directional difference, not a fitted angular coefficient."""
    for h in [.06,.03]:
        v=plane[:,0];w=plane@np.array([np.cos(np.pi/6),np.sin(np.pi/6)])
        diff=abs(np.exp(1j*S@(h*v)).mean())**2-abs(np.exp(1j*S@(h*w)).mean())**2
        expected=-(sixth_formula(0)-sixth_formula(np.pi/6))*h**6/11520
        assert abs(diff/expected-1)<.005

def test_18_phase_conjugate_intensity_and_current():
    """Identical site intensities do not select a signed current."""
    a=np.exp(2j*np.pi*np.arange(6)/6)/np.sqrt(6);b=a.conj();H=cycle_h(6)
    def current(v):return 2*np.imag(v.conj()[:,None]*H*v[None,:])
    assert np.allclose(abs(a)**2,abs(b)**2) and np.allclose(current(a),-current(b))
    assert np.linalg.norm(current(a))>0.9
