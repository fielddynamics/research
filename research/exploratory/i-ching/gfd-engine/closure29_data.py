"""Study 29. Integer wall and tree checks plus a dense reference."""
import json
import sys
from pathlib import Path
import numpy as np
from dual29 import X, Y, PAIRS, H
from reference.gfd64.model import T, chi
from gravity_units import H as periodic


def geometry():
    assert np.array_equal(T@T.T,4*np.eye(4)-1)
    masks=[]
    for mask in range(16):
        s=np.array([1-2*((mask>>j)&1) for j in range(4)])
        n=T*s[:,None]
        d=n.sum(axis=0)
        assert np.array_equal(n@d,4-s*s.sum())
        if mask in (0,15):
            assert not d.any() and (n.T@n==4*np.eye(3)).all()
        else:
            assert np.all(n@d>0)
        masks.append(int(d@d))
    rows=[np.ones(64,int)]
    for parents in [1,4,16]:
        rows.extend(np.kron(np.eye(parents,dtype=int),np.repeat(T.T,16//parents,axis=1))*int(np.sqrt(parents)))
    W=np.array(rows)
    assert np.array_equal(W@W.T,64*np.eye(64,dtype=int))
    assert np.array_equal(W.T@W,64*np.eye(64,dtype=int))
    return masks,W/8


def evaluate(z,h,p,g,W):
    r=np.linalg.norm(z[p],axis=1)/np.sqrt(2)
    assert np.max(r)<1
    F=h@z
    F[p]+=(g*r/(1-r))[:,None]*z[p]
    power=np.vdot(z,z).real
    mu=np.vdot(z,F).real/power
    delta=np.linalg.norm(F-mu*z)/np.sqrt(power)
    wedge=np.linalg.norm(np.outer(z,F)-np.outer(F,z))/(np.sqrt(2)*power)
    project=np.linalg.norm(np.outer(F,z.conj())-np.outer(z,F.conj()))/(np.sqrt(2)*power)
    cells=(F-mu*z).reshape(-1,132)
    y=cells[:,:128].reshape(-1,64)@W.T
    grades=[np.linalg.norm(y[:,i:j])**2/power for i,j in [(0,1),(1,4),(4,16),(16,64)]]
    grades.append(np.linalg.norm(cells[:,128:])**2/power)
    np.testing.assert_allclose([wedge,project,np.sqrt(sum(grades))],delta,rtol=1e-11,atol=1e-13)
    return dict(mu=mu,speed=delta,q=power,grades=grades,peak=float(max(r)))


def metadata():
    masks,W=geometry()
    rng=np.random.default_rng(2901)
    cases=[]
    for n in (1,2):
        h=H if n==1 else periodic(1,np.zeros(3)).real
        pairs=np.vstack([PAIRS+132*i for i in range(n)])
        for g in (0.,.5,1.):
            z=(rng.normal(size=132*n)+1j*rng.normal(size=132*n))*.07
            z[::7]=0
            row=evaluate(z,h,pairs,g,W)
            cases.append(dict(x=z.real.tolist(),y=z.imag.tolist(),cells=n,g=g,**row))
    scans=[]
    for a in [.125,.25,1/3,.5,.6]:
        omega=1+a/(1-a)
        z=a*(X+1j*Y/np.sqrt(2))
        result=evaluate(z,H,PAIRS,1,W)
        assert abs(result['speed']-abs(omega-2)/2)<1e-13
        scans.append(dict(a=a,rate=omega,**result))
    a=(155-np.sqrt(9913))/126
    n=a*np.sqrt((1+(9/8)**2)/2)
    pair=[]
    for k,values in [(0,[n]*4),(1,[n]*4),(1,[a,9*a/8,9*a/8,a])]:
        z=np.stack([np.r_[x*chi,y*chi,np.zeros(4)] for x,y in np.array(values).reshape(2,2)]).ravel()
        pair.append(evaluate(z,periodic(k,np.zeros(3)).real,pairs,1,W))
    return dict(masks=masks,cases=cases,scans=scans,pair=pair)


if __name__=='__main__':
    data=metadata()
    path=Path('closure29_refs.json')
    if '--write' in sys.argv:
        path.write_text(json.dumps(data,separators=(',',':'),allow_nan=False)+'\n')
    else:
        from team24_data import check
        check(data,json.loads(path.read_text()))
    print('PASS 16 masks, integer tree, minors, projector derivatives, linked and isolated references')
