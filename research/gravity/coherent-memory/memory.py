"""Study 10. Retained path amplitudes. Study 09 supplies the exact projector basis."""
from pathlib import Path
import sys
import csv
from functools import cache
from itertools import product
import numpy as np
from scipy.linalg import expm
import sympy as sp

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'clock-alignment'))
import clock as c

P = 1009
ZETA = pow(11,(P-1)//18,P)
SQ = 456
I = np.eye(21,dtype=np.int64)


def fraction_mod(x):
    a,b=sp.Rational(x).as_numer_denom()
    return int(a)*pow(int(b),-1,P)%P


def mod(A):
    return np.array(A.applyfunc(fraction_mod),dtype=np.int64)


def rank(A):
    U=A.copy()%P
    pivot=0
    for j in range(U.shape[1]):
        rows=np.flatnonzero(U[pivot:,j])
        if len(rows)==0:
            continue
        k=pivot+rows[0]
        U[[pivot,k]]=U[[k,pivot]]
        U[pivot]=U[pivot]*pow(int(U[pivot,j]),-1,P)%P
        U[pivot+1:]=(U[pivot+1:]-U[pivot+1:,j,None]*U[pivot])%P
        pivot+=1
    return pivot


def generators():
    J=sp.eye(4)[:,::-1]
    S=(9*(c.path(sp.Rational(2,9))-sp.eye(4))-J)/sp.sqrt(82)
    return S,J


def rot(M,z):
    """Evaluate z^-1 on +1 and z on -1 eigenspaces of involution M."""
    inv=pow(z,-1,P)
    return ((inv+z)*np.eye(4,dtype=np.int64)+(inv-z)*M)*pow(2,-1,P)%P


def phases(sign):
    values=(sign,)*3 if isinstance(sign,int) else tuple(sign)
    if len(values)!=3 or any(v not in (-1,1) for v in values):
        raise ValueError('use three real signs')
    return values


def check_interval(m):
    if not isinstance(m,int) or m<1 or m%2==0:
        raise ValueError('requires odd positive m')


def exact_gate(m,sign=1,z=11):
    check_interval(m)
    S,J=generators()
    Sm=mod(S.subs(sp.sqrt(82),SQ))
    U=-rot(Sm,z)@rot(mod(J),pow(ZETA,m,P))%P
    return np.diag([-1,*phases(sign)])@U%P


@cache
def projectors():
    return tuple(mod(K) for K in c.reduced())


def evolution(m,sign=1,z=11,steps=21):
    """Represent each memory leg in the range of its own rank-four projector."""
    C,B,D=projectors()
    x=I.copy()
    banks=np.zeros((2,3,21,21),dtype=np.int64)
    G=exact_gate(m,sign,z)
    for j in range(steps):
        for i,Q in enumerate((B,D)):
            active=Q@x%P
            stacked=np.concatenate((active[None],banks[i])).reshape(4,-1)
            mixed=(G@stacked%P).reshape(4,21,21)
            x=(x-active+mixed[0])%P
            banks[i]=mixed[1:]
        x=C@x%P
        yield x,banks.copy().reshape(-1,21)


@cache
def swap_frame():
    labels=sorted(set(c.p.point(t) for t in c.p.TRIPLES[1:]))
    return mod(c.p.perm(labels,lambda v:c.p.point((v[0],v[2],v[1]))))


@cache
def origin():
    X=c.compress()
    mid=sp.diag(*[int(b!=0 and d==0) for a,b,d in c.p.TRIPLES])
    return I-mod(X.T*mid*X/3)


def one_leg(m,sign):
    a,b,d=phases(sign)
    return a==d and (m%9==0 or b==-a)


@cache
def certificate(m,sign=1,z=11):
    hist=[]
    for step,(x,W) in enumerate(evolution(m,sign,z),1):
        hist.append(21-rank(W))
    return (hist,21-rank(np.vstack((W,x-I))),rank(W@((I+swap_frame())%P)),
            rank(W[:63]),rank(W[63:]),rank(W[:63]@origin()),rank(W[63:]@origin()),
            rank(W@origin()))


@cache
def physical_basis():
    C,B,D=(np.array(K,float) for K in c.reduced())
    frames=[]
    for j,Q in enumerate((B,D)):
        E=np.zeros((45,16))
        E[:21,:4]=np.linalg.eigh(Q)[1][:,-4:]
        E[21+12*j:33+12*j,4:]=np.eye(12)
        frames.append(E)
    return C,frames


def circuit(m,sign=1):
    """45 coherent coordinates. The other memory bank waits between comparisons."""
    check_interval(m)
    C,frames=physical_basis()
    K=np.array(c.path(2/9),float)
    G=np.diag([-1,*phases(sign)])@expm(-1j*m*np.pi*K)
    Q=np.eye(45,dtype=complex)
    for E in frames:
        Q=(np.eye(45)+E@np.kron(G-np.eye(4),np.eye(4))@E.T)@Q
    Q[:21]=C@Q[:21]
    return Q


def outcomes(m,sign):
    A=np.linalg.matrix_power(circuit(m,sign),21)[:21,:21]
    total=np.linalg.norm(A,'fro')**2/21
    correct=np.mean(abs(np.diag(A))**2)
    return total,correct,total-correct,1-total,np.linalg.norm(A-np.eye(21),ord=2)


def save():
    with (ROOT/'certificate.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['phase','m_mod_18',*['empty_'+str(i) for i in range(1,22)],'exact_21','rank_on_swap_fixed',
                      'bank1','bank2','bank1_on_E','bank2_on_E','joint_on_E'])
        for sign in product((1,-1),repeat=3):
            for m in range(1,18,2):
                a,b,*ranks=certificate(m,sign)
                label=''.join('+' if i==1 else '-' for i in sign)
                print(label,m,a[:5],a[-1],b,*ranks)
                out.writerow([label,m,*a,b,*ranks])
    with (ROOT/'outcomes.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['m','protocol','retained','correct','elsewhere','escaped','worst_error'])
        for m in [1,3,5,7,9,333,2925]:
            _,_,_,_,avg,wrong,e=c.cycle_result(m)
            out.writerow([m,'reset',avg,avg-wrong,wrong,1-avg,e])
            for sign in (1,-1):
                out.writerow([m,'keep' if sign==1 else 'phase_flip',*outcomes(m,sign)])


if __name__=='__main__':
    save()
