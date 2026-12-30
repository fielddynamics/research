"""Independent finite perturbations of the full and constrained dynamics."""
import json
import subprocess
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp
from probe_audit import ROOT, sites, pairs, linear_matrix


def embedding():
    # 32 parent tiles and four origins per cell. Child projection is external
    # to the integrator, which evolves only the parent variables in this case.
    cell = sparse.block_diag([sparse.kron(sparse.eye(32), np.full((4,1),.5)),
                              sparse.eye(4)])
    e = sparse.kron(sparse.eye(len(sites)),cell,format='csr')
    assert (e.T@e-sparse.eye(e.shape[1])).nnz==0
    return e


def solve(h,e,g,reduced,eps):
    # Columns alternate initial probe signs, then repeat without the source.
    matrix = (e.T@h@e).tocsr() if reduced else h
    initial = np.zeros((h.shape[0],8),complex)
    initial[132+128,:4] = 1
    initial[128] = eps*np.tile([1,-1,1j,-1j],2)
    if reduced:
        initial = e.T@initial

    def rhs(_,flat):
        a = flat.reshape(initial.shape)
        f = matrix@a
        if g:
            z = e@a if reduced else a
            force = np.zeros_like(z)
            r = np.sqrt(np.mean(abs(z[pairs])**2,axis=1))
            assert r.max()<1
            force[pairs] = z[pairs]*(g*r/(1-r))[:,None,:]
            f += e.T@force if reduced else force
        return (-1j*f).ravel()

    sol = solve_ivp(rhs,[0,1],initial.ravel(),t_eval=np.arange(41)/40,
                    method='DOP853',rtol=2e-13,atol=2e-16,max_step=.02)
    assert sol.success
    fields = sol.y.reshape(matrix.shape[0],8,-1)
    d = (fields[:,::2]-fields[:,1::2])/(2*eps)
    parent = d if reduced else (e.T@d.reshape(h.shape[0],-1)).reshape(e.shape[1],4,-1)
    return d,parent


def shifts(d):
    power = (abs(d.reshape(len(sites),-1,4,41))**2).sum(1)
    lever = sites@sites[1]/np.linalg.norm(sites[1])
    centroids = np.einsum('i,ijk->jk',lever,power)/power.sum(0)
    return centroids[:2]-centroids[2:]


def compare(h,e,g):
    code = """
    const {rows}=require('./feedback').trace({g:+process.argv[1]})
    console.log(JSON.stringify(rows.map(r=>r.phase)))
    """
    rows = json.loads(subprocess.check_output(['node','-e',code,str(g)],cwd=ROOT))
    full,projected = solve(h,e,g,False,1e-5)
    _,uniform = solve(h,e,g,True,1e-5)
    finite = dict(all=shifts(full),retained=shifts(projected),uniform=shifts(uniform),
                  field=np.linalg.norm(projected[:,:2]-projected[:,2:],axis=0),
                  control=np.linalg.norm(uniform[:,:2]-uniform[:,2:],axis=0),
                  memory=np.linalg.norm(projected[:,2:]-uniform[:,2:],axis=0))
    finite['feedback'] = finite['retained']-finite['uniform']
    for key,expected in finite.items():
        observed = np.array([[p[key] for p in row] for row in rows]).T
        error = abs(observed-expected).max()
        print(f'Finite perturbation vs tangent g={g}, {key}, max discrepancy {error:.3g}')
        tol = 1e-6 if key in ('field','control','memory') else 2e-9
        assert error<tol,(key,error)
    if g==0:
        assert max(finite[k].max() for k in ('field','control')) < 1e-9
    print(f'PASS independent finite probe g={g}, both phases and models')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('This check requires Python assertions.')
    h,e = linear_matrix(),embedding()
    for g in (0,1):
        compare(h,e,g)
