from common import *
from scipy.optimize import brentq

def equilibrium(V,k,g):
    q=np.zeros(64)
    lam=V.min()
    free=V==lam
    results=[(q.copy(),0,lam,0)]
    for A in range(1,256):
        # The active set grows monotonically since each principal Hessian
        # is a positive definite M-matrix. Re-solve when a constraint opens.
        for it in range(180):
            grad=V+k*q/(1-q)+g*(L@q)
            H=g*L[np.ix_(free,free)]+np.diag(k/(1-q[free])**2)
            residual=grad[free]-lam
            if max(abs(residual))<2e-9 and abs(q.sum()-A/4)<2e-12:
                if np.any(q< -1e-12):
                    free[q<0]=False
                    q[q<0]=0
                    continue
                new=(grad<lam-2e-9)&~free
                if np.any(new):
                    free=free|new
                    continue
                break
            move,unit=np.linalg.solve(H,np.column_stack([-residual,np.ones(free.sum())])).T
            dl=(A/4-q.sum()-move.sum())/unit.sum()
            dq=move+dl*unit
            step=min(1,.85/max(1e-16,np.max(dq/(1-q[free]))))
            q[free]+=step*dq
            lam+=step*dl
        else:raise ValueError((A,it))
        assert np.min(q)>-1e-12 and np.max(q)<1 and np.min(grad-lam)>-2.1e-9
        assert np.min(q-results[-1][0])>-2e-10
        if g==0:
            pos=np.maximum(0,lam-V)
            np.testing.assert_allclose(q,pos/(k+pos),atol=1e-9)
        e=V@q+k*(-q-np.log1p(-q)).sum()+.5*g*q@L@q
        results.append((q.copy(),e,lam,max(abs(residual))))
    return results

rows=[]; sets={}
for name,slope,k,g in [('base',1,1,1),('flat',0,1,1),('reverse',-1,1,1),('local',1,1,0),
                       ('soft',1,.1,1),('stiff',1,10,1),('cheap',1,.1,0),('steep',10,1,1)]:
    V=slope*layer.astype(float)
    fields=equilibrium(V,k,g)
    q=np.stack([t[0] for t in fields]);E=np.array([t[1] for t in fields])
    sets[name]=q;sets[name+'_E']=E
    assert np.all(np.diff(E,2)>0)
    if name=='flat':
        np.testing.assert_allclose(q.sum(1)/64,q[:,0],atol=1e-11)
    for A,(x,e,lam,err) in enumerate(fields):
        rows.append(dict(model=name,A=A,slope=slope,k=k,g=g,lower_load=4*x[low].sum(),upper_load=4*x[~low].sum(),
            active=(x>1e-10).sum(),energy=e,pressure=lam/4,increment=E[A]-E[A-1] if A else '',
            curvature=E[A+1]+E[A-1]-2*e if 0<A<255 else '',residual=err,
            **{'layer_'+str(j+1):x[layer==j].mean() for j in range(8)}))
    print(name,'first upper',np.argmax(q[:,~low].sum(1)>1e-9),'192 upper',round(4*q[192,~low].sum(),5),
          'first tip',np.argmax(q[:,0]>1e-9),'192 active',(q[192]>0).sum(),'192 layers',np.round([q[192,layer==j].mean() for j in range(8)],3))
np.savez_compressed('02-packing/state.npz',**sets)
save('02-packing/equilibria.csv',rows)
# Local equilibrium opens the next layer when the pressure reaches its height.
opens=[]
for k in [10,1,.1,.01,.001]:
    for j in range(1,8):
        d=np.maximum(j-layer,0)
        opens.append(dict(k=k,next_layer=j+1,threshold=4*np.sum(d/(k+d))))
save('02-packing/openings.csv',opens)
kcrit=brentq(lambda k:4*np.sum(np.maximum(4-layer,0)/(k+np.maximum(4-layer,0)))-191,1e-6,1)
print('local k for opening at 191',kcrit)
