"""Proof 32. Standalone rational checks. Optional --lab cross-checks source CSVs."""
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations, product
from math import isclose
import argparse
import csv

HERE = Path(__file__).resolve().parent
LAB = HERE.parent.parent / 'research/nuclear/shell-closure-lab'
LINES = ('Ne20', 'Mg24', 'Si28', 'S32', 'Ar36', 'Ca40')
CORNERS = [(z-i,z-j) for z in range(10,21,2) for i,j in product((0,2),repeat=2)]
COUNT = 0


def check(label, ok):
    global COUNT
    if not ok:
        raise AssertionError('FAIL '+label)
    COUNT += 1
    print('PASS',label)


def read(path):
    with path.open(newline='') as fp:
        return list(csv.DictReader(fp))


def key(row):
    return int(row['Z']),int(row['N'])


def compare_source():
    data = LAB/'data'
    m = {key(r):r for r in read(data/'ame2020_mass_excess.csv')}
    e = {key(r):r for r in read(data/'ame2020-sigma.csv')}
    for r in read(HERE/'masses.csv'):
        k = key(r)
        if not (r['element']==m[k]['element'] and F(r['mass_excess_keV'])==F(m[k]['mass_excess_keV'])
                and F(r['sigma_keV'])==F(e[k]['sigma_keV'])):
            raise AssertionError(k)
    data86=read(LAB/'test-86-three-neighbor/forecasts.csv')
    subset={r['isotope']:r for r in data86 if r['isotope'] in LINES}
    expected = observations()[0]
    for name,d in zip(LINES, expected):
        row=subset[name]
        if row['stencil']!='h2' or not isclose(float(row['D_observed']),float(d),rel_tol=0,abs_tol=1e-10):
            raise AssertionError(name)
    print('Source comparison passed for all 19 mass records and six Test 86 targets.')


def observations():
    rows=read(HERE/'masses.csv')
    m={key(r): -F(r['mass_excess_keV'])/1000 for r in rows}
    sig={key(r): F(r['sigma_keV'])/1000 for r in rows}
    v=[m[z,z]-m[z-2,z]-m[z,z-2]+m[z-2,z-2] for z in range(10,21,2)]
    err=[sum(sig[z-i,z-j] for i,j in product((0,2),repeat=2)) for z in range(10,21,2)]
    return v,err


def U(i,L=6):
    return F(i*(L-i),L)


def H(i,j):
    u,v=U(i),U(j)
    return u*v/(u+v) if u+v else F(0)


def mixed(f,i,j):
    return f(i,j)-f(i-1,j)-f(i,j-1)+f(i-1,j-1)


def diag(f):
    return [mixed(f,i,i) for i in range(1,7)]


def pair(v):
    return [v[i]-v[5-i] for i in range(3)]


def sign(x):
    return int(x>0)-int(x<0)


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def fit_free(v,r):
    # An arbitrary even correction is optimized by pair midpoints.
    actual=[]
    for i in range(3):
        actual.append((v[i]+v[5-i]-r[i]-r[5-i])/2)
    return actual+actual[::-1]


def digest():
    rows=read(HERE/'masses.csv')
    check('19 unique input records',len(rows)==len(set(CORNERS))==19 and set(map(key,rows))==set(CORNERS))
    check('target inventory',[r['element']+str(sum(key(r))) for r in rows
                              if r['Z']==r['N'] and int(r['Z'])>=10]==list(LINES))
    check('affine reference cancels',diag(lambda i,j: 7*i-4*j+17)==[0]*6)
    check('separable terms cancel',diag(lambda i,j: i**4+j**3)==[0]*6)
    check('Wigner term constant',diag(lambda i,j:-2*abs(i-j))==[4]*6)
    g=[F(4,z-1) for z in range(10,21,2)]
    check('symmetry coefficient',diag(lambda i,j:-F((2*i-2*j)**2,16+2*i+2*j))==g)
    check('load reflection',all(U(k,L)==U(L-k,L) for L in range(1,65) for k in range(L+1)))
    check('only reflected loads coincide',all((U(i,L)==U(j,L))==(i==j or i+j==L)
          for L in range(1,30) for i,j in product(range(L+1),repeat=2)))
    check('six-pair loads',[U(i) for i in range(7)]==[0,F(5,6),F(4,3),F(3,2),F(4,3),F(5,6),0])
    # A basis of *all* functions on the 4 x 4 distinct load pairs.
    loads=set(U(i) for i in range(7))
    basis=[lambda i,j,a=a,b=b: int(U(i)==a and U(j)==b) for a,b in product(loads,repeat=2)]
    check('every load-table basis function reflects',all(diag(f)==diag(f)[::-1] for f in basis))
    check('one-axis reversal negates a contrast',all(mixed(f,i,j)==-mixed(f,7-i,j)
          for i,j in product(range(1,7),repeat=2) for f in basis))
    check('full even range from three independent diagonal values',
          all(diag(lambda i,j: ([0,a,b-a,c-b+a][min(i,6-i)] if U(i)==U(j) else 0))
              ==[a,b,c,c,b,a] for a,b,c in [(1,0,0),(0,1,0),(0,0,1)]))
    endpoints = [(U(i-1), U(i)) for i in range(1,7)]
    folded = [(u-v)**2/(2*(u+v)) for u,v in endpoints]
    half = [F(5,12), F(3,52), F(1,204)]
    check('harmonic load separates all three pairs', diag(H) == folded == half+half[::-1])
    return g


def hierarchy():
    # Matrix entries use the exact 0-based lexicographic addressing of Test 86.
    turn=[0,2,3,1]
    rot=[16*turn[i]+4*turn[j]+turn[k] for i,j,k in product(range(4),repeat=3)]
    check('simultaneous three-cycle',all(rot[rot[rot[i]]]==i for i in range(64)))
    def P(j,a,b):
        width=4**(3-j)
        return F(int(a//width==b//width),width)
    def QP(j,a,b):
        return (P(j,a,b)+P(j,rot[a],b)+P(j,rot[rot[a]],b))/3
    def K(j,a,b):
        return QP(j,a,b)-QP(j-1,a,b)
    check('prefix traces',[sum(QP(j,i,i) for i in range(64)) for j in range(4)]==[1,2,6,22])
    check('invariant ranks',[sum(K(j,i,i) for i in range(64)) for j in range(1,4)]==[1,4,16])
    check('shared prefix diagonal',all([QP(j,i,i) for j in range(4)]==
          [F(1,64),F(1,16),F(1,12),F(1,3)] for i in range(4,10)))
    check('three common grade entries',all([K(j,i,i) for j in range(1,4)]==
          [F(3,64),F(1,48),F(1,4)] for i in range(4,10)))
    for j in range(1,4):
        G=[[sum(K(j,a,b) for a in range(i+4) for b in range(k+4))
            for k in range(7)] for i in range(7)]
        check(f'grade {j} prefix cancellation',all(mixed(lambda p,q:G[p][q],i,k)==K(j,3+i,3+k)
              for i,k in product(range(1,7),repeat=2)))


def bounds(g):
    v,err=observations()
    check('AME2020 six mixed differences',v==list(map(F,('16.313735','12.55080817',
          '12.07082811','9.01611825','7.93709714','8.304614'))))
    d,r=pair(v),pair(g)
    check('paired slopes',r==[F(40,171),F(24,187),F(8,195)])
    check('paired intercepts',d==list(map(F,['8.009121','4.61371103','3.05470986'])))
    a0=F('23.29')
    def floor(a):
        return max(abs(t-a*u) for t,u in zip(d,r))/2
    check('fixed bound controlled by Ne20 and Ca40',floor(a0)==(d[0]-a0*r[0])/2)
    check('fixed mass uncertainty budget',err[0]+err[5]==F('0.00080148'))
    star=(d[0]+d[2])/(r[0]+r[2])
    lower=(r[0]*d[2]-r[2]*d[0])/(2*(r[0]+r[2]))
    check('inner pair satisfies minimax inequality',abs(d[1]-star*r[1])<2*lower)
    check('sharp retuned bound',floor(star)==lower==F(214504323,305600000))
    lines=list(zip(d,r))+[(-a,-b) for a,b in zip(d,r)]
    knots=[(t-q)/(u-w) for (t,u),(q,w) in combinations(lines,2) if u!=w]
    check('independent envelope enumeration',min((floor(a),a) for a in knots)==(lower,star))
    for label,a in [('fixed',a0),('retuned',star)]:
        trend=[a*t for t in g]
        fit=fit_free(v,trend)
        check(label+' sharpness',max(abs(y-x-b) for y,x,b in zip(v,trend,fit))==floor(a))
    print('Fixed a floor, optimal a, optimal floor (MeV):',
          *(f'{float(x):.12f}' for x in [floor(a0),star,lower]))
    def signed(i,j):
        return (F(i+j,6)-1)*H(i,j)
    s=diag(signed)
    check('signed harmonic values',s==[F(-5,18),F(1,78),F(2,153),-F(2,153),-F(1,78),F(5,18)])
    check('signed contrast is odd',s==[-v for v in s[::-1]])
    check('additive signs cancel',diag(lambda i,j:F(i+j,6)-1)==[0]*6)
    check('product of signs is even',diag(lambda i,j:F((i-3)*(j-3),9))==[F(1,9)]*6)
    t=pair(s)
    w=[r[1]*t[2]-r[2]*t[1], r[2]*t[0]-r[0]*t[2], r[0]*t[1]-r[1]*t[0]]
    check('nondegenerate dual vector',all(w) and dot(w,r)==dot(w,t)==0)
    norm=sum(map(abs,w))
    signed_floor=abs(dot(w,d))/(2*norm)
    e=[sign(dot(w,d))*sign(x)*2*signed_floor for x in w]
    rhs=[x-y for x,y in zip(d,e)]
    a=(rhs[0]*t[1]-rhs[1]*t[0])/w[2]
    b=(r[0]*rhs[1]-r[1]*rhs[0])/w[2]
    check('signed minimax feasibility',[x-a*y-b*z for x,y,z in zip(d,r,t)]==e)
    trend=[a*x+b*y for x,y in zip(g,s)]
    fit=fit_free(v,trend)
    check('signed bound attained',max(abs(y-x-b) for y,x,b in zip(v,trend,fit))==signed_floor)
    check('signed term helps but cannot reach 0.2',F(1,5)<signed_floor<lower)
    print('Signed model optimum a, b, floor (MeV):',
          *(f'{float(x):.12f}' for x in [a,b,signed_floor]))
    # Only for bounded perturbations no larger than the tabulated marginal sigmas.
    noise=[err[i]+err[5-i] for i in range(3)]
    shift=(r[0]*noise[2]+r[2]*noise[0])/(2*(r[0]+r[2]))
    shift_s=dot(list(map(abs,w)),noise)/(2*norm)
    print('Certificate shifts under one-sigma boxes (MeV):',
          *(f'{float(x):.12f}' for x in [noise[0]/2,shift,shift_s]))
    check('perturbation budgets below 1 keV',max(noise[0]/2,shift,shift_s)<F(1,1000))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--lab',action='store_true',help='also check local lab records')
    args=parser.parse_args()
    if args.lab:
        compare_source()
    slope=digest()
    hierarchy()
    bounds(slope)
    print(f'{COUNT}/{COUNT} checks passed')
