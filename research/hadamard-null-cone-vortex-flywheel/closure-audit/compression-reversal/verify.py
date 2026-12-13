"""Dimensionless circular-register trial. Equations and assumptions in README.md."""
from pathlib import Path
import csv
import numpy as np
from scipy.integrate import solve_ivp
import sympy as sp

root=Path(__file__).resolve().parent
J0, J1, inertia = .31, 1., 1.4
N = (2+np.sqrt(.4))/3
K = 4.7-3*N-1/(2*inertia)
X0 = 2*J0/K
z0 = np.sqrt(N**2-X0**2)
initial = np.array([X0,0.,-z0,-z0,0.])

def algebra():
    n,z,j,k,u,p,r,lam,gamma,eps,i=sp.symbols(
        "n z j k u p r lam gamma eps i",positive=True)
    v=lambda a:eps*a+lam*a*(a-1)**2
    a,b=(n-z)/2,(n+z)/2
    full=v(a)+v(b)+gamma*a*b+z**2/(8*i)
    assert sp.expand(full-full.subs(z,0)+(gamma+lam*(4-3*n)-1/(2*i))*z**2/4)==0
    x,y=sp.symbols("x y",real=True)
    f=k*z+(u-z)/2
    rhs=sp.Matrix([-f*y,f*x-2*j*z,2*j*y,p,z-u])
    for invariant in (x*x+y*y+z*z, -j*x-k*z*z/4+(p*p+(u-z)**2)/8):
        assert sp.expand(sp.Matrix([sp.diff(invariant,v) for v in (x,y,z,u,p)]).dot(rhs))==0
    assert sp.expand(-j*r-k*(n*n-r*r)/4-(-k*n*n/4-j*j/k+k*(r-2*j/k)**2/4))==0
    # Conventional hydrogen benchmarks. Distances in a0, charge in units of +e.
    for prob in (4*r**2*sp.exp(-2*r),r**2*(2-r)**2*sp.exp(-r)/8):
        outside=sp.integrate(prob,(r,r,sp.oo))
        assert outside.subs(r,0)==1 and sp.limit(outside,r,sp.oo)==0
        assert sp.simplify(sp.diff(outside,r)+prob)==0
        print("hydrogen enclosed charge",sp.factor(outside),"stationary radii",
              sp.solve(sp.diff(prob,r),r))
    print("Exact identities passed")

def energy(state,j):
    x,y,z,u,p=state
    return -j*x-K*z*z/4+((u-z)**2+p*p)/8

def barrier(k):
    return -J0*N if k*N<=2*J0 else -k*N*N/4-J0**2/k

Ez, Eu = -J0*N, barrier(K-.5)
def dynamics(t,state,j):
    x,y,z,u,p=state
    a=K*z+(u-z)/2
    return np.array([-a*y,a*x-2*j*z,2*j*y,p,z-u])

def integrate(state, duration, coupling, tol=1.e-12):
    sol=solve_ivp(lambda t,s:dynamics(t,s,coupling(t)),(0,duration),state,
                  method="DOP853",rtol=tol,atol=tol*.01,dense_output=True)
    assert sol.success
    assert np.max(abs(np.sum(sol.y[:3]**2,axis=0)-N*N)) < 2.e-8
    return sol.sol

def certified(s):
    return (s[2]>0)&(s[3]>0)&(energy(s,J0)<min(Ez,Eu))

def table(name,header,data):
    with (root/name).open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(header)
        writer.writerows(data)

def exterior():
    global K
    bare=K
    for depth,c in [(0,0),(1,.25),(2,1/3)]:
        if depth:
            edges=[(0,i) for i in range(1,5)]
            if depth==2:
                edges.extend((i,5+3*(i-1)+j) for i in range(1,5) for j in range(3))
            D=sp.zeros(len(edges)+1,len(edges))
            for i,(a,b) in enumerate(edges):
                D[a,i]=1
                D[b,i]=-1
            count=4 if depth==1 else 12
            q=sp.Matrix([1]+[0]*(D.rows-1-count)+[-sp.Rational(1,count)]*count)
            field=(D.T*D).inv()*D.T*q
            assert D*field==q and field.dot(field)==sp.Rational(1,4 if depth==1 else 3)
        K=bare-2*c
        x=2*J0/K
        z=np.sqrt(N*N-x*x)
        prepared=np.array([x,0.,-z,-z,0.])
        sol=integrate(prepared,12,lambda _:J1)
        end=sol(11.74)
        gap=min(Ez,barrier(K-.5))-energy(end,J0)
        assert end[2]>0 and end[3]>0 and gap>0
        print("depth",depth,"start",-z,"release z,U",end[2:4],"margin",gap)
        if depth:
            assert not (energy(sol(12),J0)<min(Ez,barrier(K-.5)))
    K=bare

def run():
    algebra()
    exterior()
    assert abs(dynamics(0,initial,J0)).max()<1e-14
    assert 2*J0<K*N<2*J1
    print("N K z* Jcrit",N,K,z0,K*N/2)
    print("initial, z barrier, U barrier",energy(initial,J0),Ez,Eu)
    print("unit-hop maximum Jcrit over N",(4.7-1/(2*inertia))**2/24)
    t=np.arange(1601)/100
    rows=[]
    for height in (.31,.5,.7,.9,1.,1.1,1.2):
        s=integrate(initial,16,lambda _:height)(t)
        assert np.ptp(energy(s,height))<1.e-9
        ok=certified(s)
        print("height",height, "grid points below both barriers",ok.sum(),"of",len(t))
        rows.extend(zip(np.full_like(t,height),t,s[2],s[3],energy(s,J0),ok.astype(int)))
    table("scan.csv",["J_high","duration","z_after","U_after","energy_after","both_locked_outward"],rows)
    up=integrate(initial,16,lambda _:J1)
    switch=up(12.)
    assert certified(switch)
    assert not certified(up(6.))
    assert np.max(abs(integrate(initial,12,lambda _:J1,2.e-13)(12)-switch))<1e-9
    print("switch",switch,"E after",energy(switch,J0),"work",energy(switch,J0)-energy(initial,J0))
    assert abs(energy(switch,J0)-energy(initial,J0)-(J1-J0)*(switch[0]-initial[0]))<1.e-9
    # Same preparation under opposite sign and a perfectly balanced start.
    opposite=initial*np.array([1,-1,-1,-1,-1])
    mirror=integrate(opposite,12,lambda _:J1)(12)
    assert np.max(abs(mirror-switch*np.array([1,-1,-1,-1,-1])))<1e-10
    neutral=np.array([N,0.,0.,0.,0.])
    assert np.array_equal(integrate(neutral,12,lambda _:J1)(12),neutral)
    down=integrate(switch,100,lambda _:J0)
    post=down(np.arange(5001)/50)
    assert np.ptp(energy(post,J0))<1.e-9 and np.all(certified(post))
    print("min z,U after pulse sampled",post[2:].min(axis=1)[:2])
    time=np.arange(2001)/50
    s=np.column_stack([up(time[time<12]),down(time[time>=12]-12)])
    table("trace.csv",["time","X","Y","z","U","P","J","energy"],
        zip(time,*s,np.where(time<12,J1,J0),energy(s,np.where(time<12,J1,J0))))
    # C1 pulse with sin^2 edges, centred on the two square-pulse transitions.
    for width in (.1,.5,1.,2.,4.):
        def edge(t):
            return J0+(J1-J0)*np.sin(np.pi*t/(2*width))**2
        left=integrate(initial,width,edge)(width)
        mid=integrate(left,12-width,lambda _:J1)(12-width)
        right=integrate(mid,width,lambda t:edge(width-t))(width)
        print("ramp",width,"E",energy(right,J0),"both locked",certified(right))
    print("All numerical checks passed")

if __name__=="__main__":
    run()
