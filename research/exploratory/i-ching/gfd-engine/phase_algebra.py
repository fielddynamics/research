"""Exact phase optimum and all six-line Walsh preparations. See PHASE_ALGEBRA.md."""
from itertools import permutations, product
import numpy as np
import sympy as sp
from reference.gfd64.model import full, act, chi, T
from line_gate import tile
from memory_audit import js


def characters():
    ids=np.array([tile(i) for i in range(64)])
    h2=(2*full()).astype(int)
    assert np.array_equal(h2,2*full())
    changes=[act(p).argmax(axis=0) for p in permutations(range(4))]
    active=[]
    for m in range(64):
        sign=np.array([(-1)**((m&i).bit_count()) for i in range(64)])
        z=np.zeros(132,dtype=int)
        z[64+ids]=sign*chi[ids]
        time=(ids[m]<16)*chi[ids[m]]
        assert z.sum()==16*time
        assert (h2@h2@z)[128]==128*time
        v=z[64:128]
        assert any(np.array_equal(v[p],-v) for p in changes)==(not time)
        if time: active.append(m)
    assert active==[29,30,43,46,51,53]
    data=js("""
    const {Engine}=require('./engine'), rows=require('./circulation').pascal()
    console.log(JSON.stringify([0,1].map(g=>rows.map(({tile,sign},m)=>{
      const e=new Engine({seed:'transfer',g})
      for(let i=0;i<64;i++){
        if((i&m).toString(2).split('1').length%2===0)e.x[64+rows[i].tile]*=-1
      }
      e.step(.2)
      return [e.x[128],e.y[128],tile<16?sign:0]
    }))))
    """)
    for g,x in enumerate(data):
        q=np.array(x)
        assert np.array_equal(q[:,2],(ids<16)*chi[ids])
        assert np.array_equal(np.flatnonzero(np.hypot(*q[:,:2].T)>1.e-8),active)
        assert np.max(abs(q[:,:2]+q[:,2,None]*q[29,:2]))<1.e-11
        print('g',g,'active masks',active,'scalar at mask 29 t=.2',q[29,:2])


def optimum():
    z,r,e,p=sp.symbols('z r e p')
    f=z**4-r*z**3+e*z**2-r*p*z+p
    residual=r*z*z*f.diff(z,2)+(z*z-3*r*z-1)*f.diff(z)-(4*z+r)*f
    assert sp.Poly(residual,z).all_coeffs()==[
        -2*e+4*r**2-4,-5*e*r+3*r*p+3*r,
        -2*e+4*p*r**2-4*p,0]
    candidates=[{p:1,e:sp.Rational(6,5),r:sp.sqrt(sp.Rational(8,5))},
                {p:-1,e:0,r:1}]
    values=[]
    for sol in candidates:
        assert sp.simplify(residual.subs(sol))==0
        values.append(sp.simplify(sol[r]**2*abs(sp.discriminant(f.subs(sol),z))))
    assert values==[sp.Rational(442368,3125),108]
    limits=(np.sqrt(.4)+np.array([1,-1])*np.sqrt(1.2))/2
    alpha,beta=np.arccos(limits)
    angles=np.array([alpha,-alpha,beta,-beta])
    y=np.array([-2,0,1,2])
    def det(a):return np.linalg.det(np.exp(1j*np.outer(a,y)))
    peak=384*np.sqrt(15)/125
    assert abs(abs(det(angles))-peak)<1.e-12
    line1,line4=beta-alpha,-beta-alpha
    two_line=np.array([0,line4,line1,line1+line4])
    assert np.allclose(two_line+alpha,angles[[0,3,2,1]])
    assert abs(abs(det(two_line))-peak)<1.e-12
    for word in product(range(4),repeat=4):
        assert abs(det(np.array(word)*np.pi/2))<1.e-12
    for v in [angles,np.array([.1,.5,2.,1.1]),np.array([1.,0.,.5,2.1])]:
        k=-T.T@v/4
        orbit=np.exp(-1j*np.outer(T@k,y))
        assert abs(det(v)-np.exp(1j*v.mean())*np.linalg.det(orbit))<1.e-12
    print('Maximum determinant magnitude',peak,'angles',angles,'t^10 coefficient at g=1',peak/17280)


if __name__=='__main__':
    optimum()
    characters()
