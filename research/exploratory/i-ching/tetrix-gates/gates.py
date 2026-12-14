"""All projective linear gate choices over F4, with fixed middle read."""
import numpy as np
from collections import Counter
from hexagrams import D,rot,words,mask,g
# Digit d=2a+b encodes a + b*w, w^2 = 1+w. Index 2 is one.
def mul(u,v):
    a,b=divmod(u,2); c,d=divmod(v,2)
    return 2*((a*c)^(b*d)) + ((a*d)^(b*c)^(b*d))
def form(q,w):
    return mul(q[0],w[0])^mul(q[1],w[1])^mul(q[2],w[2])
def gates():
    rows=[];sets=[]
    for q in words[1:]:
        if next(i for i in q if i)!=2:continue
        F=np.array([int(form(q,w)!=0) for w in words])
        assert F.sum()==48
        assert all(form(q,rot(w))==mul(1,form(q,w)) for w in words)
        active=bool(q[1] and not q[2])
        assert np.array_equal(D@F, (F-.75)*active)
        sets.append(set(np.flatnonzero(F==0)))
        rows.append(dict(coefficients=''.join(map(str,q)),middle_power=F@D@F,
            matches_height=int(np.array_equal(F,mask))))
    assert len(sets)==21 and all(len(a&b)==4 for a in sets for b in sets if a is not b)
    assert sum(r['matches_height'] for r in rows)==1
    assert Counter(r['middle_power'] for r in rows)=={0:17,12:4}
    # Centered gate vectors of amplitude 1/4 on 48 and -3/4 on 16.
    B=np.array([[.25-(i in T) for i in range(64)] for T in sets])
    assert np.array_equal(B@B.T,12*np.eye(21))
    C=np.eye(64)[[words.index(rot(w)) for w in words]]
    assert np.array_equal(B@C,B)
    assert np.array_equal(16*(B.T@B),64*(np.eye(64)+C+C.T)-3*np.ones((64,64)))
    # Symplectic Walsh transform from the common-mode note.
    def pairing(w,v):
        return sum((i>>1)*(j&1)+(i&1)*(j>>1) for i,j in zip(w,v))%2
    W=np.array([[(-1)**pairing(w,v) for w in words] for v in words])
    assert np.array_equal(W@W,64*np.eye(64))
    for r,f in zip(rows,B):
        q=tuple(map(int,r['coefficients']))
        qb=tuple(mul(t,t) for t in q)  # Frobenius conjugate under symplectic pairing
        orb={qb,rot(qb),rot(rot(qb))}
        assert np.array_equal(W@f,-16*np.array([w in orb for w in words],int))
        r['walsh_orbit']=' '.join(''.join(map(str,w)) for w in sorted(orb))
    for s in (-1,0,1):
        A=np.eye(64)+(s-1)*D
        op=B@A@B.T/12
        assert np.array_equal(op,np.diag([s if r['middle_power'] else 1 for r in rows]))
        assert np.trace(op)==17+4*s
        print("s",s,"trace",int(np.trace(op)))
    g.write('linear_gates.csv',rows)
    print('21 projective gates, 17 silent, 4 active, one exact face-first cut.')
if __name__=='__main__':gates()
