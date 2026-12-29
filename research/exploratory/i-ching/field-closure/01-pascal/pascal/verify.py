"""Run with Python 3.10+, using the standard library and two local CSV extracts."""
import csv
from collections import Counter
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial, prod, sqrt, pi
from pathlib import Path

ROOT = Path(__file__).resolve().parent
V = ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))
D = range(4)


def totals(w):
    return tuple(sum(1 << i for i, v in enumerate(reversed(w)) if v == j) for j in D)


def radius_num(e):
    return 4 * sum(a*a for a in e) - sum(e)**2


def edges():
    with (ROOT/'reference64.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert {r['lines_bottom_up'] for r in rows} == {f'{j:06b}' for j in range(64)}
    assert len(rows) == 64
    pairs = set()
    for row in rows:
        bits = list(map(int, row['lines_bottom_up']))
        w = tuple(2*a+b for a,b in zip(bits[:3],bits[3:]))
        assert ''.join(map(str,w)) == row['word']
        e = totals(w)
        assert e == tuple(int(row[f'e{i}']) for i in D)
        assert factorial(7)//prod(map(factorial,e)) == int(row['multinomial'])
        assert radius_num(e) == int(row['64r2'])
        if len(set(w)) == 3:
            last = 6-sum(w)
            mate = row['word'][:2]+str(last)
            assert row['contact_partner'] == mate
            a,b = sorted([row['word'],mate])
            pairs.add((a,b,tuple(e[j]+(j==last) for j in D)))
        else:
            assert not row['contact_partner']
    with (ROOT/'contacts12.csv').open() as f:
        data = {(r['a'],r['b'],tuple(int(r[f'w{i}']) for i in D)) for r in csv.DictReader(f)}
    assert len(pairs) == 12 and pairs == data
    print('Matched the 64 published addresses, their coefficients, radii and 12 buried contacts.')


def geometry():
    shapes = {(0,0,0,0)}
    for n in range(1,10):
        M = 2**n - 1
        fac = [factorial(i) for i in range(M+1)]
        # Prefix recursion, modulo permutation of the four corners.
        shapes = {tuple(sorted((2*x+(i==d) for i,x in enumerate(e)),reverse=True))
                  for e in shapes for d in D}
        count = mass = 0
        cs,rs = {},{}
        for e in shapes:
            assert sum(e) == M and (e[0]|e[1]|e[2]|e[3]) == M
            c = cs[e] = fac[M]//prod(fac[x] for x in e)
            r = rs[e] = radius_num(e)
            assert c%2 == 1
            assert r == sum(sum(e[j]*V[j][i] for j in D)**2 for i in range(3))
            mult = 24//prod(map(factorial,Counter(e).values()))
            count += mult
            mass += mult*c
        assert count == 4**n
        if n<=5:
            # Independent exhaustive scan of the complete multinomial layer.
            layer = set()
            for a in range(M+1):
                for b in range(M+1-a):
                    for c in range(M+1-a-b):
                        e = (a,b,c,M-a-b-c)
                        if (fac[M]//prod(fac[x] for x in e))%2:
                            layer.add(e)
            assert layer == {totals(w) for w in product(D,repeat=n)}
        if n == 3:
            assert len(shapes)==5 and max(cs.values())==105
        if n == 4:
            assert [len(shapes),len(set(rs.values())),len(set(cs.values()))]==[15,13,14]
            assert rs[8,6,1,0]==rs[9,4,2,0]==179 and cs[8,6,1,0]==45045 and cs[9,4,2,0]==75075
            assert cs[11,4,0,0]==cs[12,2,1,0]==1365 and rs[11,4,0,0]!=rs[12,2,1,0]
            assert rs[8,7,0,0]<rs[10,4,1,0] and cs[8,7,0,0]<cs[10,4,1,0]
        if n>=3:
            h=2**(n-3)
            optimum=(4*h,2*h,h,h-1)
            assert all(sum(e[:k])>=sum(optimum[:k]) for k in range(1,4) for e in shapes)
            rmin,cmax=min(rs.values()),max(cs.values())
            assert {e for e in shapes if rs[e]==rmin}=={e for e in shapes if cs[e]==cmax}=={optimum}
            assert rmin==24*h*h+8*h+3
            for i,j,k,l in permutations(D):
                w=(i,j,k)+(l,)*(n-3)
                e=totals(w)
                assert tuple(e[d] for d in (i,j,k,l))==optimum
                assert tuple((e[d]+(d==l))//h for d in (i,j,k,l))==(4,2,1,1)
        if n<=3:
            same = sum(cs[tuple(sorted(totals(w),reverse=True))] for w in product(D,repeat=n)
                       if n>1 and w[0]==w[1])
            if n>=2:
                assert F(same,mass)=={2:F(1,10),3:F(11,410)}[n]
        print(f'{n:2d}  {count:7}  {len(shapes):6}  {len(set(rs.values())):5}  {len(set(cs.values())):6}')
        if n>=3:
            yield n,mass


def profile(h,limit=48):
    # With first two labels fixed and different, sum over t=u+v.
    # K uses an arbitrary submask of N. Its binomial weights are exact integers.
    total = second = 0
    for t in range(min(limit,2*h)):
        N=2*h-1-t
        b=1
        norm=moment=0
        for x in range(N+1):
            if x&t==0:
                norm+=b
                moment+=b*(2*x-N)**2
            b=b*(N-x)//(x+1)
        for u in range(t+1):
            v=t-u
            if u&v:
                continue
            c=comb(8*h-1,4*h+u)*comb(4*h-1-u,2*h+v)
            total+=c*norm
            second+=c*((4*(u*u+v*v)+2*(t+1)**2-1)*norm+2*moment)
    unperturbed=comb(8*h-1,4*h)*comb(4*h-1,2*h)
    B=unperturbed*2**(2*h-1)
    peak=2*unperturbed*comb(2*h-1,h)
    return total,B,peak,second


def density(masses):
    # Exact all-word cross-check through n=9, including the omitted-tail bound.
    for n,mass in masses.items():
        h=2**(n-3)
        total,B,peak,second=profile(h,2*h)
        # Repeated leading letters, independently aggregated for ordered 00.
        repeat=0
        for tail in product(D,repeat=n-2):
            e=totals((0,0)+tail)
            repeat+=factorial(8*h-1)//prod(map(factorial,e))
        assert 12*total+4*repeat == mass
        assert 0 <= (total-profile(h)[0])*2**48 <= 4*B
        if n<=7:
            direct=moment=0
            for tail in product(D,repeat=n-2):
                e=totals((0,1)+tail)
                c=factorial(8*h-1)//prod(map(factorial,e))
                direct+=c
                moment+=c*radius_num(tuple(x-y for x,y in zip(e,(4*h,2*h,h,h))))
            assert (direct,moment)==(total,second)
    C=prod(1+(4.0**-(2**j)+2.0**-(2**j))/2 for j in range(11))
    print('Conditional on a fixed distinct prefix, summed over t < 48')
    print(' n    Z/B      peak share   sqrt(h) peak share   16 h E[distance^2]')
    for n in (3,4,5,6,7,8,9,10,12,14):
        h=2**(n-3)
        z,B,peak,second=profile(h)
        print(f'{n:2d}  {z/B:9.7f}    {peak/z:9.7f}       {sqrt(h)*(peak/z):9.7f}            {second/(4*h*z):9.7f}')
    print(f'lim {C:9.7f}    0.0000000       {2/(sqrt(pi)*C):9.7f}            1.0000000')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O to enable assertions.')
    edges()
    print(' n    words  shapes  radii  coeffs')
    density(dict(geometry()))
    print('All assertions passed.')
