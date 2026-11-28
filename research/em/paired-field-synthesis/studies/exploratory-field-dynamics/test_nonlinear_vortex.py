"""E21–E30: explore Stage VII dynamics around its inherited balanced vortex.
The nonlinearity is inherited, not inferred from these scans. No expected resonance,
clock or gravity law is asserted. All trial loads are dimensionless amplitudes.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvalsh
from laboratory import norm2, unit
import stage_vii as m

T=np.linspace(0,12,301)
P=m.branch(1)['p']


def integrate(p,t=1,times=T,rtol=2e-11):
    sol=solve_ivp(lambda _,z:m.rhs(z,t),[times[0],times[-1]],p.astype(complex),t_eval=times,method='DOP853',rtol=rtol,atol=rtol/20,max_step=.05)
    assert sol.success,sol.message
    z=sol.y.T
    np.testing.assert_allclose(norm2(z,1),norm2(p),atol=2e-7,rtol=2e-7)
    np.testing.assert_allclose([m.energy(x,t) for x in z],m.energy(p,t),atol=max(4e-7,1000*rtol),rtol=2e-7)
    return z


def observe(z,t=1):
    u=np.einsum('ti,ij,tj->t',z.conj(),m.V,z).real/2
    g=m.gain(u,t)
    moment=np.zeros((len(z),3))
    for i in range(4):
        for j in range(4):
            if i!=j:
                a,b=m.inner[0,i],m.inner[1,j]
                current=2*np.imag(z[:,a]*(m.H0[b,a]+g*m.V[b,a])*z[:,b].conj())
                moment+=current[:,None]*np.cross(m.S[i]/3,-m.S[j]/3)
    np.testing.assert_allclose(moment[0],m.core_moment(z[0],g[0]),atol=1e-12)
    return dict(gain=g,moment=np.linalg.norm(moment,axis=1),axial_z=moment[:,2],
                origin=abs(z[:,m.O])**2,core=norm2(z[:,24:32],1),
                fidelity=abs(z@P.conj())**2/(norm2(z,1)*norm2(P)))


def summary(z,t=1):
    o=observe(z,t)
    return dict(energy=m.energy(z[0],t),norm=norm2(z[0]),gain_min=o['gain'].min(),gain_max=o['gain'].max(),gain_span=np.ptp(o['gain']),mean_core=o['core'].mean(),peak_origin=o['origin'].max(),mean_moment=o['moment'].mean(),min_fidelity=o['fidelity'].min())


def loaded(sites,amplitude,phase=0,base=P):
    z=base.copy();z[sites]+=amplitude*np.exp(1j*phase)/np.sqrt(len(sites));return z


def test_E21_stationary_branch_landscape(record):
    """Survey branch load, frequency, circulation and reduced stability across gain."""
    rows=[]
    assert np.count_nonzero(np.triu(m.H,1))==104
    for g in np.linspace(.12,1.82,35):
        # A negative candidate norm is a branch obstruction, not a solver failure.
        with np.errstate(invalid='ignore'):
            a=m.branch(g)
        valid=bool(a['n']>0 and np.isfinite(a['n']))
        if valid:
            p=a['p'];np.testing.assert_allclose(m.rhs(p),-1j*a['omega']*p,atol=1e-8)
        rows.append(dict(gain=g,candidate_norm=a['n'],state_exists=int(valid),omega=a['omega'],energy=a['energy'] if valid else '',core_fraction=a['core'],moment=np.linalg.norm(m.core_moment(p,g)) if valid else '',growth_sq=a['growth_sq'] if valid else ''))
    record(rows)


def test_E22_inventory_amplitude_landscape(record):
    """Load one existing TetB inner tile over a range of trial amplitudes."""
    # Refine the interval where the initial exploratory scan changed rapidly.
    # Repeat at fixed total norm to separate loading shape from total norm.
    amplitudes=np.unique(np.round(np.r_[np.linspace(0,.75,16),np.linspace(.05,.1,11)],8))
    rows=[]
    for protocol in ('added_amplitude','fixed_norm'):
        for a in amplitudes:
            initial=loaded([m.inner[1,0]],a)
            if protocol=='fixed_norm':initial=unit(initial)*np.linalg.norm(P)
            rows.append(dict(protocol=protocol,amplitude=a,**summary(integrate(initial))))
    record(rows)


def test_E23_inventory_phase_landscape(record):
    """At fixed injected amplitude, measure sensitivity to phase relative to the vortex."""
    record([dict(phase=p,**summary(integrate(loaded([m.inner[1,0]],.25,p)))) for p in np.linspace(0,2*np.pi,17)])


def test_E24_chamber_loading_comparison(record):
    """Compare loading corresponding TetA and TetB tiles, with no assumed asymmetry."""
    rows=[]
    for s in (0,1):
        for i in range(4):rows.append(dict(chamber=s,tile=i,**summary(integrate(loaded([m.inner[s,i]],.25)))))
    record(rows)


def test_E25_peripheral_and_inner_loading(record):
    """Compare an existing lateral tile, central tile and point coordinate perturbation."""
    rows=[]
    for name,i in [('lateral',m.outer[1,0,1]),('central',m.inner[1,0]),('point',m.O)]:
        for phase in (0,np.pi/2,np.pi,3*np.pi/2):rows.append(dict(location=name,phase=phase,**summary(integrate(loaded([i],.25,phase)))))
    record(rows)


def test_E26_collective_load_patterns(record):
    """Hold added amplitude norm fixed while spreading a trial load across TetB sites."""
    rows=[]
    for n in range(1,5):
        for step in (0,np.pi/2,np.pi):
            z=P.copy();z[[m.inner[1,i] for i in range(n)]]+=.3*np.exp(1j*np.arange(n)*step)/np.sqrt(n)
            rows.append(dict(sites=n,phase_step=step,**summary(integrate(z))))
    record(rows)


def test_E27_nonlinear_gain_sensitivity(record):
    """Scan the inherited gain family's parameter t, holding the same loaded state."""
    p=loaded([m.inner[1,0]],.25)
    record([dict(t=t,**summary(integrate(p,t),t)) for t in (.25,.5,1,2,4)])


def test_E28_temporal_frequency_atlas(record):
    """FFT of observed core and gain under loading; frequencies are descriptive bins."""
    times=np.linspace(0,40,1001);rows=[]
    for a in (0,.1,.3,.6):
        obs=observe(integrate(loaded([m.inner[1,0]],a),times=times));freq=np.fft.rfftfreq(len(times),times[1]-times[0]);
        for name in ('gain','moment','core'):
            x=obs[name]-obs[name].mean();power=abs(np.fft.rfft(x*np.hanning(len(x))))**2/len(x)**2
            for i in range(len(freq)):rows.append(dict(amplitude=a,observable=name,frequency=freq[i],power=power[i]))
    record(rows)


def test_E29_perturbation_separation(record):
    """Measure finite-time projective separation for nearby loaded states, not a Lyapunov claim."""
    rows=[];base=loaded([m.inner[1,0]],.3);z=integrate(base)
    for epsilon in (1e-5,1e-4,1e-3,.01):
        q=integrate(loaded([m.inner[0,2]],epsilon,base=base));overlap=np.abs(np.sum(z.conj()*q,axis=1))/np.sqrt(norm2(z,1)*norm2(q,1));d=np.sqrt(np.maximum(0,2-2*overlap))
        for i,time in enumerate(T):rows.append(dict(epsilon=epsilon,time=time,distance=d[i]))
    record(rows)


def test_E30_native_vortex_numerical_resolution(record):
    """Measure numerical convergence on a loaded nonlinear trajectory before interpreting it."""
    p=loaded([m.inner[1,0]],.4,np.pi/3);ref=integrate(p,rtol=2e-13);rows=[]
    for tol in (2e-8,2e-10,2e-12):
        z=integrate(p,rtol=tol);err=np.max(np.linalg.norm(z-ref,axis=1));rows.append(dict(rtol=tol,max_state_error=err,max_energy_drift=max(abs(m.energy(x)-m.energy(p)) for x in z)))
    assert rows[-1]['max_state_error']<2e-6
    record(rows)
