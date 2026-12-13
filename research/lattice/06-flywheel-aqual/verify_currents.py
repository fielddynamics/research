"""Read the actual Stage VII currents, then test a proposed directional cubic."""
import itertools
import csv
import numpy as np
import sympy as sp
from scipy.linalg import expm
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parents[1] /
    'hadamard-null-cone-vortex-flywheel' / 'closure-audit')]
import stage_vii as model
import ring

S=sp.Matrix(model.S)
x,y,z=sp.symbols('x y z',real=True)
a,b,c=sp.symbols('a b c',real=True)
v=sp.Matrix([x,y,z])
axis=sp.Matrix([a,b,c])
X=sp.Matrix.hstack(*(axis.cross(e) for e in sp.eye(3).columnspace()))
Q=sp.Matrix(4,4,lambda i,j:S.row(i).cross(S.row(j)).dot(axis))
assert S.T*S==4*sp.eye(3) and Q==-S*X*S.T
assert Q*S==-4*S*X and Q*sp.ones(4,1)==sp.zeros(4,1)
assert -S.T*Q*S/16==X
# Compare to the original lattice tensor, with cube labels reordered (+s_i,-s_i).
ids=[ring.cube.index(tuple((1-v)//2 for v in row)) for row in np.vstack([model.S,-model.S])]
K=ring.K.extract(ids,ids)
D=ring.D.extract(ids,ids)
T1=(K-D*K*D)/(2*sp.sqrt(3))
body={a:1/sp.sqrt(3),b:1/sp.sqrt(3),c:1/sp.sqrt(3)}
qbody=Q.subs(body)/8
assert sp.Matrix.vstack(sp.zeros(4).row_join(qbody),(-qbody.T).row_join(sp.zeros(4)))==-T1
assert (S.T*qbody*S)==-2*X.subs(body)
print('Full normalized central current equals -T1 in chamber order.')
cubic=lambda t:sum(u**3 for u in t)/24
assert sp.expand(cubic(S*v)-x*y*z)==0
Y=sp.prod(X*v)
assert sp.expand(cubic(-Q*S*v/4)-Y)==0
lap=sp.factor(sum(sp.diff(Y,k,2) for k in v))
assert sp.expand(lap+2*sp.Matrix([b*c,c*a,a*b]).dot(X*v))==0
for normal in itertools.product((-1,1),repeat=3):
    assert lap.subs(dict(zip(axis,normal)))==0
for i in range(3):
    assert Y.subs(dict(zip(axis,sp.eye(3)[:,i])))==0
assert lap.subs({a:1,b:2,c:3})!=0
print('Harmonicity condition:',lap)
# Conservative all-time Stage VII bound for the diagonal circular preparation:
# nonzero q_i have modulus 2/sqrt(3); max |q_j-q_k|=2.
bound=sp.simplify(6*(2*sp.sqrt(22)/99)/(sp.Rational(73,77)))
assert 0<bound<1
print('All-time upper bound on individual ring bond correction fraction:',bound,float(bound))

def spinor(n):
    u=np.eye(3)[np.argmin(abs(n))]
    u=u-n*(n@u)
    u/=np.linalg.norm(u)
    return (u+1j*np.cross(n,u))/np.sqrt(2)

def currents(p):
    i=[model.inner[0,k] for k in range(4)]
    j=[model.inner[1,k] for k in range(4)]
    return model.current(p,1.)[np.ix_(i,j)]

def check():
    assert np.count_nonzero(np.triu(model.H,1))==104
    frame=model.S
    start=np.array([1/3,1.,0.])
    start/=np.sqrt(start@model.G@start)
    probe=np.random.default_rng(123).normal(size=(3,100))
    probe/=np.linalg.norm(probe,axis=0)
    rows=[]
    for name,vec in [('body',[1,1,1]),('axis',[0,0,1]),('generic',[1,2,3])]:
        n=np.array(vec)/np.linalg.norm(vec)
        initial=model.embed(spinor(n))@start
        for t in (0.,.03,.2,1.,3.,9.):
            p=expm(-1j*t*model.H)@initial
            nc=np.vdot(p[24:32],p[24:32]).real
            J=currents(p)
            assert abs(p[32])<1e-13
            assert np.linalg.norm(J+J.T)<1e-13 and np.linalg.norm(J.sum(axis=1))<1e-13
            # Amplitude sensitivity of the CENTRAL-bond current sums. No normalization
            # change of the Hamiltonian, finite difference on a probe state only.
            d=frame@probe[:,0]
            def mod(sign):
                state=p.copy()
                state[28:32]*=1+sign*d/8
                return currents(state).sum(axis=1)
            np.testing.assert_allclose(4*(mod(1)-mod(-1)),J@d,atol=2e-14)
            ring=[]
            for h,i in itertools.product(range(2),range(4)):
                js=[j for j in range(4) if j!=i]
                if (i+h)%2:js.reverse()
                ports=[model.outer[h,i,j] for j in js]
                ring.extend([model.current(p,1.)[x,y] for x,y in zip(ports,ports[1:]+ports[:1])])
            # Four oriented ring means in each chamber. Recover v from all
            # 33 amplitudes in the unit-metric embed() convention.
            means=np.array(ring).reshape(2,4,3).mean(axis=-1)
            coeff=np.linalg.lstsq(model.embed(spinor(n)),p,rcond=None)[0]
            np.testing.assert_allclose(means[0],abs(coeff[1])**2*(frame@n)/6,atol=1e-14)
            np.testing.assert_allclose(means[1],-means[0],atol=1e-14)
            if name=='body':
                current8=model.current(p,1.)[24:32,24:32]
                np.testing.assert_allclose(current8,-nc*np.array(T1,float),atol=2e-14)
                assert np.min(abs(np.array(ring)))>1e-5
                assert all(min(group)*max(group)>0 for group in np.reshape(ring,(8,3)))
            err=''
            if t:
                assert nc>0
                cross=-frame.T@J@frame/(2*nc)
                expected=np.cross(n,probe.T).T
                np.testing.assert_allclose(cross@probe,expected,atol=2e-12)
                j=means[0]
                axial=np.outer(j,j)/(j@j)
                B=(-2*J/nc+axial)@frame/2
                np.testing.assert_allclose(B.T@B,np.eye(3),atol=2e-12)
                np.testing.assert_allclose(B@probe,frame@(expected+np.outer(n,n@probe))/2,atol=2e-12)
                target=np.prod(expected,axis=0)
                actual=np.sum((-2*J@frame@probe/nc)**3,axis=0)/24
                err=np.max(abs(actual-target))
                assert err<1e-12
            else:
                assert nc==0 and np.max(abs(J))==0
            rows.append(dict(axis=name,time=t,core_occupation=nc,core_bonds=int(np.sum(abs(J)>1e-13)),
                          min_abs_ring_bond=min(map(abs,ring)),max_cubic_error=err))
    with open(HERE / 'check.csv','w',newline='') as file:
        out=csv.DictWriter(file,fieldnames=rows[0],lineterminator='\n')
        out.writeheader()
        out.writerows(rows)
    print('18 full graph snapshots, 1500 nonempty-core directional probes.')
    print('Max absolute cubic error',max(t['max_cubic_error'] for t in rows if t['time']))
if __name__=='__main__':
    check()
