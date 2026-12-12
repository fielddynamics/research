"""Exact commutator witnesses for loss of signed time-average bias."""
from pathlib import Path
import sys
import json
import numpy as np
import sympy as sp

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-38-facing-ports'))
import verify_ports as ports
from verify_ports import H,P,F,prod,save

if not __debug__:
    raise RuntimeError('Run without -O to check identities.')


def certificate(D):
    # L(X)=HX-XH is self-adjoint for the Frobenius inner product.
    # Solve L(X)=D on the odd powers of L applied to D.
    def L(x):
        return H*x-x*H
    def inner(x,y):
        return sum(x.multiply_elementwise(y))
    power=[D]
    for _ in range(40):
        power.append(L(power[-1]))
    moments=[inner(x,x) for x in power]
    for n in range(1,21):
        G=sp.Matrix(n+1,n+1,lambda i,j:moments[i+j])
        if G.det(method='domain-ge')==0:
            break
    else:
        raise AssertionError('No dependence in Krylov sequence')
    co=G.nullspace()[0]
    assert co[0]!=0
    X=sum((-co[j]*power[2*j-1]/co[0] for j in range(1,n+1)),sp.zeros(36))
    assert X.T==-X and L(X)==D
    return dict(degree=n,coefficients=[str(-v/co[0]) for v in co[1:]],
                frobenius_squared=str(inner(X,X)),bound_constant=float(2*sp.sqrt(inner(X,X))))


def run():
    core=sp.diag(*[-prod(s) for s in ports.S],*([0]*28))
    allports=sum((-prod(s)*f*f.T for s,f in F.items()),sp.zeros(36))
    # The central triangle opposite a missing vertex t has normal -t.
    facets=allports-2*core
    assert H*P==3*P and P.dot(P)==8
    cert={k:certificate(D) for k,D in [('core',core),('ports',allports),('facets',facets)]}
    (HERE/'certificates.json').write_text(json.dumps(cert,indent=2)+'\n')
    print({k:(v['degree'],v['bound_constant']) for k,v in cert.items()})
    Hd=np.array(H,float)
    w,V=np.linalg.eigh(Hd)
    ts=np.linspace(0,200,2001)
    report=[]
    traces=[]
    for lattice in [False,True]:
        for k in ports.kernels:
            case=('network_' if lattice else 'pair_')+k
            y,full=ports.simulate(k,lattice,401)
            init=y[-1].copy()
            psi=full[-1]
            M=ports.system(k,lattice)
            # Remove only the links incident on this receiver.
            active=(M@psi)[36:72]-Hd@init
            work=-2*np.vdot(init,active).real
            cut=psi.copy()
            cut[36:72]=0
            energy_before=np.vdot(psi,M@psi).real
            energy_after=np.vdot(cut,M@cut).real+np.vdot(init,Hd@init).real
            assert abs(energy_after-energy_before-work)<1e-12
            state=(np.exp(-1j*np.outer(ts,w))*(V.T@init))@V.T
            power=np.vdot(init,init).real
            parity0=complex(np.asarray(P,float).flatten()@init)
            a=ports.observables(state)
            assert np.max(abs(a['total']-power))<1e-12
            assert np.max(abs(state[:,:8]@ports.signs-parity0*np.exp(-3j*ts)))<1e-11
            assert max(a['bias'])>0>min(a['bias'])
            # Exact integral for this numerical initial state over the plotted duration.
            e=V.T@init
            delta=w[:,None]-w
            kernel=np.sinc(delta*ts[-1]/(2*np.pi))*np.exp(.5j*delta*ts[-1])
            avg=np.vdot(e,((V.T@np.array(core,float)@V)*kernel)@e).real
            assert abs(avg)<cert['core']['bound_constant']*power/ts[-1]
            report.append(dict(case=case,receiver_norm=float(power),cut_work=float(work),
                               parity=float(a['parity'][0]),bias_at_release=float(a['bias'][0]),
                               min_bias=float(min(a['bias'])),max_bias=float(max(a['bias'])),
                               mean_200=float(avg)))
            if case=='pair_full':
                for j,t in enumerate(ts):
                    traces.append(dict(elapsed=float(t),parity=float(a['parity'][j]),
                                       bias=float(a['bias'][j]),core=float(a['core'][j])))
    save(HERE/'release.csv',report)
    save(HERE/'trace.csv',traces)


if __name__=='__main__':
    run()
