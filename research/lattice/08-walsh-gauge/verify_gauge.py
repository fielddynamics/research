#!/usr/bin/env python3
"""Exact Walsh and oriented octahedron checks. Requires only SymPy."""
from itertools import combinations, product
import sympy as s


def cell():
    # Tetrix edge midpoints in preprint order 01,02,03,23,13,12.
    normals = s.Matrix([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
    pairs = [(0, 1), (0, 2), (0, 3), (2, 3), (1, 3), (1, 2)]
    R = s.Matrix(4, 6, lambda i, j: int(i in pairs[j]))
    v = R.T*normals/2
    faces = normals.col_join(-normals)
    edges = [(i, j) for i, j in combinations(range(6), 2) if v.row(i).dot(v.row(j)) == 0]
    B, D = s.zeros(6, 12), s.zeros(12, 8)
    for k, (i, j) in enumerate(edges):
        B[i, k], B[j, k] = -1, 1
    for k in range(8):
        normal = faces.row(k)
        ids = [j for j in range(6) if v.row(j).dot(normal) == 1]
        a, b, c = (v.row(j) for j in ids)
        if (b-a).cross(c-a).dot(normal) < 0:
            ids.reverse()
        for i, j in zip(ids, ids[1:]+ids[:1]):
            D[edges.index(tuple(sorted((i, j)))), k] = 1 if i < j else -1
    return R, v, faces, edges, B, D


def skew(a, edges):
    A = s.zeros(6)
    for (i, j), t in zip(edges, a):
        A[j, i], A[i, j] = t, -t
    return A


def links(A, edges):
    return s.Matrix([A[j, i] for i, j in edges])


def peierls(edge_values, edges, cosine, sine):
    """Unit pattern entries in {-1,0,1}. Edge i->j has phase +a on H[j,i]."""
    H = 6*s.eye(6)
    for (i, j), k in zip(edges, edge_values):
        if k not in (-1, 0, 1):
            raise ValueError(k)
        H[j, i] = -(cosine if k else 1) - s.I*k*sine
        H[i, j] = H[j, i].conjugate()
    return H


def check(name, a, b):
    err = a-b
    terms = list(err) if isinstance(err, s.MatrixBase) else [err]
    if not all(t == 0 or s.simplify(t) == 0 for t in terms):
        raise AssertionError(f"{name}: {err}")
    check.count += 1
    print(f"{check.count:02d}  PASS  {name}")


check.count = 0


def walsh(normals):
    # Row-major bit pairs first, chamber reordering only after the 64-point read.
    idx = list(product(range(8), repeat=2))
    W = s.Matrix([[s.Rational((-1)**((a & d).bit_count()+(b & c).bit_count()), 8)
                   for c, d in idx] for a, b in idx])
    H4 = s.ones(4, 1).row_join(normals)/2
    W2 = s.Matrix(4, 4, lambda i, j: s.Rational((-1)**((i//2)*(j%2)+(i%2)*(j//2)), 2))
    check("one symplectic digit is exactly H4", W2, H4)
    check("symplectic Walsh involution", W*W, s.eye(64))
    masks = s.zeros(64, 4)
    common = s.zeros(64, 1)
    Q, J, rot = (s.zeros(64) for _ in range(3))
    for n, (a, b) in enumerate(idx):
        word = [2*((a >> k) & 1)+((b >> k) & 1) for k in (2, 1, 0)]
        # No Walsh transform used to define this independent determinant.
        value = normals[word, :].det()/8
        for k in range(4):
            if k not in word:
                masks[n, k] = value
        common[n] = int(a == 0)+int(b == 0)+int(a == b)
        Q[n, n] = int(any(t in (0, 7) for t in (a, b, a ^ b)))
        J[n, 8*b+a] = rot[n, 8*b+(a ^ b)] = 1
    K = masks*s.ones(4, 1)
    check("determinant support is the 24-site complement", s.diag(*[4*t*t for t in K]), s.eye(64)-Q)
    check("each signed face has squared norm 3/2", masks.T*masks, s.eye(4)*3/2)
    check("four signed masks transform by minus H4", W*masks, -masks*H4)
    check("three-cycle even", rot*K, K)
    check("exchange odd", J*K, -K)
    check("common vector invariant", W*common, common)
    check("common contrast orthogonal", common.dot(K), 0)
    check("Walsh image of determinant", W*K, -2*masks[:, 0])
    check("determinant pair Gram matrix", K.row_join(W*K).T*K.row_join(W*K), s.Matrix([[6, -3], [-3, 6]]))
    check("plus eigenvector equal modulus on the complement",
          s.diag(*[4*t*t for t in (K+W*K)]), s.eye(64)-Q)
    # Common-excluded space restricted to the correct 21-dimensional register.
    ident = s.eye(64)
    P = Q + (ident-Q)*(ident+J)/2
    P0 = P-common*common.T/30
    H0 = (ident+rot+rot**2)/3-common*common.T/30
    check("ranks on the contrast register", s.Matrix([H0.rank(), (P0*H0).rank(), (Q*H0).rank()]), s.Matrix([21, 17, 13]))
    constraints = (ident-H0).col_join(P0).col_join(P0*W)
    check("joint kernel dimension", 64-constraints.rank(), 2)
    check("both vectors in joint kernel", constraints*K.row_join(W*K), s.zeros(192, 2))
    t1 = masks[:, 1]+masks[:, 2]
    t2 = masks[:, 0]-masks[:, 3]
    check("Walsh of central shell is negative transition shell", W*t1, -t2)
    check("reverse shell exchange", W*t2, -t1)
    # Remove the two zero rows/columns with bit labels 0 and 7.
    outer = [3, 5, 6, 4, 2, 1]
    return [(2*t.reshape(8, 8))[outer, outer] for t in (t1, t2)]


def verify():
    R, v, S, edges, B, D = cell()
    A1, A2 = walsh(S[:4, :])
    N = s.Matrix([[0, -1, 1], [1, 0, -1], [-1, 1, 0]])
    C, I = s.ones(3)-s.eye(3), s.eye(3)
    X, Z = s.Matrix([[0, 1], [1, 0]]), s.diag(1, -1)
    check("central pattern in midpoint order", A1, s.kronecker_product(X, N))
    check("dual pattern in midpoint order", A2, s.kronecker_product(Z, N))
    a1, a2 = (links(A, edges) for A in (A1, A2))
    U, V = abs(v)/s.sqrt(2), v/s.sqrt(2)
    P = I-s.ones(3)/3
    L = 8*s.eye(6)-R.T*R
    check("zero phase is preprint midpoint Laplacian", L, peierls(a2, edges, 1, 0))
    check("zero edge boundary of every face", B*D, s.zeros(6, 8))
    check("independent transverse fluxes", s.Matrix([12-B.rank(), D.rank()]), s.Matrix([7, 7]))
    check("seven-dimensional free edge spectrum",
          (D*D.T).charpoly().as_expr(), spectrum_polynomial())
    check("both patterns are transverse edge potentials", B*a1.row_join(a2), s.zeros(6, 2))
    check("cavity basis invisible", R*U*P, s.zeros(4, 3))
    check("visible basis normalized corner map", R*V/s.sqrt(2), S[:4, :]/2)
    check("central pattern preserves levels", A1*L-L*A1, s.zeros(6))
    check("dual transfers exactly the two transverse modes", V.T*A2*U*P, N)
    check("dual pattern is a Maxwell eigenvector", D*D.T*a2, 4*a2)
    check("two +3 and six -1 oriented face fluxes", D.T*a2, s.Matrix([3,-1,-1,-1]*2))
    # Classify all co-closed potentials by the seven nonconstant face characters.
    p = s.Matrix(s.symbols("p1 p2 p3", real=True))
    u = s.Matrix(s.symbols("u1 u2 u3", real=True))
    w = s.Symbol("w", real=True)
    G = s.Matrix([[b*c, c*a, a*b] for a, b, c in S.tolist()])
    triple = s.Matrix([a*b*c for a, b, c in S.tolist()])
    basis = S.row_join(G).row_join(triple)
    check("face Walsh character independence", basis.T*basis, 8*s.eye(7))
    check("face eigenvalues by grade", D.T*D*basis, basis*s.diag(2,2,2,4,4,4,6))
    check("central pattern has grades one and three", D.T*a1, (3*triple-S*s.ones(3,1))/2)
    alpha = D*(S*u/2+G*p/4+triple*w/6)
    A = skew(alpha, edges)
    check("all seven fluxes recovered", D.T*alpha, S*u+G*p+triple*w)
    check("full first-order transfer law", V.T*A*U*P, s.diag(*p)*N)
    check("only grade two contributes to squared strength",
          s.trace((V.T*A*U*P).T*(V.T*A*U*P)), 2*p.dot(p))
    check("axial leakage criterion", s.ones(1,3)*V.T*A*U*P, p.T*N)
    # Relate to the unfiltered potential-weighted read in Lattice 07.
    H = D.T*s.diag(*list(abs(B).T*v*p/2))*B.T
    check("negative of the Lattice 07 extra block", V.T*A*U*P, -(G.T/s.sqrt(8))*H*U*P)
    check("full inversion-even link family for grades 1 and 3",
          skew(D*(S*u/2+triple*w/6),edges)*s.kronecker_product(X,I),
          s.kronecker_product(X,I)*skew(D*(S*u/2+triple*w/6),edges))
    # Exact finite-amplitude reductions. c and t stand for cos(theta), sin(theta).
    c, t = s.symbols("c t", real=True)
    H2 = peierls(a2, edges, c, t)
    H1 = peierls(a1, edges, c, t)
    check("finite central phase still preserves the levels", H1*L-L*H1, s.zeros(6))
    check("cavity diagonal", U.T*H2*U*P, (7+c)*P)
    check("visible diagonal", V.T*H2*V*P, (5+c)*P)
    check("exact transition amplitude", V.T*H2*U*P, -s.I*t*N)
    check("spin square", (s.I*N)**2, 3*P)
    Hred = H2-(6+c)*s.eye(6)
    check("squared traceless Hamiltonian", Hred**2*U*P, (1+3*t**2)*U*P)
    check("compact Maxwell nonlinear invariant line",
          D*(D.T*a2).applyfunc(lambda n: s.sin(n*t)), (s.sin(3*t)+s.sin(t))*a2)
    check("Wilson potential per unit link norm",
          sum(1-s.cos(n*t) for n in D.T*a2)/a2.dot(a2), 4*(1-s.cos(t)**3)/3)
    print(f"All {check.count} exact checks passed.")


def spectrum_polynomial():
    x = s.Symbol('lambda')
    return x**5*(x-2)**3*(x-4)**3*(x-6)


if __name__ == "__main__":
    verify()
