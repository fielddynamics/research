"""Study 09. Dimensionless time, real coupling, angular crystal momentum."""
from functools import cache
from pathlib import Path
from math import isqrt, hypot, pi, sin, cos, sqrt
from fractions import Fraction
from itertools import product
import csv
import numpy as np
import sympy as s
import paired as p
import native_cell as n

ROOT = Path(__file__).resolve().parent
A = s.Matrix(n.H)
W = s.Matrix([[0,2,2,1],[2,0,2,1],[2,2,0,1],[1,1,1,6]])/9
w = s.Matrix([1,1,1,6])
WC = w*w.T/54
ports = tuple(s.Matrix(f) for f in n.F)


def embed(offset):
    result = s.zeros(36,16)
    for i in p.F:
        order = [j for j in p.F if j!=i]+[i]
        for t,j in enumerate(order):
            result[:,4*i+j] = ports[i+offset][:,t]
    return result*p.unpack()[2].T*p.CYC


CA, CB = embed(0),embed(4)
V = CA.row_join(CB)
# Path order B1,A1,B2,A2.
PATH = s.diag(CB.row_join(CA),CB.row_join(CA))
PN = np.array(PATH,float)


def path(h):
    return s.Matrix([[1,1,0,0],[1,1,h,0],[0,h,1,1],[0,0,1,1]])


def cell72(filtered=False,kappa=1,phases=(1,1,1,1)):
    interface = WC if filtered else W
    X = -kappa*sum((phases[i]*ports[i]*interface*ports[i+4].T for i in p.F),s.zeros(36))
    return A.row_join(X).col_join(X.H.row_join(A))


@cache
def gamma_poly(filtered=False):
    return cell72(filtered).charpoly('x').as_expr()


def delta(m,kappa=1.0):
    """Largest departure from even integers of the two shifted frequencies."""
    if m<=0 or m%2!=1:
        raise ValueError('expected a positive odd return number')
    a = kappa/9
    vals = [m*(hypot(1,a)+sign*a) for sign in (1,-1)]
    return max(abs(x-2*round(x/2)) for x in vals)


def error(m,kappa=1.0):
    return 2*sin(pi*delta(m,kappa)/2)


def record_numbers(kappa,limit=2925):
    best = float('inf')
    for m in range(1,limit+1,2):
        d = delta(m,kappa)
        if d < best:
            yield m
            best = d


def exact_interval(m,den=10**24):
    """Integer enclosure of den * delta(m,1) for certified comparisons."""
    root = isqrt(82*den*den)
    ds = []
    for sign in (-1,1):
        low = m*(root+sign*den)
        high = low+m
        q = (low+9*den)//(18*den)
        assert (high+9*den)//(18*den)==q
        dl,dh = low-q*18*den,high-q*18*den
        assert dl*dh>0
        ds.append((min(abs(dl),abs(dh))//9,(max(abs(dl),abs(dh))+8)//9))
    return max(d[0] for d in ds),max(d[1] for d in ds)


def certified_records(limit=2925):
    out = []
    best = None
    for m in range(1,limit+1,2):
        lo,hi = exact_interval(m)
        if best is None or hi<best[0]:
            out.append(m)
            best = lo,hi
        elif lo<=best[1]:
            raise ArithmeticError('unresolved comparison')
    return out


def spatial_errors(k,ms):
    G=n.bloch(np.array(k),filtered=False)
    eig,U=np.linalg.eigh(G)
    B=U.conj().T@PN
    return [np.linalg.norm((np.exp(-1j*m*pi*eig)+1)[:,None]*B,ord=2) for m in ms]


@cache
def compress():
    """Unnormalized basis vectors on the 21 scalar triples of frequencies."""
    names=sorted(set(p.point(t) for t in p.TRIPLES[1:]))
    return s.Matrix([[int(any(t) and p.point(t)==q) for q in names] for t in p.TRIPLES])


@cache
def pieces():
    # After restoring the comparison sign, loss lies on an edge-cycle projector.
    Y=p.encoder()[15:,:]
    Z=p.kron(p.W,p.W)
    P=Z*Y.T*Y*Z.T
    Ht=p.kron(p.H,p.I)
    K=Ht*P*Ht
    U=p.kron(p.I,p.add())
    B=p.kron(p.I,K)
    swap=p.perm(p.TRIPLES,lambda x:(x[1],x[0],x[2]))
    # First add b <- b+c. Pull the second input projector back through this add.
    D=U.T*swap*B*swap*U
    return B,D


@cache
def reduced():
    X=compress()
    return tuple(X.T*M*X/3 for M in (p.route(),*pieces()))


def measured_step(r):
    C,B,D=(np.array(H,float) for H in reduced())
    I=np.eye(21)
    return C@(I+(r-1)*D)@(I+(r-1)*B)


def retained(m):
    """Reversed-sign amplitude on B1 only, Gamma, unit unfiltered coupling."""
    if m<1 or m%2!=1:
        raise ValueError('requires odd positive m')
    t=hypot(1,1/9)
    a,b=t+1/9,t-1/9
    return (b*cos(pi*m*a)+a*cos(pi*m*b))/(a+b)


def survivor_certificate():
    C,B,D=reduced()
    G=s.zeros(21)
    N=B+D
    for j in range(1,6):
        G+=N
        yield j,21-G.to_DM().rank(),G[:20,:20].to_DM().det()
        N=C.T*N*C


def cycle_result(m):
    """Projected read. Fresh auxiliary space before each paired operation."""
    r=retained(m)
    L=measured_step(r)
    T=np.linalg.matrix_power(L,21)
    nu=np.linalg.svd(T,compute_uv=False)
    off=T-np.diag(np.diag(T))
    return [r,1-r*r,nu[-1]**2,nu[0]**2,np.mean(nu**2),
            np.linalg.norm(off,'fro')**2/21,np.linalg.norm(T-np.eye(21),ord=2)]


def atan_bound(q,N):
    total=sum((Fraction((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(N)),Fraction(0))
    return sorted((total,total+Fraction((-1)**N,(2*N+1)*q**(2*N+1))))


def pi_walk(count=333):
    """Certify enough octal digits independently via Machin's identity."""
    a,b=atan_bound(5,count)
    c,d=atan_bound(239,count)
    lower,upper=16*a-4*d,16*b-4*c
    val=int(lower*8**count)
    assert val==int(upper*8**count)
    digits=[(val>>(3*i))&7 for i in range(count,-1,-1)]
    pos=digits[0]
    seen=set()
    for i,x in enumerate(digits[1:],1):
        step=pos,(pos+x)%8
        seen.add(step)
        pos=step[1]
        if len(seen)==64:
            return i,i+1,step
    return None


def save(name,header,rows):
    with (ROOT/name).open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(header.split())
        out.writerows(rows)


if __name__=='__main__':
    rec=certified_records()
    print('Certified record times through 2925:',rec)
    print('Octal walk (transitions, positions, last pair):',pi_walk())
    print('Reduced loss dimensions and overlap:',[z.rank() for z in reduced()[1:]],s.trace(reduced()[1]*reduced()[2]))
    save('records.csv','m phase_offset operator_error',[(m,delta(m),error(m)) for m in rec])
    ms=[1,9,333,2925]
    ks=[(0,0,0),(.001,0,0),(.01,0,0),(.1,0,0),(pi/4,0,0),(pi/4,pi/4,pi/4),(pi/2,0,0)]
    save('momenta.csv','kx ky kz err_1 err_9 err_333 err_2925',[(*k,*spatial_errors(k,ms)) for k in ks])
    kk=[.99,.999,.9999,1,1.0001,1.001,1.01]
    save('hopping.csv','kappa first_better_after_9 error_at_9 error_at_333',
         [(k,next(m for m in record_numbers(k) if m>9),error(9,k),error(333,k)) for k in kk])
    head='m r single_loss min_power max_power mean_power mean_wrong_direction worst_amplitude_error'
    save('projected.csv',head,[(m,*cycle_result(m)) for m in rec])
    save("survivor.csv","steps dimension leading_minor_20",survivor_certificate())
    for m in ms:
        print(f'{m:4d} pi   Gamma error {error(m):.9f}   projected powers min/max/mean',list(map(float,cycle_result(m)[2:5])))
    for f in (False,True):
        poly=gamma_poly(f)
        print('Filtered',f,'rational roots at Gamma',s.polys.polytools.ground_roots(poly))
        (ROOT/('filtered.txt' if f else 'full.txt')).write_text(str(s.factor(poly))+'\n')
