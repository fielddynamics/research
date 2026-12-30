"""Port selection and finite-time phase checks for the open chain."""
from itertools import permutations
import numpy as np
import sympy as sp
from scipy.optimize import minimize_scalar
from core_chain import pair_blocks, chain
from reference.gfd64.model import chi,f,c,u,parity
from ranks import LOOP

h2=(f==c)*(1+2*(u==f))
raw=np.array([np.r_[a,s*a,np.zeros(4,int)] for a,s in ((chi,1),(chi,-1),(h2,-1))])
units=raw/np.sqrt([48,48,96])[:,None]
seed=np.r_[np.zeros(64),chi,np.zeros(400)]/np.sqrt(24)

def exact(matrix):
    arr=matrix.toarray()*36
    assert np.max(abs(arr-arr.round()))<1e-11
    return sp.Matrix(arr.round().astype(int))

def covariance(blocks):
    h,v=blocks
    verts=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    for p in permutations(range(4)):
        O=verts[list(p)].T@verts//4
        P=np.zeros((132,132),int)
        P[16*np.array(p)[f]+4*np.array(p)[c]+np.array(p)[u],np.arange(64)]=1
        P[64:128,64:128]=P[:64,:64]
        P[128,128]=1
        P[129:,129:]=O
        s=parity(p)
        assert np.array_equal(P@P.T,np.eye(132))
        assert np.array_equal(raw@P,np.diag([s,s,1])@raw)
        for a,b in [(h,h)]+[(v[i],v[p[i]]) for i in range(4)]:
            assert np.max(abs(P@a@P.T-b.toarray()))<1e-13
    print('PASS S4 covariance of all pair generators and endpoint projections')

def port_test(blocks):
    h,v=blocks
    H=exact(h)
    W=exact(v[2])
    r1,r5,r2=[sp.Matrix(a) for a in raw]
    def dark(E):
        return sp.Matrix.hstack(*(H-E*36*sp.eye(132)).col_join(W).nullspace())
    V=dark(5)
    assert V.cols==3 and dark(2).T*r2==sp.zeros(3,1)
    assert not (H-36*sp.eye(132)).col_join(W).nullspace()
    proj=V*(V.T*V).inv()*V.T*r5
    assert proj.dot(proj)==sp.Rational(9,13)*48
    # Unnormalized columns. The second keeps its overlap with r5.
    B=(r5-proj)*sp.Rational(13,4)
    M=sp.Matrix.hstack(r1,B,r2)
    assert H*M==M*sp.diag(36,180,72)
    assert M.T*M==sp.diag(48,156,96)
    assert M.T*sp.diag(*([1]*64+[-1]*64+[0]*4))*M==sp.Matrix([[0,48,0],[48,0,0],[0,0,0]])
    for face in range(4):
        R=sp.zeros(132)
        for offset,sgn in [(0,1),(64,-1)]:
            seq=(offset+(LOOP^(face*21))).tolist()
            for i,j in zip(seq,seq[1:]+seq[:1]):
                R[i,j]=-sgn*H[i,j]/18
                R[j,i]=-R[i,j]
        k=-36 if face==2 else 12
        assert M.T*R*M==sp.Matrix([[0,0,-48],[0,0,k],[48,-k,0]])
    print('PASS inaccessible power 9/13, corrected E5 norm squared 13/4, exact averaged detector')

def scan(blocks):
    h=chain(blocks,(0,1,2)).toarray()
    w,V=np.linalg.eigh(h)
    coeff=V.T@seed
    modes=(units@V[-132:])*coeff
    def values(t):return modes@np.exp(-1j*w[:,None]*t)
    def error(z,s):
        a,b,d=z
        return abs(s*d+4j*b)/np.sqrt(abs(d)**2+16*abs(b)**2)
    times=np.arange(125,64001)*.002
    z=np.hstack([values(t) for t in np.array_split(times,32)])
    for s in [1,-1]:
        t=times[np.argmin(error(z,s))]
        res=minimize_scalar(lambda x:error(values(x),s)[0],bounds=(t-.002,t+.002),method='bounded')
        a,b,d=values(res.x)[:,0]
        power=np.linalg.norm(V[-132:]@(coeff*np.exp(-1j*w*res.x)))**2
        fraction=(abs(a)**2+abs(b)**2+abs(d)**2)/power
        print('orientation %+d t %.6f relative residual %.6f C2/S5 %.4f%+.4fi S1/S5 %.4f%+.4fi modal power fraction %.6f' %
              (s,res.x,res.fun,(s*d/b).real,(s*d/b).imag,(a/b).real,(a/b).imag,fraction))
        assert res.fun>.03 and abs((a/b).imag)>1

if __name__=='__main__':
    blocks=pair_blocks('resolved')
    covariance(blocks)
    port_test(blocks)
    scan(blocks)
