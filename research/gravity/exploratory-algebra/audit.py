"""One independently evaluated check per supplied label. See README for interpretation."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import csv,io,runpy,contextlib
import sympy as s
from orbit_read import f,components,R,F,h,shear,P,Q,U,T,diag,pairs,w

with contextlib.redirect_stdout(io.StringIO()):
    supplied=runpy.run_path(str(Path(__file__).with_name('exploratory_algebra_50_tests.py')))
items=[]
def check(n,result):
    if n!=len(items)+1 or not bool(result):
        raise AssertionError(n)
    items.append([n,supplied['tests'][n-1][0], 'verified'])

V=[supplied['power']((1,0,0),n) for n in range(63)]
C=[V[i::9] for i in range(9)]
W=[sum(supplied['weight'](v) for v in o) for o in C]
fixed={i for i in range(63) if f.tau(i)==i}
grades=Counter(max(j for j,v in enumerate(a) if v!=0) for a in V)
projective={frozenset(V[i::21]) for i in range(21)}
check(1,len(set(V))==63 and supplied['L'](V[-1])==V[0])
check(2,len(projective)==21 and all(len(o)==3 for o in projective) and
      all(f.mul(i,21)==(i+21)%63 and V[(i+21)%63]==tuple(supplied['mul'](2,q) for q in a)
          for i,a in enumerate(V)))
check(3,fixed==set(range(0,63,9)))
check(4,len(pairs)==28 and set(sum(([a,b] for a,b in pairs),[]))==set(range(63))-fixed)
check(5,Counter(supplied['weight'](v) for v in V)=={1:9,2:27,3:27})
check(6,{frozenset(o) for o in C}=={frozenset(o) for o in supplied['orbits7']})
check(7,all(len(set(o))==7 and supplied['L9'](o[-1])==o[0] for o in C))
check(8,len(list(combinations(C,4)))==126)
check(9,len(set(W))==3)
check(10,W==[18,16,14]*3)
unif=s.ones(7,1)/7
floor=s.Rational(1,28)
def cost(u):
    return u.dot(u)/4
check(11,cost(unif)==floor)
check(12,all(cost(s.eye(7)[:,i])>floor for i in range(7)))
check(13,Counter(f.norm(i) for i,j in pairs)=={g:4 for g in f.F8_STAR})
check(14,Counter(f.norm(i) for i in range(21))=={g:3 for g in f.F8_STAR})
check(15,Counter(f.norm(i) for i in range(63))=={g:9 for g in f.F8_STAR})
geom=Counter(name.split('_')[1] for name,d in f.GEOM)
check(16,geom=={'vertex':8,'edge':12,'opposite':8})
Y=[s.diag(*[sign if j in f.S else 1 for j in f.POINTS]) for sign in (1,0,-1)]
A,B,D=[z.trace() for z in Y]
inverse=1+geom['vertex']*B+1/s.Integer(sum(geom.values()))
check(17,inverse==s.Rational(3837,28))
check(18,B**2==289)
check(19,D**2==169)
def excess(z):
    return s.cancel((f.cycle_cost(f.source(z))-floor)/(f.local_cost()-floor))
check(20,excess(0)==s.Rational(2,289))
check(21,excess(-1)==s.Rational(8,169))
z=s.Symbol('z')
slopes=[s.diff(s.prod(1+z*r for r in y.diagonal()),z).subs(z,0) for y in Y]
check(22,slopes[1]/slopes[2]==s.Rational(17,13))
check(23,all(supplied['power'](v,63)==v for v in V+[(0,0,0)]))
check(24,sum(W)==144)
check(25,len(list(combinations(pairs,2)))==378)
check(26,len(list(combinations(projective,2)))==210)
check(27,Counter(d for _,d in f.GEOM)=={d:4 for d in range(1,8)})
x=s.symbols('x',positive=True)
mu=lambda a:a/(1+a)
check(28,mu(s.Integer(1))==s.Rational(1,2))
check(29,s.cancel(mu(x)+mu(1/x)-1)==0)
# Drained AQUAL primitive F(y)=integral_0^y mu(sqrt(v)) dv.
v=s.symbols('v',positive=True)
primitive=s.integrate(2*v*mu(v),(v,0,x))
check(30,s.limit(primitive,x,0)==0 and s.simplify(s.diff(primitive,x)-2*x*mu(x))==0)
check(31,[len(t) for t in components(R)]==[7]*4)
check(32,Counter(W)=={18:3,16:3,14:3})
check(33,cost(unif)>0 and (s.eye(7)/4).is_positive_definite)
check(34,all(Counter(f.norm(i) for a in subset for i in range(a,63,9))==
             {g:4 for g in f.F8_STAR} for subset in combinations(range(9),4)))
check(35,{i for i in range(21) if f.tau(i)%21==i}=={i%21 for i in fixed})
check(36,all(f.tau(i)==j and f.tau(j)==i for i,j in pairs) and len(pairs)==28)
K=len({d for _,d in f.GEOM if f.odd(d)})
check(37,K*(2*K-1)==sum(geom.values()))
check(38,grades=={0:3,1:12,2:48})
g=s.symbols('g:21')
shift=s.eye(21)[:,list(range(1,21))+[0]]
ret=shift*s.diag(*g)
cycle=ret**21
check(39,cycle==s.eye(21)*s.prod(g) and s.Poly(cycle[0,0],*g).total_degree()==21)
check(40,f.B.det()!=0)
check(41,1/inverse==s.Rational(28,3837))
check(42,s.Rational(1,10**45)<inverse**(-21)<s.Rational(1,10**44))
check(43,s.cancel(slopes[1]*cycle[0,0]/slopes[2]-17*s.prod(g)/13)==0)
check(44,f.source(1)==unif and A==21)
check(45,B==17 and B==slopes[1])
check(46,D==13 and D==slopes[2])
t=s.symbols('t:6')
u=s.Matrix([*t,1-sum(t)])
check(47,s.expand(cost(u)-floor-cost(u-unif))==0)
check(48,len(set(f.GEOM))==28 and f.H*s.ones(28,1)==4*s.ones(21,1))
check(49,Counter(d for name,d in f.GEOM if 'edge' in name)=={3:4,5:4,6:4})
# Replace the original test-count check with the full matrix identity.
check(50,(Q+7*T)/8==P and len(components(R,h(1),h(2),h(4),F))==2)
with open('audit.csv','w',newline='') as out:
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow(['id','supplied_label','independent_check','original_form'])
    for row in items:
        n=row[0]
        flag=('literal True' if n in (1,2,29,30,32,38,40,42,43,44,47) else
              'self comparison' if n in (22,28,39,45,46,49) else
              'count guard' if n==50 else 'other')
        writer.writerow(row+[flag])
print('Independent checks passed:',len(items))
print('L^9 Hamming sums:',W)
print('Vector grades:',dict(grades),'scan determinant:',f.B.det())
print('Candidate power:',s.N(inverse**(-21),9))
