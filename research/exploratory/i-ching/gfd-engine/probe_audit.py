"""Check the Field Lab finite probe against an independent tangent equation."""
from itertools import permutations
import subprocess
import json
from interface_audit import A, ROOT, addresses, overlap, sections
from reference.gfd64.model import full, contacts
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp

# Build the cluster from its coordinates. Recover ports by displacement.
sites = np.vstack([np.zeros(3,dtype=int), A, *[s-t for s,t in permutations(A,2)]])
n = 132*len(sites)
pairs = np.vstack([contacts+132*i+c for i in range(17) for c in [0,64]])


def linear_matrix():
    h = sparse.kron(sparse.eye(17),full(),format='lil')
    edges = 0
    for a,s in enumerate(sites):
        for p,v in enumerate(A):
            for b in np.where((sites == s+v).all(axis=1))[0]:
                w = -overlap(sections(p))/9
                src,dst = 132*a+addresses(p,0),132*b+addresses(p,1)
                h[np.ix_(src,dst)] = w
                h[np.ix_(dst,src)] = w.T
                edges += 1
    assert edges==16
    return h.tocsr()


def tangent(h,source):
    # Propagate the unperturbed source z and its exact two real-linear
    # directional derivatives w simultaneously. No finite probe here.
    def rhs(_,flat):
        z = flat.reshape(n,3)
        f = h@z
        a = z[pairs]
        base = a[:,:,0]
        r = np.linalg.norm(base,axis=1)/np.sqrt(2)
        assert r.max()<1
        force = a*(r/(1-r))[:,None,None]
        dr = (base.conj()[:,:,None]*a[:,:,1:]).real.mean(axis=1)
        dr /= np.where(r,r,1)[:,None]
        force[:,:,1:] += base[:,:,None]*(dr/(1-r[:,None])**2)[:,None,:]
        f[pairs] += force
        return (-1j*f).ravel()

    initial = np.zeros((n,3),complex)
    initial[source*132+128,0] = 1
    initial[128,1:] = [1,1j]
    # Derive acceleration numerically from the independent centroid, as a
    # check on the engine's analytic second-time derivative.
    dt = .00125
    times = np.arange(803)*dt
    sol = solve_ivp(rhs,[0,times[-1]],initial.ravel(),t_eval=times,
                    method='DOP853',rtol=2e-13,atol=2e-16,max_step=.015)
    assert sol.success
    y = sol.y.reshape(17,132,3,-1)
    w = (abs(y[:,:,1:,:])**2).sum(axis=1)
    lever = sites@sites[source]/np.linalg.norm(sites[source])
    # The control with no source has zero directional centroid by symmetry.
    c = (w*lever[:,None,None]).sum(0)/w.sum(0)
    steps = np.arange(20,801,20)
    a = sum(k*c[:,steps+j] for j,k in enumerate([-1,16,-30,16,-1],-2))/(12*dt*dt)
    return c[:,steps],a


def check(h,source):
    c,a = tangent(h,source)
    code = """
    const p=require('./probe')
    console.log(JSON.stringify([false,true].map(quadrature=>
      p.trace({source:+process.argv[1],quadrature}).rows.slice(1))))
    """
    measured = json.loads(subprocess.check_output(['node','-e',code,str(source)],cwd=ROOT))
    def compare(key,ideal,tolerance):
        observed = np.array([[r[key] for r in row] for row in measured])
        err = abs(observed-ideal).max()
        assert err<tolerance,(key,err,tolerance)
        print(f'PASS source {source}, finite {key} vs tangent, max abs. discrepancy {err:.3g}')
    compare('shift',c,1e-9)
    compare('accel',a,5e-8)
    print(f'Infinitesimal t=1, source {source}, in-phase / quadrature: shift {c[:,-1]}, acceleration {a[:,-1]}')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('This check requires Python assertions.')
    h = linear_matrix()
    for source in [1,5]:
        check(h,source)
