"""Reproduce the algebra, full-site evolutions and AME2020 comparisons."""
import json
from itertools import combinations
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.linalg import block_diag, expm
from clock import C, F, P, Q, R, S, angles, embed, face_frame, graph, projectors, scalar
from mass import compare, nuclear

HERE = Path(__file__).resolve().parent
checks = []


def require(label, condition):
    if not condition:
        raise AssertionError(label)
    checks.append(label)


def near(label, actual, expected, tol=2e-11):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=tol, err_msg=label)
    checks.append(label)


def algebra():
    o, e, d, u, v, h, g = sp.symbols("o e d u v h g", real=True)
    H = sp.diag(o, *([e+2*d]*6+[e]*8))
    for j, t in enumerate([u]*6+[v]*8, 1):
        H[0,j] = H[j,0] = t
    for i, f in enumerate(F, 1):
        for j, ff in enumerate(F, 1):
            if f@ff == 0:
                H[i,j] = h
        for j, a in enumerate(S, 7):
            k = j if f@a == 1 else j+4
            H[i,k] = H[k,i] = g
    W = sp.eye(15)[:,7:11] - sp.eye(15)[:,11:]
    V = sp.zeros(15,3)
    V[1:7,:] = sp.Matrix(F.astype(int))
    A = sp.Matrix(S)
    def zero(a):
        return a.applyfunc(sp.expand) == sp.zeros(*a.shape)
    require("odd graph restriction",zero((H-e*sp.eye(15))*W-g*V*A.T))
    require("core restriction",zero((H-e*sp.eye(15))*V-2*d*V-g*W*A))
    require("orthogonal embedding", W.T*V==sp.zeros(4,3) and
            W.T*W==2*sp.eye(4) and V.T*V==2*sp.eye(3))
    require("frame",A.T*A==4*sp.eye(3) and A*A.T==4*sp.eye(4)-sp.ones(4))
    J = sp.diag(-1,1,1,1)
    require("signed Hadamard",-J*(sp.ones(4)-2*sp.eye(4))*J==sp.ones(4,1).row_join(A))
    L = sp.Matrix([[-d,2*g],[2*g,d]])
    require("detuned square",zero(L**2-(4*g*g+d*d)*sp.eye(2)))
    # All possible matched-incidence dark common inputs have opposite signs.
    a, b = sp.symbols("a b")
    m = sp.Matrix([0]*7+[a]*4+[b]*4)
    require("common dark constraint",zero((H-e*sp.eye(15))*m -
            sp.Matrix([4*v]+[2*g]*6+[0]*8)*(a+b)))
    # Exact central/lateral weights, for each location of the central tile.
    for i in range(4):
        axis = A.row(i).T/sp.sqrt(3)
        transverse = (sp.eye(3)-axis*axis.T)*A.T/2
        c = sp.Matrix([1/sp.sqrt(2) if j==i else 1/sp.sqrt(6) for j in range(4)])
        z = sp.Matrix([1/sp.sqrt(2) if j==i else -1/sp.sqrt(6) for j in range(4)])
        B = transverse+axis*z.T
        require(f"weighted null {i}",zero(B*c))
        require(f"weighted metric {i}",zero(B.T*B-sp.eye(4)+c*c.T))
        # Enumerate the equivariant axial and transverse choices.
        valid = []
        for p in (-1,1):
            for q in (-1,1):
                M = p*transverse+q*axis*z.T
                if all(bool(t*s>0) for t,s in zip(M,A.T)):
                    valid.append((p,q))
        require(f"unique incidence signs {i}",valid==[(1,1)])
    z = sp.Symbol("z")
    U = sp.ones(4)/4+z*(sp.eye(4)-sp.ones(4)/4)
    means = []
    for j in range(5):
        terms = [U.extract(I,I).det() for I in combinations(range(4),j)]
        means.append(sum(terms)/len(terms))
    require("principal means",all(sp.expand(means[j]-((4-j)*z**j+
            (j*z**(j-1) if j else 0))/4)==0 for j in range(5)))
    for _ in range(3):
        means = [sp.expand(y-x) for x,y in zip(means,means[1:])]
    require("third differences coincide",all(sp.expand(m-(z-1)**3/4)==0 for m in means))


def local():
    rng = np.random.default_rng(8401)
    W = embed(4)
    V = np.zeros((15,3))
    V[1:7] = F/np.sqrt(2)
    errors = []
    for i in range(16):
        e, u, v, h, o = rng.normal(size=5)
        g = -rng.uniform(.2,2)
        d = 0 if i%2 == 0 else rng.normal()
        H = graph(g*S.T,e,d,o,h,u,v)
        t = np.pi/(-2*g) if d==0 else rng.uniform(.1,5)
        z,k = scalar(t,g,d)
        target = W@(P+z*(np.eye(4)-P)) + k*V@S.T/2
        actual = np.exp(1j*e*t)*expm(-1j*t*H)@W
        errors.append(np.linalg.norm(actual-target))
        near(f"full graph {i}",actual,target)
    for n,m in [(1,0),(2,1),(2,-1),(3,2),(3,0),(4,-3),(7,4)]:
        den = np.sqrt(n*n-m*m)
        H = graph(-S.T,delta=2*m/den)
        near(f"clock {n},{m}",expm(-1j*np.pi*den/2*H)@W,W@R)
    H = graph(-S.T)
    near("scale freedom",expm(-1j*H*np.pi/2),expm(-1j*H*7*(np.pi/14)))
    near("midpoint mean",W.T@expm(-1j*H*np.pi/4)@W,P)
    near("no initial energy shift",W.T@H@W,np.zeros((4,4)))
    near("energy variance",W.T@H@H@W,4*(np.eye(4)-P))
    # Matched chambers do not implement the two-independent-input map.
    A = np.eye(15)[:,7:11]
    require("independent input fails",np.linalg.norm(expm(-1j*H*np.pi/2)@A-A@R)>1)
    return max(errors)


def tree(w,label):
    p0,p1,p2,p3 = projectors(w)
    D = p2-p1
    T = 4*p1+2*p2+p3
    near(label+" static", (7*p3-T)@(T-p3)/8,D)
    near(label+" turn",C@D,D@C)
    near(label+" ranks",[np.trace(Q@(b-a)) for a,b in zip([p0,p1,p2],[p1,p2,p3])],[1,4,16])
    cells = []
    for i,face in enumerate(w.reshape(4,16)):
        frame,G = face_frame(face)
        K = -2*frame@G
        require(f"{label} incidence {i}",np.all(K*np.repeat(S.T,4,axis=1)<0))
        cells.append(graph(K))
    W = block_diag(*([embed(16)]*4))
    H = block_diag(*cells)
    near(label+" coupling metric",W.T@H@H@W,4*D)
    near(label+" dark mean",H@W@(p3-D),0)
    near(label+" vanishing energy",W.T@H@W,0)
    near(label+" spectral powers",np.linalg.matrix_power(H,3)@W,4*H@W)
    # A nonpolynomial probe tests the entire spectral reduction, not only H and H^2.
    vals, vecs = np.linalg.eigh(H)
    compressed = W.T@vecs
    f = lambda x: np.exp(-.7*(x-.3)**2)
    near(label+" spectral function", (compressed*f(vals))@compressed.T,
         f(0)*p3+((f(-2)+f(2))/2-f(0))*D)
    errors = []
    for j in range(5):
        t = j*np.pi/8
        z = np.cos(2*t)
        full = expm(-1j*t*H)@W
        compressed = W.T@full
        missing = full-W@compressed
        target = p3+(z-1)*D
        errors.append(np.linalg.norm(compressed-target))
        near(f"{label} compression {j}",compressed,target)
        near(f"{label} core {j}",missing.conj().T@missing,(1-z*z)*D)
        near(f"{label} trace {j}",np.trace((Q-p0)@compressed),17+4*z)
        near(f"{label} determinant {j}",np.linalg.det(p3+(Q-p0)@(compressed-p3)),z**4)
    return max(errors)


def main():
    algebra()
    near("angular face fractions",angles().reshape(4,4,4).sum(axis=2),
         np.ones((4,4))/24+np.eye(4)/12)
    result = dict(local_error=local(),uniform_error=tree(np.ones(64)/64,"uniform"),
                  weighted_error=tree(angles(),"angle"),oxygen=nuclear(),mae_MeV=compare())
    near("AME oxygen fourth",result["oxygen"]["fourth_keV"],-15213.36635)
    require("windows",result["oxygen"]["paths"]==516)
    scores = result["mae_MeV"]
    require("sample sizes",[r["n"] for r in scores.values()]==[357,303])
    near("Test 82 replication",scores["transfer"]["single_floors"]["uniform+"],
         .2332096035543764)
    for label,score in scores.items():
        require(label+" joint floor",score["sharing"]<score["joint_floor"]<=
                min(score["single_floors"].values()))
    result["checks"] = len(checks)
    (HERE/"results.json").write_text(json.dumps(result,indent=2)+"\n")
    print("\n".join("PASS "+name for name in checks))
    print(len(checks),"checks passed")
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
