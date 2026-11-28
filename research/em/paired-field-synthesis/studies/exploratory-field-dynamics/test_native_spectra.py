"""E01–E10: use invariant spectral projectors to explore the isolated H36 cell."""
import numpy as np
from scipy.linalg import eigh
from laboratory import groups, norm2, evolve, unit


def test_E01_eigenvalue_atlas(native,record):
    """What distinct frequencies and degeneracies exist before external coupling?"""
    h=native[0]; rows=[]
    for e,v in groups(h):
        rows.append(dict(energy=e,multiplicity=v.shape[1],gap_from_zero=abs(e)))
    assert sum(r['multiplicity'] for r in rows)==36
    record(rows)


def test_E02_chamber_parity_atlas(native,record):
    """Resolve the native spectrum into even/odd parity by the exact chamber interchange."""
    h,o,_,_,f,*_=native; p=np.zeros_like(h);p[o,o]=[1,-1,-1,-1]
    for i in range(4): p+=f[i]@f[i+4].T+f[i+4]@f[i].T
    np.testing.assert_allclose(p@p,np.eye(36));np.testing.assert_allclose(p@h,h@p)
    record([dict(energy=e,even=float(np.trace(v.T@(np.eye(36)+p)@v)/2),
                 odd=float(np.trace(v.T@(np.eye(36)-p)@v)/2)) for e,v in groups(h)])


def test_E03_origin_spectral_weight(native,record):
    """Where do scalar and directional Origin coordinates have spectral support?"""
    h,o,*_=native
    rows=[dict(energy=e,scalar=norm2(v[o[0]]),directional=norm2(v[o[1:]])) for e,v in groups(h)]
    np.testing.assert_allclose([sum(r[k] for r in rows) for k in ('scalar','directional')],[1,3])
    record(rows)


def test_E04_tile_localization(native,record):
    """Measure projector-diagonal concentration, not arbitrary degenerate eigenvectors."""
    h,o,_,_,_,_,base,_=native; outer=list(set(range(36))-set(o)-set(base))
    rows=[]
    for e,v in groups(h):
        p=norm2(v,1)/v.shape[1]
        rows.append(dict(energy=e,origin=p[o].sum(),central_tiles=p[base].sum(),lateral_tiles=p[outer].sum(),effective_sites=1/(p@p)))
        np.testing.assert_allclose(p.sum(),1)
    record(rows)


def test_E05_port_spectral_channels(native,record):
    """Map spectral strength for three distinct local interface launch shapes."""
    h,_,_,_,f,*_=native
    q=np.column_stack([unit(np.array([1,1,1,6])),unit(np.array([1,-1,0,0])),unit(np.array([0,0,0,1]))]);z=f[0]@q
    rows=[dict(energy=e,filtered=norm2(v.T@z[:,0]),contrast=norm2(v.T@z[:,1]),base=norm2(v.T@z[:,2])) for e,v in groups(h)]
    for k in ('filtered','contrast','base'):np.testing.assert_allclose(sum(r[k] for r in rows),1)
    record(rows)


def test_E06_origin_return_spectrum(native,record):
    """Map coherent scalar and vector return probability over 40 native time units."""
    h,o,*_=native;t=np.linspace(0,40,801);a=evolve(h,np.eye(36)[:,o[0]],t);b=evolve(h,np.eye(36)[:,o[1]],t)
    record([dict(time=x,scalar_return=abs(a[i,o[0]])**2,vector_return=abs(b[i,o[1]])**2) for i,x in enumerate(t)])


def test_E07_base_to_origin_conversion(native,record):
    """Explore scalar/directional conversion from a central triangular tile impulse."""
    h,o,_,_,_,_,b,_=native;t=np.linspace(0,20,401);z=evolve(h,np.eye(36)[:,b[0]],t)
    record([dict(time=x,scalar=abs(z[i,o[0]])**2,directional=norm2(z[i,o[1:]]),all_base=norm2(z[i,b])) for i,x in enumerate(t)])


def test_E08_phase_resolved_origin_chirality(native,record):
    """Vary the phase between two orthogonal Origin coordinates; measure axial read."""
    h,o,*_=native;t=np.linspace(0,15,301);rows=[]
    for phase in np.linspace(0,2*np.pi,17):
        initial=np.zeros(36,complex);initial[o[1:3]]=[1,np.exp(1j*phase)];z=evolve(h,unit(initial),t);v=z[:,o[1:]]
        axial=np.linalg.norm((-1j*np.cross(v.conj(),v)).real,axis=1)
        rows.append(dict(phase=phase,mean_axial=axial.mean(),peak_axial=axial.max(),mean_vector=norm2(v)/len(t)))
    record(rows)


def test_E09_spectral_visibility_tradeoff(native,record):
    """Compare full and filtered observable weights across every energy eigenspace."""
    h,_,_,_,f,c,*_=native;full=np.vstack([x.T for x in f]);filtered=c/np.linalg.norm(c,axis=1)[:,None]
    record([dict(energy=e,multiplicity=v.shape[1],full_weight=norm2(full@v)/v.shape[1],filtered_weight=norm2(filtered@v)/v.shape[1],filtered_rank=np.linalg.matrix_rank(filtered@v,tol=1e-9)) for e,v in groups(h)])


def test_E10_spectral_projector_transport(native,record):
    """For each eigenspace measure projected coupling between opposite full ports."""
    h,_,_,_,f,*_=native;rows=[]
    for e,v in groups(h):
        p=v@v.T
        a=f[0].T@p@f[4];b=f[0].T@p@f[1]
        rows.append(dict(energy=e,opposite_strength=norm2(a),adjacent_strength=norm2(b),opposite_rank=np.linalg.matrix_rank(a,tol=1e-9)))
    record(rows)
