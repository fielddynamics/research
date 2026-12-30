"""Open the four inner links without changing contacts or the exterior graph."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import expm_multiply
from tree21 import projections,operator,seed,force,budgets,POWER
from receiver22 import WORDS,ODD,S,U,distance
from registration21 import windows

A,B=[1,20],[107,126]
T=np.linspace(0,12,241)
WEIGHT=(2*ODD.astype(int)-1)/8

def matrices():
    h,p=operator(2)
    # Delta is H_open - H_intact. Replacing H by H_open retains all diagonals.
    opened=h.tolil()
    for i in A:
        for j in B:
            assert h[i,j]==h[j,i]==-2
            opened[i,j]=opened[j,i]=0
    opened=opened.tocsr()
    d=opened-h
    assert d.nnz==8 and (opened-opened.T).nnz==0
    x=np.isin(np.arange(128),A).astype(int)
    y=np.isin(np.arange(128),B).astype(int)
    for r in (x,y):
        assert np.array_equal(r[S],r) and np.array_equal(r[U],r)
    assert np.array_equal(d[:128,:128].toarray(),2*(np.outer(x,y)+np.outer(y,x)))
    return h,opened,p

def shortest_paths():
    # Count unsigned paths using the intact and opened support matrices.
    intact,cut,_=matrices()
    h,k=[(q!=0).astype(np.int64) for q in (intact,cut)]
    source=(seed(2,(0,))[:,0]!=0).astype(np.int64)
    x=y=source
    center,output=slice(132),slice(132,396)
    degree=int(h.sum(axis=1).max())
    assert degree**9<2**63
    for n in range(10):
        if n<=5:assert np.array_equal(x[center],y[center])
        if n<=8:assert np.array_equal(x[output],y[output])
        if n<5:assert not x[center].any()
        if n<8:assert not x[output].any()
        if n==6:assert np.any(x[center]>y[center])
        if n==9:assert np.any(x[output]>y[output])
        if n<9:x,y=h@x,k@y
    print('PASS no shortest center or exterior paths use a square link')

def evolve(opened,g,rtol=2e-10):
    intact,cut,p=matrices()
    h=cut if opened else intact
    x=seed(2,WORDS)
    assert not (cut-intact).dot(x).any()
    if g==0:
        z=expm_multiply(-1j*h,x,start=T[0],stop=T[-1],num=len(T))
    else:
        def rhs(t,w):
            return -1j*force(w.reshape(x.shape),h,p,g).ravel()
        sol=solve_ivp(rhs,(T[0],T[-1]),x.ravel(),method='DOP853',
                      rtol=rtol,atol=rtol*.001,t_eval=T)
        assert sol.success
        z=sol.y.T.reshape(len(T),*x.shape)
    pw,en,_=budgets(x,h,p,g)
    assert np.ptp(en)<1e-10 and max(abs(pw-POWER))<1e-10
    for w in z[::20]:
        m,e,_=budgets(w,h,p,g)
        assert max(abs(m-pw))<1e-7 and max(abs(e-en))<1e-6
    return z.reshape(len(T),-1,132,len(WORDS))

def observe(z):
    main=projections(z)
    center=np.minimum(main[:,:,0],main[:,:,2])
    a=z[:,1,:128]/np.sqrt(POWER)
    b=z[:,2,S]/np.sqrt(POWER)
    free=distance((a+a[:,U])/2,(b+b[:,U])/2)
    power=(abs(z[:,0])**2).sum(axis=1)@WEIGHT
    assert max(center[:,~ODD].max(),free[:,~ODD].max())<1e-10
    return dict(center=center[:,ODD].min(axis=1).tolist(),
                free=free[:,ODD].min(axis=1).tolist(),
                power=power.tolist())

def metadata():
    data={'t':T.tolist()}
    for key,g in [('native',1),('linear',0)]:
        intact=evolve(False,g)
        opened=evolve(True,g)
        data[key]=observe(intact)
        data[key+'Open']=observe(opened)
        dx=opened[:,0,:128]-intact[:,0,:128]
        nontrivial=dx-(dx+dx[:,S]+dx[:,U]+dx[:,S[U]])/4
        residual=float(abs(nontrivial).max())
        data[key+'Residual']=residual
        if not g:
            assert residual<1e-10
            assert abs(np.array(data[key]['power'])).max()<1e-10
            assert abs(np.array(data[key+'Open']['power'])).max()<1e-10
        del intact,opened
    return data

def audit(data):
    shortest_paths()
    for name in ('native','nativeOpen','linear','linearOpen'):
        q=data[name]
        for k in ('center','free'):
            y=np.array(q[k])
            print(name,k,y[-1],windows(T,y,.01),flush=True)
        print(name,'center contrast',q['power'][-1],flush=True)
    assert data['linearResidual']<1e-10<data['nativeResidual']
    for name,t0,t1 in [('native',3.60,10.30),('nativeOpen',3.60,10.05),
                       ('linear',3.55,8.),('linearOpen',3.55,7.95)]:
        for field,expected in [('center',t0),('free',t1)]:
            y=np.array(data[name][field])
            assert abs(T[y>.01][0]-expected)<1e-8
            if name!='linear':assert min(y[T>=expected])>.01
        if name.startswith('native'):assert data[name]['power'][-1]<-1e-4
    print('sector residuals',data['nativeResidual'],data['linearResidual'],flush=True)
    check=observe(evolve(True,1,2e-11))
    for k in check:
        np.testing.assert_allclose(check[k],data['nativeOpen'][k],atol=1e-8,rtol=0)
    print('PASS square deletion, budgets, reflection sectors, linear control, tolerance')

if __name__=='__main__':
    audit(metadata())
