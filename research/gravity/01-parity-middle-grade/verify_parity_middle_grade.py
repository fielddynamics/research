#!/usr/bin/env python3
"""Does spatial parity act as -1 on exactly the middle grade of the 21
invariant Walsh contrasts?  Exact arithmetic (SymPy rationals / integers).
Labels follow the Proof 35 guide: symmetric H4, corners s_a = H4[a,1:],
order-3 turn about corner 0: 1->2->3->1 on every digit."""
import itertools, random
import sympy as sp

H4 = sp.Matrix([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
s = [sp.Matrix(H4[a,1:]).T for a in range(4)]           # column 3-vectors
I4, P = sp.eye(4), sp.ones(4,4)/4
R = 2*P - I4
sig = {0:0,1:2,2:3,3:1}
n_ok = 0
def check(cond, msg):
    global n_ok
    assert cond, "FAIL: " + msg
    n_ok += 1; print(f"{n_ok:2d}  PASS  {msg}")

X = list(itertools.product(range(4), repeat=3))
idx = {x:i for i,x in enumerate(X)}
kron = lambda *M: sp.kronecker_product(*M)
chi = lambda q: sp.Matrix([H4[q[0],x[0]]*H4[q[1],x[1]]*H4[q[2],x[2]] for x in X])

# --- invariant contrast space V (21 orbit sums), graded by last nonzero digit
orbits, seen = [], set()
for q in X:
    if q == (0,0,0) or q in seen: continue
    o = [q, tuple(sig[d] for d in q)]; o.append(tuple(sig[d] for d in o[1]))
    seen |= set(o); orbits.append(o)
grade = lambda q: max(j for j in range(3) if q[j]) + 1
B = sp.Matrix.hstack(*[chi(o[0])+chi(o[1])+chi(o[2]) for o in orbits])  # 64x21
G = [grade(o[0]) for o in orbits]
check(len(orbits)==21 and [G.count(j) for j in (1,2,3)]==[1,4,16], "21 contrasts, grades 1,4,16")
check(B.T*B == 192*sp.eye(21), "orbit sums orthogonal, norm^2 192")

def on_V(O):
    """Matrix of O on V if O preserves V, else None."""
    M = B.T*O*B/192
    return M if O*B == B*M else None
def grade_traces(M):
    return tuple(sum(M[i,i] for i in range(21) if G[i]==j) for j in (1,2,3))
def report(name, O):
    M = on_V(O)
    if M is None:
        print(f"      {name:42s} does not preserve V"); return None
    diag = M.is_diagonal()
    gt = grade_traces(M)
    print(f"      {name:42s} trace {str(M.trace()):>4}  per grade {gt}  diagonal {diag}")
    return M

# ---------------- T1  barycentric parity is R --------------------------------
lam = lambda r: sp.Matrix([(1 + (s[a].T*r)[0])/4 for a in range(4)])
random.seed(1)
ok = True
for _ in range(20):
    r = sp.Matrix([sp.Rational(random.randint(-9,9),10) for _ in range(3)])
    l = lam(r)
    # recompute by solving sum lam_a (1, s_a) = (1, r) for TetA and for TetB (vertices -s_a)
    A_ = sp.Matrix.hstack(*[sp.Matrix([1]).col_join(s[a]) for a in range(4)])
    Bt = sp.Matrix.hstack(*[sp.Matrix([1]).col_join(-s[a]) for a in range(4)])
    rhs = sp.Matrix([1]).col_join(r)
    ok &= A_.solve(rhs) == l and A_.solve(sp.Matrix([1]).col_join(-r)) == R*l and Bt.solve(rhs) == R*l
check(ok, "T1  lambda_A(-r) = R lambda_A(r) = lambda_B(r): R is parity, and also the TetB reading of the same point")
J = sp.diag(-1,1,1,1)
check(-J*R*J == H4/2, "T1  R is Proof 31's local return (-JRJ = H4/2)")

# ---------------- T2  single-digit contrasts are dipoles --------------------
check(all(H4[q,a] == s[a][q-1] for q in (1,2,3) for a in range(4)),
      "T2  nonconstant rows of H4 are the coordinates x,y,z of the corners (dipole moments)")
check(R*sp.ones(4,1) == sp.ones(4,1) and all(R*H4[q,:].T == -H4[q,:].T for q in (1,2,3)),
      "T2  R fixes the monopole and flips the three dipoles")

# ---------------- candidate operators --------------------------------------
print("\n   Candidate operators on the 21 contrasts")
# C1 global parity read in TetA's frame: R on every digit
M1 = report("C1 global parity, R (x) R (x) R", kron(R,R,R))
check(M1 is not None and M1.trace() == -3 and grade_traces(M1) == (-1, 2, -4),
      "C1  global parity: sign (-1)^(Hamming weight), trace -3, not 13")

# C3 mirror reflections and other label symmetries that normalise the turn
def perm_op(pi):
    O = sp.zeros(64,64)
    for x in X: O[idx[tuple(pi[d] for d in x)], idx[x]] = 1
    return O
results = {}
for perm in itertools.permutations(range(4)):
    pi = dict(enumerate(perm))
    M = on_V(perm_op(pi))
    if M is not None: results[perm] = (M.trace(), grade_traces(M))
for perm,(t,gt) in results.items():
    print(f"      C3 corner relabelling {perm}: trace {t}, per grade {gt}")
check(all(t != 13 for t,_ in results.values()), "C3  no corner relabelling (rotation or mirror) gives trace 13")
check(len(results) == 6, "C3  exactly the 6 relabellings fixing corner 0 preserve V")

# C4 parity at one scale j (finer digits averaged, residual restored)
D = {1: kron(I4-P,P,P), 2: kron(I4,I4-P,P), 3: kron(I4,I4,I4-P)}
Pi = {1: kron(R,P,P) + D[2] + D[3], 2: kron(I4,R,P) + D[3], 3: kron(I4,I4,R)}
for j in (1,2,3):
    check(Pi[j] == sp.eye(64) - 2*D[j], f"C4  scale-{j} parity wiring equals I - 2 D_{j}")
traces = {}
for j in (1,2,3):
    M = report(f"C4 parity at scale {j}", Pi[j]); traces[j] = M.trace()
    check(M.is_diagonal() and all(M[i,i] == (-1 if G[i]==j else 1) for i in range(21)),
          f"C4  scale-{j} parity is -1 exactly on grade {j}")
check(traces == {1:19, 2:13, 3:-11}, "C4  traces 19, 13, -11: only the middle scale gives f(4,-1) = 13")
E = (sp.eye(64) + Pi[2])/2
check(on_V(E).trace() == 17, "C4  even part (I + Pi_2)/2 has trace 17 = f(4,0)")

# ---------------- T4  geometric meaning of Pi_2 -----------------------------
ok = True
for _ in range(10):
    m = sp.Matrix([random.randint(0,9) for _ in X]); m2 = Pi[2]*m
    for a in range(4):
        Ma  = sum(m[idx[(a,b,c)]]  for b in range(4) for c in range(4))
        Ma2 = sum(m2[idx[(a,b,c)]] for b in range(4) for c in range(4))
        dip  = sum(((s[b]/4)*m[idx[(a,b,c)]]  for b in range(4) for c in range(4)), sp.zeros(3,1))
        dip2 = sum(((s[b]/4)*m2[idx[(a,b,c)]] for b in range(4) for c in range(4)), sp.zeros(3,1))
        ok &= Ma == Ma2 and dip2 == -dip
    fine = lambda v: v - kron(I4,I4,P)*v
    ok &= fine(m2) == fine(m)
check(ok, "T4  Pi_2 keeps each child's mass and the finest detail, and point-reflects each child's centre of mass about the child's centre")

# ---------------- C2  doubled Tetrix, both chambers -------------------------
H2 = sp.Matrix([[1,1],[1,-1]])
H8 = kron(H2, H4)                          # rows (f,q), cols (e,a): corner (-1)^e s_a
cnt = {}
for f in itertools.product((0,1), repeat=3):
    qs = [q for q in X if (f,q) != ((0,0,0),(0,0,0))]
    orb = {frozenset([q, tuple(sig[d] for d in q), tuple(sig[sig[d]] for d in q)]) for q in qs}
    cnt[f] = (len(orb), (-1)**sum(f))      # parity multiplies character (f,q) by (-1)^|f|
tot = sum(n for n,_ in cnt.values()); tr = sum(n*e for n,e in cnt.values())
print(f"\n      C2 doubled Tetrix: invariant contrasts per chamber-frequency sector {dict((k,v[0]) for k,v in cnt.items())}")
check(tot == 175 and cnt[(0,0,0)] == (21,1), "C2  512-cell Tetrix: 175 invariant contrasts; TetA-sum sector holds the 21, all parity-even")
check(tr == -1, "C2  global parity on the doubled Tetrix acts by sector, trace -1; it does not single out grade 2")

# ---------------- T7  depth: where does a single-scale flip give f(K,-1)? ----
hits = [(n,j) for n in range(1,7) for j in range(1,n+1)
        if (4**n-1)//3 - 2*4**(j-1) == 13]
check(hits == [(3,2)], "T7  among depths 1-6, only depth 3 scale 2 gives trace 13")
ok = all((q**3-1)//(q-1) - 2*q == q*q - q + 1 for q in range(2,20))
check(ok, "T7  for any q, flipping the middle of grades 1,q,q^2 gives q^2-q+1 = f(q,-1)")

# ---------------- T8  mirrors = Frobenius; their 7 fixed contrasts ----------
# Field labels: digit 2 = omega, 3 = omega^2 (Proof 35 notes). Swapping 2,3 is a -> a^2.
MUL=[[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]; INV={1:1,2:3,3:2}
fm=lambda a,b: MUL[a][b]
def nrm(v):
    for i in (2,1,0):
        if v[i]: return tuple(fm(INV[v[i]],x) for x in v)
Lf=lambda v:(fm(2,v[2]),v[0]^v[2],v[1]^v[2])
v=(1,0,0); cyc=[nrm(v)]
for _ in range(20): v=Lf(v); cyc.append(nrm(v))
pos={p:i for i,p in enumerate(cyc)}
frob=lambda p: nrm(tuple(fm(x,x) for x in p))
fixed=sorted(pos[p] for p in cyc if frob(p)==p)
check(len(fixed)==7 and sorted(grade(p) for p in cyc if frob(p)==p)==[1,2,2,3,3,3,3],
      "T8  a mirror (corners 2<->3) is Frobenius; it fixes 7 contrasts, grades 1+2+4 (a Fano subplane PG(2,2))")
check(fixed==[0,1,2,7,14,15,20] and fixed not in [list(range(r,21,3)) for r in range(3)],
      "T8  that Fano subplane is not one of the three L^3 orbits of Proof 35's cycle")
check(not any(all(pos[frob(nrm(Lf(frob(p))))]==(pos[p]+k)%21 for p in cyc) for k in range(1,21)),
      "T8  Frobenius does not conjugate this Singer cycle to a power of itself")

prod = Pi[1]*Pi[2]*Pi[3]
check(on_V(prod) == -sp.eye(21) and on_V(prod) != on_V(kron(R,R,R)),
      "T9  Pi_1 Pi_2 Pi_3 is -1 on all 21 contrasts, unlike global parity R(x)R(x)R")

print(f"\n{n_ok} checks passed (exact).")
