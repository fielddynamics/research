"""E41–E50: explore inherited 72-coordinate Bloch model, not a new continuum law."""
import numpy as np
from scipy.linalg import eigh
from laboratory import bloch, groups, norm2, unit

DIRECTIONS={'axis':np.array([1.,0,0]),'face':unit(np.array([1.,1,0])),'body':unit(np.ones(3))}
O2=lambda native: native[1]+[36+i for i in native[1]]


def test_E41_bloch_band_paths(native,record):
    """Full band dispersion from Gamma along three directions for both overlaps."""
    rows=[]
    for v in ('full','filtered'):
        for name,d in DIRECTIONS.items():
            for k in np.linspace(0,1.5,61):
                h=bloch(native,k*d,v);np.testing.assert_allclose(h,h.conj().T,atol=1e-12)
                for n,e in enumerate(np.linalg.eigvalsh(h)):rows.append(dict(interface=v,direction=name,k=k,band=n,energy=e))
    record(rows)


def test_E42_bloch_origin_weights(native,record):
    """Track scalar and directional spectral support through momentum space."""
    rows=[];o=O2(native);scalar=[o[0],o[4]];directional=[i for i in o if i not in scalar]
    for v in ('full','filtered'):
        for k in np.linspace(0,1.5,41):
            for e,p in groups(bloch(native,k*DIRECTIONS['body'],v)):
                rows.append(dict(interface=v,k=k,energy=e,multiplicity=p.shape[1],scalar=norm2(p[scalar]),directional=norm2(p[directional])))
    record(rows)


def test_E43_flat_band_landscape(native,record):
    """Measure variation of ordered eigenvalues over a fixed momentum ensemble."""
    rng=np.random.default_rng(128);ks=rng.uniform(-np.pi/2,np.pi/2,(100,3));rows=[]
    for v in ('full','filtered'):
        e=np.array([np.linalg.eigvalsh(bloch(native,k,v)) for k in ks])
        for i in range(72):rows.append(dict(interface=v,band=i,minimum=e[:,i].min(),maximum=e[:,i].max(),width=np.ptp(e[:,i]),mean=e[:,i].mean()))
    record(rows)


def test_E44_ground_band_curvature(native,record):
    """Measure the lowest-band stiffness as k approaches zero in three directions."""
    rows=[]
    for v in ('full','filtered'):
        e0=np.linalg.eigvalsh(bloch(native,np.zeros(3),v))[0]
        for name,d in DIRECTIONS.items():
            for k in np.geomspace(.005,.6,18):
                e=np.linalg.eigvalsh(bloch(native,k*d,v))[0];rows.append(dict(interface=v,direction=name,k=k,stiffness=(e-e0)/k**2,energy=e))
    record(rows)


def test_E45_ground_band_character(native,record):
    """Observe the lowest mode's internal composition as momentum increases."""
    rows=[];o=O2(native);b=native[6]+[36+i for i in native[6]]
    for v in ('full','filtered'):
        for name,d in DIRECTIONS.items():
            for k in np.linspace(0,1.5,41):
                e,p=eigh(bloch(native,k*d,v));gap=e[1]-e[0]
                # Use spectral projector if a crossing makes the lowest eigenspace degenerate.
                p=p[:,abs(e-e[0])<1e-8];m=p.shape[1];site=norm2(p,1)/m
                rows.append(dict(interface=v,direction=name,k=k,gap=gap,origin=site[o].sum(),base=site[b].sum(),effective_sites=1/(site@site)))
    record(rows)


def test_E46_group_velocity_landscape(native,record):
    """Compare numerical momentum derivatives of sorted branches away from crossings."""
    rows=[];step=1e-4
    for v in ('full','filtered'):
        for name,d in DIRECTIONS.items():
            for k in np.linspace(.03,1.45,41):
                e=np.linalg.eigvalsh(bloch(native,k*d,v));a=np.linalg.eigvalsh(bloch(native,(k-step)*d,v));b=np.linalg.eigvalsh(bloch(native,(k+step)*d,v));vel=(b-a)/(2*step)
                rows.append(dict(interface=v,direction=name,k=k,ground_velocity=vel[0],max_ordered_velocity=abs(vel).max(),median_ordered_velocity=np.median(abs(vel)),minimum_gap=np.diff(e).min()))
    record(rows)


def test_E47_regularized_scalar_resolvent(native,record):
    """Probe scalar and directional spectral susceptibility near the lower band edge."""
    rows=[];o=O2(native);p=np.zeros(72);p[o[0]]=1;q=np.zeros(72);q[o[1]]=1
    for v in ('full','filtered'):
        edge=np.linalg.eigvalsh(bloch(native,np.zeros(3),v))[0]
        for k in np.geomspace(.01,1,24):
            h=bloch(native,k*DIRECTIONS['axis'],v)
            for delta in (.001,.01,.1):
                matrix=h-(edge-delta)*np.eye(72);x=np.linalg.solve(matrix,np.column_stack((p,q)));np.testing.assert_allclose(matrix@x,np.column_stack((p,q)),atol=1e-9)
                rows.append(dict(interface=v,k=k,regulator=delta,scalar=float((p@x[:,0]).real),directional=float((q@x[:,1]).real)))
    record(rows)


def test_E48_overlap_interpolation_atlas(native,record):
    """Interpolate the two inherited interfaces solely as a model sensitivity diagnostic."""
    rows=[];o=O2(native)
    for k in (0,.2,.7,1.2):
        a=bloch(native,k*DIRECTIONS['body'],'filtered');b=bloch(native,k*DIRECTIONS['body'],'full')
        for f in np.linspace(0,1,21):
            e,p=eigh((1-f)*a+f*b);p=p[:,abs(e-e[0])<1e-8]
            rows.append(dict(k=k,full_fraction=f,lowest=e[0],gap=e[1]-e[0],origin=norm2(p[o])/p.shape[1],near_two=int(np.count_nonzero(abs(e-2)<1e-8))))
    record(rows)


def test_E49_bloch_cell_coherence(native,record):
    """Measure cross-cell coherence of the lowest eigenspace, independent of eigenvector phase."""
    rows=[]
    for v in ('full','filtered'):
        for name,d in DIRECTIONS.items():
            for k in np.linspace(0,1.5,41):
                e,p=eigh(bloch(native,k*d,v));p=p[:,abs(e-e[0])<1e-8];rho=p@p.conj().T/p.shape[1]
                rows.append(dict(interface=v,direction=name,k=k,cell_a=float(np.trace(rho[:36,:36]).real),coherence=np.linalg.norm(rho[:36,36:]),diagonal_overlap=abs(np.trace(rho[:36,36:]))))
    record(rows)


def test_E50_density_of_states_sample(native,record):
    """Sample uniform cube of reciprocal coordinates; descriptive DOS, not exact Brillouin integration."""
    rng=np.random.default_rng(612);ks=rng.uniform(-np.pi/2,np.pi/2,(192,3));edges=np.linspace(-12,7,96);rows=[];o=O2(native)
    for v in ('full','filtered'):
        vals=[];weight=[]
        for k in ks:
            e,p=eigh(bloch(native,k,v));vals.extend(e);weight.extend(norm2(p[o],0))
        count,_=np.histogram(vals,edges);weighted,_=np.histogram(vals,edges,weights=weight)
        assert count.sum()==len(vals)
        for i in range(len(count)):rows.append(dict(interface=v,energy_mid=(edges[i]+edges[i+1])/2,count_fraction=count[i]/len(vals),origin_fraction=weighted[i]/(len(ks)*8)))
    record(rows)
