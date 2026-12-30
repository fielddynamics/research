"""Can equal power and energy registers force equal scalar evolution?"""
from fractions import Fraction as F
from itertools import permutations
import numpy as np
from registration import ledger, groups, H, PAIRS, chi
from memory_audit import js
from reference.gfd64.model import parity

idx=np.arange(64)//4%4
Z=np.array([1,1j,-1,(3-4j)/5])


# Exact Laurent polynomials over Q(i), four independent unit phases and real g.
# A key (imaginary flag, exponent vector) stores a rational coefficient.
zero={}
one={(0,(0,0,0,0,0)):F(1)}
imag={(1,(0,0,0,0,0)):F(1)}


def add(*xs):
    y={}
    for x in xs:
        for k,v in x.items():
            y[k]=y.get(k,0)+v
    return {k:v for k,v in y.items() if v}


def scale(q,x):
    return {k:q*v for k,v in x.items()} if q else zero


def conj(x):
    return {(i,tuple(-j for j in e[:4])+e[4:]):(-v if i else v) for (i,e),v in x.items()}


def mul(x,y):
    z={}
    for (i,a),u in x.items():
        for (j,b),v in y.items():
            k=(i^j,tuple(p+q for p,q in zip(a,b)))
            z[k]=z.get(k,0)+(-u if i*j else u)*v
    return {k:v for k,v in z.items() if v}


def jet():
    """Taylor series for t>=0. Linear propagation with repeated contact terms."""
    h=[[(j,F(round(2*v),2)) for j,v in enumerate(row) if v] for row in H]
    assert np.array_equal((H*2).round(),H*2)
    z=[[zero]*132]
    for i,c in enumerate(idx):
        if chi[i]:
            z[0][64+i]={(0,tuple(int(k==c) for k in range(4))+(0,)):F(int(chi[i]),2)}
    g={(0,(0,0,0,0,1)):F(1)}
    r,d=[],[]
    for k in range(10):
        # An occupied contact requires two linear hops to reach scalar origin.
        f=[add(*(scale(v,z[k][j]) for j,v in row)) for row in h]
        if k<8:
            r.append([zero]*24)
            d.append([zero]*24)
            for p,pair in enumerate(PAIRS):
                shift=int(p<12)
                if k<shift:
                    continue
                m=k+shift
                sq=scale(F(1,2),add(*(mul(z[j][i],conj(z[m-j][i]))
                         for i in pair for j in range(shift,k+1))))
                lead=F(1) if shift else F(1,2)
                if k==shift:
                    assert sq==scale(lead**2,one)
                    r[k][p]=scale(lead,one)
                else:
                    previous=add(*(mul(r[j][p],r[m-j][p]) for j in range(shift+1,k)))
                    r[k][p]=scale(1/(2*lead),add(sq,scale(-1,previous)))
                d[k][p]=scale(1 if shift else 2,add(r[k][p],*(
                    mul(d[j][p],r[k-j][p]) for j in range(k))))
                for i in pair:
                    f[i]=add(f[i],mul(g,add(*(mul(d[j][p],z[k-j][i]) for j in range(k+1)))))
        z.append([mul(scale(F(-1,k+1),imag),v) for v in f])
    assert all(not a[128] for a in z[:10])
    want={(1,e):F(-parity(p),17280) for p in permutations(range(4))
          for e in [tuple((-2,0,1,2)[k] for k in p)+(0,)]}
    assert z[10][128]==mul(want,scale(F(1,3),add(scale(2,g),mul(g,g))))
    print('Exact central scalar through order ten, 24-term alternant verified')


def check():
    jet()
    from scipy.integrate import solve_ivp
    occupied=np.flatnonzero(chi)
    restricted=H[np.ix_(64+occupied,64+occupied)]
    j,k=np.nonzero(restricted)
    assert np.all(idx[occupied[j]]==idx[occupied[k]])
    assert np.array_equal(restricted@chi[occupied],3*chi[occupied])
    for p in PAIRS:
        assert np.array_equal(chi[p%64]**2,[1,1])
    levels=(1,4,16,64)
    for a in (np.ones(4),Z,np.exp(1j*np.arange(4))):
        z=np.r_[np.zeros(64),chi*a[idx]/2,np.zeros(4)]
        e,j,_,_=ledger(z,1)
        e0=np.r_[np.zeros(64),chi**2*(.75+2*(np.log(2)-.625)),np.zeros(4)]
        assert abs(j).max()<1e-13
        assert abs(e.sum()-(18+48*(np.log(2)-.625)))<1e-12
        for n in levels:
            assert np.allclose(groups(e,n),groups(e0,n),rtol=0,atol=1e-13)
            if n>1:
                assert np.allclose(groups(z,n),0,rtol=0,atol=1e-13)
    print('Initial total energy',e.sum(),'active tile energy',e0.max())
    rows=js("""
    const {Engine}=require('./engine')
    const rows=[]
    for(const count of [1,17])for(const g of [0,1])for(const [label,w] of [
      ['repeat',[1,0]], ['square',[0,-1]], ['bright',[.6,-.8]], ['swap',[.6,-.8]]]){
      const e=new Engine({seed:'transfer',count,g})
      const a=[[1,0],[0,1],[-1,0],w]
      if(label==='swap')[a[0],a[1]]=[a[1],a[0]]
      for(let j=64;j<128;j++){
        const [r,b]=a[(j>>2)&3],c=e.x[j]
        e.x[j]=r*c;e.y[j]=b*c
      }
      const raw=e.measure()
      e.step(1)
      const q=e.measure()
      rows.push([count,g,label,e.x[128],e.y[128],q.norm,raw.energy,q.energy])
    }
    console.log(JSON.stringify(rows))
    """)
    bright={}
    for n,g,label,x,y,norm,energy,end in rows:
        assert abs(norm-6)<1e-10
        assert abs(energy-(18+g*(e.sum()-18)))<1e-10
        assert abs(end-energy)<1e-10
        o=x+1j*y
        if not g or label in ['repeat','square']:
            assert abs(o)<1e-13
        elif label=='bright':
            bright[n]=o
            assert abs(o)>2e-5
            print('Cells',n,'native scalar',o,'magnitude',abs(o))
        else:
            assert abs(o+bright[n])<1e-13

    def rhs(t,z):
        r=np.sqrt(np.mean(abs(z[PAIRS])**2,axis=1))
        v=H@z
        v[PAIRS]+=(r/(1-r))[:,None]*z[PAIRS]
        return -1j*v

    z=np.r_[np.zeros(64),chi*Z[idx]/2,np.zeros(4)]
    sol=solve_ivp(rhs,(0,1),z,method='DOP853',rtol=2e-12,atol=1e-14)
    assert sol.success and abs(sol.y[128,-1]-bright[1])<1e-12
    print('Equal energy registers, scalar controls and independent integration passed')


if __name__=='__main__':
    check()
