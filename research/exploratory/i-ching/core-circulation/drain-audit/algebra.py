"""Walsh multiplication, hybrid unitary equivalence, and contact derivatives."""
import numpy as np
from classical36 import q, G, V, bulk, R, Y, I, D, T, pairs, S, E, linear_cell
from transfer36 import ports
from fractions import Fraction
norm=np.linalg.norm
eye=np.eye(3,dtype=int)
idx=[q.index(tuple(t)) for t in [np.ones(3),*eye,*(1-eye)]]
t=G[:,idx[0]]
b=np.ones(64,dtype=int)
p=pairs[:12]
def dot(u,v):return (u[p]*v[p]).sum(axis=1)
def force(y):
    u=y[p]
    r=np.sqrt(np.mean(abs(u)**2,axis=1))
    return np.sum(t[p]*u*(r/(1-r))[:,None])
for j in range(1,4):
    e,f=idx[j],idx[j+3]
    prod=V[:,e]*V[:,f]
    support=np.nonzero(V.T@prod)[0]
    assert len(support)==3 and idx[0] in support
    assert np.array_equal(prod,V[:,support].sum(axis=1))
    print('Walsh gate product',q[e],q[f],'=>',[q[m] for m in support])
    a,c,d=V[:,idx[0]],V[:,e],V[:,f]
    A=dot(b,c)@dot(a,d)+dot(b,d)@dot(a,c)
    B=dot(b,c)@(dot(b,d)*dot(b,a))
    assert (A,B)==((96,96) if j<3 else (0,-96))
    # Independent double Fourier isolation of the holomorphic ef coefficient.
    phases=np.exp(2j*np.pi*np.arange(8)/8)
    for bg in [.05,.10]:
        h=1e-5
        coeff=sum((u*v).conjugate()*force(bg*b+h*(u*G[:,e]+v*G[:,f]))
                  for u in phases for v in phases)/(64*h*h)
        expected=((3-bg) if j<3 else (1-3*bg))/(256*np.sqrt(3)*(1-bg)**3)
        assert abs(coeff-expected)<1e-7,(coeff,expected)
        print('uniform amplitude',bg,'mixed derivative',expected,'Fourier',coeff)
h=linear_cell()
for side in [0,64]:
    m=V[:,idx].T@h[side:side+64,:64]@V[:,idx[0]]/192
    print('native TIME column',side,m)
    assert np.array_equal(m,[-1,0,1,0,0,0,0] if side==0 else [1,-1,1,1,0,0,0])
print('native four port squared norms')
for w in ports():
    y=w@V[:,idx[0]]
    print(Fraction(int(y@y),81*192))
# Unitary rotation on the 19 destination pairs. It fixes the whole gate subspace.
Z=((R.T-R)@Y)/np.sqrt(3)
assert norm(Y.T@Z)<1e-13 and norm(Z.T@Z-np.eye(19))<1e-13
M=Y@Z.T+Z@Y.T
def ham(frame):
    l=frame@G[:,bulk].T
    return 1j*(l-l.conj().T)
for angle in [-np.pi/4,0,.34,np.pi/4]:
    U=I+(np.cos(angle)-1)*(M@M)+1j*np.sin(angle)*M
    Ua=U.conj().T
    assert norm(U@Ua-I)<1e-12 and norm(U@G-G)<1e-12
    new=np.cos(angle)*Y+1j*np.sin(angle)*Z
    assert norm(U@ham(Y)@Ua-ham(new))<1e-12
    for obj in [T,D,S]:
        assert norm(U@obj@Ua-obj)<1e-12
    assert norm(E@U@E-Ua)<1e-12
    if angle==np.pi/4:
        assert norm(R@new-np.exp(2j*np.pi/3)*new)<1e-12
print('All algebra checks passed')
