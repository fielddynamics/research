"""Finer receiver sweep, longer free release and off-grid distance bound."""
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import solve_ivp
from mirror20 import even,frozen
from hold20 import block,budgets,lattice,force,decode,POWER

def run(root,depth,finish=32):
    path=Path(root)/('pair'+str(depth))
    h,p=lattice(depth)[2:]
    captured=np.load(path/'capture.npz')['q'][-1]
    start=np.zeros((h.shape[0],4),complex)
    start[block(21)]=captured
    power,energy,_=budgets(start,h,p)
    def rhs(t,y):
        return -1j*force(y.reshape(start.shape),h,p).ravel()
    x=start
    samples=[]
    for t0 in range(0,finish,4):
        t=np.linspace(0,4,401 if t0<8 else 81)
        s=solve_ivp(rhs,(0,4),x.ravel(),method='DOP853',t_eval=t,rtol=3e-11,atol=3e-14)
        assert s.success
        y=s.y.T.reshape(len(t),*start.shape)
        x=y[-1].copy()
        samples.append(y[int(t0!=0):,block(21)].copy())
        a,b,_=budgets(x,h,p)
        assert max(abs(a-power))<2e-7 and max(abs(b-energy))<2e-6
        del s,y
    q=np.concatenate(samples)
    fine=q[:801]
    error=np.max(abs(fine[::5]-np.load(path/'held.npz')['q']))
    assert error<1e-7
    d=decode(fine)
    r=np.sqrt(max(power)/2)
    norm=np.sqrt(abs(h@h).sum(axis=1).max())
    speed=(norm+r/(1-r))*np.sqrt(max(power)/POWER)
    bound=d['childUnknown']-.01*speed
    print('Depth',depth,'max power',max(power),'speed ceiling',speed,
          'grid D',d['childUnknown'],'corrected D',bound,'agreement',error,flush=True)
    assert bound>.02
    signal=even(fine)
    assert np.max(signal[:,[0,3]])<1e-8
    floor=np.min(signal[:,[1,2]])-.005*speed
    print('Mirror lower bound',floor,flush=True)
    assert floor>.05
    q=np.concatenate((fine[::5],q[801:]))
    result=decode(q)
    print('Through',finish,'minimum, unknown time, parent, face, power at end',
          min(result['child']),result['childUnknown'],min(result['parent']),
          min(result['face']),np.sum(abs(q[-1])**2,axis=0),flush=True)
    np.savez(path/'long.npz',t=np.linspace(0,finish,len(q)),speed=speed,
             fineD=d['childUnknown'],bound=bound,mirror=even(q),floor=floor,frozen=frozen(q),power=np.sum(abs(q)**2,axis=1),**result)

if __name__=='__main__':
    run(sys.argv[1],int(sys.argv[2]))
