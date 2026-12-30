"""Dyadic Pascal orbits and exact linear propagation. See DUAL16.md."""
from fractions import Fraction
from itertools import permutations
from math import factorial, prod
import numpy as np
from scipy.sparse.csgraph import dijkstra

from lattice_scale import build
from memory_audit import js
from reference.gfd64.model import T, parity, chi


def exponents(h):
    return np.array([-2*h,0,h,h+1])


def orbit(h):
    return {tuple(exponents(h)@T[list(p)]):parity(p) for p in permutations(range(4))}


def scaled(h,q):
    # Hold physical Pascal coordinates fixed, i.e. divide the position by 8h.
    d=(T@q)/8
    return np.linalg.det(np.exp(-1j*np.outer(d,exponents(h)/h)))


def contraction(q):
    d=(T@q)/8
    v=np.exp(-1j*d)
    return np.linalg.det(np.column_stack([np.exp(2j*d),np.ones(4),v,-1j*d*v]))


def verify_orbits():
    q=np.array([1.,2.,4.])
    d=T@q.astype(int)
    delta=prod(int(d[j]-d[i]) for j in range(4) for i in range(j))
    assert delta!=0
    data=js("""
      const s=require('./range_study'), a=require('./circulation').pascal()
      console.log(JSON.stringify({rows:a.filter(v=>v.sign),sizes:[5,9,17].map(d=>{
        const b=s.ball(d)
        const h=(d-1)/4
        return [b.sites.length,b.sites.filter((p,i)=>b.layer[i]===d &&
          p.map(Math.abs).sort((a,b)=>a-b).join()===[2*h-1,2*h+1,4*h+1].join())]
      })}))
    """)
    for h,(n,pts) in zip([1,2,4],data['sizes'],strict=True):
        assert set(map(tuple,pts))==orbit(h).keys()
        assert len(pts)==24
        print('JS geometry',h,n,'sites with the expected 24-point orbit')
    for depth in range(3,16):
        h=2**(depth-3)
        positions=orbit(h)
        assert len(positions)==24
        for row in data['rows']:
            p=tuple(map(int,row['word']))
            f=p[0]^p[1]^p[2]
            e=np.zeros(4,dtype=int)
            for digit in p+(f,)*(depth-3):
                e*=2
                e[digit]+=1
            x=tuple(-e@T)
            assert row['weight']==105 and positions[x]==row['sign']
            assert sum(abs(2*h-e))==4*h+1 and np.dot(x,x)==24*h*h+8*h+3
        power=[sum(s*int(np.dot(x,q))**j for x,s in positions.items()) for j in range(7)]
        assert power[:6]==[0]*6
        assert power[6]==factorial(6)*delta*h**3*(3*h+1)*(h+1)//2
        direct=sum(s*np.exp(-1j*np.dot(x,q)/(8*h)) for x,s in positions.items())
        assert abs(direct-scaled(h,q))<1e-13
    assert abs(contraction(q))>.001
    assert abs(2**16*scaled(2**16,q)-contraction(q))<1e-4
    print('PASS dyadic positions, low moments and confluent limit',contraction(q))


def onset(h,depth,stop):
    xyz,layers,H,_=build(depth)
    target=exponents(h)@T
    site,=np.where((xyz==target).all(1))[0]
    assert layers[site]==4*h+1
    scalar=132*site+128
    # Graph distance to any occupied source tile ignores signs and amplitudes.
    dist=dijkstra(abs(H),indices=64+np.flatnonzero(chi),unweighted=True,min_only=True)
    shortest=int(dist[scalar])
    vals=np.rint(36*H.data).astype(np.int64)
    assert np.array_equal(vals,36*H.data)
    # Multiply the scalar row by 36H repeatedly. At each step discard only
    # terms that cannot reach the signed launch by the requested last power.
    row={scalar:1}
    for j in range(1,stop+1):
        new={}
        for i,v in row.items():
            if v:
                for t in range(H.indptr[i],H.indptr[i+1]):
                    k=H.indices[t]
                    if dist[k]<=stop-j:
                        new[k]=new.get(k,0)+v*int(vals[t])
        row=new
        num=sum(row.get(i+64,0)*int(s) for i,s in enumerate(chi))
        if num:
            a=Fraction(num,2*36**j)
            print('h, graph depth, sites, target, shortest, first, coefficient',
                  h,depth,len(xyz),target,shortest,j,a,flush=True)
            return shortest,j,a
    raise AssertionError('No scalar coefficient through requested order')


def run():
    verify_orbits()
    for h,depth,n,den in [(1,5,48128,729),(2,9,7522746368,531441),
                          (2,11,7522746368,531441),(4,17,927369542185309437952,282429536481)]:
        order=14*h+2
        assert onset(h,depth,order)==(12*h+3,order,Fraction(n,den))
    print('PASS exact linear powers on four open graphs')


if __name__=='__main__':
    run()
