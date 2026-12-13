"""Exact selection rules for the inherited graphs and for the proposed four-face response."""
from itertools import permutations
import sympy as sp
from model import (maps, PE, PT, PY, PD, ports, B, H, R, L, V, O, four_parts, sv, pairs, wc, swap, ns)

def exact(matrix):
    return sp.Matrix(matrix).applyfunc(lambda x: sp.Rational(str(x)))

def simplify(x):
    return x.applyfunc(lambda a: sp.simplify(sp.expand_complex(a)))

def projectors(n, p=PD):
    return [sp.Matrix(b)*p*sp.Matrix(b.T) for b in maps(n)[1]]

def run():
    for p, rank in [(PE,2), (PT,3), (PY,3)]:
        assert p.rank() == rank and p*p == p == p.T
    assert PE*PT == sp.zeros(12) and PY*PD == sp.zeros(12)
    assert (R.col_join(L))*PD == sp.zeros(8,12)
    # Active permutation of labels. The three-cycle fixes address 0, while
    # the four-cycle permutes all addresses transitively.
    w = (-1+sp.I*sp.sqrt(3))/2
    for perm, z, eigen in [((0,2,3,1), [0,1,w,w.conjugate()], w.conjugate()),
                           ((1,3,0,2), [1+sp.I,1-sp.I,-1+sp.I,-1-sp.I], sp.I)]:
        pi = sp.eye(4)[:,list(perm)]
        assert simplify(pi*sp.Matrix(z)-eigen*sp.Matrix(z)) == sp.zeros(4,1)
        cycled = sp.Matrix(12,12,lambda k,l: int(pairs[k]==tuple(perm[a] for a in pairs[l])))
        amp = sp.Matrix([z[i]+3*z[j] for i,j in pairs])
        assert simplify(cycled*amp-eigen*amp)==sp.zeros(12,1)
    h36 = sp.Matrix(H)
    # Check the transposition action on the entire hidden space.
    for a,b in (B,B[::-1]):
        assert h36*sp.Matrix(a)*PD == (sp.Matrix(a)-sp.Matrix(b)*swap)*PD
    # Registered ports and split response transform together, including polar O.
    vi36 = [exact(m) for m in four_parts(36)]
    frame = sp.Matrix(ns["A"])
    # Inversion exchanges A/B, fixes the scalar and negates the polar origin.
    inv = sp.diag(1,*([0]*32),-1,-1,-1)
    for i in range(4):
        left, right = sp.Matrix(ports[i]), sp.Matrix(ports[4+i])
        inv += left*right.T + right*left.T
    assert inv*inv == sp.eye(36) and inv*h36 == h36*inv
    assert all(inv*m == m*inv for m in vi36)
    for perm in permutations(range(4)):
        rotation = frame[list(perm),:].T*frame/4
        U = sp.zeros(36)
        U[0,0] = 1
        U[33:,33:] = rotation
        for s in (0,4):
            for i in range(4):
                old, new = [sp.Matrix(ports[s+k]) for k in (i,perm[i])]
                U += new[:,3]*old[:,3].T
                for j in range(4):
                    if j!=i:
                        U[ns["idx"][s+perm[i],s+perm[j]], ns["idx"][s+i,s+j]]=1
        assert U.T*U == sp.eye(36) and U*h36 == h36*U
        for i in range(4):
            assert U*vi36[i]*U.T == vi36[perm[i]]
            for s in (0,4):
                assert U*sp.Matrix(ports[s+i])*sp.Matrix(wc)==sp.Matrix(ports[s+perm[i]])*sp.Matrix(wc)
    for n, h, link in ((33, exact(sv.H0), exact(sv.V)), (36, h36, sp.Matrix(V))):
        for p in (PE, PT, PD):
            a,b = projectors(n,p)
            q = a+b
            assert q*h == h*q and q*link == link*q
            if n == 36:
                assert h*h*q == 2*h*q
                assert sp.eye(36)[O,:]*q == sp.zeros(4,36)
                for f in ports:
                    assert q*sp.Matrix(f)*sp.Matrix(wc) == sp.zeros(36,1)
        # Equal attribution of a cross term to its two face labels.
        vi = [exact(m) for m in four_parts(n)]
        assert sum(vi, sp.zeros(n)) == link
        # Matched T2 input on both arms. It is a test vector, not a loading solution.
        w = (-1+sp.I*sp.sqrt(3))/2
        z = [0,1,w,w.conjugate()]
        v = sp.Matrix([z[i]+3*z[j] for i,j in pairs])/sp.sqrt(72)
        assert simplify(PY*v-v) == sp.zeros(12,1)
        aa,bb = maps(n)[1]
        x = sp.Matrix(aa+bb)*v/sp.sqrt(2)
        assert simplify(x.H*x)[0] == 1
        a,b = projectors(n)
        assert simplify((a+b)*x) == sp.zeros(n,1)
        ui = [simplify(x.H*m*x)[0]/2 for m in vi]
        assert ui[0]!=ui[1] and ui[1]==ui[2]==ui[3]
        # Unit change of the gain on face zero, relative to the common lateral gain.
        f = vi[0]*x
        out = []
        for p in (PE, PT):
            q = sum(projectors(n,p),sp.zeros(n))
            out.append(simplify(f.H*q*f)[0])
        assert out[0] > 0 and out[1] > 0 and out[0]/out[1] == sp.Rational(8,3)
        print(n,"overlaps",ui,"E and T1 squared source strengths per squared gain difference",out)
    # Single matching port with a zero-sum outer triplet and empty centre.
    j = sp.zeros(12,2)
    j[:3,:] = sp.Matrix([[1,0],[0,1],[-1,-1]])
    for p, frac in [(PE,sp.Rational(1,4)),(PT,sp.Rational(3,8)),(PY,sp.Rational(3,8))]:
        assert j.T*p*j == frac*(j.T*j)
    # Within a tetrahedron a single symmetric signal leaves the S3 stabilizer unbroken.
    # A zero-row, zero-column pattern fixed by every permutation of 1,2,3 must vanish.
    fixed = sp.Matrix(12,3,lambda k,a: int(a==(0 if pairs[k][0]==0 else 1 if pairs[k][1]==0 else 2)))
    assert PD*fixed == sp.zeros(12,3)
    print("All exact identities passed.")

if __name__ == "__main__":
    run()
