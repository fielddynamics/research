"""An exact six-line gate and mean squared power over tied occupations."""
from itertools import product,combinations
import numpy as np
from lab import benchmark as g

words=list(product(range(4), repeat=3))
names="Earth Mountain Water Wind Thunder Fire Lake Heaven".split()
def trig(w,shift):return sum(((d>>shift)&1)*s for d,s in zip(w,(4,2,1)))
def rot(w):return tuple([0,3,1,2][d] for d in w)
height=np.array([trig(w,1)|trig(w,0) for w in words])
J=np.ones((4,4))/4
I=np.eye(4)
D=np.kron(I,np.kron(I-J,J))
assert np.array_equal(D@D,D)
mask=(height>=4).astype(int)
def atlas():
    rows=[]
    for i,w in enumerate(words):
        a,b=trig(w,1),trig(w,0)
        bits=f'{a:03b}{b:03b}'
        assert (trig(rot(w),1),trig(rot(w),0))==(b,a^b)
        assert rot(rot(rot(w)))==w
        assert ((a|b)==(b|(a^b)))
        assert mask[i]==int(bits[0]+bits[3]!='00')
        assert 4*mask[i]==3-(-1)**int(bits[0])-(-1)**int(bits[3])-(-1)**(int(bits[0])+int(bits[3]))
        rows.append(dict(lines_bottom_to_top=bits,lower=names[a],upper=names[b],
            word=''.join(map(str,w)),height=height[i],face_first_layer=8-height[i],
            in_first_48=mask[i],orbit=''.join(map(str,min(w,rot(w),rot(rot(w)))))))
    assert len({r['lines_bottom_to_top'] for r in rows})==64
    assert len({r['orbit'] for r in rows if r['in_first_48']})==16
    assert len({r['orbit'] for r in rows if not r['in_first_48']})==6
    assert mask.sum()==48 and not (D@mask).any()
    # Ordinary Walsh coefficients with line indices 1 through 6.
    coeff={}
    for m in product(range(2),repeat=6):
        c=sum(r['in_first_48']*(-1)**sum(u*int(v) for u,v in zip(m,r['lines_bottom_to_top'])) for r in rows)
        if c: coeff[tuple(i+1 for i,x in enumerate(m) if x)]=c/64
    assert coeff=={():.75,(1,):-.25,(4,):-.25,(1,4):-.25}
    g.write('addresses.csv',rows)
    print("Gate harmonics",coeff)
def curve(level,operator=D):
    # Fill one center completely before opening another. Average over all
    # permutations in the active layer without averaging amplitudes first.
    ans=[]
    for t in sorted(set(level)):
        f=(level<t).astype(float)
        v=(level==t).astype(float)
        L=int(v.sum())
        sub=operator[v>0][:,v>0]
        for i in range(4*L):
            m,r=divmod(i,4)
            s1=m+r/4
            s2=m+(r/4)**2
            A=s2/L
            B=(s1**2-s2)/(L*(L-1)) if L>1 else 0
            avg=f@operator@f+2*(s1/L)*f@operator@v+A*np.trace(sub)+B*(sub.sum()-np.trace(sub))
            ans.append(avg)
    return np.array(ans+[0.])
def curves():
    face=curve(-height)
    tip=curve(height)
    np.testing.assert_allclose(face,tip[::-1],atol=1.e-12)
    assert np.flatnonzero(np.isclose(face,0)).tolist()==[0,192,256]
    np.testing.assert_allclose(face[[188,190,192,194,196]],[3/16,3/64,0,3/64,3/16],atol=1.e-12)
    # Direct enumeration of the last three and next nine addresses.
    for l in [3,4]:
        base=(height>l).astype(float)
        q=np.flatnonzero(height==l)
        for size in range(len(q)+1):
            vals=[]
            for ids in combinations(q,size):
                x=base.copy();x[list(ids)]=1
                vals.append(x@D@x)
            assert abs(np.mean(vals)-face[int(4*base.sum())+4*size])<1.e-12
    # Controls for ignoring scale, or replacing all tied entries by their mean.
    weights=-(height[:,None]>>np.arange(3)&1).sum(axis=1)
    equal=[]
    for a in range(257):
        x=np.zeros(64)
        for j in range(7,-1,-1):
            v=height==j
            x[v]=np.clip((a/4-x.sum())/v.sum(),0,1)
        equal.append(x@D@x)
    C=np.eye(64)[[words.index(rot(w)) for w in words]]
    Q=(np.eye(64)+C+C.T)/3
    assert np.allclose(Q@D,D@Q)
    invariant=curve(-height,D@Q)
    assert np.all(invariant<=face+1e-10)
    for idx,delta,value in [(4,-1,1/16),(3,1,1/48)]:
        for j in np.flatnonzero(height==idx):
            x=mask.copy(); x[j]+=delta
            assert np.isclose(x@D@Q@x,value)
    assert np.allclose(invariant[[188,192,196]],[1/16,0,1/48])
    out=dict(face=face,tip=tip,hamming=curve(weights),equal=np.array(equal),invariant=invariant)
    g.write('power.csv',[dict(A=i,**{s:p[i] for s,p in out.items()}) for i in range(257)])
    return out
if __name__=='__main__':
    atlas()
    p=curves()
    for a in [184,188,190,192,194,196,200]:
        print(a,*[round(y[a],5) for y in p.values()])
