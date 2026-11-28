"""Initial algebra for EM01–EM12. No target physical outcome is asserted.
Exact identities are checked symbolically, and illustrative model calculations
are recorded (including discrepancies) without requiring agreement with nature.
Run from any directory: python verify_algebra.py. Requires NumPy and SymPy.
"""
from itertools import combinations, product
from pathlib import Path
import json
import numpy as np
import sympy as sp
from native_h36 import native

RESULTS = {}


def record(task, **values):
    """Record JSON-safe results with their task ID."""
    RESULTS[task] = values
    print(task, json.dumps(values, ensure_ascii=False))


def em01():
    """Compare oriented Clifford generators with unsigned address adjacency."""
    eye = sp.eye(8)
    X, L = [], []
    for i in range(3):
        x = sp.zeros(8); l = sp.zeros(8)
        for a in range(8):
            x[a ^ (1 << i), a] = 1
            l[a ^ (1 << i), a] = (-1)**((a & ((1 << i)-1)).bit_count())
        X.append(x); L.append(l)
    for i,j in combinations(range(3),2):
        assert X[i]*X[j] == X[j]*X[i]
        assert L[i]*L[j] == -L[j]*L[i]
        assert X[i]*X[j]*X[i]*X[j] == eye
        assert L[i]*L[j]*L[i]*L[j] == -eye
    k=sp.symbols('k0:3'); D=sum((k[i]*L[i] for i in range(3)),sp.zeros(8))
    assert sp.simplify(D*D-sum(v*v for v in k)*eye)==sp.zeros(8)
    assert (L[0]*L[1]*L[2])**2 == -eye
    assert (X[0]*X[1]*X[2])**2 == eye
    record('EM01',unsigned_spectrum={str(k):v for k,v in sum(X,sp.zeros(8)).eigenvals().items()},signed_spectrum={str(k):v for k,v in sum(L,sp.zeros(8)).eigenvals().items()},face_holonomy_unsigned=1,face_holonomy_signed=-1)


def em02():
    """Check the constitutive energy balance by independent differentiation."""
    Z,Zt,E,Et,B,Bt,J=sp.symbols('Z Zt E Et B Bt J',real=True)
    # In 1D E_x and B_y; Faraday B_t=-E_x,z; Ampere -B_y,z times Z
    # (constant spatial Z at this point) = Z E_t+Z_t E+J.
    # General spatial gradients of Z are already included in S_z.
    udot=Zt*(E**2+B**2)/2+Z*(E*Et+B*Bt)
    sdiv=-Z*B*Bt-E*(Z*Et+Zt*E+J)
    assert sp.expand(udot+sdiv+J*E-Zt*(B**2-E**2)/2)==0
    z1,z2=sp.symbols('Z1 Z2',positive=True); r,t=sp.symbols('r t')
    sol=sp.solve([1+r-t,z1*(1-r)-z2*t],[r,t]); assert sp.simplify(sol[r]-(z1-z2)/(z1+z2))==0
    record('EM02',energy_exchange='Zdot*(B^2-E^2)/2',reflection_amplitude=str(sol[r]),transmitted_power='4 Z1 Z2/(Z1+Z2)^2')


def em03():
    """Derive the polynomial circle and Berry connection for the two-angle spinor."""
    x=sp.symbols('x',positive=True); theta,phi=sp.symbols('theta phi',real=True)
    w=(sp.sqrt(x)+sp.I)**2/(1+x); mu=x/(1+x)
    assert sp.simplify(w*sp.conjugate(w))==1
    assert sp.simplify(sp.re(17+4*w)-(13+8*mu))==0
    assert sp.simplify(x*sp.diff(2*sp.atan(1/sp.sqrt(x)),x)+sp.sqrt(x)/(1+x))==0
    z=sp.Matrix([sp.cos(theta/2),sp.exp(sp.I*phi)*sp.sin(theta/2)])
    conn=sp.simplify((-sp.I*z.conjugate().T*z.diff(phi))[0]); curv=sp.simplify(sp.diff(conn,theta))
    assert sp.simplify(conn-sp.sin(theta/2)**2)==0
    assert sp.simplify(curv-sp.sin(theta)/2)==0
    record('EM03',circle=str(sp.expand(w)),berry_phi=str(conn),curvature_theta_phi=str(curv),sphere_flux=str(sp.integrate(curv,(theta,0,sp.pi))*2*sp.pi))


def em04():
    """Exact parity decomposition and dephased charge for the inherited H36.

    A common eigenvalue is not enough: inspect the full degenerate subspace.
    The commutator rank and projector transition amplitudes are observations.
    """
    h,*_=native(); H=sp.Matrix(h); I=sp.eye(36)
    Q=sp.diag(0,*([-1]*16),*([1]*16),0,0,0); P=sp.zeros(36);P[0,0]=1
    for i in range(33,36):P[i,i]=-1
    for i in range(1,17):P[i,i+16]=P[i+16,i]=1
    assert P*P==I and P*H==H*P and P*Q*P==-Q
    l=sp.symbols('l'); polys=[]; dims=[]
    for sign in (1,-1):
        basis=sp.Matrix.hstack(*(P-sign*I).nullspace());dims.append(basis.cols)
        reduced=(basis.T*basis).inv()*basis.T*H*basis
        polys.append(sp.factor(reduced.charpoly(l).as_expr()))
    gcd=sp.factor(sp.gcd(*polys)); assert gcd==l**2*(l-2)**2
    shared=[]
    for e in (0,2):
        B=sp.Matrix.hstack(*(H-e*I).nullspace()); gram=B.T*Q*B
        assert gram==sp.zeros(B.cols)
        shared.append({'energy':e,'dimension':B.cols,'Q_compression':'zero (exact)'})
    # The two shared eigenspaces form five exact exchange doublets.
    B0=sp.Matrix.hstack(*H.nullspace())
    assert (H-2*I)*Q*B0==sp.zeros(36,B0.cols)
    assert Q**2*B0==B0
    assert (Q*B0).T*(Q*B0)==B0.T*B0
    # All remaining eigenspaces carry one parity; Q vanishes on each.
    # Explore off-diagonal transition blocks numerically, not individual degenerate eigenvectors.
    vals,U=np.linalg.eigh(h.astype(float)); groups=np.split(np.arange(36),np.flatnonzero(np.diff(vals)>1e-8)+1)
    q=np.array(Q,dtype=float); strengths=[]; qbar=np.zeros((36,36))
    for i,g in enumerate(groups):
        Ug=U[:,g]; Pg=Ug@Ug.T; qbar+=Pg@q@Pg
        for f in groups[i+1:]:
            Uf=U[:,f]; amp=float(np.linalg.norm(Ug.T@q@Uf,'fro'))
            if amp>1e-9:strengths.append({'energy_from':float(vals[g[0]]),'energy_to':float(vals[f[0]]),'frequency':float(vals[f[0]]-vals[g[0]]),'frobenius_strength':amp})
    strengths.sort(key=lambda p:p['frobenius_strength'],reverse=True)
    assert np.linalg.norm(qbar)<1e-10
    record('EM04',parity_dimensions=dims,characteristic_polynomials=list(map(str,polys)),gcd=str(gcd),shared_eigenspaces=shared,commutator_rank=int((H*Q-Q*H).rank()),dephased_Q_frobenius=float(np.linalg.norm(qbar)),odd_conserved_hermitian_dimension=24,exact_exchange_doublets=5,doublet_oscillation="cos(2t) for normalized equal superposition",transition_blocks=strengths)


def cubical_cells(d):
    for axes in combinations(range(3),d):
        fixed=[i for i in range(3) if i not in axes]
        for bits in product((0,1),repeat=len(fixed)):
            origin=[0]*3
            for i,b in zip(fixed,bits):origin[i]=b
            yield tuple(origin),axes


def incidence(d):
    low=list(cubical_cells(d)); high=list(cubical_cells(d+1)); B=sp.zeros(len(high),len(low))
    for row,(origin,axes) in enumerate(high):
        for j,i in enumerate(axes):
            remaining=tuple(a for a in axes if a!=i); up=list(origin);up[i]=1
            B[row,low.index((tuple(up),remaining))]+=(-1)**j
            B[row,low.index((origin,remaining))]-=(-1)**j
    return B


def em05():
    """Build actual oriented cube boundary maps and check gauge continuity."""
    B0,B1,B2=[incidence(d) for d in range(3)]
    assert B1*B0==sp.zeros(6,8) and B2*B1==sp.zeros(1,12)
    rng=np.random.default_rng(42); p=rng.normal(size=8)+1j*rng.normal(size=8); chi=rng.normal(size=8)
    H=np.zeros((8,8),complex)
    for i,j in combinations(range(8),2):
        if (i^j).bit_count()==1:H[i,j]=-np.exp(1j*rng.normal());H[j,i]=H[i,j].conjugate()
    D=np.diag(np.exp(1j*chi)); p2=D@p; H2=D@H@D.conj().T
    def curr(H,p):return -2*np.imag(p.conj()[:,None]*H*p[None,:])
    np.testing.assert_allclose(curr(H,p),curr(H2,p2),atol=1e-12)
    dn=2*np.real(p.conj()*(-1j*H@p));np.testing.assert_allclose(dn,-curr(H,p).sum(axis=1),atol=1e-12)
    record('EM05',incidence_ranks=[int(B.rank()) for B in (B0,B1,B2)],gauge_reduced_edge_dimension=12-int(B0.rank()),gauge_current_error=float(np.max(abs(curr(H,p)-curr(H2,p2)))),continuity_error=float(np.max(abs(dn+curr(H,p).sum(axis=1)))))


def em06():
    """Observe phase selection of the inherited normalized tetrahedral basis."""
    _,_,S,_,_,_,_,W=native();U=np.column_stack([np.ones(4),S])/2
    np.testing.assert_allclose(U.T@U,np.eye(4),atol=1e-14)
    out=[]
    for m in range(1,5):
        p=np.r_[np.ones(m)/np.sqrt(m),np.zeros(4-m)];z=U.T@p
        out.append({'active':m,'scalar':float(abs(z[0])**2),'directional':float(np.sum(abs(z[1:])**2))})
        np.testing.assert_allclose([out[-1]['scalar'],out[-1]['directional']],[m/4,1-m/4],atol=1e-14)
    z=U.T@np.array([1,1j,-1,-1j])/2;b=z[1:];C=-1j*np.cross(b.conj(),b)
    Wc=np.outer([1,1,1,6],[1,1,1,6])/54
    record('EM06',coherent_input=out,quadrature_scalar_power=float(abs(z[0])**2),quadrature_axial=C.real.tolist(),quadrature_axial_norm=float(np.linalg.norm(C)),full_overlap_eigenvalues=np.linalg.eigvalsh(W).tolist(),filtered_overlap_eigenvalues=np.linalg.eigvalsh(Wc).tolist())


def em07():
    """Free Maxwell transverse symbol and diamond acoustic expansion."""
    _,_,S,*_=native(); k=np.array([.2,.3,.4]); cross=np.array([[0,-k[2],k[1]],[k[2],0,-k[0]],[-k[1],k[0],0]])
    M=np.block([[np.zeros((3,3)),-cross],[cross,np.zeros((3,3))]])
    vals=np.linalg.eigvalsh(M);np.testing.assert_allclose(vals,[-np.linalg.norm(k)]*2+[0]*2+[np.linalg.norm(k)]*2,atol=1e-14)
    # The scalar stiffness is a different symbol; record convergence in distinct directions.
    results=[]
    for direction in ([1,0,0],[1,1,1],[1,2,3]):
        u=np.asarray(direction,dtype=float);u/=np.linalg.norm(u)
        results.append({'direction':direction,'ratios':[float((4-abs(np.exp(1j*S@(r*u)).sum()))/r**2) for r in (.2,.1,.05,.025)]})
    record('EM07',maxwell_symbol_eigenvalues=vals.tolist(),diamond_stiffness_ratios=results)


def em08():
    """Radial Maxwell field energy in a specified flat constitutive medium."""
    r,R,b,Q=sp.symbols('r R b Q',positive=True); integrand=sp.exp(-b/r)/r**2
    primitive=sp.exp(-b/r)/b; assert sp.simplify(sp.diff(primitive,r)-integrand)==0
    E=Q**2/(8*sp.pi)*(1-sp.exp(-b/R))/b
    assert sp.limit(E,b,0)==Q**2/(8*sp.pi*R)
    record('EM08',exterior_energy=str(E),constant_Z1_limit=str(sp.limit(E,b,0)))


def em09():
    """Eliminate the inherited constants and compare the geometric alpha numerically."""
    a,m,c,h,K=sp.symbols('alpha m c hbar K',positive=True); G=sp.Rational(17,13)*a**21*h*c/m**2*(1+a/(2*sp.pi)); re=a*h/(m*c)
    a0=sp.factor(K**2*G*m/re**2); sens=sp.simplify(a*sp.diff(a0,a)/a0)
    assert sp.simplify(sens-(19+a/(2*sp.pi+a)))==0
    inv=float(sp.Rational(3837,28)); obs=137.035999177; err=(inv/obs-1)*1e6
    record('EM09',candidate_inverse_alpha=inv,CODATA_2022=obs,inverse_alpha_error_ppm=err,a0_eliminated=str(a0),a0_alpha_log_sensitivity=str(sens),G_ratio_geom_to_measured_alpha=float((obs/inv)**21*(1+1/(inv*2*np.pi))/(1+1/(obs*2*np.pi))))


def em10():
    """Illustrative one-loop RG intersections, not a fitted matching scale."""
    s=.23122; ainv=127.95; alpha_s=.118; MZ=91.1876
    A=(1-s)*ainv;B=s*ainv;C=1/alpha_s; by=41/6;b2=-19/6;b3=-7
    t=2*np.pi*(.25*(A+B)-B)/(-b2+.25*(by+b2))
    def crossing(X,Y,bx,by,factor):return 2*np.pi*(X-factor*Y)/(bx-factor*by)
    t_cb=crossing(C,B,b3,b2,2)
    results=[]
    for name,a,b in [('conventional',A,by),('SU5_normalized',3*A/5,41/10)]:
        t_ba=crossing(B,a,b2,b,2)
        results.append({'hypercharge':name,'ln_scale_C_eq_2B':t_cb,'ln_scale_B_eq_2A':t_ba})
    record('EM10',illustrative_inputs={'alpha_em_inverse':ainv,'sin2':s,'alpha_s':alpha_s,'MZ_GeV':MZ},ln_scale_for_quarter=t,scale_GeV_for_quarter=MZ*np.exp(t),inverse_ratio_crossings=results)


def em11():
    """Exact Walsh charge map and symbolic anomaly family."""
    n=sp.symbols('Nc',positive=True); y=1/n
    hyper=[(2*n,y),(2,-1),(n,-1-y),(n,1-y),(1,2),(1,0)]
    cubic=sp.simplify(sum(m*q**3 for m,q in hyper));linear=sp.simplify(sum(m*q for m,q in hyper)); assert cubic==linear==0
    data=[]
    for s in product((1,-1),repeat=3):
        p=int(np.prod(s));k=(3-sum(s))//2;q=sp.Rational(p*k,3);walsh=sp.Rational(p,2)-sp.Rational(sum(s[i]*s[j] for i,j in combinations(range(3),2)),6);assert q==walsh
        qopp=sp.Rational(-p*(3-k),3);data.append({'corner':s,'popcount':k,'charge':str(q),'complement_charge':str(qopp)})
    record('EM11',cubic_anomaly=str(cubic),mixed_gravity_anomaly=str(linear),vertex_map=data)


def em12():
    """Explicit constitutive derivative at fixed canonical displacement."""
    N,D,B,E,c,Phi=sp.symbols('N D B E c Phi',positive=True);Z=N**-2;u=(D**2/Z+Z*B**2)/2
    log_derivative=sp.simplify(N*sp.diff(u,N));assert sp.simplify(log_derivative.subs(D,Z*E)-Z*(E**2-B**2))==0
    Zp=sp.exp(-2*Phi/c**2);L=Zp*(E**2-B**2)/2
    assert sp.simplify(sp.diff(L,Phi)-Zp*(B**2-E**2)/c**2)==0
    record('EM12',fixed_D_log_lapse_derivative=str(log_derivative),explicit_Phi_derivative=str(sp.diff(L,Phi)),coordinate_generator_log_derivative=str(sp.simplify(N*sp.diff(N*u,N))))


def main():
    for experiment in (em01,em02,em03,em04,em05,em06,em07,em08,em09,em10,em11,em12):experiment()
    Path(__file__).with_name('results.json').write_text(json.dumps(RESULTS,indent=2,ensure_ascii=False)+'\n')
    print('Completed all twelve initial algebra studies.')


if __name__=='__main__':main()
