"""Reconstruct the two depth-two tetrahedral surfaces of Study 19.
The local coordinates are exactly face, channel, subchannel in Proof 23.
"""
import numpy as np
from itertools import product,combinations,permutations
from collections import defaultdict
D=range(4)
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
grid=list(product(D,repeat=3))
index={w:n for n,w in enumerate(grid)}
f,c,u=np.array(grid).T
k=f^c^u
def parity(w):
    if len(set(w))!=4: return 0
    return (-1)**sum(x>y for x,y in combinations(w,2))
chi=np.array([parity(w) for w in zip(c,u,k,f)])
pairs=list(permutations(D,2))
contacts=np.array([[index[t,i,j] for t in D if t not in (i,j)] for i,j in pairs])
v=np.array([parity((i,j,0,i^j)) for i,j in pairs])
M=np.array([[int(i==a and j!=b) for a,b in pairs] for i,j in pairs])
def read(x):
    return (v@M@x[contacts].sum(axis=1))/6
def act(p):
    return np.eye(64,dtype=int)[:,[index[tuple(p[a] for a in w)] for w in grid]]
def tile(w):
    a,b,d=w
    corner={j:4*T[j] for j in D if j!=a}
    for x in [b,d]:
        if x==a:
            corner={j:sum(q for h,q in corner.items() if h!=j)//2 for j in corner}
        else:
            corner={j:(q+corner[x])//2 for j,q in corner.items()}
    return tuple(sorted(tuple(pt) for pt in corner.values()))
tiles=[tile(w) for w in grid]
def build():
    edges=defaultdict(list)
    for p in range(128):
        tri=tiles[p%64]
        if p>=64: tri=sorted(tuple(-a for a in pt) for pt in tri)
        for edge in combinations(tri,2): edges[edge].append(p)
    L=np.zeros((128,128),int)
    B=L.copy()
    for group in edges.values():
        for i,j in combinations(group,2):
            if i//4==j//4:
                L[i,i]+=1; L[j,j]+=1
                L[i,j]=L[j,i]=-1
            else: B[i,j]=B[j,i]=-2
    return L,B
L,B=build()
def surface(sigma=1,kappa=1):
    assert sigma in (-1,1)
    return kappa*L[:64,:64]+B[:64,:64]+sigma*B[:64,64:]
def port(sigma=1):
    return -(f==c)[:,None].astype(int)*(np.ones((64,1)) if sigma==1 else -T[f])/np.sqrt(2.)
def full():
    F=np.block([[np.ones((64,1)),-T[f]],[np.ones((64,1)),T[f]]])
    W=-np.tile(f==c,2)[:,None].astype(int)*F/2
    return np.block([[L+B,W],[W.T,np.zeros((4,4))]])
def oddbasis():
    P=sum(parity(p)*act(p) for p in permutations(D) if p[0]==0)
    r=[i for i in range(64) if P[i,i] and not np.any(P[i,:i])]
    return P[:,r],[grid[i] for i in r]
def standard():
    return np.array([(0,1,0,-1)[i^j]/2 for i,j,l in grid])
if __name__=='__main__':
    U,names=oddbasis()
    print(names)
    for sig in (1,-1):
        H=surface(sig)
        print('sigma',sig,'lambda',np.unique(H@chi*chi),'chi outside',np.linalg.norm((1-abs(chi))*(H@chi)))
        print(U.T@H@U//6)
        print('chi',U.T@chi//6,'read',read(U),'TIME',U.T@((f==0)*chi)//6)
        print('eigs',np.linalg.eigvalsh(U.T@H@U/6))
        print('rank port',np.linalg.matrix_rank(port(sig)))
