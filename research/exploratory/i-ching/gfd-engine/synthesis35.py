"""Audit sections 3–6 of the supplied I Ching / gravity synthesis."""
import json
import numpy as np
from scipy.linalg import expm
from hybrid35 import build, check, projector, star, alpha
from transfer31 import S as surface, U, W, Q, J, K
from weights34 import frames


def ranks():
    G,pair,bulk,Y,L,T,D,E,S,fixed=build()
    F=frames()[0]
    I=np.eye(64)
    rot=F[:,21:]
    # The E-even space is the graph of E on one rotating sector.
    even=(I+E)@rot[:,:21]/np.sqrt(2)
    check(star(even)@even,np.eye(21))
    check(E@even,even)
    even_gate=(I+E)@G/2
    rank=lambda a:int(np.linalg.matrix_rank(a,tol=1e-9))
    counts=[]
    z=np.exp(2j*np.pi/3)
    for m in [0,1,2]:
        P=(I+z**(-m)*S+z**m*S.T)/3
        counts.append([rank(P@f) for f in (G,even_gate,even)])
    assert counts==[[9,6,7],[6,4,7],[6,4,7]]
    assert [rank((I+sign*E)@Y) for sign in [1,-1]]==[13,6]
    # Projection of the explicitly covariant destinations to E-even loses six.
    assert rank((I+E)@L)==13
    assert rank((I-E)@G)==7
    assert sum(np.linalg.norm((I-E)@Y[:,j])<1e-10 for j in range(19))==7
    return counts


def three_sweep(t):
    # Real signed amplitude. Three successive axes rotate by 120 degrees.
    s=expm(2*np.pi/3*np.array([[0,0,0],[0,0,-1],[0,1,0]]))
    p=expm(t/3*np.array([[0,-1,0],[1,0,0],[0,0,0]]))
    a=np.linalg.matrix_power(s@p,3)
    check(a[0,0],1-2*np.sin(t/6)**6)
    return dict(theta=t,bulk=np.cos(t),amplitude=a[0,0],power=a[0,0]**2,
                defect=np.linalg.norm(a@s-s@a))


def native():
    # Constant linear 134-coordinate cell. No imposed grading or phases.
    b=U@W+Q@J
    H=np.block([[surface,b.T],[b,K]])
    X=np.zeros((134,21))
    X[:64]=frames()[0][:,:21].real
    A=projector(X)
    speed=np.linalg.norm(A@H-H@A,ord=2)
    w,V=np.linalg.eigh(H)
    C=V.T@X
    # Tr(T†T)/21 from the real symmetric spectral Gram kernel.
    grid=np.linspace(0.,24.,2401)
    e=np.exp(-1j*grid[:,None]*w)
    means=np.sum((e@((C@C.T)**2))*e.conj(),axis=1).real/21
    lower=means.min()-speed*.005
    assert lower>alpha
    rows=[]
    for t in [0.,.37,1.,grid[np.argmin(means)],24.]:
        a=X.T@expm(-1j*t*H)@X
        p=np.linalg.svd(a,compute_uv=False)**2
        check(means[round(100*t)],p.mean())
        efficiency=float(np.exp(np.log(p).mean())/p.mean())
        assert efficiency<=1+1e-12
        rows.append(dict(t=t,mean=p.mean(),efficiency=efficiency,min=p.min(),max=p.max()))
    return dict(speed=speed,lower=lower,rows=rows)


def codata():
    h,c,m=6.62607015e-34,299792458,9.1093837139e-31
    scale=h*c/(2*np.pi*m*m)
    listed=3.816503e34
    observed=6.67430e-11
    ung=17/13*alpha**21
    correction=1+alpha/(2*np.pi)
    ppm=lambda x:(x/observed-1)*1e6
    vals=[]
    for n in [0,1,2,21]:
        x=ung*scale*correction**n
        vals.append(dict(factors=n,G=x,ppm=ppm(x)))
    assert abs(vals[1]['ppm']+12.12828)<.0001
    return dict(scale=scale,printedScale=listed,printedPPM=ppm(ung*listed*correction),
                observed=observed,std=1.5e-15,relativePPM=1.5e-15/observed*1e6,
                alpha=alpha,dimensionless=ung,correction=correction,cases=vals)


def run():
    # The fixed-trace maximum selects powers, with aliases in the angles.
    for x in np.linspace(.01,.99,53):
        for y in [.01,.3,x,.81]:
            v=(19*x+2*y)/21
            gap=21*np.log(v)-19*np.log(x)-2*np.log(y)
            assert gap>=-1e-12 and (x==y or gap>1e-10)
    check(np.cos(2*np.pi/3),np.cos(4*np.pi/3))
    return dict(ranks=ranks(),sweeps=[three_sweep(t) for t in (.37,1.,np.arccos(np.sqrt(alpha)))],
                native=native(),codata=codata())


if __name__=='__main__':print(json.dumps(run(),indent=2))
