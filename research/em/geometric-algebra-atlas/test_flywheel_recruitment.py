"""Independent checks of identities, actual bond blocks and finite-time coefficients."""
import itertools as it
import numpy as np
from numpy.testing import assert_allclose as close
from flywheel_recruitment import *
from scipy.linalg import eigh

def test_inherited_collective_subspace():
    """The port-side embedding of the even IX ansatz intertwines the actual H."""
    for z in np.eye(3):
        E=np.column_stack([collective(z,*x) for x in np.eye(3)])
        close(H@E,E@M9,atol=1e-14);close(E.T@E,8*rho**2*G,atol=1e-14)
    close(G@M7,M7.T@G);close(M7@np.array([1/3,1,-4/15]),1.1*np.array([1/3,1,-4/15]))

def test_ring_current_dictionary():
    """Use actual Stage VII ring/central bonds with the stated current convention."""
    for axis in [[1,2,3],[1,1,1],[0,0,1]]:
        z=circular(axis);v=1+.2j;w=-.3j;u=.2+.1j;j,I=current_read(z,v,w)
        for i in range(8):
            # order the other three normals by their orientation about s_i.
            a=i%4;other=[k for k in range(4) if k!=a];q=S@z
            if np.dot(signs[i],np.cross(signs[4*(i//4)+other[1]]-signs[4*(i//4)+other[0]],signs[4*(i//4)+other[2]]-signs[4*(i//4)+other[0]]))<0:other[1],other[2]=other[2],other[1]
            x=rho*np.array([u*q[a]+v*q[k] for k in other]); ring=-2*np.imag(x*np.roll(x.conj(),-1));close(ring.mean(),j[i],atol=1e-14)
        y=rho*w*(S@z);close(-2*np.imag(y[:,None]*y.conj()[None,:]),I,atol=1e-14)
        close(j[4:],-j[:4]);close(np.sum(j*j),abs(v)**4*np.linalg.norm(axial(z))**2/32)
        close(I.sum(axis=1),0,atol=1e-14)

def test_walsh_and_cubic_orientation():
    """Eight outward means are grade-one data, with a grade-three cubic read."""
    for axis in [[1,2,3],[1,1,1],[0,0,1]]:
        z=circular(axis);C=axial(z);j,_=current_read(z,1,1);a=1/16
        close(signs.T@j/(8*a),C);close(j@np.prod(signs,axis=1),0,atol=1e-14)
        close(np.prod(signs,axis=1)@j**3/8,6*a**3*np.prod(C),atol=1e-14)

def test_circular_capacity_complement():
    """Circular preparation: port intensity complements squared winding."""
    for axis in [[1,2,3],[1,1,1],[0,0,1]]:
        z=circular(axis);C=axial(z);q=S@z
        close(abs(q)**2+(S@C)**2/2,1.5,atol=1e-14)
        close(np.sum(abs(q)**2),4)

def test_native_interface_power_exact():
    """Compare analytic per-face source norms with actual 36x36 overlap blocks."""
    for z in [circular([1,2,3]),circular([1,1,1]),np.array([1,2j,3])/np.sqrt(14)]:
        for m,v,w in [(0,1,0),(0,1,-4/15),(.2j,.8,-.5),(-.4,1,.2)]:
            x=collective(z,m+v/3,v,w)
            for fil in [True,False]:
                actual=np.array([np.linalg.norm(b.T@x)**2 for b in bonds(fil)])
                close(actual,source_power(z,m,v,w,fil),atol=1e-14)

def test_recruitment_reversal():
    """The full interface slope switches sign at the derived core/winding ratio."""
    z=circular([1,1,1]);q2=abs(S@z)**2
    for w in [.1,4/np.sqrt(117),.8]:
        expected=rho**2/81*(39*w*w-16/3)
        slope=np.dot(q2-q2.mean(),source_power(z,0,1,w,False))/np.sum((q2-q2.mean())**2)
        close(slope,expected,atol=1e-15)
    assert source_power(z,0,1,.1,True)[0]<source_power(z,0,1,.1,True)[1]
    assert source_power(z,0,1,.1,False)[0]>source_power(z,0,1,.1,False)[1]

def test_dark_surface_and_release():
    """Filtered blind surface and exact first nonzero derivative in Stage IX."""
    z=circular([1,2,3]);x=collective(z,1/3,1,0)
    close([np.linalg.norm(b.T@x) for b in bonds(True)],0,atol=1e-14)
    close(sum(np.linalg.norm(b.T@x)**2 for b in bonds(False)),2/81)
    close(sum(np.linalg.norm(b.T@H@x)**2 for b in bonds(True))/4,637/2916)
    for fil,order,coeff in [(False,2,2/81),(True,4,637/2916)]:
        errs=[abs(early_power(z,fil,t)/t**order-coeff) for t in [.004,.002,.001]]
        assert errs[-1]<errs[0]/4 and errs[-1]<1e-5

def test_circular_source_multipole():
    """Signed coherent contrast has no monopole; leading dipole is tetrahedral."""
    z=circular([1,2,3]);n=np.array([2,-3,1])/np.sqrt(14)
    close(source_factor(z,np.zeros(3)),0,atol=1e-14)
    k=1e-5*n;close(source_factor(z,k)/(4j*1e-5),n@z,atol=2e-5)
    close(abs(n@z)**2,(1-(n@axial(z))**2)/2)
    close(np.sum(abs(S@z)**2),4)

def test_twelve_direction_structure_and_angular_moments():
    """Second-neighbour shell projection and exact small-k scalar dispersion."""
    roots=np.array([a-b for i,a in enumerate(S) for j,b in enumerate(S) if i!=j]);n=S[0]/np.sqrt(3)
    p=roots-(roots@n)[:,None]*n;vals=np.sort(np.sum(p*p,axis=1));close(vals,np.r_[np.full(6,8/3),np.full(6,8)])
    k=np.array([.17,-.28,.31]);close(structure(k),(1+3*np.mean(np.cos(roots@k)))/4)
    e=np.array([1,2,3])/np.sqrt(14);close((4-4*np.sqrt(structure(1e-3*e)))/1e-6,2,atol=2e-6)

def test_fixed_band_edge_source_projection():
    """Direct four-neighbour source projected onto the actual k=0 ground-band receiver."""
    from spatial_algebra import bloch
    z=circular([1,2,3]);q=S@z;x=collective(z,1/3,1,-4/15)
    for fil in [True,False]:
        ev,V=eigh(bloch(np.zeros(3),fil));b=V[36:,0];a=np.array([-b@B.T@x for B in bonds(fil)])
        h=np.vdot(q,a)/4;close(a,h*q,atol=1e-14);assert abs(h)>1e-4
        close(a.sum(),0,atol=1e-14)

def test_band_edge_derivative_including_receiver_motion():
    """Differentiate the actual H72 eigenvector, compare centred differences."""
    z=circular([1,2,3]);n=np.array([2,-3,1])/np.sqrt(14)
    for fil in [True,False]:
        for w in [0,-4/15]:
            e,a,d,d0,K=band_edge_source(z,1/3,1,w,fil)
            close(a,0,atol=1e-14);close(K,np.eye(3)*np.trace(K)/3,atol=1e-14)
            h=1e-4;ep,ap=band_source_at(h*n,z,1/3,1,w,fil);em,am=band_source_at(-h*n,z,1/3,1,w,fil)
            close((ap-am)/(2*h),d@n,atol=1e-8);close(((ep+em)/2-e)/h**2,n@K@n,atol=1e-6)
            # Tetrahedral symmetry forces the derivative to be a scalar times z.
            close(d,z*np.vdot(z,d),atol=1e-14)

def test_intensity_multipoles_and_axial_reversal():
    """Squared amplitudes have a monopole and a tetrahedral third-moment alias."""
    z=circular([1,2,3]);C=axial(z);I=abs(S@z)**2
    close(I.sum(),4);close(S.T@I,-4*np.array([C[1]*C[2],C[2]*C[0],C[0]*C[1]]))
    close(abs(S@z.conj())**2,I);close(axial(z.conj()),-C)
    close(signs.T@np.r_[I,I],0,atol=1e-14)
