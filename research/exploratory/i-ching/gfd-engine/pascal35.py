"""Exact cyclic subspace and frequency-dependent response of the native Pascal pair."""
import json
from fractions import Fraction as F
import numpy as np
from scipy.linalg import expm
from transfer31 import U,W,Q,J,K,S
from hybrid35 import gate_rotation,build,check,projector

def gcd_degree(a,b):
    # Polynomial Euclid over Q, descending order.
    a,b=[F(int(x)) for x in a],[F(int(x)) for x in b]
    while a and not a[0]:a.pop(0)
    while b and not b[0]:b.pop(0)
    while b:
        while len(a)>=len(b):
            r=a[0]/b[0]
            for i,y in enumerate(b):a[i]-=r*y
            while a and not a[0]:a.pop(0)
        a,b=b,a
    return len(a)-1

def run():
    G,pair,bulk,Y,L,T,D,E,sig,fixed=build()
    # On both trajectories, only the uniform core can be populated.
    # Twice its Hamiltonian has integer entries, including the -1 onsite.
    b=U@W+Q@J
    h=np.block([[S,b.T],[b,K]])
    J2=(6*Q@J).round().astype(int)
    check(6*Q@J,J2)
    check(K@U[:,0],-U[:,0])
    H=np.block([[2*S,2*W[:1].T],[2*W[:1],np.array([[-2]])]])
    assert np.array_equal(H,H.astype(int))
    H=H.astype(int).astype(object)
    _,V,_=gate_rotation()
    odd=V[:,[(q.max()==1 and q.sum()%2==1) for q in np.array(gate_rotation()[0])]].T.astype(object)
    minus,plus=V[:,pair[0]]-V[:,pair[1]],V[:,pair].sum(axis=1)
    def lift(x):
        return np.r_[x[:128],float(x[128])*U[:,0]].astype(float)
    from reference.gfd64.model import act
    R=act((0,3,1,2))
    specs=[(1,minus,[1,-1]),(-1,minus,[1,-5]),
           (1,plus,[1,4,-61,-32,720,-64,-2032]),(-1,plus,[1,-9,8,88,-176,48])]
    rows=[]
    allvec=[]
    integer=[]
    for sign,seed,coeff in specs:
        x=np.r_[seed,sign*seed,0].astype(object)
        assert x@x==768
        n=len(coeff)-1
        moments=[]
        residual=x*0
        v=x
        for i in range(n+1):
            residual+=coeff[n-i]*2**(n-i)*v
            if i<n:
                assert not (J2@v[:128]).any()
                # Every spanning column stays in Fix(R). Test odd labels in
                # each chamber separately, with exact integer products.
                for part in (v[:64],v[64:128]):
                    assert not (odd@part).any()
                    assert not (R@part-part).any()
                assert not ((2*W[1:]).astype(int)@v[:128]).any()
                moments.append(F(x@v,768*2**i))
                allvec.append(lift(v))
                integer.append(v)
            v=H@v
        assert not residual.any()
        # Form the numerator of <x,(z-H)^-1 x> from its Laurent expansion.
        top=[sum(coeff[i]*moments[j-i] for i in range(j+1)) for j in range(n)]
        assert all(t.denominator==1 for t in top)
        top=list(map(int,top))
        assert gcd_degree(coeff,top)==0
        for row in rows:assert gcd_degree(coeff,row['den'])==0
        rows.append(dict(swap=sign,den=coeff,num=top))
    # Coprime denominators show even a single A launch with X and Y content
    # has all thirteen spectral poles.
    frame=np.linalg.qr(np.column_stack(allvec))[0]
    reduced=frame.T@h@frame
    check(h@frame,frame@reduced)
    for t in [.37,1.,8.,24.]:
        check(expm(-1j*t*h)@frame,frame@expm(-1j*t*reduced))
    assert frame.shape==(134,13)
    # Spectral residues give B-to-matched-mode amplitudes for the offline lab.
    for row in rows:
        d,n=row['den'],row['num']
        poles=np.sort(np.roots(d))
        assert np.isrealobj(poles)
        weights=np.polyval(n,poles)/np.polyval(np.polyder(d),poles)
        assert min(weights)>0
        check(weights.sum(),1)
        row.update(poles=poles.tolist(),weights=weights.tolist())
    for t in [0.,.34,1.,4.,8.]:
        u=expm(-1j*t*h)[64:128,:64]
        for j,seed in enumerate((minus,plus)):
            ret=sum(r['swap']*np.dot(r['weights'],np.exp(-1j*t*np.array(r['poles'])))
                    for r in rows[2*j:2*j+2])/2
            check(ret,seed@u@seed/384)
    # Compare with the grade inside both chamber registers, core sign +.
    grade=np.eye(134)
    grade[:64,:64]-=2*D
    grade[64:128,64:128]-=2*D
    leak=np.linalg.norm((np.eye(134)-projector(frame))@grade@frame)
    check(grade@frame,frame)
    # The energy-dependent symmetric channel eigenvalues are z - den/num.
    # At identical onsite and signed coupling magnitude, the unordered
    # eigenvalue pair must be {1,5}. No polynomial pair shares a root.
    def test(r,value):
        return np.polysub(r['den'],np.convolve([1,-value],r['num']))
    for a,b in [(1,5),(5,1)]:
        assert gcd_degree(test(rows[2],a),test(rows[3],b))==0
    data=[]
    for row in rows[2:]:
        data.append((np.poly1d(row['den']),np.poly1d(row['num'])))
    (d1,n1),(d2,n2)=data
    # g_Y=(d2/n2-d1/n1)/2. Check directly against full projected resolvent.
    num=(d2*n1-d1*n2).c
    assert all(num%2==0)
    den=(n1*n2).c
    assert gcd_degree(num,den)==0
    assert num[0]==-36
    for z in [1j,1+.2j,4+.01j]:
        f=np.zeros((134,2))
        f[:64,0]=f[64:128,1]=plus/np.sqrt(384)
        h_eff=z*np.eye(2)-np.linalg.inv(f.T@np.linalg.solve(z*np.eye(134)-h,f))
        check(h_eff[1,0],np.polyval(num,z)/(2*np.polyval(den,z)))
    from contact35 import experiment,spatial
    assert set(minus)=={-4,0,4}
    nonlinear=experiment(integer,minus//4,frame,reduced,minus,plus)
    return dict(spatial=spatial(frame,minus,plus,integer),nonlinear=nonlinear,dim=frame.shape[1],modes=rows,throatNum=(num//2).tolist(),
                throatDen=den.tolist(),gradeLeak=leak,
                gradeTrace=float(np.trace(frame.T@grade@frame)))
if __name__=='__main__':print(json.dumps(run(),indent=2))
