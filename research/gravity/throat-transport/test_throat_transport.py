"""GFD hourglass transport. Independent geometry, algebra and 30 checks.

Run python -B -m unittest or python test_throat_transport.py --tables results.
Python >=3.10, NumPy, SciPy, SymPy. No network or repository needed.
Conventions from fielddynamics/research at 28fdf13. Flux means graph occupation
unless another conserved quantity is specified. Acceleration identifications,
passive static loading, independent outlet rates and the leads are hypotheses.
"""
from pathlib import Path
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from types import SimpleNamespace
import sys
import unittest
import csv
import argparse
import numpy as np
from numpy.testing import assert_allclose
import sympy as sp
from scipy.linalg import block_diag
from scipy.integrate import solve_ivp

I3=np.eye(3)
AXES=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
ZETA=np.array([1,1j,0])/np.sqrt(2)
N=sp.Symbol('nu',real=True)
S=sp.Symbol('s',real=True)

def close(a,b,tol=2e-10):
    assert_allclose(a,b,rtol=tol,atol=tol)

def build():
    # O first. In each chamber, the face missing vertex j contains one
    # central triangle and three lateral ones. A lateral i misses j.
    records=[]; central={}; external={}
    for c,axis in enumerate((AXES,-AXES)):
        for j in reversed(range(4)):
            ids=[i for i in range(4) if i!=j]
            mids={(i,k):tuple((axis[i]+axis[k])//2) for i in ids for k in ids if i!=k}
            # Centroid of this central triangle is -axis[j]/3.
            central[1-c,j]=1+len(records)
            records.append(set(mids.values()))
            for i in ids:
                external[c,i,j]=1+len(records)
                records.append({tuple(axis[i])}|{mids[i,k] for k in ids if i!=k})
    H=np.zeros((36,36),int)
    for i,j in combinations(range(32),2):
        if len(records[i]&records[j])==2:H[i+1,j+1]=H[j+1,i+1]=-1
    C=np.zeros((8,36),int);Y=np.zeros((36,6));D=np.zeros((36,6))
    for (c,i),b in central.items():
        r=4*c+i; s=slice(3*c,3*c+3)
        H[0,b]=H[b,0]=-1
        H[b,33:]=H[33:,b]=(-1)**(c+1)*AXES[i]
        C[r,b]=6
        Y[b,s]=AXES[i]/2
        for j in range(4):
            if j==i:continue
            k=external[c,i,j]
            C[r,k]=1
            D[k,s]=AXES[i]/3+AXES[j]
    return H,C,Y,D,external

H,C,Y,D,EXT=build()
A=Y[:,:3];B=Y[:,3:]
EA=A@A.T; EB=B@B.T
W=C.T@block_diag(AXES/2,AXES/2)
F=W/np.sqrt(39.)
CHANNELS=(A,B)
BASE=np.nonzero(np.any(Y,axis=1))[0]

def source(weights=(1,1),pol=ZETA):
    # Equal total forcing norm for phase comparisons, not fixed injected power.
    z=D@np.kron(np.array(weights,dtype=complex),pol)
    return z/np.linalg.norm(z)

def flux(a):return np.vdot(a,a).real

def solve(nu=0.,rates=(.5,.5),weights=(1,1),pol=ZETA,size=36,
          force=None,detune=0.,graph=None,self_energy=None):
    """Full harmonic system with minimum norm selection on uncoupled null modes."""
    h=np.array(H if graph is None else graph,dtype=float)[:size,:size].copy()
    if size==36:h[33:,33:]+=detune*I3
    f=(source(weights,pol) if force is None else force)[:size]
    sigma=-1j*np.asarray(rates) if self_energy is None else np.asarray(self_energy)
    assert np.all(sigma.imag<0)
    op=nu*np.eye(size)-h-(sigma[0]*EA+sigma[1]*EB)[:size,:size]
    v=np.linalg.lstsq(op,f,rcond=1.e-12)[0]
    residual=np.linalg.norm(op@v-f)
    if residual>5.e-9:raise RuntimeError('incompatible frequency/source')
    a,b=(Y[:size].T@v).reshape(2,3)
    flows=-2*sigma.imag*np.array([flux(a),flux(b)])
    return SimpleNamespace(h=h,nu=nu,f=f,op=op,v=v,a=a,b=b,j=flows,
                           rate=-sigma.imag,total=flows.sum(),residual=residual,
                           pump=2*np.vdot(v,f).imag)

def signed_into(sol,rows,cols):
    return 2*np.vdot(sol.v[rows],sol.h[np.ix_(rows,cols)]@sol.v[cols]).imag

def polar_flow(sol):
    return np.array([signed_into(sol,np.flatnonzero(np.any(P,axis=1)),np.arange(33,36))
                     for P in CHANNELS])

def odd(nu):
    return nu*(nu**2+nu-4)/(nu**4+2*nu**3-19*nu**2-4*nu+32)

def omega_ratio(nu,a,b):
    # Equal phased, symmetric, lateral forcing only. Use away from zero output.
    g=odd(nu)
    return a/b*(1+(b*g)**2)/(1+(a*g)**2)

def transfer_fraction(nu,a,b):
    # Rational, evaluated without division by nu or a bare pole.
    h=nu**2+nu-4
    d=nu**4+2*nu**3-19*nu**2-4*nu+32
    return -4*(a-b)/(a+b)*h*d/(d*d+a*b*(nu*h)**2)

def axial(z):
    return np.real(-1j*np.cross(z.conj(),z))

def lead(nu,t,k):
    # Hopping -t, contact -k. Select the positive group velocity solution.
    if abs(nu)>=2*t:raise ValueError('outside open band')
    theta=np.arccos(-nu/(2*t))
    return -k*k*np.exp(1j*theta)/t,theta

def krylov(h,y,degree,var,sign):
    """Exact resolvent on the reachable subspace. Verify invariance first."""
    m=sp.Matrix(np.asarray(h,dtype=int))
    v=sp.Matrix(np.asarray(y,dtype=int))
    cols=[v]
    for _ in range(degree-1):cols.append(m*cols[-1])
    q=sp.Matrix.hstack(*cols)
    gram=q.T*q
    k=gram.inv()*q.T*m*q
    assert m*q==q*k and q.rank()==degree
    r=q*(var*sp.eye(degree)+sign*k).inv()[:,0]
    return sp.factor((v.T*r)[0]/(v.T*v)[0]),r

@lru_cache(None)
def green(size,parity):
    v=np.rint(2*(A+parity*B)[:size,0]).astype(int)
    return krylov(H[:size,:size],v,4 if size==36 and parity==-1 else 3,N,-1)[0]

@lru_cache(None)
def cap_branch(parity):
    v=np.rint(2*(W[:,0]+parity*W[:,3])).astype(int)
    lam,r=krylov(H,v,3 if parity==1 else 4,S,1)
    return lam,sp.factor(r[33]/2)

def cap_load(k,s=8.,direction=np.array([1.,0.,0.])):
    m=s*np.eye(36)+H
    if np.linalg.eigvalsh(m)[0]<=0:raise ValueError('passive shift required')
    v=np.r_[direction,np.zeros(3)]
    z=np.linalg.solve(m+k*F@F.T,k*F@v)
    initial=np.linalg.solve(m,F@v)[33:]
    a=np.vdot(initial,z[33:])/flux(initial)
    return a,k*(1-np.dot(v,F.T@z)),z

def parallel(x,M,L,Q):
    """Transmission for a passive linear interface, Q columns normalized."""
    return x*Q.T@L@np.linalg.solve(x*M+L,M@Q)

def cause_counter(x):
    # A strictly positive monotone alternative to simple odds.
    return x/(1+x)+x*x*(x-1)/(1+x)**5

def test_01_a_torque_free_streamline_is_not_a_rolling_contact():
    q=sp.Symbol('radius_ratio',positive=True)
    assert sp.solve(q*q-q,q)==[1]
    # rA=4,rB=1 and unit upstream speed. Downstream omega ratios 4 vs 16.
    rA,rB,U,mdot=4,1,1,2
    assert (U/rB)/(U/rA)==4 and (rA*U/rB**2)/(U/rA)==16
    assert mdot*U*(rB-rA)==-6  # torque needed to enforce equal rim speeds

def test_02_closed_passive_torque_requires_an_energy_ledger():
    # No wall torques and positive drag. Angular momentum conserved, kinetic
    # energy converted into heat. A persistent rate difference needs a drive.
    i,j,k=2.,5.,.7
    def rhs(t,y):
        w,v,_=y
        return [k*(v-w)/i,-k*(v-w)/j,k*(w-v)**2]
    z=solve_ivp(rhs,[0,60],[1.,4.,0.],rtol=2e-12,atol=1e-13)
    assert z.success
    w,v,heat=z.y
    close(i*w+j*v,22);close((i*w*w+j*v*v)/2+heat,41)
    assert heat[-1]>0 and abs(v[-1]-w[-1])<1e-9

def test_03_native_geometry_against_pinned_arrays():
    # SHA256 references taken from native_cell.py at 28fdf13. Little-endian i64.
    assert np.count_nonzero(H[:33,:33])==208
    for array,digest in [(H,'8577449565fe6e3838671ffec49f865838a41af8136d00a574468d2db34582e0'),
                       (C,'d47cf081d7190e73f6b3f12c65777b0ba9bf31d64127ee6ecef25134431b8e43')]:
        assert sha256(array.astype('<i8').tobytes()).hexdigest()==digest
    close(H,H.T);close(C@C.T,39*np.eye(8))

def test_04_three_directional_modes_and_a_dark_scalar():
    close(Y.T@Y,np.eye(6));close(H[0]@Y,np.zeros(6))
    close(H[33:]@Y,np.c_[-2*I3,2*I3])
    close(F.T@F,np.eye(6));close(AXES@AXES.T/4,np.eye(4)-np.ones((4,4))/4)
    assert np.linalg.matrix_rank(H[33:]@Y)==3

def test_05_reproduce_the_upstream_eight_ring_witness():
    for n in (33,36):
        w=solve(2,size=n)
        close(w.j,[.6,.6]);close(w.pump,6/5)
        for c in range(2):
            for i in range(4):
                ring=[j for (s,r,_),j in EXT.items() if (s,r)==(c,i)]
                close(signed_into(w,BASE,ring),3/20)
    close(solve(2).v[33:],0)

def test_06_shared_amplitude_with_unequal_loads():
    # Three input polarizations, 9 decades of load ratio. No target curve
    # enters the solve. Test relative complex amplitudes, not just norms.
    for r in np.logspace(-4,5,37):
        for v in (ZETA,I3[0],np.array([.2j,1,2-.7j])):
            w=solve(rates=(r/2,.5),pol=v)
            close(w.a,w.b,1e-9);close(w.j[0]/w.total,r/(1+r),2e-10)
            close(w.pump,w.total,1.e-9)

def test_07_port_matching_does_not_require_a_symmetric_source():
    for weights in [(1,0),(0,1),(1,1j),(2-1j,1+.1j)]:
        w=solve(weights=weights,rates=(1.2,.3))
        close(w.a,w.b);close(w.j[0],4*w.j[1]);assert w.total>.01
    # A fully antisymmetric drive can leave both outputs dark.
    assert solve(weights=(1,-1)).total<1.e-22

def test_08_nullspace_does_not_change_any_readout():
    w=solve(rates=(1.,.4))
    _,sig,vh=np.linalg.svd(w.op)
    z=vh.conj().T[:,sig<1.e-11]
    assert z.shape==(36,5)
    close(w.op@z,0);close(Y.T@z,0);close(z[33:],0)
    close(w.op@(w.v+z@np.arange(5)),w.f)

def test_09_origin_transfers_exactly_half_the_outlet_imbalance():
    for a,b in [(2,.5),(.5,2),(.75,.75),(.3,.07)]:
        w=solve(rates=(a,b))
        close(w.v[33:],-1j*(a-b)*w.a/4)
        close(polar_flow(w),np.array([1,-1])*(w.j[0]-w.j[1])/2)
        close(w.j-polar_flow(w),w.total/2)

def test_10_scalar_centre_alone_fails_the_matching_test():
    u=solve(rates=(2,.5),size=33);v=solve(rates=(2,.5))
    close(u.j[0]/u.total,.5);close(v.j[0]/v.total,.8)
    assert np.linalg.norm(u.a-u.b)>.1

def test_11_exact_condition_for_a_general_polar_interface():
    # An invertible common matrix preserves matching. Loss of rank leaves
    # the absent direction free. One-sided strength changes the ratio squared.
    k=np.array([[2,1,0],[.2,1,0],[0,.1,3.]])
    def changed(ka,kb,pol=I3[0]):
        h=H.copy().astype(float)
        h[33:,:]=-2*ka@A.T+2*kb@B.T
        h[:,33:]=h[33:,:].T
        return solve(graph=h,rates=(2,.5),pol=pol)
    w=changed(k,k,pol=ZETA);close(w.a,w.b)
    w=changed(np.diag([0,1,1]),np.diag([0,1,1]));close(w.j[0]/w.total,.5)
    w=changed(2*I3,I3);close(2*w.a,w.b);close(w.j[0]/w.total,.5)

def test_12_origin_forcing_or_detuning_breaks_the_lock():
    f=source();f[33:]=(.2+.4j)*ZETA
    w=solve(force=f);close(2*(w.a-w.b),f[33:])
    w=solve(rates=(2,.5),detune=.7)
    close(2*(w.a-w.b),.7*w.v[33:])
    assert abs(w.j[0]/w.total-.8)>.005
    # At the shifted matching frequency equality returns.
    w=solve(.7,rates=(2,.5),detune=.7);close(w.a,w.b)

def test_13_resolvents_by_exact_graph_reduction():
    p=N**2+N-4
    assert sp.cancel(green(33,-1)-p/(N**3+2*N**2-11*N+4))==0
    assert sp.cancel(green(36,-1)-N*p/(N**4+2*N**3-19*N**2-4*N+32))==0
    assert sp.cancel(1/green(36,-1)-1/green(33,-1)+8/N)==0
    for n in [33,36]:
        assert sp.cancel(green(n,1)-(N-1)*(N+2)/(N**3-7*N+2))==0

def test_14_finite_frequency_law_on_full_graph():
    for n in np.linspace(-3.6,3.6,121):
        for a,b in [(2,.5),(.2,1.3)]:
            w=solve(n,rates=(a,b))
            if abs(n+1)<1e-10:continue
            close(w.pump,w.total);close(w.j[0]/w.j[1],omega_ratio(n,a,b),1e-8)
            close(polar_flow(w)/w.total,transfer_fraction(n,a,b)*np.array([1,-1]),1.e-8)
            close((1+1j*a*odd(n))*w.a,(1+1j*b*odd(n))*w.b,1e-8)

def test_15_three_matches_and_quadratic_detuning():
    for n in [0.,(-1+np.sqrt(17))/2,(-1-np.sqrt(17))/2]:
        w=solve(n,rates=(2,.5));close(w.a,w.b);assert w.total>.001
        # Match the total as well. Local polar transfer may still differ.
        ref=solve(rates=(2,.5))
        fixed=solve(n,rates=(2,.5),force=w.f*np.sqrt(ref.total/w.total))
        close(fixed.j,ref.j)
        close(polar_flow(fixed)/fixed.total,([.3,-.3] if n==0 else [0.,0.]))
    g=green(36,-1)
    assert g.diff(N).subs(N,0)==-sp.Rational(1,8)
    # Normalized odds change first at quadratic order.
    assert sp.limit(((1+g*g/4)/(1+4*g*g)-1)/N**2,N,0)==-sp.Rational(15,256)

def test_16_fixed_rates_can_reverse_the_dominant_outlet():
    w=solve(0.,rates=(2,.5));v=solve(1.4,rates=(2,.5))
    # Near a pole the criterion is |G_-| > 1/sqrt(gamma_A gamma_B).
    # At 1.4 the dominant outlet has already reverted. Test all four roots.
    close(w.j[0]/w.total,.8);close(v.j[0]/v.total,.6438164045898848)
    assert abs(odd(1.4))<1
    for freq in np.roots([1,2,-19,-4,32]):
        v=solve(freq.real,rates=(2,.5))
        close(v.j[0]/v.total,.2);close(v.pump,v.total)
        close(2*v.a,.5*v.b); assert v.total>.001
        close(polar_flow(v),0)
    # Equal outputs on either side of a reversal band can be accompanied
    # by opposite signed internal currents. Match total by changing amplitude.
    lo,hi=[float(next(x.real for x in np.roots([1,2+t,-19+t,-4-4*t,32]) if 1.3<x.real<1.4))
           for t in (1,-1)]
    for n,sgn in [(lo,1),(hi,-1)]:
        r=solve(n,rates=(2,.5))
        r=solve(n,rates=(2,.5),force=r.f/np.sqrt(r.total))
        close(r.j,[.5,.5]);close(r.pump,1)
        close(polar_flow(r)[0],sgn*1.2/n)

def test_17_phase_controls_confirm_that_share_and_throughput_differ():
    # Stage VIII control at two frequencies.
    for theta in np.linspace(0,np.pi,25):
        w=solve(2,weights=(1,np.exp(1j*theta)),size=33)
        close(w.j[0],w.j[1]);close(w.total,3-1.8*np.cos(theta))
        close(w.pump,w.total);close(flux(w.f),1)
    for sign in [1,-1]:
        w=solve(1,weights=(1,sign*1j),size=33)
        close(w.total,11/17);close(w.pump,w.total)
        close((w.j[0]-w.j[1])/w.total,sign*8/33)

def test_18_identical_complex_outputs_opposite_internal_currents():
    # Symbolic check in the full H36 coordinates. Construct an exact
    # seven-column invariant basis for one polarization. The same equations
    # hold along each direction, hence also for circular combinations.
    a=sp.Matrix(np.rint(2*A[:,0]).astype(int))/2
    b=sp.Matrix(np.rint(2*B[:,0]).astype(int))/2
    h=sp.Matrix(H)
    U=sp.Matrix.hstack(*[(h**j)*v for v in (a+b,a-b) for j in range(3 if v==a+b else 4)])
    L=(U.T*U).inv()*U.T
    ga,gb,c,t=sp.symbols('ga gb c t',real=True)
    source_a=sp.Matrix(np.rint(3*D[:,0]).astype(int))/3
    source_b=sp.Matrix(np.rint(3*D[:,3]).astype(int))/3
    f=(c-sp.I*t)*source_a+(c+sp.I*t)*source_b
    op=-h+sp.I*(ga*a*a.T+gb*b*b.T)
    # On this invariant span the other polarizations decouple.
    assert sp.Matrix(np.rint(2*Y[:,[1,2,4,5]]).astype(int)).T*U==sp.zeros(4,7)
    v=U*(L*op*U).inv()*L*f
    assert (op*v-f).applyfunc(sp.cancel)==sp.zeros(36,1)
    p=-sp.Rational(8,3)*c/(1-sp.I*(ga+gb)/2)
    assert sp.cancel((a.T*v)[0]-p)==sp.cancel((b.T*v)[0]-p)==0
    assert sp.cancel(v[33]-sp.I*(sp.Rational(2,3)*t-(ga-gb)*p/4))==0
    # The input has length 8/sqrt(3) at c^2+t^2=1. Test the normalized
    # formulas directly, including mixed complex circular polarizations.
    for a0,b0 in [(.5,.5),(2,.5),(.3,1.1)]:
        for phi in np.linspace(-np.pi,np.pi,31):
            w=solve(weights=np.exp(.5j*phi*np.array([-1,1])),rates=(a0,b0))
            m=(a0+b0)/2
            p=-np.cos(phi/2)/np.sqrt(3)/(1-1j*m)*ZETA
            close(w.a,p);close(w.b,p)
            close(w.v[33:],1j*np.sin(phi/2)/(4*np.sqrt(3))*ZETA-1j*(a0-b0)*p/4)
            close(polar_flow(w)[0],(a0-b0)*flux(p)+np.sin(phi)/(6*(1+m*m)))
    plus,minus=[solve(weights=np.exp(.25j*np.pi*np.array([-s,s]))) for s in (1,-1)]
    close(plus.a,minus.a);close(plus.b,minus.b)
    for sign,w in [(1,plus),(-1,minus)]:
        close(w.j,[2/15,2/15]);close(w.pump,4/15)
        close(polar_flow(w),sign*np.array([2/15,-2/15]))

def test_19_directional_charge_is_distinct_from_occupation():
    # Exact three-component rotational covariance on the excited subspace.
    # Instead of assuming independent modes, retain the column span by power.
    blocks=[np.linalg.matrix_power(H,j)@V for V in [A,B] for j in range(4)]
    U=np.column_stack(blocks)
    assert np.linalg.matrix_rank(U)==21
    for m in [U.T@U,U.T@H@U,U.T@EA@U,U.T@EB@U]:
        close(m,np.kron(m[::3,::3],I3),1.e-7)
    # Mixed polarizations. Test the injected quadratic axial charge
    # against the exported charge, independently of the scalar norm ledger.
    force=source((1,0),ZETA)+.6*source((0,1),np.roll(ZETA,1))
    w=solve(1.6,rates=(2.,.5),force=force)
    def charge_derivative(v,dv):
        p=np.linalg.lstsq(U,v,rcond=1.e-12)[0].reshape(-1,3)
        d=np.linalg.lstsq(U,dv,rcond=1.e-12)[0].reshape(-1,3)
        close(U@p.ravel(),v,1.e-8);close(U@d.ravel(),dv,1.e-8)
        gram=(U.T@U)[::3,::3]
        return 2*np.imag(np.cross(p.conj(),gram@d)).sum(axis=0)
    close(charge_derivative(w.v,-1j*H@w.v),0,1.e-8)
    close(charge_derivative(w.v,-1j*force),4*axial(w.a)+axial(w.b),1.e-8)
    for pol in (ZETA,I3[0],np.array([.25,.5j,1.])):
        w=solve(rates=(2,.5),pol=pol)
        q=2*(2*axial(w.a)+.5*axial(w.b))
        close(q,w.total*axial(pol)/flux(pol))
        assert w.total>.01

def test_20_receiver_waves_export_the_injected_current():
    # An outgoing half-line on each of the three coordinates of each side.
    # Exercise two unequal bandwidths, including reactive and dissipative parts.
    ts=[2.,2.5];ks=[.9,1.7]
    for n in [-3.2,-1.33,0.,.82,1.35,3.1]:
        sigma,angle=zip(*(lead(n,t,k) for t,k in zip(ts,ks)))
        w=solve(n,self_energy=sigma)
        for t,k,theta,p,j in zip(ts,ks,angle,(w.a,w.b),w.j):
            r=np.exp(1j*theta); y1=k/t*r*p;y2=r*y1;y3=r*y2
            close(n*y1,-k*p-t*y2);close(n*y2,-t*(y1+y3))
            close(2*t*np.vdot(y1,y2).imag,j)
            close(2*k*np.vdot(p,y1).imag,j)
        close(w.pump,w.total)
        # For a real tight-binding Hamiltonian a monochromatic wave has
        # relative energy current frequency times occupation current.
        close(n*w.pump,n*sum(w.j))

def test_21_reversal_survives_lossless_outgoing_receivers():
    for t in [3.,6.,10.]:
        for freq in [0.,*np.roots([1,2,-19,-4,32])]:
            sig=[lead(freq,t,np.sqrt(t*r))[0] for r in [2.,.5]]
            w=solve(freq,self_energy=sig)
            close(w.j[0]/w.total,.8 if freq==0 else .2)
            close(w.total,w.pump)

def test_22_closed_receivers_conserve_norm_energy_and_axial_charge():
    # Two finite chains of vector receivers, no prescribed sink or forcing.
    # Work in the invariant direction sector to compute the axial charge.
    U=np.column_stack([np.linalg.matrix_power(H,j)@V for V in [A,B] for j in range(4)])
    keep=[]
    for i in range(0,U.shape[1],3):
        if np.linalg.matrix_rank(U[:,keep+[i]])>len(keep):keep.append(i)
    X=U[:,[i+k for i in keep for k in range(3)]]
    # Whitening in the multiplicity index leaves the three spatial axes fixed.
    gram=(X.T@X)[::3,::3]
    T=X@np.kron(np.linalg.inv(np.linalg.cholesky(gram).T),I3)
    close(T.T@T,np.eye(21)); close(H@T,T@(T.T@H@T))
    L=6;d=21+6*L
    ham=np.zeros((d,d));ham[:21,:21]=T.T@H@T
    for i,P in enumerate([A,B]):
        a=21+i*3*L
        ham[:21,a:a+3]=-np.sqrt([2.,.5][i])*T.T@P
        for j in range(a,a+3*(L-1),3):ham[j:j+3,j+3:j+6]=-2*I3
    ham=np.triu(ham)+np.triu(ham,1).T
    close(ham,np.kron(ham[::3,::3],I3),1e-8)
    u0=np.zeros(d,complex);u0[:21]=T.T@source(weights=(1,.7j))
    vals,vecs=np.linalg.eigh(ham)
    times=np.linspace(0,12,80)
    states=(vecs@(np.exp(-1j*np.outer(vals,times))*(vecs.T@u0)[:,None])).T
    occ=np.sum(abs(states)**2,axis=1)
    energy=np.einsum('ij,ij->i',states.conj(),states@ham)
    z=states.reshape(len(times),-1,3)
    spin=(-1j*np.cross(z.conj(),z)).real.sum(axis=1)
    close(occ,1.);close(energy,energy[0]);close(spin,np.tile([0,0,1],(len(times),1)),1.e-9)
    received=np.sum(abs(states[:,21:])**2,axis=1)
    assert max(received)>.15 and np.min(np.diff(received))<-.001

def test_23_forcing_amplitude_is_not_an_acceleration_law():
    for n in [0.,1.35,2.]:
        base=solve(n,rates=(2,.5))
        for gain in [.03,.5,10.,40.]:
            alt=solve(n,rates=(2,.5),force=gain*source())
            close(alt.j,gain**2*base.j);close(alt.j/alt.total,base.j/base.total)
    # Equal constant loads do not generate a family of quiet shares.
    assert abs(solve().j[0]/solve().total-4/5)>.25

def test_24_conservation_and_exchange_leave_rival_laws():
    # Candidate outlet fraction that has the deep slope and exchanges exactly
    # under x -> 1/x, but differs in the transition. Monotonicity and positivity
    # follow because the cleared numerators have nonnegative coefficients.
    x=sp.Symbol('x',positive=True)
    m=cause_counter(x)
    assert sp.factor(m+m.subs(x,1/x)-1)==0 and sp.limit(m/x,x,0)==1
    assert sp.limit(x*(1-m),x,sp.oo)==1
    slope=(x*(1-m)).diff(x)
    # The capacity slope has a negative cubic term. Complete the square.
    assert sp.factor((1+x)**6*slope-(2*x*x*(x-sp.Rational(1,2))**2+
                              sp.Rational(17,2)*x*x+4*x+1))==0
    for g in (m,1-m,m.diff(x),1-x*(1-m)):
        assert all(t>=0 for t in sp.Poly(sp.fraction(sp.cancel(g))[0],x).all_coeffs())
    for x in [.25,.5,2.,4.]:
        m=cause_counter(x)
        w=solve(rates=(m,1-m));close(w.pump,w.total);close(w.j[0]/w.total,m)
        assert abs(m-x/(1+x))>.002

def test_25_independent_scale_comparison_is_a_new_assumption():
    # A common one-variable port law makes ratios transitive for any three
    # scales. Deep linear normalization then fixes the ratio by a weak probe.
    odds=lambda x:cause_counter(x)/(1-cause_counter(x))
    assert abs(odds(2)*odds(3)-odds(6))>.01
    for p in [1,1.25,2.]:
        r=lambda a,b:(a/b)**p
        close(r(2,3)*r(3,5),r(2,5))
        assert (abs(r(1.e-6,1)/1.e-6-1)<1.e-7)==(p==1)
    # No assumed transitivity extends to self-consistently nested galaxies.

def test_26_actual_h36_polar_response_and_paired_contact_stiffness():
    for parity in [1,-1]:
        eig,polar=cap_branch(parity)
        if parity==1:
            assert polar==0 and eig.subs(S,8)==sp.Rational(1205,8853)
        else:
            assert polar.subs(S,8)==sp.Rational(11,15)
            assert eig.subs(S,8)==sp.Rational(157,585)
    for s in (7.1,8.,10.,30.):
        G=F.T@np.linalg.solve(s*np.eye(36)+H,F)
        for t in (1,-1):
            lam,p=cap_branch(t)
            U=np.vstack([I3,t*I3])
            close(G@U,float(lam.subs(S,s))*U)
            close(np.linalg.solve(s*np.eye(36)+H,W@U)[33:],float(p.subs(S,s))*I3)

def test_27_even_and_odd_static_coefficients_cannot_coincide():
    # H has an eigenvalue below -7 by an exact Rayleigh witness.
    h=sp.Matrix(H);w=sp.ones(36,1);w[33:36,0]=sp.zeros(3,1)
    for _ in range(6):w=-h*w
    assert (w.T*(h+7*sp.eye(36))*w)[0]<0
    even,_=cap_branch(1);oddmode,p=cap_branch(-1)
    for expr in (even,oddmode,p,oddmode-even):
        top,bot=sp.fraction(sp.cancel(expr))
        for pol in (top,bot):
            assert all(c>0 for c in sp.Poly(pol.subs(S,S+7),S).all_coeffs())

def test_28_polar_read_and_one_chamber_are_different():
    s=8.;le,lo=1205/8853,157/585
    for k in np.logspace(-4,4,21):
        out,one,z=cap_load(k)
        close(out,k/(1+k*lo),1.e-9)
        close(one,k/2*(1/(1+k*lo)+1/(1+k*le)),1.e-9)
        close((s*np.eye(36)+H+k*F@F.T)@z,k*F[:,0],1.e-8)
    a_low=2/(lo+le);a_high=(1/lo+1/le)/2
    close(a_high/a_low,1.11972450495,1e-10)
    close(cap_load(a_low)[1]/a_low,.51373247756,1e-10)

def test_29_matching_theorem_and_hidden_directional_mismatch():
    # Three zero-sum directions embedded into the 4 x 4 x 4 read.
    E=np.repeat(AXES/2,16,axis=0)/4
    V=np.tile(np.repeat(AXES/2,4,axis=0),(4,1))/4
    close(E.T@V,0);close(E.T@E,I3);close(V.T@V,I3)
    c=1/3;mix=E@V.T+V@E.T
    M=np.eye(64)+c*mix;L=np.eye(64)-c*mix
    Delta=(M-L)@E
    close(E.T@M@E,I3);close(E.T@L@E,I3)
    close(Delta.T@np.linalg.solve(L,Delta),.5*I3)
    from itertools import permutations
    for p in permutations(range(4)):
        order=np.arange(64).reshape(4,4,4)[np.ix_(p,p,p)].ravel()
        close(mix[np.ix_(order,order)],mix)
    for x in [.001,.1,1,3,700]:
        R=parallel(x,M,L,E);mu=x/(1+x)
        close(mu*I3-R,mu**2*Delta.T@np.linalg.solve(x*M+L,Delta))
        close(parallel(x,M,M,E),mu*I3)
    close(parallel(1,M,L,E),4/9*I3)
    # Non-identical kernels can still match on the driven subspace.
    close(parallel(3,M,M+.4*V@V.T,E),.75*I3)

def test_30_work_conjugacy_and_aqual_tangent():
    # With calibrated k=g and a=1/lo, radial integrated force gives the
    # static AQUAL energy. Verify against independent 36-variable solves.
    from scipy.integrate import quad
    a=585/157
    for x in [.1,1.,4.]:
        r=a*x
        correction=quad(lambda k:cap_load(k)[0],0,r,epsabs=1.e-11)[0]
        close(.5*r*r-correction,a*a*(.5*x*x-x+np.log1p(x)))
        n=np.array([2.,1.,-2.])/3
        def fluxvec(v):
            t=np.linalg.norm(v)
            return v-cap_load(t,direction=v/t)[0]*v/t
        d=1.e-5
        jac=np.column_stack([(fluxvec(r*n+d*h)-fluxvec(r*n-d*h))/(2*d) for h in I3])
        mu=x/(1+x)
        close(jac,mu*I3+mu*(1-mu)*np.outer(n,n),1.e-8)
        # Static contact loading is a separate variational problem. Its
        # energy derivative is a squared drop, not the AQUAL correction.
        _,_,z=cap_load(r)
        assert abs(.5*flux(np.eye(6)[0]-F.T@z)-cap_load(r)[0])>.01
        close(np.linalg.eigvalsh(jac),[mu,mu,mu*(2-mu)],1.e-8)

def write_tables(folder):
    folder.mkdir(exist_ok=True,parents=True)
    def emit(name,rows):
        with (folder/name).open('w',newline='',encoding='utf-8') as fh:
            wr=csv.DictWriter(fh,fieldnames=list(rows[0]),lineterminator="\n")
            wr.writeheader();wr.writerows(rows)
    rows=[]
    for x in np.logspace(-3,3,61):
        w=solve(rates=(x/2,.5));v=solve(rates=(x/2,.5),size=33)
        rows.append(dict(assumed_rate_ratio=x,flow_a=w.j[0],flow_b=w.j[1],total=w.total,
            injection=w.pump,origin_into_a=polar_flow(w)[0],origin_into_b=polar_flow(w)[1],
            h36_share=w.j[0]/w.total,h33_share=v.j[0]/v.total,ratio_prediction=x/(1+x),
            amplitude_error=np.linalg.norm(w.a-w.b)))
    emit('matched.csv',rows)
    rows=[]
    roots=np.sort(np.roots([1,2,-19,-4,32]))
    bounds=np.r_[np.roots([1,3,-18,-8,32]),np.roots([1,1,-20,0,32])]
    critical=np.r_[0.,roots,bounds,(-1+np.sqrt(17))/2,(-1-np.sqrt(17))/2,1.4,2.]
    for n in np.unique(np.r_[np.linspace(-5.5,3.5,901),np.linspace(1.25,1.6,351),critical]):
        w=solve(n,rates=(2,.5))
        sigma=[lead(n,4,np.sqrt(4*r))[0] for r in [2.,.5]]
        u=solve(n,self_energy=sigma)
        if w.total<1e-18:continue # dark output, ratio undefined
        num=n*(n*n+n-4);den=n**4+2*n**3-19*n**2-4*n+32
        expected=4*(den**2+.25*num**2)/(5*den**2+5*num**2)
        rows.append(dict(frequency=n,flow_a=w.j[0],flow_b=w.j[1],total=w.total,pump=w.pump,
              share_a=w.j[0]/w.total,exact_share_a=expected,outgoing_share_a=u.j[0]/u.total,
              matched=bool(n==0 or abs(n*n+n-4)<1e-10),odd_pole=abs(den)<1e-9,
              polar_into_a=polar_flow(w)[0],polar_into_b=polar_flow(w)[1],
              polar_fraction=polar_flow(w)[0]/w.total,exact_fraction=transfer_fraction(n,2,.5)))
    emit('frequency.csv',rows)
    rows=[]
    for n in (1.,2.):
        for phi in np.linspace(-np.pi,np.pi,73):
            w=solve(n,weights=(1,np.exp(1j*phi)),size=33)
            rows.append(dict(frequency=n,phase=phi,flow_a=w.j[0],flow_b=w.j[1],total=w.total,
                             pump=w.pump,share_a=w.j[0]/w.total))
    emit('phase.csv',rows)
    rows=[]
    for phi in np.linspace(-np.pi,np.pi,145):
        w=solve(weights=np.exp(.5j*phi*np.array([-1,1])))
        rows.append(dict(phase_degrees=np.degrees(phi),injection=w.pump,flow_a=w.j[0],flow_b=w.j[1],
            polar_into_a=polar_flow(w)[0],polar_into_b=polar_flow(w)[1],
            port_a_x_real=w.a[0].real,port_a_x_imag=w.a[0].imag,
            port_b_x_real=w.b[0].real,port_b_x_imag=w.b[0].imag))
    emit('direction.csv',rows)
    rows=[]
    for s in [7.1,8.,10.,30.]:
        e,o=[float(cap_branch(p)[0].subs(S,s)) for p in [1,-1]]
        for x in np.logspace(-2,2,81):
            k=x/o;v,a,_=cap_load(k,s)
            rows.append(dict(shift=s,k=k,odd_scale=1/o,even_scale=1/e,normalized_load=x,
                             polar_output=v,one_side_output=a,polar_fraction=v/k,
                             polar_complement=1-v/k,one_side_complement=1-a/k,
                             effective_one_side_scale=k*a/(k-a)))
    emit('static.csv',rows)
    print('Wrote five tables to',folder)

def load_tests(loader, tests, pattern):
    """Expose the same functions to the gravity suite and to pytest."""
    for name, check in sorted(globals().items()):
        if name.startswith("test_") and callable(check):
            tests.addTest(unittest.FunctionTestCase(check))
    return tests


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tables", type=Path)
    args = parser.parse_args()
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        sys.exit(1)
    if args.tables is not None:
        write_tables(args.tables)
