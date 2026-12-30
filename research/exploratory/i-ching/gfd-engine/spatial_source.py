"""17-cell field equation and shell-source audit. See SPATIAL_SOURCE.md."""
from itertools import permutations
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from scipy.sparse.linalg import expm_multiply

from memory_audit import js
from probe_audit import linear_matrix, sites, pairs, n
from reference.gfd64.model import T, act, parity, chi

outer = np.array([np.cross(T[i], T[j]) for i,j in permutations(range(4),2)])
radial = sites[5:] / np.sqrt(8)


def reduce_odd(h):
    """Exact signed projector and primitive disjoint columns."""
    den = 36
    h36 = h * den
    assert np.allclose(h36.data,h36.data.round(),atol=1e-12,rtol=0)
    h36.data = h36.data.round()
    h36 = h36.astype(np.int64)
    launch=np.zeros(n,dtype=np.int64)
    launch[64:128]=chi
    col=launch.copy()
    for j in range(1,8):
        assert int(abs(col).max())*int(abs(h36).sum(axis=1).max())<2**63
        col=h36@col
        assert int(col[5*132+130])==(0 if j<7 else -32*36**7//27)
    b,norm = symmetry_basis(h36, alternating=True)
    assert b.shape[1]==73
    assert b[np.arange(17)*132+128].nnz==0
    polar = (np.arange(17)[:,None]*132+np.arange(129,132)).ravel()
    v = b[polar].toarray()
    assert np.count_nonzero(v[:15])==0
    ids = np.any(v[15:],axis=0)
    assert ids.sum()==1
    assert np.array_equal(abs(v[15:,ids].ravel()),abs(outer.ravel()//2))
    assert abs(v[15:,ids].ravel()@outer.ravel()) == 48
    print('Exact signed rank',b.shape[1],'polar rank',ids.sum())
    return b,norm


def symmetry_basis(h36, alternating):
    """Orthogonal integer columns spanning one of the two scalar characters."""
    group_sum = sparse.csr_matrix(h36.shape,dtype=np.int64)
    cp = set(tuple(sorted(p)) for p in pairs)
    for p in permutations(range(4)):
        r = T[list(p)].T @ T // 4
        assert np.array_equal(T @ r.T,T[list(p)])
        s = np.array([np.flatnonzero((sites == r @ q).all(axis=1))[0] for q in sites])
        local = sparse.block_diag((act(p),act(p),[[1]],r),format='csr')
        u = sparse.kron(np.eye(17,dtype=int)[:,s],local,format='csr')
        assert (u @ h36 - h36 @ u).nnz == 0
        u.eliminate_zeros()
        assert u.nnz==n
        rows = u.tocsc().indices
        assert {tuple(sorted(p)) for p in rows[pairs]} == cp
        group_sum += (parity(p) if alternating else 1) * u
    group_sum.eliminate_zeros()
    assert (group_sum @ group_sum - 24*group_sum).nnz == 0
    p = group_sum.tocsc()
    starts = [i for i in p.diagonal().nonzero()[0] if p.indices[p.indptr[i]] == i]
    b = p[:,starts].sign().tocsr()
    norm = np.asarray(b.power(2).sum(axis=0)).ravel()
    assert (b @ sparse.diags(24//norm,dtype=np.int64) @ b.T - p).nnz == 0
    assert (abs(b).sum(axis=1)<=1).all()
    return b,norm


def simulate(h,b,norm,g):
    # Disjoint columns permit exact compression of the linear operator.
    left=sparse.diags(1/norm) @ b.T
    h0=left @ h @ b
    def rhs(t,a):
        z=b@a
        r=np.linalg.norm(z[pairs],axis=1)/np.sqrt(2)
        assert r.max()<1
        f=np.zeros_like(z)
        f[pairs]=z[pairs]*(g*r/(1-r))[:,None]
        assert np.linalg.norm(b@(left@f)-f)<1e-12
        return -1j*(h0@a+left@f)
    y=np.zeros(n,complex)
    y[64:128]=chi/2
    assert np.allclose(b@(left@y),y)
    sol=solve_ivp(rhs,(0,1),left@y,method='DOP853',rtol=2e-12,atol=2e-14,
                  max_step=.025,t_eval=[.25,.5,1])
    assert sol.success
    return (b@sol.y).T


def live(seed,g):
    data=js("""
      const {Engine}=require('./engine')
      const e=new Engine({count:17,seed:'%s',g:%d})
      const record=()=>[Array.from(e.x),Array.from(e.y)]
      console.log(JSON.stringify([0,.25,.5,1].map(t=>{while(e.time<t-0.025)e.step(.025);e.step(t-e.time);return record()})))
    """%(seed,g))
    x,y=np.array(data).transpose(1,0,2)
    return x+1j*y


def run():
    h=linear_matrix()
    b,norm=reduce_odd(h)
    for seed,g in [('transfer',0),('transfer',1),('origin',0),('whirl',0)]:
        z=live(seed,g)
        if seed=='transfer':
            ideal=simulate(h,b,norm,g)
        else:
            ideal=np.array([expm_multiply(-1j*t*h,z[0]) for t in [.25,.5,1.]])
        err=np.max(abs(ideal-z[1:]))
        assert err<5e-10
        q=z[-1].reshape(17,132)
        scalar=q[:,128]
        v=q[5:,129:]
        r=(v*radial).sum(axis=1)
        tangent=np.linalg.norm(v-r[:,None]*radial,axis=1)
        power=(abs(q[5:])**2).sum()/np.vdot(q,q).real
        if seed=='transfer':
            assert max(abs(scalar))<1e-13 and max(abs(r))<1e-13
            assert min(tangent)>1e-5 and power>1e-5
            assert np.ptp(tangent)<1e-12
        if seed=='origin':
            assert min(abs(r))>1e-5 and abs(scalar[-1])>1e-5
        if seed=='whirl':
            assert abs(scalar[5:].sum())<1e-13 and abs(r.sum())<1e-13
            assert max(abs(scalar))>1e-5
        print(seed, g, 'max error %.3g, outer power fraction %.10g, scalar max %.9g, radial max %.9g, transverse max %.9g' %
              (err,power,max(abs(scalar[5:])),max(abs(r)),max(tangent)))


if __name__=='__main__':
    run()
