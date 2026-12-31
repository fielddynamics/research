"""Exact projective and translation content of the first interface crossing."""
from fractions import Fraction
import json
from subprocess import check_output
import numpy as np
from classical36 import V, blocks, pair, q, diag, F, root, check
from singer27 import times
from reference.gfd64.model import c,u,k


def triples():
    # Independent Walsh characters. The trace is the omega coefficient.
    coords=np.array([0,2,1,3])[np.array([c,u,k]).T]
    mult=np.array([[times(j,i) for i in range(4)] for j in range(4)])
    dots=np.bitwise_xor.reduce(mult[coords[:,None,:],np.array(q)[None,:,:]],axis=2)
    cols=1-2*(mult[[1,2,3]][:,dots]>>1)
    assert np.array_equal(cols.sum(axis=0),V)
    basis=cols.transpose(1,0,2).reshape(64,63)
    assert np.array_equal(basis.T@basis,64*np.eye(63))
    return cols


def ports():
    js="""const e=require('./core31').launch(6,5,1,'corner')
    console.log(JSON.stringify(e.interfaces))"""
    links=json.loads(check_output(['node','-e',js],cwd=root))
    B=np.zeros((4,128,64),int)
    for i,group in enumerate(links):
        for a,b,w in group:
            if a>b:a,b=b,a
            assert a<134 and b//134==i+1 and abs(w*9-round(w*9))<1e-13
            if a<64:
                assert b%134<128
                B[i,b%134,a]+=round(w*9)
    for i in range(4):
        assert np.array_equal(B[i],np.kron(np.eye(2,dtype=int),diag[i])@B[0]@diag[i])
        for t in diag[1:]:
            assert not (B[i].T@np.kron(np.eye(2,dtype=int),t)@B[i]).any()
    return B


def measure():
    B=ports()
    frames=triples()
    records=[]
    for name,sign in [('signed',-1),('symmetric',1)]:
        x=V[:,pair[0]]+sign*V[:,pair[1]]
        assert not (B[:,:64]@x).any()
        vel=B[:,64:]@x
        rows=[]
        for i,v in enumerate(vel):
            norm=int(v@v)
            assert np.array_equal(v,diag[i]@vel[0])
            def ratio(num,d=1):return Fraction(int(num),norm*d)
            # Separate the gate sum from the full Walsh-label triple.
            cols=frames.transpose(0,2,1)@v
            full=[ratio(np.sum(cols[:,a]**2),64) for a in blocks]
            gate=[ratio(np.sum((v@V[:,a])**2),192) for a in blocks]
            dc=ratio(v.sum()**2,64)
            assert sum(full)+dc==1
            assert sum(full[:2])==Fraction(3,4)
            assert all(f==a*(1 if not i or j>=2 else 9)
                       for j,(f,a) in enumerate(zip(full,gate)))
            for j in range(3):
                # Cross-check against complex projective frames.
                for b,a in enumerate(blocks):
                    val=np.linalg.norm(F[:,np.array(a)+21*j].conj().T@v)**2/norm
                    check(val,float(gate[b] if not j else (full[b]-gate[b])/2))
            chars=[sum(((-1)**((d&t).bit_count()))*g for d,g in enumerate(diag))
                   for t in range(4)]
            character=[ratio(np.sum((p@v)**2),16) for p in chars]
            assert character==[Fraction(1,4)]*4
            if sign<0:assert full==[Fraction(3,4),0,0,Fraction(1,4)] and dc==0
            else:assert full==[Fraction(n,216) for n in (62,100,19,8)] and dc==Fraction(1,8)
            rows.append(dict(port=i,labels=list(map(str,full)),gates=list(map(str,gate)),
                             dc=str(dc),Rpower=str(1-sum(gate)-dc),V4=list(map(str,character))))
        records.append(dict(launch=name,ports=rows))
    return records

if __name__=='__main__':print(json.dumps(measure(),indent=2))
