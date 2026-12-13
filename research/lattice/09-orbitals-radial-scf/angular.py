"""Exact orbital reconstruction from the Lattice 07 incidences and polynomial tests."""
from itertools import combinations, product, permutations
from functools import lru_cache
import sympy as s

x,y,z = xyz = s.symbols("x y z", real=True)
e = s.eye(3)
E = (s.Matrix([1,-1,0])/s.sqrt(2)).row_join(s.Matrix([-1,-1,2])/s.sqrt(6))
N = s.Matrix([[0,-1,1],[1,0,-1],[-1,1,0]])
S = s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])


def require(a, b, name):
    err = a-b
    it = err if isinstance(err,s.MatrixBase) else [err]
    if not all(t == 0 or s.simplify(t)==0 for t in it):
        raise AssertionError((name,err))
    require.n += 1
    print(f"{require.n:02d} PASS  {name}")


require.n = 0


def build_graph():
    nodes = e.col_join(-e)
    faces = S.col_join(-S)
    edges = [(i,j) for i,j in combinations(range(6),2) if nodes.row(i).dot(nodes.row(j))==0]
    L,D = s.zeros(6,12),s.zeros(12,8)
    for k,(i,j) in enumerate(edges):
        L[i,k],L[j,k] = -1,1
    for k in range(8):
        normal = faces.row(k)
        ids = [j for j in range(6) if nodes.row(j).dot(normal)==1]
        a,b,c = (nodes.row(j) for j in ids)
        if (b-a).cross(c-a).dot(normal)<0:
            ids.reverse()
        for i,j in zip(ids,ids[1:]+ids[:1]):
            D[edges.index(tuple(sorted((i,j)))),k]=1 if i<j else -1
    F = faces/s.sqrt(8)
    G = s.Matrix([[j*k,i*k,i*j] for i,j,k in faces.tolist()])/s.sqrt(8)
    U, Ue = nodes/s.sqrt(2),abs(nodes)/s.sqrt(2)
    H = D.T*s.diag(*list(abs(L).T*nodes*s.Matrix(xyz)/2))*L.T
    return L,D,U,Ue,F,G,H


@lru_cache(None)
def sphere(poly):
    """Normalized spherical mean of a polynomial by double factorials."""
    ans = 0
    for powers,k in s.Poly(poly,*xyz).terms():
        if any(i%2 for i in powers):
            continue
        ans += k*s.prod(s.factorial2(i-1) for i in powers)/s.factorial2(sum(powers)+1)
    return s.expand(ans)


def basis():
    r2 = x*x+y*y+z*z
    sets = [[s.S.One],list(xyz),list(s.Matrix([[x*x,y*y,z*z]])*E)+[y*z,z*x,x*y],
            [x*y*z]+[i*(5*i*i-3*r2) for i in xyz]+[x*(y*y-z*z),y*(z*z-x*x),z*(x*x-y*y)]]
    return [[f/s.sqrt(sphere(f*f)) for f in shell] for shell in sets]


def rotation(f,k):
    i,j = xyz[(k+1)%3], xyz[(k+2)%3]
    return -s.I*(i*s.diff(f,j)-j*s.diff(f,i))


def graph_d(k, gain, sign):
    off = -s.diag(*e[:,k])*N*E*gain
    return s.zeros(2).row_join(-off.T).col_join(off.row_join(sign*e[:,k].hat()))


def gram(a,b):
    return s.Matrix([[sphere(f*g) for g in b] for f in a])


def samples(functions,points):
    return s.Matrix([[f.subs(dict(zip(xyz,r))) for f in functions] for r in points])


@lru_cache(None)
def shell_strengths():
    harmonics = basis()
    # Sum over magnetic components of a closed subshell for one field direction.
    return {(i,j):s.trace((a:=gram([z*f for f in fi],fj))*a.T)
            for i,fi in enumerate(harmonics) for j,fj in enumerate(harmonics) if abs(i-j)==1}


def verify():
    L,D,U,Ue,F,G,H = build_graph()
    axis = s.Matrix(xyz)
    X,B = s.simplify(F.T*H*U),s.simplify(G.T*H*Ue)
    require(L*D,s.zeros(6,8),"face boundaries close")
    require(X,axis.hat(),"p block from incidence")
    require(B,-s.diag(*xyz)*N,"eg to t2g block from incidence")
    require(H,F*X*U.T+G*B*Ue.T,"complete unfiltered map")
    hybrid = (s.ones(6,1)/s.sqrt(6)).row_join(U).row_join(Ue*E)
    require(hybrid.T*hybrid,s.eye(6),"octahedral hybrid basis")
    R=(s.ones(4,6)+S*(U*s.sqrt(2)).T)/2
    require((8*s.eye(6)-R.T*R)*hybrid,hybrid*s.diag(2,6,6,6,8,8),"midpoint energies")
    tetra = s.ones(4,1).row_join(S)/2
    require(tetra.T*tetra,s.eye(4),"tetrahedral hybrid basis")
    a,b = s.symbols("a b",real=True)
    A = [graph_d(k,a,b) for k in range(3)]
    defects = A[0]*A[1]-A[1]*A[0]-A[2]
    polynomials = list(set(s.factor(t) for t in defects if t!=0))
    roots = s.solve(polynomials,(a,b))
    if set(roots)!={(0,0),(0,1),(s.sqrt(2),-1),(-s.sqrt(2),-1)}:
        raise AssertionError(roots)
    print("Lie closure roots (gain, sign)",roots)
    # Do not impose cubic symmetry on the two unknown skew diagonal blocks.
    # For nonzero cross gain divide the lower-left commutator by that gain.
    unknown = s.symbols("d0:3 t0:9")
    dd = [s.Matrix([[0,-t],[t,0]]) for t in unknown[:3]]
    tt = [s.Matrix(unknown[3+3*k:6+3*k]).hat() for k in range(3)]
    bb = [-s.diag(*e[:,k])*N*E for k in range(3)]
    system = []
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        system.extend(list(tt[i]*bb[j]-tt[j]*bb[i]+bb[i]*dd[j]-bb[j]*dd[i]-bb[k]))
    coeff,rhs = s.linear_eq_to_matrix(system,unknown)
    require(coeff.rank(),12,"cross commutators fix all 12 unknown skew entries")
    require(coeff*s.Matrix([0]*3+list(-e)),rhs,"unique zero Eg and negative spin-one T2g blocks")
    orb = basis()
    allf = sum(orb,[])
    require(gram(allf,allf),s.eye(16),"continuum spherical orthonormality through f")
    for l,fs in enumerate(orb):
        Js = [gram(fs,[rotation(f,k) for f in fs]) for k in range(3)]
        for k in range(3):
            j,h=(k+1)%3,(k+2)%3
            require(Js[j]*Js[h]-Js[h]*Js[j],s.I*Js[k],f"l={l} commutator axis {k}")
            if l == 1:
                require(Js[k],s.I*X.diff(xyz[k]),"p angular momentum")
            if l == 2:
                require(Js[k],s.I*graph_d(k,s.sqrt(2),-1),"d angular momentum with t2g completion")
        require(sum((m*m for m in Js),s.zeros(2*l+1)),l*(l+1)*s.eye(2*l+1),f"l={l} Casimir")
        pauli = (s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1))
        so = sum((s.kronecker_product(j,p)/2 for j,p in zip(Js,pauli)),s.zeros(4*l+2))
        if l:
            if so.eigenvals() != {s.Rational(l,2):2*l+2,-s.Rational(l+1,2):2*l}:
                raise AssertionError("spin orbit spectrum")
            print("spin-orbit spectrum",l,so.eigenvals())
    # Polar site samples, with the orientation twist of physical face cochains removed.
    pts = (U*s.sqrt(2)).tolist() + (F*s.sqrt(s.Rational(8,3))).tolist()
    M = samples(allf,pts)
    require(M.rank(),13,"14 directions see only 13 of the 16 harmonics")
    require(M[:,-3:],s.zeros(14,3),"all three T2u cubics invisible")
    require(s.Matrix([rotation(x*y*z,k) for k in range(3)]),
            -s.I*s.Matrix([x*(y*y-z*z),y*(z*z-x*x),z*(x*x-y*y)]),"rotating xyz leaves the sampled subspace")
    pts += [[s.Integer(j)/s.sqrt(2) for j in a] for a in product((-1,0,1),repeat=3) if a.count(0)==1]
    M = samples(allf,pts)
    weights = s.diag(*([s.Rational(1,21)]*6+[s.Rational(9,280)]*8+[s.Rational(4,105)]*12))
    require(M.T*weights*M,s.eye(16),"26-point shell Gram identity")
    for k in range(3):
        require(M.T*weights*s.diag(*[p[k] for p in pts])*M,gram(allf,[xyz[k]*f for f in allf]),
                f"full dipole matrix axis {k}")
    for (l,j),val in shell_strengths().items():
        require(val,s.Rational(max(l,j),3),f"dipole strength {l} to {j}")
    vec = s.diag(*xyz)
    require((s.sqrt(2)*B*E).T*(s.sqrt(2)*B*E),2*E.T*N.T*vec**2*N*E,"orbital mixing tensor")
    for j,target in enumerate(([1,1,4],[3,3,0])):
        req = [sum(t*t for t in s.sqrt(2)*B.diff(axis)*E[:,j]) for axis in xyz]
        require(s.Matrix(req),s.Matrix(target),"squared orbital couplings on real Eg basis")
    # Degree eight is beyond the exactness of the 26-node rule.
    cubic = x**4+y**4+z**4-s.Rational(3,5)
    exact = gram(orb[2],[cubic*g for g in orb[2]])
    require(105*exact,s.diag(12,12,-8,-8,-8),"quartic crystal-field angular matrix")
    screen = samples(orb[2],pts)
    require(screen.T*weights*samples([cubic*g for g in orb[2]],pts),9*exact/4,
            "26-point quadrature overstates the d gap by factor 9/4")
    # Classical degree-nine, 38-node Lebedev rule. Use squared coordinates to
    # evaluate even monomials without any numerical approximations.
    a2 = (1-1/s.sqrt(3))/2
    for i,j,k in product(range(5),repeat=3):
        if i+j+k>4:
            continue
        value = 0
        for pt,w,mult in [((1,0,0),s.Rational(1,105),2),
                          ((s.S.One/3,)*3,s.Rational(9,280),8),
                          ((a2,1-a2,0),s.Rational(1,35),4)]:
            value += w*mult*sum(m**i*n**j*r**k for m,n,r in set(permutations(pt)))
        if s.simplify(value-sphere(x**(2*i)*y**(2*j)*z**(2*k))) != 0:
            raise AssertionError((i,j,k))
    print("PASS  all 35 even moments through degree 8 on 38 nodes, odd moments by reflection")
    # Lattice 07 finite-amplitude diagonal vacuum and its Hessian.
    r,t = s.symbols("r t",positive=True)
    L0 = lambda q:q-s.log(1+q)
    radial = r**2/2-L0(r)-L0(t*r)
    require(s.diff(radial,r),r*(1-1/(1+r)-t*t/(1+t*r)),"diagonal stationarity")
    h=r**2
    delta=s.symbols("delta",real=True)
    split=-(L0(t*s.sqrt(h+delta))+L0(t*s.sqrt(h-delta)))/2
    require(2*r*r*s.diff(split,delta,2).subs(delta,0),t**3*r/(2*(1+t*r)**2),"tangent stiffness")
    require(s.diff(radial,r,2).subs({r:1,t:1}),s.Rational(1,2),"parallel stiffness at full gain")
    # Uniform density limits of the proposed correlation per particle.
    # Set n=u^6 to keep both the Fermi energy and plasma frequency algebraic.
    u,h = s.symbols("u h", positive=True)
    f = (3*s.pi**2)**s.Rational(2,3)*u**4/2
    p = 4*s.pi*u**6*h
    om = s.sqrt(f*f+p)
    ec = -p**2/(4*om*(om+f)**2)
    require(s.limit(ec,u,s.oo),-8*h*h/(9*s.pi**2),"KL high-density saturation")
    require(s.limit(ec/u**3,u,0),-s.sqrt(s.pi*h)/2,"KL dilute square-root limit")
    print("Exact comparisons:", require.n)


if __name__ == "__main__":
    verify()
