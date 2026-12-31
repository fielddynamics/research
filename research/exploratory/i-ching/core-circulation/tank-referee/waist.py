"""Exact obstruction to a DC waist current in the isolated linear corner cell.
Use PYTHONPATH=../../gfd-engine OPENBLAS_NUM_THREADS=1 python -B waist.py"""
from transfer31 import S,W,J,axes
import numpy as np
import sympy as sp
def mat(a):
    assert np.array_equal(a,np.rint(a))
    return sp.Matrix(a.astype(int))
# Coordinates (s, y=U^T q, b=Q q) contain 128, 4 and 6 entries with b
# restricted to the even zero-sum axial plane. The enlarged rational
# operator preserves this physical 134-D subspace. Q is the corner projector.
Q=sp.eye(6)-sp.ones(6)/6-mat(axes@axes.T)/2
W2=mat(2*W)/2
JJ=mat(J)
L=sp.Matrix.vstack(
 sp.Matrix.hstack(mat(S),W2.T,JJ.T*Q),
 sp.Matrix.hstack(W2,sp.diag(-1,1,1,1),sp.zeros(4,6)),
 sp.Matrix.hstack(Q*JJ,sp.zeros(6,4),2*sp.eye(6)))
assert L==L.T and Q*Q==Q
x=sp.Symbol('x')
def minimal(signal):
    row=signal
    rows=row
    for j in range(1,20):
        row=row*L
        rows=rows.col_join(row)
        dep=rows.T.nullspace()
        if dep:
            coeff=dep[0]/dep[0][-1]
            assert coeff.T*rows==sp.zeros(1,L.cols)
            return sp.Poly(sum(c*x**k for k,c in enumerate(coeff)),x)
    raise AssertionError("no minimal relation")
def run():
    # A matrix signal needs a shared minimal polynomial for all its rows.
    def joint(B):
        p=sp.Poly(1,x)
        for i in range(B.rows):
            p=sp.lcm(p,minimal(B[i,:]))
        return p
    T=sp.eye(138)
    scalar=joint(T[128:129,:])
    even=joint(Q*T[132:,:])
    odd=joint(T[129:132,:])
    for name,p in [('scalar',scalar),('even contrast',even),('odd',odd)]:
        print(name, p.degree(), sp.factor(p.as_expr()))
        assert p.is_sqf and p.count_roots(-sp.oo,sp.oo)==p.degree()
    print('even-odd gcd:',sp.gcd(scalar*even,odd))
    assert sp.gcd(scalar*even,odd).degree()==0
    for name,p in [('scalar',scalar),('even contrast',even)]:
        a,b=min(((float(a),float(b)) for a in sp.nroots(p) for b in sp.nroots(odd)),key=lambda ab: abs(ab[0]-ab[1]))
        print(name,'closest pair',a,b,'beat period',2*np.pi/abs(a-b))
if __name__=='__main__':run()
