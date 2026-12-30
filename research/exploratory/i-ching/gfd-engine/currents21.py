"""Per-edge currents for the central TIME rings and a quadratic power contrast."""
import numpy as np
from tree21 import run
from swirl import loop,tail,H
from tree21_data import freeze,options

def trace(phase):
    t,z=run(words=range(16),phase=phase)
    weights=np.array([2*(i.bit_count()%2)-1 for i in range(16)])/8
    power=np.array([(abs(q)**2).sum(axis=1)@weights for q in z])
    assert np.max(abs(power.sum(axis=1)))<1e-7
    def currents(offset):
        a,b=loop+offset,tail+offset
        return (-2*H[a,b][None,:,None]*(z[:,0,a].conj()*z[:,0,b]).imag).transpose(0,2,1)
    a,b=currents(-64),currents(0)
    def winding(offset,flow):
        prod=z[:,0,loop+offset].conj()*z[:,0,tail+offset]
        turns=np.angle(prod).sum(axis=1)/(2*np.pi)
        ok=np.min(abs(flow),axis=2)>1e-10
        assert np.max(abs(turns[ok]-np.rint(turns[ok])),initial=0)<1e-9
        # No winding is reported when a current is unresolved.
        return np.where(ok,np.rint(turns),0).astype(int)
    wa,wb=winding(-64,a),winding(0,b)
    if phase==0:
        assert (wb[229,3],wb[229,12])==(3,-3)
        np.testing.assert_allclose(power[-1,0],-.000164074,atol=1e-9)
        np.testing.assert_allclose(b[229,3].sum(),.03516684362,atol=1e-9)
    return dict(A=a.tolist(),B=b.tolist(),turnsA=wa.tolist(),turnsB=wb.tolist(),center=power[:,0].tolist(),l1=abs(power).sum(axis=1).tolist())

if __name__=='__main__':
    args=options()
    freeze('CurrentData21',dict(native=trace(0),phase=trace(np.pi/2)),args.write)
