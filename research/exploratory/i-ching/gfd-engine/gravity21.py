"""Energy moments of the relay parity contrast and a separate static clock test."""
import numpy as np
from hold20 import budgets,lattice,force
from relay21 import simulate
from tree21 import run
from gravity18 import response

TIME=12.
KS=(.001,.002,.01,.1)

def energy(q,h,p,g=1.):
    """Half of each bond goes to each endpoint. All contact pairs are local."""
    x=q.reshape(h.shape[0],-1)
    r=np.sqrt(np.mean(abs(x[p])**2,axis=1))
    assert np.all(p[:,0]//132==p[:,1]//132) and np.max(r)<1
    e=(x.conj()*(h@x)).real.reshape(q.shape).sum(axis=1)
    np.add.at(e,p[:,0]//132,4*g*(-np.log1p(-r)-r-.5*r*r))
    assert np.max(abs(e.sum(axis=0)-budgets(x,h,p,g)[1]))<1e-11
    return e

def flow(q,h,p,g):
    """Sum antisymmetric intercell currents and check against a directional derivative."""
    x=q.reshape(h.shape[0],-1)
    f=force(x,h,p,g)
    incoming=(x.conj()*(h@f)-(h@x).conj()*f).imag.reshape(q.shape).sum(axis=1)
    assert np.max(abs(incoming.sum(axis=0)))<1e-11
    step=1e-6
    v=-1j*step*f.reshape(q.shape)
    de=(energy(q+v,h,p,g)-energy(q-v,h,p,g))/(2*step)
    assert np.max(abs(de-incoming))<3e-8
    return incoming

def measure(t,z,depth=2,time=TIME,g=1.):
    xyz,_,h,p=lattice(depth)
    w=z.shape[-1]
    assert w in (4,16)
    weight=np.array([2*(i.bit_count()%2)-1 for i in range(w)])*(2./w)
    initial=energy(z[0],h,p,g)
    assert np.ptp(initial,axis=1).max()<1e-11
    j,=np.flatnonzero(abs(t-time)<1e-9)
    e=energy(z[j],h,p,g)
    drift=np.max(abs(e.sum(axis=0)-initial.sum(axis=0)))
    delta=e@weight
    # Reflection symmetries of each parity class leave only the axial dipole.
    d=xyz.T@delta
    Q=xyz.T@(delta[:,None]*xyz)
    rates=flow(z[j],h,p,g)@weight
    power=(abs(z[j])**2).sum(axis=1)@weight
    assert abs(power.sum())<1e-7
    info=dict(powerL1=float(abs(power).sum()),centerPower=float(power[0]),
              centerEnergy=float(delta[0]),centerFlow=float(rates[0]),totalEnergy=float(initial[:,0].sum()),energyDrift=float(drift),
              contrastL1=float(abs(delta).sum()),monopole=float(delta.sum()),
              dipole=d.tolist(),quadrupole=Q.tolist())
    spectra=[]
    for k in KS:
        # Center at k=0 to avoid counting solver drift as a source.
        f=np.expm1(-1j*k*xyz[:,0])@delta
        spectra.append(float(abs(f)))
    return info,spectra

def metadata():
    paths=simulate()
    relay,a=measure(*paths)
    clockRelay,_=measure(*paths,time=10.)
    paths=run(words=tuple(range(16)))
    tree,b=measure(*paths)
    clockTree,_=measure(*paths,time=10.)
    rows=[dict(response(k),relay=x,tree=y) for k,x,y in zip(KS,a,b)]
    return dict(time=TIME,relay=relay,tree=tree,clockRelay=clockRelay,
                clockTree=clockTree,rows=rows,linearTree=linear_tree())

def linear_tree():
    from scipy.sparse.linalg import expm_multiply
    from tree21 import seed
    x=seed(2,tuple(range(16)))
    y=expm_multiply((-1j*TIME)*lattice(2)[2],x)
    data,_=measure(np.array([0.,TIME]),np.array([x,y]).reshape(2,-1,132,16),g=0.)
    assert data['powerL1']<1e-11
    return data['contrastL1']

def audit():
    m=metadata()
    assert m["linearTree"]<1e-11
    for name in ("relay","tree"):
        a=m[name]
        print(name,a,flush=True)
        assert a["powerL1"]>1e-8
        assert a["energyDrift"]<1e-6 and abs(a["monopole"])<1e-7
        assert a["contrastL1"]>1e-4 and max(map(abs,a["dipole"][1:]))<1e-10
        assert a["dipole"][0]<0<m["clock"+name.title()]["dipole"][0]
        assert abs(m["rows"][0][name]/KS[0]/abs(a["dipole"][0])-1)<1e-5
    b,_=measure(*run(words=tuple(range(16)),rtol=2.e-11))
    for field in ("powerL1","contrastL1","dipole","centerEnergy","centerFlow"):
        assert np.max(abs(np.asarray(b[field])-m["tree"][field]))<1e-7
    x,y=m["rows"][:2]
    assert x["plus"]<0<x["minus"] and 9.95<x["phase"]<9.97
    assert max(abs(x[f]/y[f]-.25) for f in ("polePlus","poleMinus"))<1e-5
    print("PASS local continuity, parity contrast, tolerance, linear control and static clock tests")

if __name__=='__main__':
    audit()
