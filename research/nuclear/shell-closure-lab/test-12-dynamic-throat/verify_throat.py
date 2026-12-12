"""Test 12. Eliminate omitted modes and the gate, retaining the full cell."""
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-11-three-faces'))
import verify_faces as f


def eliminate(h,F):
    W=np.linalg.qr(F,mode='complete')[0][:,F.shape[1]:]
    e,U=np.linalg.eigh(W.T@h@W)
    coupling=F.T@h@W@U
    def reduced(z):
        if min(abs(e-z))<1e-9:
            return None
        return F.T@h@F+(coupling/(z-e))@coupling.T
    return reduced,e,coupling


def groups(e):
    return np.split(np.arange(len(e)),np.where(np.diff(e)>1e-8)[0]+1)


def run():
    h=f.cells()['IX']
    F=f.basis(h)
    K,_,_=eliminate(h,F)
    L,poles,T=eliminate(h,F[:,:3])
    u=np.ones(3)/np.sqrt(3)
    a,b,c,d=f.coeff(F.T@h@F)
    drive=a+2*b
    rows=[]
    for ids in groups(poles):
        t=T[:,ids]
        bright=np.linalg.norm(u@t)**2
        dark=np.linalg.norm(t-u[:,None]*(u@t))**2
        rows.append(dict(pole=poles[ids].mean(),multiplicity=len(ids),
                         uniform=bright,contrast_total=dark))
    f.write(HERE/'poles.csv',rows)
    eig,V=np.linalg.eigh(h)
    def probe(z):
        k=K(z)
        l=L(z)
        if k is None or l is None or abs(z-k[3,3])<1e-9:
            return None
        _,_,c0,d0=f.coeff(k)
        mediated=c0**2/(z-d0)
        np.testing.assert_allclose(l,k[:3,:3]+mediated,atol=1e-8)
        np.testing.assert_allclose(l,(l[0,0]-l[0,1])*np.eye(3)+l[0,1],atol=1e-8)
        return dict(c=c0,d=d0,mediated=mediated,total_edge=l[0,1])
    modes=[]
    for ids in groups(eig):
        z=eig[ids].mean()
        x=F.T@V[:,ids]
        vals=probe(z)
        if len(ids)==3:
            assert np.linalg.matrix_rank(x[:3],tol=1e-8)==3
            np.testing.assert_allclose(L(z),z*np.eye(3),atol=1e-8)
        modes.append(dict(energy=z,multiplicity=len(ids),uniform=np.linalg.norm(u@x[:3])**2,
                       gate=np.linalg.norm(x[3])**2,regular=int(vals is not None),
                       **(vals or {k:np.nan for k in ['c','d','mediated','total_edge']})))
    f.write(HERE/'modes.csv',modes)
    grid=np.linspace(-8,6,701)
    for z in grid:
        if min(abs(z-eig))<1e-5 or probe(z) is None:
            continue
        np.testing.assert_allclose(F[:,:3].T@np.linalg.solve(z*np.eye(len(h))-h,F[:,:3]),
                                   np.linalg.inv(z*np.eye(3)-L(z)),atol=1e-7)
    primary=probe(drive)
    assert primary is not None and drive!=d
    trials={}
    for name,edge in dict(full=primary['total_edge'],isolated=b+c*c/(drive-d),
                          mediated=primary['mediated'],plus=1.,minus=-1.).items():
        B=f.signed(np.pad(edge*np.ones((3,3)),((0,1),(0,1))))
        for j in range(4):
            trials[f'{name}_{j}']=(f.placed(B,j),1,False)
    summary=f.score(HERE,trials,'full_3')
    summary.update(drive=drive,isolated_mediated=c*c/(drive-d),full=primary)
    f.record(HERE,summary)
    print(primary,summary['metrics']['full_3'])
    if '--plot' in sys.argv:
        import matplotlib.pyplot as plt
        fig,ax=plt.subplots(figsize=(9,4.6),layout='constrained')
        x=np.linspace(-8,6,3501)
        bare=c*c/np.where(abs(x-d)<1e-8,np.nan,x-d)
        full=np.array([np.nan if L(z) is None else L(z)[0,1]-b for z in x])
        for y,color,label in [(bare,'#cc6530','Gate alone'),(full,'#006775','All omitted modes')]:
            ax.plot(x,np.where(abs(y)<5,y,np.nan),color=color,lw=1.6,label=label)
        ax.axhline(0,color='0.45',lw=.7)
        ax.axvline(drive,color='#24364f',lw=1,ls='--',label='Fixed drive')
        ax.set(xlim=(-8,6),ylim=(-4,4),xlabel='Frequency in cell units',
               ylabel='Change in lateral coupling',title='How the rest of the cell changes the gate response')
        ax.legend(ncol=3,loc='lower center',framealpha=1)
        for fmt in ['pdf','png']:
            fig.savefig(HERE/('impedance.'+fmt),dpi=160)


if __name__=='__main__':
    run()
