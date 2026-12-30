"""Study 28. Physical deletion, uninterrupted evolution and grade loss."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.linalg import eigh, expm, svdvals
from gravity_units import H
from singer27 import readout

Q,C,grade=readout()
h=H(1,np.zeros(3)).real
X=np.zeros((264,21))
Y=X.copy()
X[64:128]=Q
Y[132:196]=Q
N=21
GRID=np.arange(10,81)/20


def clock(H0):
    w,v=eigh(H0)
    def evolve(t,u):
        return (v*np.exp(-1j*t*w))@(v.T@u)
    return evolve


def volume(K):
    s=svdvals(K)
    assert min(s)>1e-12
    return 2*np.log10(s).sum()


def read(h0,x):
    z=clock(h0)(1,x)
    k=Y.T@z
    dz=-1j*h0@z
    remote=np.sum(abs(z[132:])**2)/N
    incoming=2*np.vdot(z[132:],dz[132:]).real/N
    np.testing.assert_allclose(z.conj().T@z,x.T@x,atol=2e-13)
    return dict(projected=np.linalg.norm(k)**2/N,remote=remote,current=incoming,
                origin=np.linalg.norm(z[260:])**2/N),k


def pins(basis):
    _,K=read(h,X)
    cases=[]
    for j in range(N):
        u=basis[:,j]
        v=X@u
        P=np.eye(len(h))-np.outer(v,v)
        G=P@h@P
        np.testing.assert_allclose(G@v,0,atol=1e-13)
        row,k=read(G,P@X)
        s=svdvals(k)
        assert s[-1]<1e-14 and s[-2]>1e-8
        row['smallestRetained']=s[-2]
        row['inputOnly']=np.linalg.norm(K@(np.eye(N)-np.outer(u,u)))**2/N
        assert row['projected']>0 and row['remote']>0
        cases.append(row)
    return cases


def loss(k):
    # Trace each grade of -log10(K* K) without forming the normal matrix.
    _,s,vh=np.linalg.svd(k,full_matrices=False)
    assert min(s)>1e-12 and max(s)<1
    d=(-2*np.log10(s))@(abs(vh)**2)
    a,b,c=[d[grade==i].sum() for i in (1,2,3)]
    np.testing.assert_allclose(a+b+c,-volume(k),atol=1e-10,rtol=0)
    return dict(first=a,middle=b,last=c,ratio=(a+c)/(a-b+c),logVolume=-(a+b+c))


def trajectory():
    run=clock(h)
    rows=[]
    for t in GRID:
        z=run(t,X)
        k=Y.T@z
        # B0 -> A1 -> B0. Keep or discard the complement at the midpoint.
        full=X.T@run(2*t,X)
        watched=k.T@k
        bypass=X.T@run(t,z-Y@k)
        np.testing.assert_allclose(full,watched+bypass,atol=3e-13)
        np.testing.assert_allclose(z.conj().T@z,np.eye(N),atol=2e-13)
        row=loss(k)
        rows.append(dict(t=t,**row,complete=volume(full),watched=2*row['logVolume'],
                         freePower=np.linalg.norm(full)**2/N,watchedPower=np.linalg.norm(watched)**2/N,
                         bypassPower=np.linalg.norm(bypass)**2/N))
    return rows


def cosine_basis():
    j=np.arange(N)
    cosine=np.sqrt(2/N)*np.cos(np.outer(j+.5,j)*np.pi/N)
    cosine[:,0]/=np.sqrt(2)
    np.testing.assert_allclose(cosine.T@cosine,np.eye(N),atol=1e-14)
    return cosine


def metadata():
    original,k=read(h,X)
    np.testing.assert_allclose(k,Y.T@expm(-1j*h)@X,atol=1e-13)
    cosine=cosine_basis()
    rows=trajectory()
    at=next(r for r in rows if r['t']==1)
    assert abs(at['logVolume']+62.6229084923)<1e-8
    np.testing.assert_allclose(loss(np.eye(N)*.3)['ratio'],17/13,atol=1e-14)
    return dict(base=original,pins=pins(np.eye(N)),rotated=pins(cosine),rows=rows)


if __name__=='__main__':
    d=metadata()
    header='const DetData28='
    raw=json.dumps(d,separators=(',',':'),allow_nan=False)
    path=Path('det28_data.js')
    if '--write' in sys.argv:
        path.write_text(header+raw+"\nif(typeof module!=='undefined')module.exports=DetData28\n")
    else:
        from team24_data import check
        check(json.loads(raw),json.loads(path.read_text().splitlines()[0][len(header):]))
    print(d['base'],d['rows'][10])
    for r in ('pins','rotated','rows'):
        for k in (('projected','current','remote','origin') if r!='rows' else ['ratio']):
            a=[m[k] for m in d[r]]
            print(r,k,min(a),max(a))
