"""Exact chamber, displacement and simplicial matrices. Uses the original K."""
from pathlib import Path
import csv
from itertools import combinations
import sys
import sympy as s

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from ring import cube, D, X, K, N, parity, project, length2, H

def save(file,records):
    with (HERE/file).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
        out.writeheader()
        out.writerows(records)

def delta(a,b):
    return tuple(y-x for x,y in zip(a,b))

def comm(a,b):
    return a*b-b*a

def rotate(p):
    x,y=p
    return x-y,x

def orbit(p):
    v=[]
    for _ in range(6):
        v.append(p)
        p=rotate(p)
    return v

R=s.sqrt(3)
I=s.eye(8)
flip=I[:,[cube.index(tuple(1-t for t in a)) for a in cube]]
dual=D*K*D
Z=(K+dual)/R
P=-Z**2
T1=(K-dual)/(2*R)
T2=D*Z/2
T3=D*flip*P/2
mid=(K**2+dual**2)/2
jump=(dual**2-K**2)/2

# Main axis is the projected x-axis. The middle ring is shifted by +30 degrees.
sites=[(0,0)]+orbit((1,0))+orbit((2,1))+orbit((2,0))
def aggregate(U):
    v=s.zeros(19,1)
    for i,a in enumerate(cube):
        for j,b in enumerate(cube):
            v[sites.index(project(delta(a,b)))]+=U[i,j]
    return v

def mask(k):
    return s.diag(*[(-1)**sum(t*((k>>j)&1) for j,t in enumerate(a)) for a in cube])

def complex_matrices():
    edges=[(i,j) for i,j in combinations(range(19),2)
           if length2(delta(sites[i],sites[j]))==1]
    faces=[f for f in combinations(range(19),3) if all(e in edges for e in combinations(f,2))]
    d0=s.zeros(len(edges),19)
    d1=s.zeros(len(faces),len(edges))
    for k,(i,j) in enumerate(edges):
        d0[k,i],d0[k,j]=-1,1
    for k,(i,j,h) in enumerate(faces):
        for edge,sign in [((i,j),1),((i,h),-1),((j,h),1)]:
            d1[k,edges.index(edge)]=sign
    d=s.zeros(19+len(edges)+len(faces))
    d[19:19+len(edges),:19]=d0
    d[19+len(edges):,19:19+len(edges)]=d1
    return edges,faces,d0,d1,d+d.T

edges,faces,d0,d1,dirac=complex_matrices()
lap=d0.T*d0
def angular(m):
    U=s.zeros(19,3)
    for k in range(3):
        for j in range(6):
            theta=m*(2*j+(k==1))*s.pi/6
            U[1+6*k+j,k]=s.cos(theta)+s.I*s.sin(theta)
    return U

def block(m):
    c=2*s.cos(m*s.pi/6)
    return s.Matrix([[6-2*s.cos(m*s.pi/3),-c,-1],[-c,4,-c],[-1,-c,3]])

def weighted():
    # C6 orbits without imposing mirror equality on the two staggered links.
    turn=[sites.index(rotate(p)) for p in sites]
    def orbit_label(edge):
        images=[]
        for _ in range(6):
            images.append(edge)
            edge=tuple(sorted(turn[i] for i in edge))
        return min(images)
    kinds=list(map(orbit_label,edges))
    w={p:s.Symbol('w_%d_%d'%p,positive=True) for p in set(kinds)}
    return w,d0.T*s.diag(*(w[p] for p in kinds))*d0

if __name__=='__main__':
    fields={'K':K,'dual':dual,'K2':K**2,'dual2':dual**2,'middle':mid,
            'doubling':jump,'commutator':T3,'signed_commutator':D*T3,
            **{'weight_'+str(i):mask(i)*K for i in range(8)}}
    profiles={k:aggregate(v) for k,v in fields.items()}
    save('sites.csv',[dict(u=p[0],v=p[1],radius2=length2(p),
         **{k:z[i] for k,z in profiles.items()}) for i,p in enumerate(sites)])
    save('edges.csv',[dict(start=i,end=j) for i,j in edges])
    save('faces.csv',[dict(i=i,j=j,k=k) for i,j,k in faces])
    print('Vertices, edges, triangles, Dirac size:',len(sites),len(edges),len(faces),dirac.shape)
    for m in [1,2]:
        print('m',m,block(m),'det(tI-L)',block(m).charpoly('t').as_expr().factor())
        print(s.nroots(block(m).charpoly('t').as_expr()))
