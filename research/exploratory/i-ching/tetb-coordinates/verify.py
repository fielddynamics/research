"""Rebuild the TetB coordinate atlas with Python 3.10+ (standard library)."""
from itertools import product, combinations, accumulate
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json, csv

if not __debug__:
    raise RuntimeError('Checks require Python without -O')

root = Path(__file__).resolve().parent
names = 'Earth Mountain Water Wind Thunder Fire Lake Heaven'.split()
V = [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
pairs = list(product(range(8),repeat=2))


def address(p):
    a,b = p
    return ''.join(str(2*((a>>k)&1) + ((b>>k)&1)) for k in (2,1,0))


def xyz(p):  # integer numerator, denominator 8
    a,b = p
    return tuple(7-2*k for k in (a,b,a^b))


def rotate(p):
    a,b = p
    return b,a^b


def edge(a,b):
    return tuple(sorted((a,b)))


def certify_pi(n=332, terms=270):
    # Positive BBP tail is bounded by a geometric sum as in sweep_engine.py.
    lo=sum((4*F(1,8*k+1)-2*F(1,8*k+4)-F(1,8*k+5)-F(1,8*k+6))/16**k for k in range(terms))
    hi=lo+F(64,15*(8*terms+1)*16**terms)
    assert int(lo*8**n)==int(hi*8**n)
    return format(int(lo*8**n),'o')


digits = (root/'certified_octal_pi.txt').read_text().strip().replace('.','')
assert certify_pi()==digits
v = list(accumulate(map(int,digits), lambda a,b:(a+b)%8))
walk = list(zip(v,v[1:]))
assert len(walk)==332 and len(set(walk[:-1]))==63 and walk[-1]==(3,2)
assert len(set(walk))==64
byword = {address(p):p for p in pairs}
assert len(byword)==len(set(map(xyz,pairs)))==64
vertices, orbits, rows = {}, set(), []
for p in pairs:
    a,b=p
    word=address(p)
    digits4=list(map(int,word))
    x,y,z=xyz(p)
    assert xyz(rotate(p))==(y,z,x)
    assert rotate(rotate(rotate(p)))==p
    orbit=frozenset((p,rotate(p),rotate(rotate(p))))
    if p!=(0,0):
        assert len(orbit)==3
        orbits.add(orbit)
    num=tuple(sum(k*V[i][j] for k,i in zip((4,2,1),digits4)) for j in range(3))
    assert num==(x,y,z)
    vertices[word]={tuple(n+d for n,d in zip(num,u)) for u in V}
    rows.append(dict(word=word,lower=a,upper=b,lower_name=names[a],upper_name=names[b],
                     x=x/8,y=y/8,z=z/8,r2_times_64=x*x+y*y+z*z,
                     rotated=address(rotate(p)),pi_first=walk.index(p)+1,
                     pi_visits=walk.count(p)))
assert len(orbits)==21
assert Counter(r['r2_times_64'] for r in rows)=={35:24,51:12,67:12,99:12,147:4}
with (root/'contacts.csv').open() as f:
    data=list(csv.DictReader(f))
links={edge(r['a'],r['b']):int(r['interior']) for r in data}
rebuilt={}
for i,j in combinations(vertices,2):
    shared=vertices[i]&vertices[j]
    if not shared:
        continue
    assert len(shared)==1
    t=next(iter(shared))
    # Exterior if one barycentric coordinate (8+dot(t,u))/32 is zero.
    m=min(8+sum(a*b for a,b in zip(t,u)) for u in V)
    assert m>=0
    rebuilt[edge(i,j)]=int(m>0)
assert rebuilt==links and len(links)==126
assert {edge(*(address(rotate(byword[w])) for w in e)):h for e,h in links.items()}==links
inner={e for e,h in links.items() if h}
ends=[w for e in inner for w in e]
assert len(inner)==12 and len(set(ends))==24
assert set(ends)=={r['word'] for r in rows if r['r2_times_64']==35}
assert set(ends)=={w for w in byword if len(set(w))==3}
for r in rows:
    r['inner_partner']=next((w for e in inner if r['word'] in e for w in e if w!=r['word']),'')
possible={edge(address((a,b)),address((b,c))) for a,b,c in product(range(8),repeat=3)}
steps=[edge(address(i),address(j)) for i,j in zip(walk,walk[1:])]
assert len(possible & set(links))==23
assert possible & inner=={('031','032'),('301','302')}
assert [(i+1,i+2,e) for i,e in enumerate(steps) if e in inner]==[(304,305,('301','302'))]
assert sum(e in links for e in steps)==14
assert sum(rotate(i)==j for i,j in zip(walk,walk[1:]))==36
# Compare the study to the repository sources when available, while
# retaining the two small input snapshots for standalone reproduction.
research = root.parents[2]
for name, source in [
    ('contacts.csv', 'nuclear/shell-closure-lab/test-20-tetb-chamber/contacts.csv'),
    ('certified_octal_pi.txt', '3 sweep understanding/outputs/certified_octal_pi.txt')
]:
    if (research/source).exists():
        assert (root/name).read_text() == (research/source).read_text()

def rep(word):
    p = byword[word]
    return min(address(q) for q in (p, rotate(p), rotate(rotate(p))))


def shared(p):
    a,b = p
    return any(x in (0,7) for x in (a,b,a^b))


for r in rows:
    i,j,k = r['word']
    assert r['r2_times_64'] == 35 + 64*(i==j) + 32*(i==k) + 16*(j==k)
    assert shared(byword[r['word']]) == (len({i,j,k}) < 3)
    r['shared_zone'] = int(shared(byword[r['word']]))
    r['orbit'] = rep(r['word'])
    r['grade'] = max((i for i,d in enumerate(r['word'],1) if d!='0'),default=0)

representatives = {rep(w) for w in byword}
outer = {w for w in representatives if shared(byword[w])}
core = representatives - outer
assert len(outer)==14 and len(core)==8
assert sum((int(a==0)+int(b==0)+int(a==b))**2 for a,b in pairs)==30
assert Counter(r['grade'] for r in rows if r['word']==r['orbit'])=={0:1,1:1,2:4,3:16}
assert Counter(r['r2_times_64'] for r in rows if r['word']==r['orbit']!='000')=={
    35:8,51:4,67:4,99:4,147:1}
# Pairs on the quotient. Exchange conjugates R to its inverse. The
# unique buried partner commutes with R because R preserves the matching.
J = {rep(w):rep(address(byword[w][::-1])) for w in ends}
B = {rep(w):rep(u) for e in inner for w,u in (e,e[::-1])}
for w in ends:
    assert J[rep(w)] == rep(address(byword[w][::-1]))
for u,v in inner:
    assert B[rep(u)] == rep(v)
for w in core:
    assert J[J[w]]==B[B[w]]==w and w not in (J[w],B[w])
    assert J[B[w]]==B[J[w]]

def matching(M):
    return sorted({edge(w,M[w]) for w in core})

common = {frozenset([w,J[w],B[w],J[B[w]]]) for w in core}
assert sorted(map(len,common))==[2,2,4]
assert len(set(matching(J)) & set(matching(B)))==2
assert (len(outer)-1, len(outer)-1+len(matching(J)),
        len(outer)-1+len(common),len(representatives)-1)==(13,17,16,21)
# Joint inner eigenspaces, via traces of (I+sJ)(I+tB)/4.
dims = {}
for s,t in product((1,-1),repeat=2):
    tr = sum(1+s*(J[w]==w)+t*(B[w]==w)+s*t*(J[B[w]]==w) for w in core)
    assert tr%4==0
    dims[f'{s:+d},{t:+d}']=tr//4
assert list(dims.values())==[3,1,1,3]
assert J['120']=='130' and B['120']=='123'
for values,keep,remove in [((1,1,-1,-1),J,B),((1,-1,1,-1),B,J)]:
    signal=dict.fromkeys(core,0)
    signal.update(zip(('120','130','123','132'),values))
    for w in core:
        assert signal[keep[w]]==signal[w] and signal[remove[w]]==-signal[w]

banks = []
seen = set()
for n,p in enumerate(walk,1):
    seen.add(p)
    sizes = [len(seen & o) for o in orbits]
    completed = {rep(address(next(iter(o)))) for o in orbits if o <= seen}
    banks.append([n,len(seen),*[sum(k>=j for k in sizes) for j in (1,2,3)],
                  len(completed & outer),len(completed & core)])
assert [next(r[0] for r in banks if r[j]==21) for j in (2,3,4)]==[156,192,332]
milestones = [banks[i-1] for i in (156,192,332)]
assert milestones==[[156,54,21,19,13,7,6],[192,60,21,21,17,11,6],[332,64,21,21,21,13,8]]
assert Counter(next(i for i in range(3) if a[i]!=b[i]) for a,b in possible & set(links))=={0:1,1:2,2:20}
assert len(set(steps) & set(links))==12
assert sum(a==b for a,b in steps)==4
with (root/'banks.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['step','distinct','bank1','bank2','bank3','complete_outer','complete_inner'])
    w.writerows(banks)
summary = dict(orbit_exchange=matching(J),orbit_contact=matching(B),
               inner_joint_dimensions=dims, bank_milestones=milestones,
               possible_interior=sorted(possible & inner),
               traversed_interior=sorted(set(steps) & inner),
               reach_by_first_difference=[1,2,20])
(root/'results.json').write_text(json.dumps(summary,indent=2)+'\n')
print('PASS  shared support / ranks 13, 17, 21 / joint rank 16 / three bank milestones')

with (root/'coordinates.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
with (root/'pi_trace.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['step','octal_digit','lower','upper','word','from_previous_cell','matches_R'])
    for i,p in enumerate(walk):
        kind='start' if not i else {1:'interior',0:'exterior',None:'no contact'}[links.get(steps[i-1])]
        w.writerow([i+1,digits[i+1],*p,address(p),kind,int(rotate(walk[i-1])==p) if i else ''])
print('PASS  64 cells / 21 triples + fixed address / 126 contacts / 12 interior')
print('PASS  332 pi addresses / 331 transitions / 14 contacts / 1 interior')
print('PASS  512 overlapping triples / 23 reachable contacts / 2 interior')
payload=dict(rows=rows,vertices=V,links=[[i,j,h] for (i,j),h in links.items()],
             walk=[8*a+b for a,b in walk],digits=digits,names=names)

(root/'atlas.html').write_text((root/'template.html').read_text().replace('DATA_HERE',json.dumps(payload)))
