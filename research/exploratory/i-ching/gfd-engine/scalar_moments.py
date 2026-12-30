"""The first spatial scalar is a sixth-degree alternating multipole. See RANGE.md."""
from itertools import permutations, product
from math import prod, factorial
import numpy as np
from reference.gfd64.model import T, parity
from memory_audit import js


def run():
    c=(-2,0,1,2)
    orbit={tuple(np.array(c)@T[list(p)]):parity(p) for p in permutations(range(4))}
    assert len(orbit)==24 and orbit[-5,-3,-1]==1
    moments={}
    for powers in product(range(7), repeat=3):
        if sum(powers)>6:
            continue
        moment=sum(s*prod(int(xi)**k for xi,k in zip(x,powers)) for x,s in orbit.items())
        if sum(powers)<6:
            assert moment==0
        if moment:
            moments[powers]=moment
    print('Nonzero signed moments through order six',moments)
    assert len(moments)==6
    # Identity of homogeneous degree-six polynomials, checked on a product grid.
    for k in product(range(7),repeat=3):
        d=list(map(int,T@k))
        delta=prod(d[j]-d[i] for j in range(4) for i in range(j))
        power6=sum(s*int(np.dot(x,k))**6 for x,s in orbit.items())
        assert power6==factorial(6)*4*delta
    data=js("""
    const s=require('./range_study')
    const rows=[]
    for(const d of [5,6,7]){
      const e=s.create(d); e.step(2)
      const orbit=[]
      e.cells.sites.forEach((p,i)=>{
        if(p.reduce((v,z)=>v+z*z,0)===35)orbit.push([p,e.x[i*132+128],e.y[i*132+128]])
      })
      rows.push(orbit)
    }
    console.log(JSON.stringify(rows))
    """)
    for n,row,target in zip((147,239,363),data,(5.33052450,5.33052546,5.33052547)):
        z={tuple(p):complex(a,b) for p,a,b in row}
        assert z.keys()==orbit.keys()
        ref=z[-5,-3,-1]
        err=max(abs(z[p]/ref-s) for p,s in orbit.items())
        assert err<1e-9 and abs(abs(ref)*1e9-target)<2e-8
        print(n,'cells, peak',abs(ref),'relative parity residual',err,'mean',abs(sum(z.values()))/24)


if __name__=='__main__':
    run()
