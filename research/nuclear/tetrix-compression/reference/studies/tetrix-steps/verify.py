"""Exact integer checks of geometry, rotation orbits, contacts and Walsh read."""
from itertools import product, combinations
from collections import Counter, deque
from math import factorial,prod
from pathlib import Path
import csv
import numpy as np
out=Path(__file__).resolve().parent
def write(name,rows):
    with (out/(name+'.csv')).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0])
        w.writeheader()
        w.writerows(rows)
def code(w):return ''.join(map(str,w))
W=list(product(range(4),repeat=3))
I=np.eye(64,dtype=int)
V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
centers=np.array([[4,2,1]@V[list(w)] for w in W]) # units of 1/8
assert len(set(map(tuple,centers)))==64
verts=[set(map(tuple,c+V)) for c in centers]
edges=[(i,j) for i,j in combinations(range(64),2) if verts[i]&verts[j]]
assert len(edges)==126
graph=[set() for w in W]
for i,j in edges:
    graph[i].add(j);graph[j].add(i)
def bfs(origin):
    dist={origin:0};q=deque([origin])
    while q:
        v=q.popleft()
        for j in graph[v]-dist.keys():
            dist[j]=dist[v]+1;q.append(j)
    return [dist[i] for i in range(64)]
ham=np.array([[sum(a!=b for a,b in zip(w,v)) for v in W] for w in W])
for tip in range(4):
    h=np.array([sum((c!=tip)*v for c,v in zip(w,(4,2,1))) for w in W])
    origin=W.index((tip,)*3)
    assert np.array_equal(21-4*h,centers@V[tip])
    assert np.array_equal(h,bfs(origin))
    assert list(ham[origin])==[int(t).bit_count() for t in h]
    assert list(np.bincount(h))==[1,3,3,9,3,9,9,27]
    for i,t in enumerate(h):
        assert sum(h[j]<t for j in graph[i])==int(t!=0)
        assert sum((h<t)&(ham[i]==1))==int(t).bit_count()
        assert sum((h==t)&(ham[i]==1))==2*int(t).bit_count()
print('All four directions: projection, contact distance, Hamming distances and lower neighbors pass.')
h=np.array(bfs(0))
k=ham[0]
a=np.array([sum(m*(c//2) for m,c in zip((4,2,1),w)) for w in W])
b=np.array([sum(m*(c%2) for m,c in zip((4,2,1),w)) for w in W])
assert np.array_equal(h,a|b)
assert np.array_equal(centers,7-2*np.array([a,b,a^b]).T)
R=[W.index(tuple([0,3,1,2][x] for x in w)) for w in W]
C=I[R]
assert np.array_equal(C@C@C,I)
orbits=sorted({tuple(sorted({i,R[i],R[R[i]]})) for i in range(64)},key=lambda v:(h[v[0]],v))
assert len(orbits)==22 and all(len(o)==3 for o in orbits[1:])
assert all(len(set(h[list(o)]))==1 for o in orbits)
atlas=[]
for oid,o in enumerate(orbits):
    for i in o:
        atlas.append(dict(word=code(W[i]),orbit=oid,lower=a[i],upper=b[i],
                          x8=centers[i,0],y8=centers[i,1],z8=centers[i,2],
                          height=h[i],hamming=k[i],lower_hamming_links=k[i],
                          lower_contact_links=int(i!=0)))
write('centers',atlas)
# Optional regression against the prior independent hexagram atlas.
old=out.parent/'tetb-iching'
if (old/'coordinates.csv').exists():
    with (old/'coordinates.csv').open() as f:
        for r in csv.DictReader(f):
            i=int(r['word'],4)
            assert [8*float(r[c]) for c in 'xyz']==list(centers[i])
    with (old/'contacts.csv').open() as f:
        assert {tuple(sorted((int(r['a'],4),int(r['b'],4)))) for r in csv.DictReader(f)}==set(edges)
    print('All centers and contact edges match the earlier hexagram atlas.')
# 4-point real Walsh, with output digit order reversed across scales.
H=np.column_stack((np.ones(4,dtype=int),V))
K=np.kron(H,np.kron(H,H))[[W.index(w[::-1]) for w in W]]
assert np.array_equal(K@K.T,64*I)
M=np.ones((4,4),dtype=int)
D16=np.kron(np.eye(4,dtype=int),np.kron(4*np.eye(4,dtype=int)-M,M))
assert np.array_equal(D16@D16,16*D16)
mid=((h>=2)&(h<=3)).astype(int)
assert np.array_equal(K.T@(mid[:,None]*K),4*D16)
assert np.array_equal(K@(ham==1).astype(int),(9-4*k)[:,None]*K)
Q64=64*(I+C+C.T)-3*np.ones_like(I) # 192 times invariant contrast projector
assert np.array_equal(K@Q64@K.T,64*(64*(I+C+C.T)-192*I[:1].T@I[:1]))
# Independent direct spatial read of a filled mask, in units of 1/8.
E8=8*I-D16
assert np.array_equal(E8@E8,64*I)
assert not np.array_equal(E8,8*np.diag(1-2*mid))
counts=Counter(h[o[0]] for o in orbits[1:])
rows=[]
for t in range(8):
    x=(h<=t).astype(int)
    j=0 if t==0 else int(t).bit_length()-1
    assert counts[t]==(0 if t==0 else 3**(int(t).bit_count()-1))
    if t:
        # Pick a leading 1 of weight 2^j. Choose a subset of lower active bits.
        assert counts[t]==sum(3**sum(bits) for bits in product((0,1),repeat=j)
            if 2**j+sum(bit*2**r for r,bit in enumerate(bits))==t)
    traces=[]
    for s in (-1,0,1):
        A16=16*I+(s-1)*D16
        assert np.array_equal(K@A16,16*(1+(s-1)*mid)[:,None]*K)
        read=K.T@(x[:,None]*K)
        tr=np.trace(Q64@A16@read)
        expected=sum(counts[u]*(s if u in (2,3) else 1) for u in range(1,t+1))
        assert tr==192*16*64*expected
        traces.append(expected)
    y=K@x
    assert 4*(x@D16@x)==y[mid==1]@y[mid==1]
    rows.append(dict(height=t,binary=format(t,'03b'),hamming=int(t).bit_count(),
        new_centers=int(sum(h==t)),filled=int(x.sum()),new_triplets=counts[t],
        signed_minus=traces[0],middle_off=traces[1],unsigned=traces[2],
        local_three_slot_capacity=3*int(x.sum()),physical_middle_power=float(x@D16@x/16),
        echo_overlap=float(x@E8@x/8)))
assert traces==[13,17,21]
assert [r['filled'] for r in rows]==[1,4,7,16,19,28,37,64]
assert [r['new_triplets'] for r in rows]==[0,1,1,3,1,3,3,9]
assert np.array_equal(E8@(h<=3),8*(h<=3))
assert not np.array_equal(E8@(h<=1),8*(h<=1))
write('steps',rows)
print('64 x 64 Walsh conjugation, Hamming adjacency, all 24 signed partial traces and frozen masks pass.')
print('Triplet choices in each layer:',list(counts[t] for t in range(1,8)))
print('Height-compatible triplet orders:',prod(factorial(c) for c in counts.values()))
print('Face-first cumulative counts:',np.cumsum(np.bincount(h)[::-1]))
# Demonstrate how counts extrapolate without the middle sign.
for d in range(1,8):
    walk=Counter(sum((c!=0)*2**j for j,c in enumerate(w)) for w in product(range(4),repeat=d))
    assert all(walk[t]==3**t.bit_count() for t in range(2**d))
    assert all(sum(walk[t] for t in range(2**j))==4**j for j in range(d+1))
print('Depths 1 to 7 pass the dyadic population identities.')
# A height-respecting binary snapshot has every preceding layer full,
# any subset of its current layer full, and all later layers empty.
# At an arbitrary cut some children of each node have fixed counts,
# others independently range from the previous to the current capacity.
# D2 is silent iff all four counts per first-digit group agree.
possible=set()
for t in range(8):
    lo=(h<t).reshape(4,4,4).sum(2)
    hi=(h<=t).reshape(4,4,4).sum(2)
    ranges=[range(max(L),min(U)+1) for L,U in zip(lo,hi)]
    for choice in product(*ranges):
        possible.add(4*sum(choice))
print("Possible middle-silent inventories, including cuts within a layer:",sorted(possible))
assert possible=={0,16,64}
# Search all symmetry-preserving snapshot choices without enumerating orders.
opt={}
for t in range(1,8):
    sets=[o for o in orbits if h[o[0]]==t]
    for flags in product((0,1),repeat=len(sets)):
        x=(h<t).astype(int)
        for flag,o in zip(flags,sets):
            x[list(o)]=flag
        n=int(x.sum())
        power=int(x@D16@x)
        opt.setdefault(n,set()).add(power)
assert {n for n,powers in opt.items() if 0 in powers}=={16,64}
write("intermediate",[dict(centers=n,triplets=(n-1)//3,min_power=min(scores)/16,
   max_power=max(scores)/16,distinct_powers=len(scores)) for n,scores in sorted(opt.items())])
print("Whole-triplet intermediate masks pass. Distinct powers near the end:",list(opt.items())[-5:])
# Complementing a tip-first cut gives an allowed face-first cut.
assert {64-n for n in possible}=={0,48,64}
assert not (D16@np.ones(64,dtype=int)).any()
# The three nonzero first digits are exactly the first 48 in face-first order.
assert np.array_equal(h>=4,np.array([w[0]!=0 for w in W]))
assert np.array_equal(D16@(h>=4),np.zeros(64))
# Hamming alone allows 000 and the three middle-digit moves to fill first.
trial=np.array([w[0]==w[2]==0 for w in W],int)
assert trial.sum()==4 and not (D16@trial).any() and max(k[trial==1])==1
print('Face-first silence at 48 and Hamming-only counterexample at 4 verified.')
# Full 256 child-address test of the two arrangements.
for positions,target in [(np.repeat((h>=4)[:,None],4,axis=1).astype(int),0),
                          (np.tile([0,1,1,1],(64,1)),48)]:
    totals=positions.sum(1)
    assert totals.sum()==192 and not (D16@totals).any()
    assert ((positions@H[:,1:])**2).sum()==4*target
    assert (totals*(4-totals)).sum()==4*target
print('Two 192-occupancy constructions have finest contrast powers 0 and 48.')
