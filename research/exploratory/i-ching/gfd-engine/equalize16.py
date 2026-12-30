"""Recursion, exchange parity and channel equalization. See EQUALIZE16.md."""
from math import factorial
import numpy as np
from scipy.linalg import eigh, expm
import sympy as sp
from gravity_units import frames, transfer, H
from collective_read import frame
from reference.gfd64.model import c,u,k,chi

a=4*(c>>1)+2*(u>>1)+(k>>1)
b=4*(c&1)+2*(u&1)+(k&1)
flip=np.argsort(8*a+b)[8*b+a]
J=np.eye(64,dtype=int)[flip]
ax=(a[:,None]&b[None,:])^(b[:,None]&a[None,:])
W=np.array([1-2*i.bit_count()%4 for i in range(8)])[ax]/8
def gate(m):
    sel=(a*b!=0)&(a!=b)&(a!=m)&(b!=m)&((a^b)!=m)
    return np.eye(64)[np.where(sel,flip,np.arange(64))]

def logvolume(M):
    return float(2*np.linalg.slogdet(M)[1]/np.log(10))

def metadata():
    Q=frames()['orientation']
    d,V=eigh(Q.T@J@Q)
    assert (d<0).sum()==7
    K=Q.T@transfer(1,1)@Q
    s=Q.T@chi/np.sqrt(24)
    gains=[]
    for v in (V[:,:7],V[:,7:]):
        gains.append(10**(logvolume(v.T@K@v)/v.shape[1]))
    odd,even=gains
    signed=abs(s@K@s)**2
    lv=logvolume(K)
    other=10**((lv-np.log10(signed))/20)
    assert abs(lv-7*np.log10(odd)-14*np.log10(even))<1e-8
    plain=walsh=orient=K
    rows=[]
    for n in range(1,9):
        free=Q.T@transfer(1,n)@Q
        def ratio(x):
            return float(n*lv-21*np.log10(x))
        def mean(m):
            return float(np.linalg.norm(m)**2/21)
        rows.append(dict(n=n,repeated=ratio(mean(plain)),free=float(logvolume(free)-21*np.log10(mean(free))),
                         bound=ratio((signed**n+20*other**n)/21),signed=float(signed**n),mean=mean(plain),
                         exchangeBound=ratio((odd**n+2*even**n)/3),orientationCycle=ratio(mean(orient)),walsh=ratio(mean(walsh))))
        plain=K@plain
        orient=K@(Q.T@gate(n%8)@Q)@orient
        walsh=K@(Q.T@W@Q)@walsh
    return dict(rows=rows,oddGain=odd,evenGain=even)

def certificate():
    # Integer contrasts can be grouped into two parity frames by pairing
    # opposite orientations, while the seven dependent triples stay even.
    D,_=frame()
    swap=D[flip,:]
    pp=[j for j in range(21) if not np.array_equal(D[:,j],swap[:,j]) and
        np.argmax(D[:,j])<np.argmax(swap[:,j])]
    single=[j for j in range(21) if np.array_equal(D[:,j],swap[:,j])]
    assert len(single)==len(pp)==7
    odd=(D-swap)[:,pp]
    even=np.column_stack((D[:,single],(D+swap)[:,pp]))
    A=np.column_stack((odd,even,chi.astype(int)))
    h=H(1,np.zeros(3)).real
    assert abs(h).sum(0).max()<=17
    H36=(36*h).astype(int)
    assert np.array_equal(H36,36*h)
    i,j=np.nonzero(H36)
    weights=H36[i,j,None].astype(object)
    x=np.zeros((264,22),object)
    x[64:128]=A
    order=84
    den=36**order*factorial(order)
    coeff=den
    t=np.zeros((2,22,22),object)
    for n in range(1,order+1):
        y=np.zeros_like(x)
        np.add.at(y,i,weights*x[j])
        x=y
        coeff//=36*n
        t[n%2]+=(-1)**((n+1)//2)*coeff*(A.T@x[132:196])
    assert 48*17**85*10**16<factorial(85)
    for sl,lo,hi in [(slice(7),1309,1311),(slice(7,21),824,826),(slice(21,22),80480,80530)]:
        gram=A[:,sl].T@A[:,sl]
        assert max(abs(gram).sum(0))<=24
        N=len(gram)
        scale=10**13
        a1,b1=(t[:,sl,sl]*scale+den//2)//den
        # Rounded real representation. Error in operator norm below 3e-12.
        P=np.block([[a1,-b1],[b1,a1]])
        inv=np.rint(np.linalg.inv(np.asarray(P,float)/scale)*10**10).astype(np.int64).astype(object)
        assert abs(inv).sum()<10**10*10**7
        assert abs(P@inv-scale*10**10*np.eye(2*N,dtype=object)).sum()<scale*10**4
        # Relative errors in singular values of P/scale bounded by 1/10000.
        value=int(sp.Matrix(P.tolist()).det())
        base=scale**(2*N)*int(sp.Matrix(gram.tolist()).det())**2
        assert lo**N*base*10000**(2*N)<value*9999**(2*N)*10**(6*N)
        assert hi**N*base*10000**(2*N)>value*10001**(2*N)*10**(6*N)
        print('Certified geometric power gain bounds',N,lo/1e6,hi/1e6)

def audit():
    certificate()
    q=frames()['orientation']
    s=q.T@chi/np.sqrt(24)
    h=H(1,np.zeros(3)).real
    # Exchange the two binary labels of each digit, which swaps Cartesian x,y.
    r=np.eye(132)
    r[:64,:64]=r[64:128,64:128]=J
    r[[129,130]]=r[[130,129]]
    r=np.kron(np.eye(2),r)
    assert np.array_equal(r@h,h@r)
    X=np.zeros((264,4),int)
    for i,start in enumerate([0,64,132,196]):
        X[start:start+64,i]=chi
    mat=np.rint(36*h).astype(int)
    assert np.array_equal(24*mat@X,X@(X.T@mat@X))
    for op in (W,*map(gate,range(8))):
        assert np.array_equal(op@J,J@op)
        assert np.linalg.norm((q.T@op@q)@(q.T@op@q)-np.eye(21))<1e-12
    K=q.T@expm(-1j*h)[132:196,64:128]@q
    assert np.linalg.norm(K@s-(s@K@s)*s)<1e-12
    data=metadata()
    print('Odd and even geometric mean power',data['oddGain'],data['evenGain'])
    for row in data['rows']:
        n=row['n']
        assert row['repeated']<=row['bound']<0
        assert max(row['walsh'],row['orientationCycle'])<=row['exchangeBound']<0
        M=np.linalg.matrix_power(K,n)
        assert abs(row['mean']/(np.linalg.norm(M)**2/21)-1)<1e-10
        assert abs(row['signed']/np.linalg.norm(M@s)**2-1)<1e-10
        print(row)
    # Positive intervention: cycle all singular axes using the measured SVD.
    U,t,Vh=np.linalg.svd(K)
    B=Vh.conj().T@np.roll(np.eye(21),1,axis=0)@U.conj().T
    assert abs(s@B@s)<1e-10
    assert np.linalg.norm(B.conj().T@B-np.eye(21))<1e-12
    P=np.roll(np.eye(21),1,axis=0)
    assert np.linalg.norm(P@np.diag(t)-Vh@(B@K)@Vh.conj().T)<1e-12
    assert np.linalg.norm(np.linalg.matrix_power(P@np.diag(t),21)/np.prod(t)-np.eye(21))<1e-12
    j=q.T@J@q
    assert np.linalg.norm(j@B-B@j)>1
    print('PASS repeated, coherent and reoriented maps. Calibrated cycle gain',np.prod(t*t))

if __name__=='__main__': audit()
