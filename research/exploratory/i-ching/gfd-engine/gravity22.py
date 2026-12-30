"""Orientation, parity and energy transport in the aligned four-source experiment."""
import numpy as np
from scipy.sparse.linalg import expm_multiply
from gravity21 import energy,flow
from tree21 import lattice,run,seed,POWER
from tree21_audit import swap

RING=np.array([1,107,20,126])
TOBS=8.25
TIMES=(TOBS,10.,12.)

def labels():
    signs=np.array([[(-1)**((w>>j)&1) for w in range(16)] for j in range(4)])
    s=(signs[0]*signs[3]-signs[1]*signs[2])//2
    assert np.array_equal(abs(s),[w.bit_count()%2 for w in range(16)])
    for j in (1,2):
        assert np.array_equal(s,-s[[swap(w,j) for w in range(16)]])
    return s

def angular(q,xyz):
    # Odd under each reflection. Two shell amplitudes fix all 17 entries.
    a,b=q[6],q[11]
    pred=np.where(xyz[:,0]>0,a,b)*(xyz[:,2]**2-xyz[:,1]**2)/4
    np.testing.assert_allclose(q,pred,atol=1e-10)
    assert abs(q.sum())<1e-10 and np.linalg.norm(xyz.T@q)<1e-10
    quadrupole=(xyz[:,1]**2-xyz[:,2]**2)@q
    assert abs(quadrupole+16*(a+b))<1e-10
    for k in [(.13,-.21,.37),(.32,.45,.45),(.001,.002,.004)]:
        x,y,z=k
        form=2*(a*np.exp(-2j*x)+b*np.exp(2j*x))*(np.cos(2*z)-np.cos(2*y))
        assert abs(np.exp(-1j*(xyz@k))@q-form)<1e-10
    return float(quadrupole)

def moments(q,time,g):
    xyz,_,h,p=lattice(2)
    s=labels()
    if time==TOBS:
        v=q[0,RING]
        nxt=np.roll(RING,-1)
        w=np.asarray(h[RING,nxt]).ravel()
        assert np.all(w==-2)
        j=-2*w[:,None]*(v.conj()*np.roll(v,-1,axis=0)).imag/POWER
        assert np.min(j[:,s!=0]*s[None,s!=0])>1e-6
        assert np.max(abs(j[:,s==0].sum(axis=0)))<1e-10
    weights=np.stack([s/4,(2*abs(s)-1)/8],axis=1)
    e=energy(q,h,p,g)
    assert np.ptp(e.sum(axis=0))<1e-7
    hand,parity=(e@weights).T
    hand_rate,parity_rate=(flow(q,h,p,g)@weights).T
    for delta in (parity,parity_rate):
        assert abs(delta.sum())<1e-7
        assert np.linalg.norm(xyz[:,1:].T@delta)<1e-10
        assert abs((xyz[:,1]**2-xyz[:,2]**2)@delta)<1e-10
    return dict(time=time,a=float(hand[6]),b=float(hand[11]),
                quadrupole=angular(hand,xyz),quadrupoleRate=angular(hand_rate,xyz),
                axial=float(xyz[:,0]@parity),center=float(parity[0]),
                centerRate=float(parity_rate[0]),energyL1=float(abs(parity).sum()))

def metadata():
    t,z=run(words=tuple(range(16)))
    rows=[moments(z[np.argmin(abs(t-time))],time,1.) for time in TIMES]
    h=lattice(2)[2]
    q=expm_multiply(-1j*TOBS*h,seed(2,range(16))).reshape(17,132,16)
    linear=moments(q,TOBS,0.)
    assert linear['energyL1']<1e-10 and abs(linear['quadrupole'])>.04
    assert rows[0]['quadrupole']<0<rows[1]['quadrupole']
    assert rows[0]['center']>0>rows[-1]['center']
    return dict(t=TOBS,labels=labels().tolist(),rows=rows,linear=linear)

if __name__=='__main__':
    import sys,json
    from pathlib import Path
    out=metadata()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(out,allow_nan=False))
    print(json.dumps(out,indent=2))
    print('PASS handed and parity moments, energy continuity, exact Fourier forms and linear control')
