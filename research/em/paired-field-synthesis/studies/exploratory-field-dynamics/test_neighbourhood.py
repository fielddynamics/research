"""E11–E20: open five-cell star, with no externally imposed read or settlement."""
import numpy as np
from laboratory import star, launch, evolve, star_observables, norm2, unit, groups

T=np.linspace(0,24,481)


def scan(native,variant,initial,strength=1.):
    z=evolve(star(native,variant,strength),initial,T)
    return star_observables(native,z)


def summary(o):
    return dict(peak_center=o['center'].max(),mean_center=o['center'].mean(),
                peak_scalar=o['scalar_series'].max(),peak_vector=o['vector'].max(),
                peak_axial=o['axial'].max())


def test_E11_single_neighbour_launch(native,record):
    """Track where the initial excitation travels in the central and four adjacent cells."""
    rows=[]
    for variant in ('full','filtered'):
        o=scan(native,variant,launch(native,[1,0,0,0]))
        for i,t in enumerate(T):rows.append(dict(interface=variant,time=t,center=o['center'][i],leaf_0=o['leaves'][i,0],other_leaves=o['leaves'][i,1:].sum(),scalar=o['scalar_series'][i],vector=o['vector'][i]))
    record(rows)


def test_E12_neighbour_phase_interference(native,record):
    """Scan two-neighbour relative phase, at fixed initial norm, in both interfaces."""
    rows=[]
    for variant in ('full','filtered'):
        for phase in np.linspace(0,2*np.pi,17):
            rows.append(dict(interface=variant,phase=phase,**summary(scan(native,variant,launch(native,[1,np.exp(1j*phase),0,0])))))
    record(rows)


def test_E13_coherent_neighbour_count(native,record):
    """Compare one to four in-phase neighbours with identical total launch power."""
    record([dict(interface=v,neighbours=n,**summary(scan(native,v,launch(native,[1]*n+[0]*(4-n))))) for v in ('full','filtered') for n in range(1,5)])


def test_E14_four_face_walsh_launches(native,record):
    """Launch each face sign pattern and observe scalar, directional and axial conversion."""
    patterns=[[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]
    record([dict(interface=v,pattern=i,**summary(scan(native,v,launch(native,p)))) for v in ('full','filtered') for i,p in enumerate(patterns)])


def test_E15_chiral_neighbour_phases(native,record):
    """Sweep a travelling phase around the four labelled neighbours; order is a trial."""
    rows=[]
    for variant in ('full','filtered'):
        for step in np.linspace(-np.pi,np.pi,17):
            rows.append(dict(interface=variant,phase_step=step,**summary(scan(native,variant,launch(native,np.exp(1j*step*np.arange(4)))))))
    record(rows)


def test_E16_port_shape_dependence(native,record):
    """Vary the injected lateral/base mixture without changing native hopping."""
    rows=[]
    for variant in ('full','filtered'):
        for angle in np.linspace(0,np.pi,13):
            tile=np.cos(angle)*np.array([0,0,0,1])+np.sin(angle)*np.array([1,-1,0,0])/np.sqrt(2)
            rows.append(dict(interface=variant,mixing_angle=angle,**summary(scan(native,variant,launch(native,[1,0,0,0],tile)))))
    record(rows)


def test_E17_interface_strength_response(native,record):
    """Sensitivity scan of the open-patch bond multiplier, not a physical fit."""
    record([dict(interface=v,strength=g,**summary(scan(native,v,launch(native,[1,0,0,0]),g))) for v in ('full','filtered') for g in (0,.125,.25,.5,1,2,4)])


def test_E18_central_to_neighbour_recruitment(native,record):
    """Compare scalar, directional and chiral Origin launches into the adjacent cells."""
    rows=[];o=native[1]
    for v in ('full','filtered'):
        for name,coords in [('scalar',[1,0,0,0]),('direction',[0,1,0,0]),('chiral',[0,1,1j,0])]:
            z=np.zeros(180,complex);z[o]=coords;data=scan(native,v,unit(z));leaves=data['leaves'];
            for i,t in enumerate(T):rows.append(dict(interface=v,launch=name,time=t,total_recruited=leaves[i].sum(),spread=float(np.std(leaves[i])),axial=data['axial'][i]))
    record(rows)


def test_E19_star_resonance_splitting(native,record):
    """Map the finite star's resonances and central weight under both inherited links."""
    rows=[]
    for variant in ('full','filtered'):
        for e,v in groups(star(native,variant)):
            rows.append(dict(interface=variant,energy=e,multiplicity=v.shape[1],central_weight=norm2(v[:36])/v.shape[1],origin_weight=norm2(v[native[1]])/v.shape[1]))
    record(rows)


def test_E20_phase_disorder_ensemble(native,record):
    """Compare random coherent neighbourhood phases against the in-phase launch."""
    rng=np.random.default_rng(20261128); rows=[];phases=np.r_[np.zeros((1,4)),rng.uniform(-np.pi,np.pi,(40,4))]
    for variant in ('full','filtered'):
        for i,phase in enumerate(phases):
            rows.append(dict(interface=variant,sample=i,coherence=abs(np.exp(1j*phase).mean())**2,**summary(scan(native,variant,launch(native,np.exp(1j*phase))))))
    record(rows)
