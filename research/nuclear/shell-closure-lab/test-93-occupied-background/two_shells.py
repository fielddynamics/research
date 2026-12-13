"""Exact two-shell obstruction plus a certified fixed-clock bound."""
from itertools import product
from fractions import Fraction as F
import csv
import numpy as np
import sympy as sp
from scipy.optimize import linprog
import background as b
from certificate import EPS,require,two_slopes,oracle,directions

cube=b.previous.cube
Z=list(range(10,30,2))
PAIRS=[(0,5),(1,4),(2,3),(6,9),(7,8)]
NORMAL=(-1,-2,4,2,1)


def pairs(seq):
    return [seq[i]-seq[j] for i,j in PAIRS]


def masses():
    def values(file,key):
        with (b.LAB/'data'/file).open() as f:
            return {(int(t['Z']),int(t['N'])):F(t[key])/1000 for t in csv.DictReader(f)}
    m=values('ame2020_mass_excess.csv','mass_excess_keV')
    s=values('ame2020-sigma.csv','sigma_keV')
    points=[[(z-i,z-j) for i,j in product((0,2),repeat=2)] for z in Z]
    contrasts=[sum(a*m[p] for a,p in zip((-1,1,1,-1),pts)) for pts in points]
    errors=[sum(s[p] for p in pts) for pts in points]
    require(contrasts[:6]==b.proof.observations()[0])
    r=pairs([F(4,z-1) for z in Z])
    d=[x-F('23.29')*y for x,y in zip(pairs(contrasts),r)]
    return d,[errors[i]+errors[j] for i,j in PAIRS]


def pattern(q):
    n=np.count_nonzero(q)
    return f'one type {n}' if cube.kind(q)=='one type' else cube.kind(q)


def design():
    h=cube.base.H64
    c=cube.base.h.PERMS[0]
    q=np.eye(64,dtype=int)+c+c.T
    classes=list(dict.fromkeys(map(pattern,cube.WORDS)))
    require(len(classes)==7)
    blocks=[]
    for name in classes:
        mask=[pattern(w)==name for w in cube.WORDS]
        k=h[:,mask]@h[mask]
        # Keep integer sums. Bilinear columns have factor 192, cubic factor 64.
        blocks.append([pairs(np.diag(q@k)[4:14]),pairs(np.tril(k,-1).sum(1)[4:14])])
    return classes, np.array(blocks,dtype=int).transpose(1,2,0)


def free_bound():
    d,err=masses()
    classes,(p,u)=design()
    mat=sp.Matrix(np.column_stack([p,u]))
    require(mat.rank()==4 and mat.T*sp.Matrix(NORMAL)==sp.zeros(14,1))
    offset=sum(n*x for n,x in zip(NORMAL,d))
    denom=2*sum(map(abs,NORMAL))
    floor=abs(offset)/denom
    uncertainty=sum(abs(n)*x for n,x in zip(NORMAL,err))/denom
    # Construct a rational fit on independent columns, then pair midpoints can
    # absorb every even part of the target. No nuclear prediction is involved.
    e=[2*floor*(1 if n*offset>0 else -1) for n in NORMAL]
    rhs=sp.Matrix([y-x for y,x in zip(d,e)])
    basis=mat[:,list(mat.rref()[1])]
    beta=basis.gauss_jordan_solve(rhs)[0]
    require(basis*beta==rhs)
    require(floor-uncertainty>F(1,5))
    print('Classes',classes)
    print('192 times projected bilinear directions\n',p)
    print('64 times raw cubic directions\n',u)
    print('Joint rank',mat.rank(),'normal',NORMAL)
    print('Observed weighted residual',offset,float(offset))
    print('Sharp relaxed optimum',floor,float(floor),'uncertainty radius',float(uncertainty))
    return floor,uncertainty


def fixed_clock():
    d,_=masses()
    classes,(p,u)=design()
    weights=dict(zip(['uniform']+b.previous.timing.p.TYPES,
        [F(1,2)]+[F(round(g*10**12),10**12) for g in b.previous.timing.approximations(3)]))
    w=[weights['one type' if name.startswith('one type') else name]**2 for name in classes]
    v=[sum(F(int(x),192)*s for x,s in zip(row,w)) for row in p]
    z=[sum(F(int(x),64)*s for x,s in zip(row,w)) for row in u]
    six=directions()
    require(v[:3]==six['bilinear'] and z[:3]==six['raw'])
    # The first, second, fifth pair alone furnish a rigorous lower bound.
    # With at most 26 entries, 3e-12 per entry, EPS still encloses each sum.
    active=[0,1,4]
    lo,_=two_slopes([v[i] for i in active],[z[i] for i in active],[d[i] for i in active])
    # Feasible common coefficients, rounded after the LP. Account for the enclosure.
    a,beta=F('-51.41547526'),F('-69.99131686')
    hi=max(abs(obs-a*x-beta*y) for obs,x,y in zip(d,v,z))/2+EPS*(abs(a)+abs(beta))/2
    require(F('0.7053317')<lo<=hi<F('0.7053320'))
    X=np.array([v,z],float).T
    target=np.array(d,float)
    lp=linprog([0,0,1],np.c_[np.r_[X,-X],-2*np.ones(10)],np.r_[target,-target],
               bounds=(None,None),method='highs')
    require(lp.success and float(lo)<=lp.fun<=float(hi))
    _,fit,_=oracle([six['bilinear'],six['raw']])
    print('Sharp fixed-clock optimum in',float(lo),float(hi))
    print('Frozen six-fit slopes',fit)
    print('Later pairs, unavoidable errors with frozen slopes',abs(target-X@fit)[3:]/2)
    names=['Ne20-Ca40','Mg24-Ar36','Si28-S32','Ti44-Ni56','Cr48-Fe52']
    b.save('pairs.csv',[dict(pair=name,required=obs,weight=weight,bilinear=x,raw_cubic=y,
        frozen_six_fit=h,ten_fit=k) for name,obs,weight,(x,y),h,k in
        zip(names,target,NORMAL,X,X@fit,X@lp.x[:2])])
    return float(lo),float(hi)


if __name__=='__main__':
    free_bound()
    fixed_clock()
