"""Python 3, standard library. Run alongside the 64-row GFD atlas."""
from collections import Counter, defaultdict
from pathlib import Path
from itertools import product, permutations
import csv

root = Path(__file__).resolve().parent
grid, pairs = {}, defaultdict(list)
D = range(4)
with (root/'atlas.csv').open() as src:
    for r in csv.DictReader(src):
        i,j,k = map(int,r['address'])
        assert [i,j,k] == [2*int(a)+int(b) for a,b in zip(r['lower_bits'],r['upper_bits'])]
        f = i^j^k
        assert k == f^i^j
        key = f,i,j
        assert key not in grid
        q = (-1)**((i==f)+(j==f))
        chi = int(r['chi'])
        aperture = len({f,i,j}) == 3
        assert aperture == (int(r['C'])==105) == bool(chi)
        assert int(r['TIME_incidence']) == (aperture and f==0)
        if aperture:
            assert f == int(r['omitted_face']) and q==1
            # Footprint centroid on face f, coordinates scaled by 24.
            first = {i:13,j:7,k:4}
            second = {a:2*u-24*(a==i) for a,u in first.items()}
            assert {a for a in first if first[a]>12}=={i}
            assert {a for a in second if second[a]>12}=={j}
            pairs[i,j].append((f,chi,q))
        grid[key] = dict(face=f,channel=i,subchannel=j,slot_0_to_15=4*i+j,
            lower=r['lower'],upper=r['upper'],lower_bits=r['lower_bits'],
            upper_bits=r['upper_bits'],Pascal_word=r['address'],C=r['C'],
            pointing=q,aperture=int(aperture),chi=chi,TIME_face=int(f==0),
            TIME_incidence=r['TIME_incidence'],
            face_basis='footprint' if aperture else 'XOR extension')
assert set(grid)==set(product(D,repeat=3))
for f in D:
    rows=[grid[f,i,j] for i,j in product(D,repeat=2)]
    assert Counter(x['pointing'] for x in rows)=={1:10,-1:6}
    assert Counter(x['chi'] for x in rows)=={0:10,1:3,-1:3}
    assert all(sum(grid[f,i,j]['chi'] for j in D)==0 for i in D)
    assert [1+sum(1+s*x['pointing'] for x in rows) for s in (-1,0,1)]==[13,17,21]
    print('Face',f,'16 slots, pointing 10/6, signed incidences 3/3, traces 13/17/21')
assert set(pairs)==set(permutations(D,2))
for (i,j),records in pairs.items():
    (a,u,p),(b,v,q)=records
    assert {a,b}==set(D)-{i,j} and u==-v and p==q==1
print('12 contacts. Both records have equal pointing and opposite aperture sign.')
with (root/'GFD-4-faces-64.csv').open('w',newline='') as dest:
    w=csv.DictWriter(dest,fieldnames=list(grid[0,0,0]),lineterminator='\n')
    w.writeheader()
    w.writerows(grid[key] for key in sorted(grid))
