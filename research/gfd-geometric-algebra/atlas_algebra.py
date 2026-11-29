"""Geometry-led extensions of GFD; dimensionless exact identities and exploratory models."""
import itertools as it
import numpy as np
import sympy as sp
from scipy.linalg import null_space
from spatial_algebra import S

pairs=list(it.combinations(range(4),2))
B=np.zeros((4,6),int)
for j,(a,b) in enumerate(pairs): B[a,j]=1;B[b,j]=-1
D=B.T@S
A=np.array([np.cross(S[i],S[j]) for i,j in pairs])
U=np.column_stack([D,A])/4
J=np.block([[np.zeros((3,3)),-np.eye(3)],[np.eye(3),np.zeros((3,3))]])
star=U@J@U.T

def cross(k):
    x,y,z=k; return np.array([[0,-z,y],[z,0,-x],[-y,x,0]])

def edge_wave(k):
    """Kinematic Maxwell comparator in the six-edge basis, not an H36 derivation."""
    K=cross(k);return U@np.block([[np.zeros((3,3)),-K],[K,np.zeros((3,3))]])@U.T

def cube_graph():
    corners=np.array(list(it.product([-1,1],repeat=3))); edges=[(i,j) for i,j in it.combinations(range(8),2) if np.count_nonzero(corners[i]!=corners[j])==1]
    H=np.zeros((8,8),int)
    for i,j in edges: H[i,j]=H[j,i]=1
    return corners,edges,H

def subdivided_cube():
    corners,edges,_=cube_graph(); coords=list(corners.astype(float)); H=np.zeros((32,32),int)
    for k,(i,j) in enumerate(edges):
        a,b=8+2*k,9+2*k;coords.extend([(2*corners[i]+corners[j])/3,(corners[i]+2*corners[j])/3]);
        for x,y in [(i,a),(a,b),(b,j)]:H[x,y]=H[y,x]=1
    return np.array(coords),H

def axial_quotient(H):
    """Keep normalized even axial combination, eliminate odd. Axial vertices indices 0 and 7."""
    n=len(H); a=np.eye(n)[:,0];b=np.eye(n)[:,7];keep=np.column_stack([(a+b)/np.sqrt(2),np.eye(n)[:,[i for i in range(n) if i not in (0,7)]]]);dark=(a-b)/np.sqrt(2)
    return keep.T@H@keep,keep.T@H@dark,dark@H@dark,keep

def cycle_h(n):
    X=np.roll(np.eye(n),1,axis=0);return X+X.T

def ring_hub(n,g=1):
    return np.block([[np.zeros((1,1)),np.ones((1,n))*g],[np.ones((n,1))*g,cycle_h(n)]])

def star_vertices(R=1):
    return np.array([[R*np.cos(j*np.pi/3),R*np.sin(j*np.pi/3)] for j in range(6)])

def area(p):
    return abs(np.dot(p[:,0],np.roll(p[:,1],-1))-np.dot(p[:,1],np.roll(p[:,0],-1)))/2

def lens(R,d):
    if d>=2*R:return 0.
    return 2*R**2*np.arccos(d/(2*R))-.5*d*np.sqrt(4*R**2-d**2)

def angular_moment(theta,order=6):
    """Actual projected root directions, outer hexagon orientation chosen as zero."""
    q=np.array([s-t for i,s in enumerate(S) for j,t in enumerate(S) if i!=j]);n=S[0]/np.sqrt(3); e1=(S[1]-S[2])/np.sqrt(8);e2=np.cross(n,e1);k=np.cos(theta)*e1+np.sin(theta)*e2
    return np.sum((q@k)**order)

def sixth_formula(theta):
    R=np.sqrt(8);r=np.sqrt(8/3)
    return 6/32*(10*(R**6+r**6)+(R**6-r**6)*np.cos(6*theta))

def oriented_edge_action(perm):
    E=np.zeros((6,6),int)
    for col,(i,j) in enumerate(pairs):
        a,b=perm[i],perm[j];E[pairs.index(tuple(sorted((a,b)))),col]=1 if a<b else -1
    return E

def rotation(perm):
    # active R s_i = s_perm[i]
    return S[list(perm)].T@S/4

def triangular_counts(n):
    return n*(n+1)//2,n*(n-1)//2,n*n
