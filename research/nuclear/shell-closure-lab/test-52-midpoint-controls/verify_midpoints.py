"""Extend the pi walk with a Machin enclosure and a matched random-digit control."""
import csv
from math import comb
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
sys.path.insert(0,str(LAB/'test-34-four-gains'))
from verify_gains import save

if not __debug__:
    raise RuntimeError('Run without -O to verify.')


def table(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def pi_digits(n=36000):
    # Machin: pi=16 atan(1/5) - 4 atan(1/239). Every rounded term
    # errs by <1 fixed-point unit and the first omitted term by <1.
    guard=36
    unit=1 << (3*n+guard)
    def atan(q):
        total,k,power=0,0,unit//q
        while power:
            total+=(-1 if k%2 else 1)*(power//(2*k+1))
            power//=q*q
            k+=1
        return total,k+1
    a,ea=atan(5)
    b,eb=atan(239)
    value=16*a-4*b
    err=16*ea+4*eb
    assert (value-err)>>guard==(value+err)>>guard
    return format(value>>guard,'o')


def periods(digits,support):
    v=3
    mask=seen=0
    for t,d in enumerate(digits,1):
        w=(v+d)&7
        bit=1<<(8*v+w)
        v=w
        if mask & bit:
            continue
        mask|=bit
        seen+=1
        if seen==32:
            mid=t
            count=(mask & support).bit_count()
        if seen==64:
            yield mid,t,count
            mask=seen=0


def run():
    support=sum(1<<(8*int(r['lower'])+int(r['upper']))
                for r in table(LAB/'test-48-mode-routing/modes.csv')
                if r['mode']=='responsive' and int(r['integer']))
    assert support.bit_count()==12
    digits=pi_digits()
    prev='3'+''.join(r['digit'] for r in table(LAB/'test-47-closure-curves/curves.csv'))
    assert digits.startswith(prev)
    walk=periods(map(int,digits[1:]),support)
    rows=[]
    for j in range(1,94):
        mid,end,count=next(walk)
        rows.append(dict(period=j,mid=mid,end=end,active=count))
    counts=[r['active'] for r in rows]
    assert counts[:3]==[3,4,5]
    save(HERE/'continuation.csv',rows)
    rng=np.random.Generator(np.random.PCG64(4817))
    def random_stream():
        while True:
            yield from rng.integers(0,8,size=262144,dtype=np.uint8).tolist()
    null=periods(random_stream(),support)
    random_counts=[next(null)[2] for _ in range(150000)]
    summary=[]
    for name,x in [('pi_later',counts[3:]),('iid_octal',random_counts)]:
        triples=list(zip(x[::3],x[1::3],x[2::3]))
        summary.append(dict(source=name,periods=len(x),mean=sum(x)/len(x),triples=len(triples),
                            exact345=triples.count((3,4,5)),
                            ascending_unit=sum(a+1==b and b+1==c for a,b,c in triples),
                            ascending=sum(a<b<c for a,b,c in triples)))
    save(HERE/'summary.csv',summary)
    save(HERE/'distribution.csv',[dict(k=i,pi_later=counts[3:].count(i),
         iid_octal=random_counts.count(i),uniform_subset=comb(12,i)*comb(52,32-i)/comb(64,32))
         for i in range(13)])
    print(counts[:12],summary)


if __name__=='__main__':
    run()
