"""Static response over *all* pair gradients orthogonal to a common phase."""
import numpy as np
from scipy.linalg import solve, eigh
from invariant16 import u, b, tangent, H, L, B0, D

# The complement is fixed in the physical-site Bloch convention. Gradients
# spanning additional cells can have an O(k) component along u, treated in
# GEOMETRY.md. No gradient is inferred from the projected response.
P = np.eye(len(u))-np.outer(u,u)
G = solve(B0+np.outer(u,u), P, assume_a='pos')
assert np.linalg.norm(G@B0-P)<1e-11


def norm(m):
    return np.linalg.norm(m,ord=2)


def audit():
    assert eigh(B0,eigvals_only=True)[1]>.5
    assert eigh(B0+D,eigvals_only=True)[0]>.01
    for ray in ([1,0,0],[1,1,1],[1,2,3],[3,-2,1]):
        n=ray/np.linalg.norm(ray)
        v=G@(np.einsum('i,ijk->jk',n,tangent)@u)
        limit=G+np.outer(v,v)/b
        print('ray',ray,'projected limit norm',norm(limit))
        errors=[]
        for k in (.04,.02,.01,.005):
            B=H(1,k*n)+L
            # Compare the full matrix on the fixed complement with its
            # predicted finite limit, including the rank-one correction.
            inv=solve(B,np.eye(len(u)),assume_a='pos')
            restricted=P@inv@P
            err=norm(restricted-limit)
            errors.append(err)
            coefficient=k*k*(u@inv@u).real
            print('k, projected norm, error, phase control',k,norm(restricted),err,coefficient)
            assert norm(k*k*inv-np.outer(u,u)/b)<10*k
        assert errors[-1]<.015 and errors[-1]<.15*errors[0]
        assert abs(coefficient*b-1)<2e-5
    print('PASS bounded projected inverse and singular phase control')


if __name__=='__main__':
    audit()
