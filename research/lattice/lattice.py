"""All ordered cube endpoint pairs. SymPy exact calculation in a triangular basis."""
from itertools import product,permutations
from collections import Counter,defaultdict
from pathlib import Path
import csv
import sympy as s

H=s.Matrix([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/2
W=s.Matrix(s.kronecker_product(H,H,H))
words=list(product(range(4),repeat=3))
eps=s.Matrix([s.LeviCivita(i,j,k) if i*j*k else 0 for i,j,k in words])
T=W*eps
def index(w):
    return w[0]*16+w[1]*4+w[2]
def project(z):
    return (z[0]-z[2],z[1]-z[2])
def length2(z):
    x,y=z
    return x*x-x*y+y*y
def decode(w):
    a=tuple(c//2 for c in w)
    b=tuple(c%2 for c in w)
    return a,b
def parity(a):
    return (-1)**sum(a)
def add(x,y):
    return tuple(a+b for a,b in zip(x,y))
def inv(x):
    return tuple(-a for a in x)
def diff(w):
    a,b=decode(w)
    return tuple(y-x for x,y in zip(a,b))
def signed(w):
    return T[index(w)]
def points():
    groups=defaultdict(list)
    for w in words:
        groups[project(diff(w))].append(w)
    return groups
def compute():
    groups=points()
    table=[]
    for d,group in sorted(groups.items(),key=lambda x:(length2(x[0]),x[0])):
        a=sum(signed(w) for w in group if parity(decode(w)[0])==1)
        b=sum(signed(w) for w in group if parity(decode(w)[0])==-1)
        table.append(dict(u=d[0],v=d[1],radius2=length2(d),count=len(group),
                          nonzero=sum(signed(w)!=0 for w in group),
                          total=a+b,source_even=a,source_odd=b,contrast=a-b))
    return table
def checks():
    assert W*W.T==s.eye(64)
    assert len(set(map(decode,words)))==64
    assert T.dot(T)==6 and list(T).count(0)==40
    for w in words:
        i,j,k=w
        S=2*H[:,1:]
        assert signed(w)==S.row(i).cross(S.row(j)).dot(S.row(k))/8
        assert signed(w)==-signed((j,i,k))
        a,b=decode(w)
        assert signed(w)==-signed(tuple(2*y+x for x,y in zip(a,b)))
        q=s.Matrix(diff(w))
        P=s.eye(3)-s.ones(3)/3
        assert s.Rational(3,2)*(q.T*P*q)[0]==length2(project(diff(w)))
    g=points()
    assert len(g)==19 and sum(map(len,g.values()))==64
    table=compute()
    assert Counter((r['radius2'],r['count']) for r in table)=={(0,10):1,(1,6):6,(3,2):6,(4,1):6}
    assert all(r['total']==0 for r in table)
    assert all(abs(r['contrast'])==int(r['radius2']==3) for r in table)
    assert all(sum(signed(w) for w in words if diff(w)==d)==0 for d in set(map(diff,words)))
    assert {r['nonzero'] for r in table if r['radius2'] in (1,3)}=={2}
    assert all((r['radius2'] in (1,3)) or not r['nonzero'] for r in table)
    for p in permutations(range(4)):
        assert all(signed(tuple(p[k] for k in w))==s.LeviCivita(*p)*signed(w) for w in words)
    # Recovered sign on the six offset sites changes with each 60-degree step.
    mask={(r['u'],r['v']):r['contrast'] for r in table}
    for (a,b),val in mask.items():
        assert mask[a-b,a]==-val
    # Independent check by the autocorrelation of the seven projected locations.
    projected=Counter(project(z) for z in product(range(2),repeat=3))
    assert projected[(0,0)]==2 and len(projected)==7
    autocorr=Counter()
    for x,m in projected.items():
        for y,n in projected.items():
            autocorr[add(y,inv(x))]+=m*n
    assert autocorr==Counter({point:len(group) for point,group in g.items()})
    # The projected tetrahedral two-hop stencil and straight continuation.
    cube4=[project(a) for a in product(range(2),repeat=3) if parity(a)==1]
    qset={add(a,inv(b)) for a in cube4 for b in cube4 if a!=b}
    assert qset=={d for d in g if length2(d) in (1,3)}
    assert {add(u,u) for u in qset if length2(u)==1}=={d for d in g if length2(d)==4}
    # Four identical labels in any common permutation only change overall sign.
    print('Exact checks passed for all ordered pairs and all 24 common label permutations.')
if __name__=='__main__':
    checks()
    rows=compute()
    with open('sites.csv','w') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader();w.writerows(rows)
    with open('pairs.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['word','source','destination','u','v','source_parity','signed_read','parity_weighted'])
        for word in words:
            a,b=decode(word)
            w.writerow([''.join(map(str,z)) for z in (word,a,b)]+list(project(diff(word)))+[parity(a),signed(word),parity(a)*signed(word)])
