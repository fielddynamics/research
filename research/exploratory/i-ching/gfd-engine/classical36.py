"""Cuo, Zong and projective labels in the Study 35 register convention."""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import block_diag,expm
from hybrid35 import build,gate_rotation,comm,check,projector,surface,frames
from reference.gfd64.model import T as corners,c,u,k,act
from transfer31 import U,W,Q,J,K,pairs

root=Path(__file__).resolve().parent
I=np.eye(64,dtype=int)
site=np.arange(64)
q,V,_=gate_rotation()
G,pair,bulk,Y,L,T,D,E,S,_=build()
F=frames()[0]
R=act((0,3,1,2))
C=I[:,site^63]
reverse=I[:,16*(c^u^k)+4*k+u]
Z=E@reverse
blocks=[
    [i for i,t in enumerate(q) if max(t)>1 and i not in pair],
    [i for i,t in enumerate(q) if max(t)==1 and sum(t)%2],
    [i for i,t in enumerate(q) if max(t)==1 and not sum(t)%2],
    pair]
active=blocks[0]+blocks[1]
quiet=blocks[2]+pair
# Complement the two lines belonging to just one F4 digit. Recompute f.
partial=[I[:,site^mask] for mask in (60,51,48)]
diag=[I[:,site^(21*d)] for d in range(4)]

def linear_cell():
    drive=U@W+Q@J
    return np.block([[surface,drive.T],[drive,K]])

def register_checks():
    assert list(map(len,blocks))==[12,4,3,2]
    # Independent bit permutation in lower-then-upper line order.
    pairs3=np.array([c,u,k]).T
    bits=np.hstack((pairs3>>1,pairs3&1))
    def encode(lines):
        a,b,d=(2*lines[:,:3]+lines[:,3:]).T
        return 16*(a^b^d)+4*a+b
    assert np.array_equal(encode(bits),site)
    assert np.array_equal(I[:,encode(1-bits)],C)
    assert np.array_equal(I[:,encode(bits[:,::-1])],Z)
    assert np.array_equal(partial[0]@partial[1]@partial[2],C)
    for a in [C,Z,reverse]:
        assert np.array_equal(a@a,I)
    for a in [E,S,Z,reverse]:
        assert np.array_equal(a@C,C@a)
    assert np.array_equal(Z@S@Z,S.T)
    assert np.trace(C)==0 and np.trace(Z)==8
    # The gate frame V is integral, with squared length 192 per column.
    assert np.array_equal(V.T@C@V,np.diag([192 if i in quiet else -64 for i in range(21)]))
    assert np.array_equal(C@V[:,quiet],V[:,quiet])
    for g in [C,S,Z]:
        assert np.array_equal(g@V[:,pair],V[:,pair])
    assert [j for j in range(21) if all(np.array_equal(g@V[:,j],V[:,j])
            for g in [C,S,Z])]==pair
    rank=lambda a: int(np.linalg.matrix_rank(a,tol=1e-9))
    def fixed(operators):
        return 21-rank(np.vstack([(g-I)@V for g in operators]))
    assert fixed([C,S,Z])==3 and fixed([C,S,Z,E])==2
    # One independent invariant sum in G3 accompanies the Pascal pair.
    scaffold=G[:,blocks[2]].sum(axis=1)/np.sqrt(3)
    even=G[:,pair].sum(axis=1)/np.sqrt(2)
    for a in (E,S,Z,C,I-2*D):
        check(a@scaffold,scaffold)
        check(a@even,even)
        check(comm(a,np.outer(scaffold,even)+np.outer(even,scaffold)))
    # The part outside G of each Cuo image exactly coincides with Study 35.
    Jrot=I-projector(G)-np.ones((64,64))/64
    W16=3/(2*np.sqrt(2))*Jrot@C@G[:,active]
    check(W16,L@G[:,active])
    check(W16.T@W16,np.eye(16))
    for e,r in [(1,10),(-1,6)]:
        assert rank((I+e*E)@W16)==r
    check(C@W16,(2*np.sqrt(2)*G[:,active]+W16)/3)
    assert rank((I-E)@G[:,bulk])==6
    check(C@G[:,blocks[2]],G[:,blocks[2]])
    # The half sum has exactly two identical active contributions per even gate.
    W3=3/(4*np.sqrt(2))*Jrot@sum(partial)@G[:,blocks[2]]
    check(W3,L@G[:,blocks[2]])
    recovered=W16@G[:,active].T+W3@G[:,blocks[2]].T
    check(recovered,L)
    for g in [S,E,Z,I-2*D]:
        check(comm(g,L))
        check(comm(g,T))
    internal=1j*(L-L.T)
    check(C@internal@C,internal-2j*(W16@G[:,active].T-G[:,active]@W16.T))
    check(comm(C,internal),np.sqrt(128))
    return recovered

def dual(L19):
    hi=1j*(L19-L19.T)
    ht=np.kron([[0,-1j],[1j,0]],T)
    h=block_diag(hi,hi)+ht
    P=np.diag(np.repeat([1.,0.],64))
    check(1j*(P@h-h@P),np.kron([[0,1],[1,0]],T))
    for a in [S,Z,E,I-2*D]:check(comm(h,block_diag(a,a)))
    check(comm(h,block_diag(C,C)),16)
    for s in [-1.,0.,1.]:
        grade=I+(s-1)*D
        d=block_diag(grade,grade)
        check(comm(h,d))
        t,phi=.76,.14
        a=G.T@expm(-1j*(t*h+phi*d))[:64,:64]@G
        check(np.linalg.det(a)/(np.cos(t)**21*np.exp(-1j*phi*(17+4*s))),1)

def native():
    H=linear_cell()
    for d,p in enumerate(diag):
        # Coordinate sign reversal on the six axial sites extends a translation.
        j=np.arange(6)
        axes=np.where(np.tile(corners[d],2)<0,(j+3)%6,j)
        g=block_diag(p,p,np.eye(6)[:,axes])
        check(comm(g,H))
        perm=np.argmax(g,axis=0)
        assert {tuple(sorted(a)) for a in perm[pairs]}=={tuple(sorted(a)) for a in pairs}
    assert comm(surface[:64,:64],Z)>1 and comm(surface[:64,:64],S)>1
    # The measured hopping is B<-A. Rows of the table denote input blocks.
    B=surface[64:128,:64].astype(int)
    assert np.array_equal(B,surface[64:128,:64])
    b=V.T@B@V
    assert not (b%192).any()
    b=b//192
    table=[[int(np.sum(b[np.ix_(out,src)]**2)) for out in blocks] for src in blocks]
    assert table==[[48,12,0,0],[12,16,0,0],[0,0,9,0],[0,0,0,4]]
    total=[int(np.sum((B@V[:,a])**2)//192) for a in blocks]
    assert total==[60,28,18,4]
    h5=V[:,quiet].T@surface[:64,:64]@V[:,quiet]/192
    check(h5[:3,3:],np.array([[-1,-1],[0,0],[2,2]]))
    return dict(hopping=table,total=total,within=h5.astype(int).tolist())

def run():
    dual(register_checks())
    return dict(labels=q,blocks=blocks,native=native())

if __name__=='__main__':print(json.dumps(run(),indent=2))
