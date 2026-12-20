"""Run python v4.py with SymPy and mpmath."""
import sympy as s
import csv
from model import I, F, Id, C, S, M, T, B, v
u=B.inv()[0,:]
print('dual',u)
print('Gram polynomial',s.factor((B.T*B).charpoly().as_expr()))
N=T**21
assert N!=N.T
p=(729*T).charpoly().as_poly()
print(s.factor(p.as_expr()))
print('simple',p.is_sqf,N.charpoly().as_poly().is_sqf)
roots=sorted([a/729 for a in p.nroots(n=42,maxsteps=300)],key=lambda z:-abs(complex(z)))
for z in roots[:7]: print(z.evalf(12),abs(complex(z)),complex(z)**21)
O=s.Matrix.vstack(*[v.T*T**j for j in range(21)])
print('O',O.to_DM().rank())
# Rational Rouche disks for all roots of p(z) at scale 729.
# Compare the linear Taylor term to all others using L1 upper bounds.
def upper(a):
    x,y=a.expand().as_real_imag()
    return abs(x)+abs(y)
def lower(a):
    x,y=a.expand().as_real_imag()
    return max(abs(x),abs(y))
centres=[]
rad=s.Rational(1,10**20)
for z in roots:
    parts=z.as_real_imag()
    c=sum(f*s.Rational(s.floor(q*729*10**25+s.Rational(1,2)),10**25) for f,q in zip((1,s.I),parts))
    centres.append(c)
    a=[s.Integer(0)]
    for coeff in p.all_coeffs():
        a=[(c*t+prev).expand() for t,prev in zip(a+[0],[coeff]+a)]
    assert lower(a[1])*rad>upper(a[0])+sum(upper(a[k])*rad**k for k in range(2,len(a)))
assert all(lower(c-d)>2*rad for i,c in enumerate(centres) for d in centres[:i])
for i,c in enumerate(centres):
    for d in centres[i+1:]:
        if d!=c.conjugate():
            assert s.expand(c*c.conjugate()-d*d.conjugate())>2*rad*(upper(c)+upper(d))+2*rad**2
import mpmath as mp
mp.mp.dps=75
def mpq(x):
    return mp.mpf(int(x.p))/int(x.q)
def svd(X):
    return mp.svd(mp.matrix([[mpq(q) for q in row] for row in X.tolist()]), compute_uv=False)
sv=svd(O)
print('O singular extrema and condition',*[mp.nstr(a,15) for a in (sv[0],sv[20],sv[0]/sv[20])])
print('log rate ratio',mp.nstr(mp.log(mp.mpf(9)/2)/mp.log(mp.mpf(9)/5),16))
assert T.det()==s.Rational(5**18*2**30,9**48)
assert N.det()==T.det()**21
assert (C**21)==Id and (S*M).T==S*M
assert B.det()==-2**19 and B.inv().T==s.Matrix.hstack(*[C**j*u.T for j in range(21)])
assert (B.T*B).eigenvals()=={1:1,2:12,8:6,16:2}
assert O.to_DM().rank()==21
assert p.is_irreducible and N.charpoly().as_poly().is_sqf
print('All roots certified, radius',rad,'in units of 729*T.')
print('Number real',sum(int(bool(c.is_real)) for c in centres))
print('Leading radii and gaps')
for m in (1,21):
    a,b=[abs(z).evalf(25)**m for z in [roots[0],roots[2]]]
    print(m,a,b,a-b,b/a)
with open('spectrum.csv','w',newline='') as out:
    writer=csv.writer(out)
    writer.writerow(['step_real','step_imag','step_modulus','cycle_real','cycle_imag','cycle_modulus','scaled_disk_x','scaled_disk_y'])
    for z,c in zip(roots,centres):
        row=[]
        for k in (1,21):
            a,b=(z**k).evalf(30).as_real_imag()
            row.extend([a.evalf(18),b.evalf(18),abs(z).evalf(24)**k])
        writer.writerow(row+list(c.as_real_imag()))
# Check the transposition mixture and a distinct decomposition.
from itertools import combinations
assert 9*F==s.Matrix([[6,1,1,1],[1,4,2,2],[1,2,4,2],[1,2,2,4]])
def perm(i,j):
    idx=list(range(4))
    idx[i],idx[j]=idx[j],idx[i]
    return I[:,idx]
pairs=list(combinations(range(4),2))
weights={(i,j):s.Rational(1 if i==0 else 2,9) for i,j in pairs}
assert sum(weights.values())==1
assert sum((w*perm(i,j) for (i,j),w in weights.items()),s.zeros(4))==F
assert perm(0,1)+perm(2,3)==I+perm(0,1)*perm(2,3)
print('Both decompositions verified.')
for name,A in [('shift_decoder',B.inv().T),('engine_decoder',O.inv(method='DM'))]:
    assert A*(B.T if name=='shift_decoder' else O)==Id
    with open(name+'.csv','w',newline='') as out:
        csv.writer(out).writerows(A.tolist())

# Bond logarithm, trace preservation and decoder file round trips.
mean=s.ones(4)/4
d=s.Matrix([3,-1,-1,-1])
central=d*d.T/12
dark=I-mean-central
assert all(P==P.T==P*P for P in (mean,central,dark))
assert 9*F==9*mean+5*central+2*dark
a,b=s.symbols('a b')
rates=-a*central-b*dark
assert rates*s.ones(4,1)==s.zeros(4,1)
assert rates[0,1]==a/4 and rates[1,2]==b/3-a/12
assert sum((w*perm(i,j).T*perm(i,j) for (i,j),w in weights.items()),s.zeros(4))==I
assert all(perm(i,j)*mean==mean for i,j in pairs)
for name,read in [('shift_decoder',B.T),('engine_decoder',O)]:
    with open(name+'.csv',newline='') as file:
        decoder=s.Matrix([[s.Rational(q) for q in row] for row in csv.reader(file)])
    assert decoder*read==read*decoder==Id
print('Bond projectors, swap normalization, rates and decoder CSVs verified.')
