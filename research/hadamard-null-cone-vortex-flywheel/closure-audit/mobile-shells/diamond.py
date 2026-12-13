"""Symmetry reduction of a diamond ball, zero exterior. No analytical radial potential."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import cg, eigsh

TET = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
def canonical(p, polar):
    a,b,c = p.T
    if polar:
        x = abs(a)
        y = np.maximum(abs(b),abs(c))
        z = np.minimum(abs(b),abs(c))
        # The sign representation changes with x. On x=0 use sign(yz).
        sign = np.where(a==0,np.sign(b*c),np.sign(a))
        factor = np.where(a==0,1,np.sign(a*b*c))
        return np.column_stack((x,y,z*factor)),sign
    z,y,x = np.sort(abs(p),axis=1).T
    return np.column_stack((x,y,z*np.sign(a*b*c))),np.ones(len(a),int)

def representatives(n,polar):
    chunks=[]
    for x in range(n+1):
        top=int(np.sqrt(n*n-x*x))
        if not polar: top=min(top,x)
        y,z = np.mgrid[0:top+1,-top:top+1]
        use=(abs(z)<=y)&(y*y+z*z<=n*n-x*x)&((y-x)%2==0)&((z-x)%2==0)
        use &= (x+y+z)%4==3*(x%2)
        if x==0 and polar: use &= z>0
        chunks.append(np.column_stack((np.full(use.sum(),x),y[use],z[use])))
    p=np.concatenate(chunks).astype(np.int64)
    x,y,z=abs(p).T
    m=np.where((x>0).astype(int)+(y>0)+(z>0)>=2,4,np.where(x+y+z>0,2,1))
    if polar:
        m=m*np.where(y==z,1,2)
    else:
        m=m*np.where(x==z,1,np.where((x==y)|(y==z),3,6))
    return p,m

class Ball:
    def __init__(self,n,polar=False):
        self.n=n
        self.p,self.m=representatives(n,polar)
        self.r=np.linalg.norm(self.p,axis=1)
        self.code=self.encode(self.p)
        assert np.all(np.diff(self.code)>0)
        rows,cols,values=[],[],[]
        for step in TET:
            dest=self.p+step*(1-2*(self.p[:,:1]%2))
            canon,sign=canonical(dest,polar)
            keep=((dest**2).sum(axis=1)<=n*n)&(sign!=0)
            i=np.flatnonzero(keep)
            j=self.lookup(canon[keep])
            rows.append(i)
            cols.append(j)
            values.append(-sign[i]*np.sqrt(self.m[i]/self.m[j]))
        size=len(self.p)
        self.M=coo_matrix((np.concatenate(values),(np.concatenate(rows),np.concatenate(cols))),shape=(size,size)).tocsr()
        self.M.setdiag(self.M.diagonal()+4)
        self.M.sort_indices()
        assert abs(self.M-self.M.T).max()<1e-13

    def encode(self,p):
        return ((p[:,0]*(self.n+2)+p[:,1])*(2*self.n+3)+p[:,2]+self.n+1)

    def lookup(self,p):
        ix=np.searchsorted(self.code,self.encode(p))
        assert np.array_equal(p,self.p[ix])
        return ix

    def green(self):
        assert self.r[0]==0
        rhs=np.zeros(len(self.p))
        rhs[0]=1
        f,info=cg(self.M,rhs,rtol=1e-12)
        assert info==0 and np.linalg.norm(self.M@f-rhs)<2e-11
        return np.pi*f/np.sqrt(self.m)

    def solve(self,h,g,k,scale=1.):
        H=self.M/(4*h*h)
        H.setdiag(H.diagonal()-scale*g/h)
        init=np.random.default_rng(147).normal(size=len(g))
        vals,vecs=eigsh(H,k=k,which="SA",v0=init,tol=2e-10,ncv=36)
        res=np.linalg.norm(H@vecs-vecs*vals,axis=0)
        assert max(res)<2e-8
        return vals,vecs,res
