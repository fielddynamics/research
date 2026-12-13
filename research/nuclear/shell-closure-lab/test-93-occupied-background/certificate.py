"""Rational bounds for the sharp six-target max error, with a fixed symmetry coefficient."""
from fractions import Fraction as F
from itertools import product, combinations
import numpy as np
from scipy.optimize import linprog
import background as b

proof=b.proof
cube=b.previous.cube
timing=b.previous.timing
pair=proof.pair
D=[x-F('23.29')*r for x,r in zip(pair(proof.observations()[0]),
                                   pair([F(4,z-1) for z in range(10,21,2)]))]
# A +/- 1e-12 amplitude enclosure gives <3e-12 for a squared gain.
# Each coefficient of K is bounded in error by the spectral norm, hence by
# 3e-12. Two prefixes on the six targets use at most 18 such entries.
EPS=F(1,10**10)


def require(ok):
    if not ok:
        raise ArithmeticError('Certificate failed')


def directions():
    timing.constants()
    gains=[F(1,2)]+[F(round(g*10**12),10**12) for g in timing.approximations(3)]
    require(all(abs(x)<1 for x in gains))
    weights=[x*x for x in gains]
    h=cube.base.H64
    c=cube.base.h.PERMS[0]
    q=np.eye(64,dtype=int)+c+c.T
    types=['uniform']+timing.p.TYPES
    raw=np.zeros((64,64),dtype=object)
    for name,w in zip(types,weights):
        mask=[cube.kind(word)==name for word in cube.WORDS]
        raw=raw+(h[:,mask]@h[mask]).astype(object)*(w/64)
    # Orthogonal projection commutes with the kernel by symbol symmetry.
    projected=q.astype(object)@raw*F(1,3)-F(1,256)
    ids=[]
    for row in b.g.read(b.Path(cube.__file__).with_name('pi_ledger.csv')):
        i=cube.index(f"{int(row['a']):03b}/{int(row['b']):03b}")
        if i not in ids:
            ids.append(i)
    require(len(ids)==64)
    tables=dict(cubic=projected,raw=raw,pi=projected[np.ix_(ids,ids)],
                count=np.full((64,64),F(1,64)),flat=q.astype(object)*F(1,3)-F(1,64))
    v={'bilinear':pair(np.diag(projected)[4:10])}
    for tag,k in tables.items():
        entries=[sum(k[i,:i]) for i in range(4,10)]
        v[tag]=pair(entries)
        if tag!='pi':
            require(v[tag][2]==-k[7,6])
    require(v['bilinear'][2]==0)
    return v


def corners(v):
    return [tuple(x+s*EPS for x,s in zip(v,signs)) for signs in product([-1,1],repeat=3)]


def cross(x,y):
    return [x[(j+1)%3]*y[(j+2)%3]-x[(j+2)%3]*y[(j+1)%3] for j in range(3)]


def one_slope(v):
    """Intersection of three slope intervals, evaluated at the box corners."""
    require(all(abs(t)>EPS for t in v))
    lower,upper=[],[]
    for i,j in combinations(range(3),2):
        values=[(u[i]*D[j]-u[j]*D[i])/(2*(abs(u[i])+abs(u[j]))) for u in corners(v)]
        lo,hi=min(values),max(values)
        lower.append(max(F(0),lo,-hi))
        upper.append(max(abs(lo),abs(hi)))
    return max(lower),max(upper)


def two_slopes(v,u,target=D):
    """Chebyshev dual in three dimensions. Signs of the normal are fixed on the box."""
    normals=[cross(x,y) for x,y in product(corners(v),corners(u))]
    for j in range(3):
        col=[w[j] for w in normals]
        require(min(col)>0 or max(col)<0)
    values=[proof.dot(w,target)/(2*sum(map(abs,w))) for w in normals]
    lo,hi=min(values),max(values)
    return max(F(0),lo,-hi),max(abs(lo),abs(hi))


def oracle(columns):
    """Independent linear program on the three paired residuals."""
    X=np.array(columns,dtype=float).T
    y=np.array(D,dtype=float)
    lp=linprog([0]*len(columns)+[1],np.c_[np.r_[X,-X],-2*np.ones(6)],
               np.r_[y,-y],bounds=(None,None),method='highs')
    require(lp.success)
    coef=lp.x[:-1]
    e=(y-X@coef)/2
    np.testing.assert_allclose(max(abs(e)),lp.fun,atol=1e-10,rtol=0)
    return lp.fun,coef,e


def bounds():
    vec=directions()
    rows=[]
    for tag in ('cubic','raw','pi','flat','count'):
        for add in (False,True):
            cols=([vec['bilinear']] if add else [])+[vec[tag]]
            lo,hi=two_slopes(*cols) if add else one_slope(*cols)
            val,beta,e=oracle(cols)
            require(float(lo)-1e-10<=val<=float(hi)+1e-10)
            # Round outwards using integers. The saved limits enclose the exact optimum.
            scale=10**9
            lower=(lo*scale)//1
            upper=-((-hi*scale)//1)
            rows.append(dict(model=('bilinear_' if add else '')+tag,
                      **{f'pair{i+1}':float(x) for i,x in enumerate(vec[tag])},
                      floor_low=lower/scale,floor_high=upper/scale,
                      optimum=val,bilinear_slope=beta[0] if add else '',
                      cubic_slope=beta[-1],Ne_Ca=e[0],Mg_Ar=e[1],Si_S=e[2]))
    return rows


if __name__=='__main__':
    print('Residual differences in MeV',*map(float,D))
    rows=bounds()
    for row in rows:
        print(row['model'],row['floor_low'],row['floor_high'])
    b.save('bounds.csv',rows)
