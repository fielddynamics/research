"""Native chamber response, serial controls and post-hoc Paper 07 comparison."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.linalg import eigh, expm, svdvals
from scipy.optimize import brentq
from gravity_units import H, frames
from reference.gfd64.model import chi
from singer27 import readout

Q,C,GRADE = readout()
E = (GRADE!=2).astype(float)
U = 2*E-1
ORIENT=frames()['orientation']
N=len(GRADE)
GRID=np.unique(np.r_[np.arange(10,81)/20,np.pi/4,np.pi/2,np.pi])


def propagator(kappa=1.):
    h=H(kappa,np.zeros(3)).real
    # Site swap, A/B exchange and polar inversion identify the two ends.
    idx=np.r_[64:128,0:64,128:132]
    idx=np.r_[132+idx,idx]
    signs=np.tile(np.r_[np.ones(129),-np.ones(3)],2)
    np.testing.assert_array_equal(h,h[idx][:,idx]*np.outer(signs,signs))
    w,v=eigh(h)
    def block(t):
        return (v[132:196]*np.exp(-1j*t*w))@v[64:128].T
    return block


def logvolume(A):
    s=svdvals(A)
    assert s[-1] > 1e-12, s[-1]
    return 2*np.log10(s).sum()


def power(A):
    return np.vdot(A,A).real


def compare(block,t):
    A=block(t)
    K=Q.T@A@Q
    np.testing.assert_allclose(K,K.T,atol=2e-13,rtol=0)
    total=power(K)
    p=(abs(K)**2).sum(axis=0)
    sv=svdvals(K)**2
    diag=abs(np.diag(K))**2
    routed=(abs(K*C)**2).sum()/total
    assert routed <= .5+1e-12
    volume=logvolume(K)
    raw=logvolume(A@Q)
    projected=logvolume(ORIENT.T@A@ORIENT)
    signed=power(K@(Q.T@chi))/24
    mean=total/N
    assert volume <= raw+1e-7 and volume <= N*np.log10(mean)+1e-10
    return dict(t=t,logVolume=volume,logResolved=raw,logOrientation=projected,
                logColumns=np.log10(p).sum(),mean=mean,geometric=10**(volume/N),
                signed=signed,mixed=1-diag.sum()/total,routed=routed,sv=sv.tolist(),
                matrix=(abs(K)**2).tolist(),columns=p.tolist(),logDiagonal=np.log10(diag).sum())


def clocks():
    # First detected maximum of each vacuum power, without a target value.
    w,v=eigh(H(1.,np.zeros(3)).real)
    x,y=Q.T@v[132:196],v[64:128].T@Q
    out=[]
    for key,u in [('signed',y@(Q.T@chi[:,None])/np.sqrt(24)),('mean',y/np.sqrt(21))]:
        def slope(t):
            z=x*np.exp(-1j*w*t)
            return 2*np.vdot(z@u,(z*(-1j*w))@u).real
        def peak(step):
            times=np.arange(step,3.,step)
            last=slope(times[0])
            for t in times[1:]:
                now=slope(t)
                if last>0 and now<=0:
                    return brentq(slope,t-step,t)
                last=now
            raise AssertionError(key)
        t=peak(.01)
        assert abs(t-peak(.0025))<1e-10
        out.append((key,t))
    return out


def exterior(k):
    """A joint alternating read of all columns. No diagonal deletion or cycle."""
    def slope(A,Y):
        def response(e):
            return abs(np.linalg.det(A*np.sqrt(1+e*Y)))**2
        h=.0002
        return (response(-2*h)-8*response(-h)+8*response(h)-response(2*h))/(12*h)
    numerator=slope(k,E)
    denominator=slope(np.eye(N),U)
    value=numerator/denominator
    v=10**logvolume(k)
    assert abs(numerator/v-17)<1e-6 and abs(denominator-13)<1e-9
    # Replacing one input by a duplicate leaves no 21-volume.
    duplicate=k.copy()
    duplicate[:,0]=duplicate[:,1]
    assert abs(np.linalg.det(duplicate))**2 < 1e-18*v
    return dict(slope=numerator/v,reference=denominator,calibrated=value,
                geometricPower=10**(logvolume(k)/N))


def metadata():
    b=propagator()
    rows=[compare(b,t) for t in GRID]
    r=next(r for r in rows if r['t']==1)
    p=frames()['grade']
    np.testing.assert_allclose(Q@Q.T,p@p.T,atol=1e-14)
    np.testing.assert_allclose(b(1),expm(-1j*H(1.,np.zeros(3)))[132:196,64:128],atol=1e-13)
    k=Q.T@b(1)@Q
    assert abs(2*np.linalg.slogdet(k)[1]/np.log(10)-r['logVolume'])<1e-9
    np.testing.assert_allclose(logvolume(p.T@b(1)@p),r['logVolume'],atol=1e-9,rtol=0)
    assert np.isclose(power(C),21) and not (C*C.T).any()
    joint=exterior(k)
    weak=[]
    for j in range(7):
        g=2.**-j
        a=compare(propagator(g),1.)
        weak.append(dict(kappa=g,volume=a['logVolume'],mean=np.log10(a['mean']),signed=np.log10(a['signed'])))
    for key,n in [('mean',1),('signed',1),('volume',21)]:
        slope=(weak[-2][key]-weak[-1][key])/np.log10(4)
        assert abs(slope-n)<.002
    peaks=[]
    for label,t in clocks():
        r=compare(b,t)
        peaks.append(dict(label=label,t=t,logVolume=r['logVolume'],gain=r[label]))
    alpha=1/137.035999177
    paper=28/3837
    factor=17/13
    goal=factor*alpha**21
    matches=[]
    for pref in (1.,factor):
        target=np.log10(goal/pref)
        def gap(t):
            return logvolume(Q.T@b(t)@Q)-target
        for u,v in zip(rows,rows[1:]):
            if (u['logVolume']-target)*(v['logVolume']-target)<0:
                t=brentq(gap,u['t'],v['t'])
                assert abs(gap(t))<1e-9
                matches.append(dict(factor=pref,t=t,minus=10**gap(t-.01),plus=10**gap(t+.01),
                                    other=10**(compare(b,t)['logOrientation']-target)))
    return dict(rows=rows,joint=joint,peaks=peaks,weak=weak,alpha=alpha,paper=paper,goal=goal,paperGoal=factor*paper**21,
                matches=matches,q=Q.T.tolist(),grades=GRADE.tolist())


if __name__=='__main__':
    d=metadata()
    path=Path('transmission27_data.js')
    head='const TransmissionData27='
    raw=json.dumps(d,allow_nan=False,separators=(',',':'))
    if '--write' in sys.argv:
        path.write_text(head+raw+"\nif(typeof module!=='undefined')module.exports=TransmissionData27\n")
    else:
        saved=json.loads(path.read_text().splitlines()[0][len(head):])
        for key in ('alpha','paper','goal','paperGoal','grades','q'):
            assert d[key]==saved[key]
        np.testing.assert_allclose(d['joint']['calibrated'],saved['joint']['calibrated'],rtol=1e-7,atol=0)
        from team24_data import check
        for key in ('rows','weak','matches','peaks','joint'):
            check(d[key],saved[key])
        for r,s in zip(d['rows'],saved['rows']):
            np.testing.assert_allclose(r['sv'],s['sv'],rtol=1e-6,atol=0)
    print(d['goal'],d['paperGoal'],d['matches'])
