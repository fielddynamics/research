"""E31–E40: watch the actual half-owned interaction-energy ledger evolve.
The 64 pair entries are not assumed to be the recursive geometric subchildren.
Walsh and tree decompositions are passive analysis tools, not imposed dynamics.
"""
import numpy as np
from laboratory import star, launch, evolve, ledger, walsh, norm2

T=np.linspace(0,30,601)


def data(native,variant='full',phases=(1,1j,-1,-1j),tile=(0,0,0,1)):
    z=evolve(star(native,variant),launch(native,phases,tile),T)
    return z,ledger(native,z,variant).reshape(-1,64)


def grades(l):
    """Orthogonal ANOVA decomposition: common, face, channel, pair residual."""
    a=l.reshape(-1,4,4,4)
    common=np.broadcast_to(a.mean(axis=(1,2,3),keepdims=True),a.shape)
    face=np.broadcast_to(a.mean(axis=(2,3),keepdims=True),a.shape)
    channel=np.broadcast_to(a.mean(axis=3,keepdims=True),a.shape)
    p=np.column_stack([norm2(q.reshape(-1,64),1) for q in (common,face-common,channel-face,a-channel)])
    np.testing.assert_allclose(p.sum(axis=1),norm2(l,1),atol=1e-11)
    return p


def test_E31_time_resolved_ledger_grades(native,record):
    """Observe common and hierarchical detail power as energy traverses the patch."""
    rows=[]
    for v in ('full','filtered'):
        _,l=data(native,v);g=grades(l)
        for i,t in enumerate(T):rows.append(dict(interface=v,time=t,common=g[i,0],face=g[i,1],channel=g[i,2],pair=g[i,3],signed_total=l[i].sum()))
    record(rows)


def test_E32_walsh_mode_spectral_atlas(native,record):
    """Rank the 64 Walsh coefficients by actual time-integrated power, without selecting 21."""
    rows=[]
    for v in ('full','filtered'):
        _,l=data(native,v);w=l@walsh(64);np.testing.assert_allclose(norm2(w,1),norm2(l,1),atol=1e-12)
        for i in range(64):rows.append(dict(interface=v,mode=i,hamming_weight=i.bit_count(),mean_power=norm2(w[:,i])/len(T),peak=abs(w[:,i]).max()))
    record(rows)


def test_E33_ledger_phase_sensitivity(native,record):
    """Compare phase-dependent grade distributions with the initial norm held fixed."""
    rows=[]
    for phase in np.linspace(0,2*np.pi,13):
        _,l=data(native,phases=(1,np.exp(1j*phase),0,0));p=grades(l).sum(axis=0);p/=p.sum()
        rows.append(dict(phase=phase,common=p[0],face=p[1],channel=p[2],pair=p[3],net_energy_rms=np.sqrt(np.mean(l.sum(axis=1)**2))))
    record(rows)


def test_E34_ledger_temporal_rank(native,record):
    """Measure singular spectrum of centered ledger trajectories; no forced rank."""
    rows=[]
    for variant in ('full','filtered'):
        for name,phase in [('in_phase',(1,1,1,1)),('quadrature',(1,1j,-1,-1j)),('single',(1,0,0,0))]:
            _,l=data(native,variant,phase);a=l-l.mean(axis=0);s=np.linalg.svd(a,compute_uv=False);p=s*s/(s@s)
            for i in range(64):rows.append(dict(interface=variant,launch=name,index=i+1,power_fraction=p[i],cumulative=p[:i+1].sum()))
    record(rows)


def test_E35_coherent_vs_incoherent_ledger(native,record):
    """Compare coherent four-cell launch with equal incoherent mixture of single launches."""
    _,coh=data(native,phases=(1,1,1,1));mix=np.mean([data(native,phases=np.eye(4)[i])[1] for i in range(4)],axis=0)
    rows=[]
    for i,t in enumerate(T):rows.append(dict(time=t,coherent_total=coh[i].sum(),mixed_total=mix[i].sum(),ledger_distance=np.linalg.norm(coh[i]-mix[i]),coherent_power=norm2(coh[i]),mixed_power=norm2(mix[i])))
    record(rows)


def test_E36_grade_temporal_correlations(native,record):
    """Compute lagged correlations between face/channel/pair powers, not an assumed sweep order."""
    # Quadrature four-face launch has a numerically dark face grade (E31).
    # Use a two-face excitation to measure three resolved grade histories instead.
    _,l=data(native,phases=(1,1j,0,0));g=grades(l);rows=[]
    for a,b in ((1,2),(1,3),(2,3)):
        x=g[:,a]-g[:,a].mean();y=g[:,b]-g[:,b].mean()
        assert min(np.linalg.norm(x),np.linalg.norm(y)) > 1e-8, 'Unresolved grade variation'
        c=np.correlate(y,x,'full')/(np.linalg.norm(x)*np.linalg.norm(y))
        for lag in range(-120,121):rows.append(dict(first=a,second=b,lag=lag*(T[1]-T[0]),correlation=c[len(T)-1+lag]))
    record(rows)


def test_E37_ledger_basis_compressibility(native,record):
    """Compare loss from truncated coordinate and Walsh representations on the same trajectory."""
    _,l=data(native);w=l@walsh(64);rows=[]
    for name,a in [('coordinate',l),('walsh',w)]:
        # Learn ordering only on the first half, evaluate held-out second half.
        order=np.argsort(norm2(a[:300],0))[::-1];p=norm2(a[300:],0)
        for k in (1,4,8,13,16,17,21,32,48,64):rows.append(dict(basis=name,retained=k,heldout_fraction=p[order[:k]].sum()/p.sum()))
    record(rows)


def test_E38_ledger_return_landscape(native,record):
    """Compare return of the 64-vector with return of the total complex state."""
    z,l=data(native);j=np.argmax(norm2(l[:100],1));ref=l[j];rows=[]
    for i in range(j+1,len(T)):
        rows.append(dict(time_since_reference=T[i]-T[j],state_fidelity=abs(np.vdot(z[j],z[i]))**2,ledger_distance=np.linalg.norm(l[i]-ref),total_difference=abs(l[i].sum()-ref.sum())))
    record(rows)


def test_E39_pair_energy_and_current_phase(native,record):
    """Measure real and imaginary cross-port quadratures over a trajectory."""
    z,l=data(native);f=native[4];w=native[-1];rows=[]
    for i in range(4):
        p=z[:,:36]@f[i];q=z[:,36*(i+1):36*(i+2)]@f[i+4];cross=np.einsum('ti,ij,tj->t',p.conj(),w,q)
        np.testing.assert_allclose(-cross.real,l.reshape(-1,4,16)[:,i].sum(axis=1),atol=1e-10)
        for j,t in enumerate(T):rows.append(dict(face=i,time=t,bond_energy=-2*cross[j].real,imaginary_quadrature=2*cross[j].imag))
    record(rows)


def test_E40_grade_ordering_sensitivity(native,record):
    """Compare face-first hierarchy to other axis orderings of the same pair ledger."""
    _,l=data(native);a=l.reshape(-1,4,4,4);rows=[]
    from itertools import permutations
    for order in permutations((1,2,3)):
        p=grades(a.transpose((0,)+order).reshape(-1,64)).sum(axis=0);p/=p.sum()
        rows.append(dict(order=''.join(map(str,order)),common=p[0],first_detail=p[1],second_detail=p[2],third_detail=p[3]))
    record(rows)
