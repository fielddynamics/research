"""Count raw Pascal words, test paired lifts and bound the static source cost.
Run with Python 3.10+ and the standard library only.
"""
from itertools import product
from math import prod, comb, fsum, sqrt, log1p, log, erf, isclose

D = range(4)


def coefficient(word, f):
    e = [0]*4
    for j, corner in enumerate(reversed(word)):
        e[corner] += 1 << j
    return f[-1] // prod(f[x] for x in e)


def weights(n):
    """Exact strata 000, 001, 010, 011, 012 under corner permutations."""
    h = 2**(n-3)
    f = [1]
    for k in range(1,8*h):
        f.append(k*f[-1])
    all_mass = 0
    for prefix, size in [((0,0,0),4), ((0,0,1),12), ((0,1,0),12), ((0,1,1),12), ((0,1,2),24)]:
        a = [coefficient(prefix+x,f) for x in product(D,repeat=n-3)]
        all_mass += size*sum(a)
    # Last prefix corresponds to one side of contact 01. Pair with the other side.
    mate = (0,1,3,2)
    assert a == [coefficient((0,1,3)+tuple(mate[i] for i in x),f) for x in product(D,repeat=n-3)]
    assert a[-1] == max(a)  # The extremal word is 012 followed by 3s.
    assert a[-1] == f[-1]//prod(f[x] for x in (4*h,2*h,h,h-1))
    return all_mass,a


def split(z, eta=.5):
    s,d = (z[0]+z[1])/2,(z[0]-z[1])/2
    return sqrt(abs(s)**2+eta*abs(d)**2), (s+eta*d,s-eta*d)


def vacancy(r):
    # 2*(-2*r-2*log(1-r)-r*r) evaluated stably at small radius.
    assert 0 <= r < 1
    if r < 1.e-3:
        return 4*fsum(r**k/k for k in range(3,11))
    return 2*(-2*r-2*log1p(-r)-r*r)


def energy(z, c):
    r,ds = split(z)
    b = r/c
    return c*c*vacancy(b),tuple(d*b/(1-b) for d in ds)


def check_lift(p):
    # Complex amplitudes and nonzero mean and contrast.
    z = (0.24+0.07j,-0.16+0.11j)
    V,g = energy(z,1.0)
    costs,norms = [],[]
    for x in p:
        a = sqrt(x)
        y = tuple(a*b for b in z)
        value,grad = energy(y,a)
        costs.append(value)
        norms.append(sum(abs(i)**2 for i in y))
        assert max(abs(d-a*t) for d,t in zip(grad,g)) <= 1.e-13*a
    assert isclose(fsum(norms),sum(abs(i)**2 for i in z),rel_tol=2.e-13)
    assert isclose(fsum(costs),V,rel_tol=2.e-13)
    r = .25
    unit = fsum(vacancy(sqrt(x)*r) for x in p)/vacancy(r)
    assert unit <= sqrt(max(p))+1.e-14
    return unit


def flow(before,after):
    """Total variation of raw parent weights versus the marginalized new ones."""
    a,b = sum(before),sum(after)
    target = [sum(after[i:i+4]) for i in range(0,len(after),4)]
    d = [x*b-y*a for x,y in zip(before,target)]
    assert sum(d)==0
    # Maximal diagonal. Allocate all remaining surplus to remaining deficits.
    row = [min(x*b,y*a) for x,y in zip(before,target)]
    col = row.copy()
    pos = [[i,x] for i,x in enumerate(d) if x>0]
    neg = [[i,-x] for i,x in enumerate(d) if x<0]
    moved = 0
    while pos:
        i,x = pos[-1]
        j,y = neg[-1]
        q = min(x,y)
        row[i] += q
        col[j] += q
        moved += q
        if x==q:
            pos.pop()
        else:
            pos[-1][1]-=q
        if y==q:
            neg.pop()
        else:
            neg[-1][1]-=q
    assert not neg and row==[x*b for x in before] and col==[x*a for x in target]
    assert 2*moved==sum(abs(x) for x in d)
    return moved/(a*b)


def capsule(n,total):
    """Lower bound summing 12 disjoint capsules, using just u=v=0 words."""
    h=2**(n-3)
    length=1/sqrt(h)
    width=1/(4*h)
    R=length
    # P_ij have mutual separation at least sqrt(8)/8 and face clearance 1/(2 sqrt(3)).
    if 1.5*length >= sqrt(8)/16:
        return None
    # For u=v=0 with x in the third bin, |parallel displacement|<=length/2.
    N=2*h-1
    m=comb(8*h-1,4*h)*comb(4*h-1,2*h)*sum(
        comb(N,x) for x in range(N+1) if (2*x-N)**2<=8*h)/total
    cost=12*m*m/length*log((R/width)*(length+2*width)/(length+2*R))
    return 12*m,cost


def main():
    if not __debug__:
        raise ValueError('Run with assertions enabled')
    print(' n   kept_raw   max_p    unit_cost_ratio   equal_capacity_r_max   min_moved_from_prev')
    old = None
    caps = []
    for n in range(3,11):
        t,w = weights(n)
        b=sum(w)
        p=[x/b for x in w]
        if n==3:
            assert t==3280 and b==105
        u=check_lift(p)
        equal=.25*sqrt(len(p)*max(p))
        moved='--' if old is None else f'{flow(old,w):.7f}'
        print(f'{n:2}  {24*b/t:.7f}  {max(p):.7f}      {u:.7f}           {equal:9.6f}             {moved}')
        if (result:=capsule(n,t)) is not None:
            caps.append((n,*result))
        old=w
    A=prod(1+(4.0**-(2**j)+2.0**-(2**j))/2 for j in range(10))
    d=sqrt(2*log(11/(4*sqrt(2))))
    print(f'Asymptotic minimum cross-parent fraction: {(11*erf(d)/8-erf(d/sqrt(2)))/A:.9f}')
    print('Capsule test in TetB units with G=1 and total physical source=1')
    print(' n    fraction captured (lower bound)    positive field energy (lower bound)')
    for n,f,c in caps:
        print(f'{n:2}           {f:.7f}                            {c:.7f}')
    print(f'Limiting captured fraction from u=v=0 alone: {erf(sqrt(2))/A:.7f}')
    print('PASS: symmetry, maximum, conservation of norm and extra cost,')
    print('      gradient intertwining, unit upper bound and minimal cross-parent flows.')


if __name__=='__main__':
    main()
