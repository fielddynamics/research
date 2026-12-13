"""Run the end-to-end diagnostics. Run test_unity.py separately for controls."""
import json
import numpy as np
from response import (weights, levels, ONES, Q, HERE, Echo, response, isolated,
                      recover, gradient, spectral, return_map, carrier_values, sv,
                      physical_echo, tree_frame)
from balance import compare, cluster_packing


def period_phase(g):
    # Reference rephased after 4 turns, observation time also varies with g.
    return -8*np.pi*(sv.branch(g)['omega']-1)/g


def slope(e):
    return 8*np.pi*e.delta/(e.n*e.g**2)


def measure():
    rng=np.random.default_rng(831)
    w=weights()
    p=levels(w)
    dc=p[0]
    target=p[2]-p[1]
    I=np.eye(64)
    x=rng.lognormal(size=64)
    idx=rng.permutation(64)
    reports={}
    for regime in (0,1):
        K=response(ONES,w,regime=regime)
        select,eig=spectral(K,w)
        variable=response(x,w,regime=regime)
        recovered,projs=recover(variable[np.ix_(idx,idx)])
        reports[['exterior','bound'][regime]]=dict(
            eigenvalues=eig.tolist(),selector_error=float(np.linalg.norm(select-target)),
            recovery_error=float(max(np.linalg.norm(h[np.ix_(idx,idx)]-q)
                                     for h,q in zip(p,projs))),
            weight_error=float(np.max(abs(recovered-w[idx]))))
    K=isolated(x,w)
    U,eigenvalues=spectral(K,w)
    select=Q@U
    reports['bound_two_load']=dict(
        eigenvalues=eigenvalues.tolist(),rank=int(np.linalg.matrix_rank(select,tol=1e-9)),
        slope_error=float(np.linalg.norm(gradient(4*x,w)/2-gradient(x,w)-K@x)),
        selector_error=float(np.linalg.norm(U-target)))
    e=Echo()
    step=carrier_values(e)
    forward=return_map(w,step)
    theory=I-2*U
    test=Q@(rng.normal(size=64)+1j*rng.normal(size=64))
    test-=dc@test
    test/=np.linalg.norm(test*np.sqrt(w))
    y,cells=physical_echo(test,w)
    dt=1e-5
    ds=(period_phase(e.g+dt)-period_phase(e.g-dt))/(2*dt)
    reports['return']=dict(
        bright_matrix_error=float(np.linalg.norm(step+np.eye(3))),
        global_matrix_error=float(np.linalg.norm(forward-theory)),
        direct_nonlinear_error=float(np.linalg.norm(np.sqrt(w)*(y-theory@test))),
        evolved_cells=cells, phase_slope=float(slope(e)),finite_difference=float(ds),
        traces=[float(np.trace(Q@(I-dc+(s-1)*U))) for s in [1,0,-1]])
    reports['alpha_minima']=cluster_packing()
    reports['determinant']=compare()
    return reports


if __name__=='__main__':
    output=json.dumps(measure(),indent=2)+'\n'
    (HERE/'results.json').write_text(output)
    print(output)
