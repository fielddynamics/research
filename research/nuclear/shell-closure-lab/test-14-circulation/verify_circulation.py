"""Test 14. Reversal, particle-hole exchange and a full-cell continuity check."""
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-11-three-faces'))
import verify_faces as f

sys.path.insert(0,str(HERE.parent/'test-13-mixed-asymmetry'))
import verify_asymmetry as a


def current(M,P):
    return 1j*(M@P-P@M)


def run():
    keys,z,n,_,obs,_=f.masses({})
    mask=(z%2==0)&(n%2==0)
    p,q=z[mask]//2,n[mask]//2
    x=f.drive(p,q,1,True)
    y=f.drive(p,q)
    np.testing.assert_allclose(f.drive(p,q,-1,True),x.conj(),atol=1e-13)
    overlap=abs((x*y).sum(axis=1))
    np.testing.assert_allclose(overlap,1.,atol=1e-13)
    P=np.diag([0,0,0,1])
    rows=[]
    for stage,h in f.cells().items():
        F=f.basis(h)
        M=F.T@h@F
        J=current(M,P)
        G=F@P@F.T
        C=current(h,G)
        np.testing.assert_allclose(F.T@C@F,J,atol=1e-12)
        # Start the full cell within the four-coordinate subspace.
        initial=x@F.T
        rates=f.expect(initial,C)
        np.testing.assert_allclose(rates,-f.expect(y,J),atol=1e-12)
        np.testing.assert_allclose(f.expect(x,M),f.expect(y,M),atol=1e-12)
        e,V=np.linalg.eigh(h)
        # All equal-energy matrix elements of the current vanish.
        assert abs((V.T@C@V)[abs(e[:,None]-e)<1e-9]).max()<1e-10
        def evolved(t):
            return ((initial@V)*np.exp(-1j*t*e))@V.T
        dt=1e-6
        diff=(f.expect(evolved(dt),G)-f.expect(evolved(-dt),G))/(2*dt)
        np.testing.assert_allclose(diff,rates,atol=1e-8)
        for t in [1,10,100,1000]:
            mean=(f.expect(evolved(t),G)-f.expect(initial,G))/t
            assert max(abs(mean))<=1/t+1e-12
            rows.append(dict(stage=stage,time=t,peak_initial=max(abs(rates)),
                      peak_abs_mean=max(abs(mean)),bound=1/t))
    f.write(HERE/'continuity.csv',rows)
    h=f.cells()['IX']
    F=f.basis(h)
    M=F.T@h@F
    B=f.signed(M)
    J=f.normalized(current(M,P))
    trials={'energy':(B,1,True),'ordinary':(B,1,False),'reversal':(B,-1,True),
            'swapped':(B[::-1,::-1],1,True),'swapped_current':(J[::-1,::-1],1,True),
            'current':(J,1,True),'reverse_current':(J,-1,True)}
    for i in range(4):
        trials['current_'+str(i)]=(f.placed(J,i),1,True)
    assert np.allclose(sum(f.placed(J,i) for i in range(4)),0)
    trials['average_current']=(np.zeros_like(J),1,True)
    assert not np.allclose(f.expect(x,B),f.expect(x[:,::-1],B))
    np.testing.assert_allclose(f.expect(x,J),-f.expect(y,J),atol=1e-12)
    summary=f.score(HERE,trials,'energy')
    *_,pred=f.masses(trials)
    for test in ['ordinary','reversal']:
        np.testing.assert_allclose(pred[test],pred['energy'],rtol=0,atol=1e-10)
    np.testing.assert_allclose(pred['current']+pred['reverse_current'],2*pred['zero'],atol=1e-10)
    _,ix,w,_=a.design(keys)
    selected=((z!=n)&~(np.isin(z,[48,50,52])&np.isin(n,[80,82,84])))[ix].all(axis=1)
    assert selected.sum()==357
    summary['asymmetry_transfer']={tag:abs((v[ix[selected]]-obs[ix[selected]])@w).mean()
        for tag,v in pred.items() if np.isfinite(v[ix[selected]]).all()}
    summary['current_criteria']={
        k:summary['metrics']['current'][k]<min(summary['metrics'][tag][k] for tag in
            ['constant','directional','zero']) for k in ['tin','change_transfer']}
    f.record(HERE,summary)
    for k in ['current','reverse_current','energy','swapped']:
        print(k,summary['metrics'][k]['tin'],summary['metrics'][k]['change_transfer'],
              summary['asymmetry_transfer'][k])


if __name__=='__main__':
    run()
