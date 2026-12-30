"""Compare a single bond with four open ports on the same hidden turn."""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import numpy as np
import sympy as sp
from scipy.linalg import eigh
from port_spectrum import native, integral, eigenspace
from folded import G, F
from scipy.sparse import block_diag
import subprocess
import json
from pathlib import Path

R2=sp.Rational(713,10368)
ROOT=Path(__file__).resolve().parent


def certify():
    H=integral(native(5,'resolved'))
    assert (H[132:,132:] - block_diag([H[:132,:132]]*4)).nnz==0
    V=eigenspace(5)
    D=V*(V.T*V).inv()*V.T
    # A spanning set of the folded triplet. The final column is a duplicate
    # direction, so the identity tests arbitrary coherent superpositions.
    X=sp.Matrix(G)*(4*sp.eye(4)-sp.ones(4))
    assert D*X==X and X.rank()==3
    Y=sp.zeros(132,4)
    h=sp.Matrix([0,2,-1+sp.sqrt(3)*sp.I,-1-sp.sqrt(3)*sp.I])
    x=X*h
    shares=[]
    for k in range(1,5):
        T=sp.Matrix(H[132*k:132*(k+1),:132].toarray())/36
        Y+=D*T.T*D*T*X
        shares.append(sp.simplify((D*T*x).norm()**2/(x.norm()**2*R2)))
    assert Y==R2*X
    assert shares==[sp.Rational(33,5704)]+[sp.Rational(5671,17112)]*3
    print('PASS all three contrasts, resonant rate squared', R2, 'weak peak power shares',shares)


def compare():
    zeta=np.exp(2j*np.pi/3)
    x=F @ np.array([0,1,zeta,zeta*zeta])/np.sqrt(3)
    for k in [1,.25,.1,.025]:
        H=native(5,'resolved',k)
        E,V=eigh(H.toarray())
        t=np.pi/(2*k*np.sqrt(float(R2)))
        predicted=V@(np.exp(-1j*t*E)*(V[:132].T@x))
        driver="""
        const {Engine}=require('./engine')
        const e=new Engine({count:5,kappa:+process.argv[1],seed:'helix'})
        e.step(+process.argv[2])
        console.log(JSON.stringify([[...e.x],[...e.y]]))
        """
        a,b=json.loads(subprocess.check_output(['node','-e',driver,str(k),str(t)],cwd=ROOT))
        err=np.linalg.norm(predicted-np.array(a)-1j*np.array(b))
        assert err<1e-9
        power=(abs(predicted)**2).reshape(5,132).sum(1)
        assert np.ptp(power[2:])<1e-11 and power[1:].sum()>.61
        if k==.025:
            assert power[0]<.00051
        print(f'κ={k:.3f} t={t:.6f} received {sum(power[1:]):.9f} port 0 {power[1]:.9f} other each {power[2]:.9f} error {err:.3g}')


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    certify()
    compare()
