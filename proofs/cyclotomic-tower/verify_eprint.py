"""Verify "Where to Apply the Coset Shift in a Goldilocks NTT".

Run python -B verify_eprint.py with Python 3.10+ and the standard library.
The paper numbers stages by i in decreasing order. Here s = n-i is the
logarithm of the block length and increases in execution order.

The small-field search enumerates every stage constant modulo A in F_p^*,
including schedules with constants that are neither 1 nor the coset twist.
Every constant in a class has the same cost. No wall-clock timings are used.
"""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt
from random import Random

P = 2**64 - 2**32 + 1
Q = 2**32
G = 7
C = Q - 1
U = (Q - 1) // 3
RNG = Random(34)


def require(ok, *details):
    if not ok:
        raise AssertionError(details)


def v2(m):
    return (m & -m).bit_length() - 1


def ceildiv(a, b):
    return (a+b-1)//b


def trial_prime(p):
    return p > 1 and all(p % i for i in range(2, isqrt(p)+1))


def ord_two(p):
    x = 1
    for i in range(1, p):
        x = x*2 % p
        if x == 1:
            return i
    raise AssertionError(p)


def root(n):
    return pow(G, (P-1) >> n, P)


def w(n, h, s):
    return 1 << (n-s+min(h, s)-1)


def verify_fields():
    # Full order p-1 in the unit group certifies primality.
    factors = [3, 5, 17, 257, 65537]
    odd = 1
    for f in factors:
        require(trial_prime(f), f)
        odd *= f
    require(odd*Q == P-1 and pow(G, P-1, P) == 1)
    require(all(pow(G, (P-1)//f, P) != 1 for f in [2]+factors))
    print("PASS Goldilocks primality and order of 7 certified")
    for k, ps in enumerate(((13,), (241,), (97, 673), (193, 22253377), (P,), (769,)), 1):
        t = 2**(2**(k+1)) - 2**(2**k) + 1
        acc = 1
        for p in ps:
            require(p == P or trial_prime(p))
            acc *= p
            d = 3 << (k+1)
            require(t % p == 0 and pow(2, d, p) == 1)
            require(all(pow(2, d//f, p) != 1 for f in (2, 3)))
            require(v2(p-1) == (2, 4, 5, 6, 32, 8)[k-1])
        require(acc == t if k < 6 else acc < t)
    require(2**64 % P == C and pow(C, 2, P) == P-Q and pow(C, 3, P) == 1)
    require(pow(8, 32, P) == P-1 and pow(8, 64, P) == 1)
    require(all(v2(P**d-1) == 32+v2(d) for d in range(1, 33)))
    print("PASS tower levels 1-5, factor 769 of level 6, extension degrees 1-32")
    # x = lo + Q*hi, C*x = Q*lo - (lo+hi) mod P.
    def cmul(x):
        lo, hi = x & (Q-1), x >> 32
        y = (lo << 32) - (lo+hi)
        require(-P < y < P)
        return y + P if y < 0 else y
    edges = [0, 1, Q-1, Q, Q+1, P-Q, P-2, P-1]
    for x in edges+[RNG.randrange(P) for _ in range(10000)]:
        require(cmul(x) == C*x % P and cmul(cmul(x)) == pow(C, 2, P)*x % P)
    print("PASS 10008 cubic-shift reductions in both directions")
    # Short reduction for all 192 powers of two, with explicit range checks.
    for x in edges+[RNG.randrange(P) for _ in range(100)]:
        for e in range(192):
            r, t = divmod(e, 32)
            hi, lo = divmod(x << t, 1 << 64)
            v = lo + (hi << 32) - hi
            require(0 <= v < 2*P)
            if v >= P:
                v -= P
            for _ in range((2*r) % 3):
                v = cmul(v)
            if r % 2 and v:
                v = P-v
            require(v == (x << e) % P, x, e)
    print("PASS 192 powers of two on each of 108 field inputs")


def rotation(a, n, p):
    """Project onto the Sylow 2-subgroup by CRT and test membership in H_n."""
    two = 1 << v2(p-1)
    odd = (p-1)//two
    a2 = pow(a, odd*pow(odd, -1, two), p)
    require(pow(a2, two, p) == pow(a*pow(a2, -1, p), odd, p) == 1)
    return a2 if pow(a2, 1 << n, p) == 1 else 1


def proof_counts(n, ell, h, m, mask, hits):
    """Audit the two branches of the upper bound on inputs in A."""
    L = 1 << ell
    bound = ceildiv(L, m)
    if m % 2:
        # Relax membership to matching one residue per exceptional bit pattern.
        assignment = {}
        for j in hits:
            require(assignment.setdefault(j & mask, j % m) == j % m)
        matches = sum(j % m == assignment.get(j & mask, 0) for j in range(L))
        require(matches >= len(hits))
        while mask:
            i = mask.bit_length()-1
            mask ^= 1 << i
            # Dropping the bit reuses the target at its zero branch.
            restored = sum(j % m == assignment.get(j & mask, 0) for j in range(L))
            require(matches-restored <= 1 << i <= w(n, h, n-i))
            matches = restored
        require(matches <= bound)
    else:
        residues, groups = {}, [0]*(ell+1)
        for j in hits:
            pattern = j & mask
            low = j % (1 << v2(m))
            require(residues.setdefault(pattern, low) == low)
            groups[pattern.bit_length()] += 1
            if not pattern:
                require(j % m == 0)
        require(groups[0] <= bound)
        require(all(groups[i+1] <= w(n, h, n-i) for i in range(ell)))


def enumerate_schedules(p, size=None):
    """Compare an explicit minimum with the formula for every quotient schedule."""
    require(trial_prime(p))
    d = ord_two(p) if size is None else size
    require(d % 2 == 0 and (p-1) % d == 0)
    h = v2(d)
    A = {x for x in range(1, p) if pow(x, d, p) == 1}
    g = next(x for x in range(2, p) if len({pow(x, i, p) for i in range(p-1)}) == p-1)
    reps = [pow(g, j, p) for j in range((p-1)//d)]
    cases = schedules = improved = 0
    for n in range(1, v2(p-1)+1):
        N = 1 << n
        H = {x for x in range(1, p) if pow(x, N, p) == 1}
        require(len({pow(x, N, p) for x in A}) == d >> min(h, n))
        require(len(H) == N)
        # Count actual entries of the half tables by multiplication in F_p.
        weights = {}
        for s in range(1, n+1):
            z = pow(g, (p-1) >> s, p)
            roots = [pow(z, j, p) for j in range(1 << (s-1))]
            AHs = {x*pow(z, i, p) % p for x in A for i in range(1 << s)}
            for factor in reps:
                free = (N >> s)*sum((factor*y % p) in A for y in roots)
                require(free == (w(n, h, s) if factor in AHs else 0))
                weights[s, factor] = free
        for ell in range(1, n+1):
            L = 1 << ell
            stages = range(n-ell+1, n+1)
            W = sum(w(n, h, s) for s in stages)
            B = N*ell//2
            for a in reps:
                cases += 1
                delta = rotation(a, n, p)
                c = a*pow(delta, -1, p) % p
                m = next(t for t in range(1, p) if pow(c, t, p) in A)
                require(v2(m) == 0 or v2(m) > max(n-h, 0))
                target = B-W+L-ceildiv(L, m)
                # Independent search over all rotations, including the identity.
                def input_count(y):
                    return sum(pow(a*pow(y, -1, p), j, p) in A for j in range(L))
                require(input_count(delta) == max(map(input_count, H)) == ceildiv(L, m))
                improved += input_count(delta) > input_count(1)
                best = B+L
                for bs in product(reps, repeat=ell):
                    schedules += 1
                    free = sum(weights[s, b] for s, b in zip(stages, bs))
                    # Append one binary digit at a time, least significant first.
                    residuals = [1]
                    for s, b in reversed(list(zip(stages, bs))):
                        factor = pow(a, 1 << (n-s), p)*pow(b, -1, p) % p
                        residuals += [r*factor % p for r in residuals]
                    zero_cost = sum(r in A for r in residuals)
                    cost = B-free+L-zero_cost
                    best = min(best, cost)
                    require(cost >= target, p, d, n, ell, a, bs, cost, target)
                    mask = sum(1 << (n-s) for s, b in zip(stages, bs)
                               if weights[s, b] == 0)
                    hits = [j for j, value in enumerate(residuals) if value in A]
                    proof_counts(n, ell, h, m, mask, hits)
                require(best == target, p, d, n, ell, a, best, target)
    print(f"PASS p={p} |A|={d} minima={cases} schedules={schedules} strict improvements={improved}")
    return cases, schedules, improved


def worked_examples():
    A = {pow(2, i, 17) for i in range(8)}
    require([pow(3, i, 17) for i in range(4)] == [1, 3, 9, 10])
    require(3 not in A and 9 in A and 10 not in A)
    require(len({pow(5, i, 97) for i in range(96)}) == 96)
    require(ord_two(97) == 48)
    delta = rotation(5, 5, 97)
    c = 5*pow(delta, -1, 97) % 97
    require(pow(c, 3, 97) == 1 and c != 1 and pow(delta, 16, 97) == 96)
    W = sum(w(5, 4, s) for s in range(1, 6))
    require(80-W == 8 and 80-W+16 == 24)
    print("PASS worked examples over F_17 and F_97")


def fft(coeff, n, a, bs):
    """Direct implementation of the stage-scaled DIT network, natural output."""
    N, ell = 1 << n, len(bs)
    data = [0]*N
    for j, x in enumerate(coeff):
        r = pow(a, j, P)
        for s, b in enumerate(bs, n-ell+1):
            if (j >> (n-s)) & 1:
                r = r*pow(b, -1, P) % P
        data[int(format(j, f"0{n}b")[::-1], 2)] = r*x % P
    for s, b in enumerate([1]*(n-ell)+bs, 1):
        step = 1 << s
        for i in range(0, N, step):
            t = b
            for j in range(i, i+step//2):
                u, v = data[j], t*data[j+step//2] % P
                data[j], data[j+step//2] = (u+v) % P, (u-v) % P
                t = t*root(s) % P
    return data


def evaluate(poly, x):
    v = 0
    for b in reversed(poly):
        v = (v*x+b) % P
    return v


def fold(poly, beta):
    return [(a+beta*b) % P for a, b in zip(poly[::2], poly[1::2])]


def verify_fft():
    comparisons = folds = 0
    for n in range(1, 10):
        for ell in range(1, n+1):
            coeff = [RNG.randrange(P) for _ in range(1 << ell)]
            for a in (G, C, C*C % P, 2, 1):
                target = [evaluate(coeff, a*pow(root(n), i, P) % P) for i in range(1 << n)]
                delta = rotation(a, n, P)
                for bs in ([1]*ell, [pow(a, 1 << j, P) for j in reversed(range(ell))],
                           [pow(delta, 1 << j, P) for j in reversed(range(ell))],
                           [RNG.randrange(1, P) for _ in range(ell)]):
                    require(fft(coeff, n, a, bs) == target, n, ell, a)
                    comparisons += 1
                # Check the fold identity while successively squaring the shift.
                poly, gamma = coeff, a
                for _ in range(ell):
                    beta = RNG.randrange(1, P)
                    twisted = [c*pow(gamma, j, P) % P for j, c in enumerate(poly)]
                    poly = fold(poly, beta*gamma % P)
                    gamma = gamma*gamma % P
                    result = [c*pow(gamma, j, P) % P for j, c in enumerate(poly)]
                    require(fold(twisted, beta) == result)
                    folds += 1
    require((comparisons, folds) == (900, 825))
    print(f"PASS {comparisons} complete DITs vs direct evaluation, {folds} binary fold identities")


def selective_discount():
    """Count signs and specialised uses from the actual stage tables in Fig. 1."""
    N, L = 1 << 23, 1 << 20
    powers = {pow(2, e, P) for e in range(192)}
    specialised = signed = 0
    # The first three active lengths are 16, 32 and 64.
    for s in (4, 5, 6):
        z = root(s)
        half = [pow(z, j, P) for j in range(1 << (s-1))]
        blocks = N >> s
        require(all(t in powers for t in half))
        require(sum(t in (1, P-1) for t in half) == 1)
        shift = pow(G, blocks, P)
        require(all(t*shift % P not in powers for t in half))
        signed += blocks
        specialised += blocks*(len(half)-1)
    require(root(7) not in powers)
    require(signed == 917504 and specialised == 11665408)
    # Only signs are cheap elsewhere. Compare separate and fused schedules.
    total = N*20//2
    signs_elsewhere = L-1-signed
    for rho in (0, Fraction(1, 2), 1):
        separate = (L-1) + rho*specialised + (total-3*N//2-signs_elsewhere)
        require(total-separate == (1-rho)*specialised)
    print("PASS 16-, 32-, 64-point stages: 917504 signs, 11665408 discounted uses")


def goldilocks():
    modulus = (P-1)//192
    require(modulus == (1 << 26)*U)
    require(3*U == Q-1 and U % 3 != 0 and gcd(Q-1, 192) == 3)
    delta = rotation(G, 32, P)
    oddpart = G*pow(delta, -1, P) % P
    require(pow(delta, Q, P) == 1 and pow(delta, Q//2, P) == P-1)
    require(pow(oddpart, U, P) == C or pow(oddpart, U, P) == C*C % P)
    require(all(pow(oddpart, 192*(U//v), P) != 1 for v in (5, 17, 257, 65537)))
    table = {
        # W, separate, fused, exact minimum
        (6, 6): (192, 63, 192, 63),
        (10, 10): (3552, 2591, 5120, 2591),
        (20, 20): (3669984, 7864351, 10485760, 7864351),
        (20, 23): (16777184, 68157471, 83886080, 68157471),
        (24, 32): (536870880, 51019513887, 51539607552, 51019513887),
        (31, 32): (12884901856, 55834574879, 66571993088, 55834574878),
        (32, 32): (15032385504, 57982058527, 68719476736, 57982058524),
    }
    num = 0
    for n in range(1, 33):
        N = 1 << n
        require(rotation(G, n, P) == (1 if n < 32 else delta))
        shifts = {pow(2, j*N, P) for j in range(192)}
        require(len(shifts) == 192 >> min(n, 6))
        require((pow(2, N, P) == pow(16, N, P)) == (n >= 6))
        require(pow(G, N, P) not in shifts)
        for r in range(n+1):
            images = {pow(pow(2, j << r, P), N >> r, P) for j in range(192)}
            require(images == shifts)
        for ell in range(1, n+1):
            L = 1 << ell
            B = N*ell//2
            W = sum(w(n, 6, s) for s in range(n-ell+1, n+1))
            require(W == sum(min(32 << i, N//2) for i in range(ell)))
            costs = {}
            for h in range(1, 7):
                for odd in (1, 3):
                    size = odd << h
                    order_c = P-1 if n < 32 else 3*U
                    m = order_c//gcd(size, order_c)
                    require(m == ((P-1)//size if n < 32 else 3*U//odd))
                    require(v2(m) == 0 or v2(m) > max(n-h, 0))
                    count = sum(w(n, h, s) for s in range(n-ell+1, n+1))
                    costs[size] = B-count+L-ceildiv(L, m)
                    for i in range(ell):
                        # A fully fused stage has no eligible twiddle.
                        union_size = size*(N >> i)//gcd(size, N >> i)
                        require(pow(G, union_size << i, P) != 1)
            lower = costs[192]
            require(lower == B-W+L-(ceildiv(L, U) if n == 32 else 1))
            require(costs[2] == B-int(ell == n == 32))
            require((B-W+L-1)-lower == {(31, 32): 1, (32, 32): 3}.get((ell, n), 0))
            signs = sum(w(n, 1, s) for s in range(n-ell+1, n+1))
            require(signs == L-1)
            for rho in (0, Fraction(1, 4), Fraction(1, 2), 1):
                weighted = B-W+L-1+rho*(W-signs)
                require(B-weighted == (1-rho)*(W-L+1))
                require((1-rho)*lower+rho*costs[2] <= weighted)
            if (ell, n) == (20, 23):
                require(W-L+1 == 15728609 and B-W == 67108896)
            if (ell, n) in table:
                row = (W, B-W+L-1, B, lower)
                require(row == table[ell, n], ell, n, row, table[ell, n])
                print(f"ell={ell:2} n={n:2} W={W} separate={B-W+L-1} fused={B} "
                      f"minimum={lower} cubic_domain={B-W}")
            num += 1
    print("PASS 12 subgroups containing -1 and weighted break-even through n=32")
    require(num == 528)
    print(f"PASS {num} Goldilocks domain shapes, all 192 shifts at each size and fold depth")


if __name__ == "__main__":
    verify_fields()
    worked_examples()
    counts = [enumerate_schedules(p) for p in (13, 17, 41, 97, 193, 241)]
    totals = tuple(map(sum, zip(*counts)))
    require(totals == (207, 124259, 30))
    print("TOTAL <2> (minima, schedules, strict improvements over separate):", totals)
    controls = [enumerate_schedules(p, size) for p, size in ((17, 2), (41, 10))]
    all_counts = tuple(map(sum, zip(totals, *controls)))
    require(all_counts == (311, 167443, 80))
    print("TOTAL all subgroups tested (minima, schedules, strict improvements):", all_counts)
    verify_fft()
    selective_discount()
    goldilocks()
    print("PASS all ePrint checks")
