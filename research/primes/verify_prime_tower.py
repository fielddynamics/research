"""
Verification script for the cyclotomic prime tower at K = 4.

Companion to README.md in this folder. Every check is exact integer or
symbolic algebra; nothing here is numerical. Run it from this folder:

    python3 verify_prime_tower.py

Requires sympy. Runs in under a minute.

Sections
  1   The coupling polynomial as three cyclotomic polynomials (restated)
  2   The squaring rule for cyclotomic polynomials
  3   The tower as a product, and its closed form at K = 4
  4   The levels, their factorisations and their new primes
  5   Primitive prime divisors at base 4 (Zsygmondy, no exceptional level)
  6   The address map p -> ord_p(4), and the two slices
  7   K = 4 as the unique base whose level-0 value carries D(K + D)
  8   The base-2 re-indexing (the limit of the tower's own evidence)
"""

import sympy as sp

x, Ksym, s = sp.symbols("x K s")

CHECKS = []

K = 4
D = 3


def check(label, condition, shown=None):
    """Record and print one exact check."""
    ok = bool(condition)
    CHECKS.append((label, ok))
    mark = "ok  " if ok else "FAIL"
    suffix = "" if shown is None else f"   {shown}"
    print(f"  [{mark}] {label}{suffix}")
    return ok


def quiet(label, condition):
    """Record a check without printing it (used inside loops)."""
    CHECKS.append((label, bool(condition)))
    return bool(condition)


def phi(n, val):
    """Cyclotomic polynomial Phi_n evaluated at val (exact)."""
    return sp.cyclotomic_poly(n, val)


def pow2(n):
    m = int(n)
    return m > 0 and (m & (m - 1)) == 0


def three_sweep(n):
    """n = 3 * 2^k for some k >= 0."""
    n = int(n)
    return n % 3 == 0 and pow2(n // 3)


def banner(title):
    print()
    print(title)
    print("-" * len(title))


# ---------------------------------------------------------------------------
banner("1. The coupling polynomial is three cyclotomic polynomials")
# Established in the BBP ladder proof, Theorem 1
# (proofs/bbp-coupling-polynomial-ladder/). Restated here as the frame.

coupling = 1 + s * Ksym + Ksym**2

for s_val, n, name in [(1, 3, "TetA"), (0, 4, "Field Origin"), (-1, 6, "TetB")]:
    lhs = sp.expand(coupling.subs(s, s_val))
    rhs = sp.expand(sp.cyclotomic_poly(n, Ksym))
    check(
        f"f(K, {s_val:+d}) = Phi_{n}(K)   [{name}]",
        sp.simplify(lhs - rhs) == 0,
        f"-> {phi(n, K)} at K = 4",
    )

check("f(4,+1) = 21", phi(3, K) == 21)
check("f(4, 0) = 17", phi(4, K) == 17)
check("f(4,-1) = 13", phi(6, K) == 13)
check("range f(4,+1) - f(4,-1) = 2^D = 8", phi(3, K) - phi(6, K) == 2**D)
check("mean (f(4,+1) + f(4,-1))/2 = f(4,0)", (phi(3, K) + phi(6, K)) / 2 == phi(4, K))

# ---------------------------------------------------------------------------
banner("2. The squaring rule")
# Squaring the argument splits an odd index and shifts an even one.

for n in range(1, 41):
    lhs = sp.expand(sp.cyclotomic_poly(n, x**2))
    if n % 2 == 1:
        rhs = sp.expand(sp.cyclotomic_poly(n, x) * sp.cyclotomic_poly(2 * n, x))
        label = f"Phi_{n}(x^2) = Phi_{n}(x) * Phi_{2 * n}(x)  (n odd)"
    else:
        rhs = sp.expand(sp.cyclotomic_poly(2 * n, x))
        label = f"Phi_{n}(x^2) = Phi_{2 * n}(x)  (n even)"
    ok = sp.simplify(lhs - rhs) == 0
    if n <= 4:
        check(label, ok)
    else:
        quiet(label, ok)
print("  ... the rule is checked for every n from 1 to 40 (40 checks)")

check(
    "level 0 splits: Phi_3(K^2) = Phi_3(K) * Phi_6(K)",
    sp.simplify(
        sp.expand(sp.cyclotomic_poly(3, Ksym**2))
        - sp.expand(sp.cyclotomic_poly(3, Ksym) * sp.cyclotomic_poly(6, Ksym))
    )
    == 0,
)
check(
    "so the two chamber values multiply to the next level: 21 * 13 = Phi_3(16) = 273",
    phi(3, K) * phi(6, K) == phi(3, K**2) == 273,
)

# ---------------------------------------------------------------------------
banner("3. The tower as a product, and its closed form")

for k in range(0, 6):
    lhs = sp.expand(sp.cyclotomic_poly(3, Ksym ** (2**k)))
    rhs = sp.expand(
        sp.prod([sp.cyclotomic_poly(3 * 2**m, Ksym) for m in range(0, k + 1)])
    )
    check(
        f"Phi_3(K^(2^{k})) = prod_(m=0..{k}) Phi_(3*2^m)(K)",
        sp.simplify(lhs - rhs) == 0,
    )

closed_ok = True
for k in range(1, 8):
    lhs = sp.expand(sp.cyclotomic_poly(3 * 2**k, Ksym))
    rhs = sp.expand(Ksym ** (2**k) - Ksym ** (2 ** (k - 1)) + 1)
    closed_ok &= quiet(f"closed form, general K, level {k}", sp.simplify(lhs - rhs) == 0)
check(
    "Phi_(3*2^k)(K) = K^(2^k) - K^(2^(k-1)) + 1 for k = 1..7, as polynomials in K",
    closed_ok,
)

for k in range(1, 7):
    check(
        f"Phi_(3*2^{k})(4) = 2^(2^{k + 1}) - 2^(2^{k}) + 1",
        phi(3 * 2**k, 4) == 2 ** (2 ** (k + 1)) - 2 ** (2**k) + 1,
    )

# ---------------------------------------------------------------------------
banner("4. The levels, their factorisations and their new primes")
# Factorisation is shown to level 5; beyond that the values are too large to
# factor here, and section 5 tests them without factoring.

seen = set()
structural = []
for k in range(0, 6):
    n = 3 * 2**k
    value = phi(n, K)
    factors = sp.factorint(value)
    new = sorted(p for p in factors if p not in seen)
    seen |= set(factors)
    structural.extend(new)
    shown = " * ".join(
        f"{p}" + (f"^{e}" if e > 1 else "") for p, e in sorted(factors.items())
    )
    print(f"  level {k}:  Phi_{n}(4) = {value}")
    print(f"            = {shown}")
    print(f"            new primes: {new}")
    check(f"level {k} contributes at least one new prime", len(new) >= 1)

check(
    "the sequence of new primes begins 3, 7, 13, 241, 97, 673, 193",
    structural[:7] == [3, 7, 13, 241, 97, 673, 193],
    f"-> {structural[:7]}",
)
check("level 0 is 21 = 3 * 7, the D(K+D) pair", sp.factorint(phi(3, K)) == {3: 1, 7: 1})

# ---------------------------------------------------------------------------
banner("5. Primitive prime divisors at base 4 (no exceptional level)")

# Zsygmondy's exceptional cases for a^n - b^n are (a, b, n) = (2, 1, 6), and
# n = 2 when a + b is a power of two. Neither applies at a = 4, b = 1.
check("the exception (a,b,n) = (2,1,6) does not apply at a = 4", K != 2)
check(
    "the exception at n = 2 needs a + b a power of two; 4 + 1 = 5 is not",
    not pow2(K + 1),
)

# A prime divisor p of Phi_n(a) either has ord_p(a) = n or divides n. So a
# primitive prime divisor exists exactly when stripping the primes of n from
# Phi_n(4) leaves more than 1. This needs no general factorisation.
missing = []
for n in range(2, 1001):
    rest = phi(n, K)
    for p in sp.primefactors(n):
        while rest % p == 0:
            rest //= p
    if rest == 1:
        missing.append(n)
check(
    "every Phi_n(4) for n = 2..1000 has a primitive prime divisor",
    missing == [],
    f"-> levels without one: {missing}",
)
print("  so every level of the tower contributes a prime seen at no earlier level")

goldilocks = 2**64 - 2**32 + 1
check("level 5 is Phi_96(4) = 2^64 - 2^32 + 1", phi(96, K) == goldilocks)
check(
    "2^64 - 2^32 + 1 is prime (the Goldilocks prime)",
    sp.isprime(goldilocks),
    f"-> {goldilocks}",
)

# ---------------------------------------------------------------------------
banner("6. The address map p -> ord_p(4), and the two slices")

bad = []
for p in sp.primerange(3, 2000):
    n_p = sp.n_order(K, p)
    if phi(n_p, K) % p != 0:
        bad.append(p)
check(
    "every odd prime p < 2000 divides Phi_(ord_p(4))(4)",
    bad == [],
    f"-> failures: {bad}",
)

# The address is unique only in the primitive sense. A prime p divides
# Phi_n(4) either with ord_p(4) = n, or when p itself divides n: for example
# 3 divides Phi_9(4) and Phi_27(4), and 5 divides Phi_10(4) and Phi_50(4).
# So "exactly one address" has to be stated as "exactly one primitive
# address", and the extra divisions are confined to n that p divides.
phi_small = {n: phi(n, K) for n in range(1, 61)}
unexplained = []
extra = []
for p in sp.primerange(3, 400):
    n_p = sp.n_order(K, p)
    for n, val in phi_small.items():
        if n != n_p and val % p == 0:
            extra.append((p, n))
            if n % p != 0:
                unexplained.append((p, n, n_p))
check(
    "for p < 400 and n <= 60, p | Phi_n(4) with n != ord_p(4) only when p | n",
    unexplained == [],
    f"-> unexplained: {unexplained[:5]}",
)
print(f"  such non-primitive divisions do occur: {sorted(set(extra))[:6]} ...")
check(
    "so each odd prime has exactly one primitive address, not exactly one divisor",
    len(extra) > 0,
)

sweep, fermat, other = [], [], []
odd_primes_100 = list(sp.primerange(3, 100))
for p in odd_primes_100:
    n_p = sp.n_order(K, p)
    if three_sweep(n_p):
        sweep.append(p)
    elif pow2(n_p) or n_p == 1:
        fermat.append(p)
    else:
        other.append(p)

print(f"  odd primes below 100:           {len(odd_primes_100)}")
print(f"  on the 3-sweep slice n = 3*2^k: {sweep}")
print(f"  on the Fermat slice n = 2^k:    {fermat}")
print(f"  on neither slice:               {other}")

check("3-sweep slice below 100 is {7, 13, 97}", sweep == [7, 13, 97])
check("Fermat slice below 100 is {3, 5, 17}", fermat == [3, 5, 17])
check(
    "18 of the 24 odd primes below 100 lie on neither slice",
    len(other) == 18 and len(odd_primes_100) == 24,
)

for m in range(1, 6):
    check(
        f"Fermat column: Phi_(2^{m})(4) = F_{m} = 2^(2^{m}) + 1",
        phi(2**m, K) == 2 ** (2**m) + 1,
    )

tot = s_cnt = f_cnt = 0
for p in sp.primerange(3, 20000):
    n_p = sp.n_order(K, p)
    tot += 1
    if three_sweep(n_p):
        s_cnt += 1
    elif pow2(n_p) or n_p == 1:
        f_cnt += 1
print(
    f"  odd primes below 20000: {tot}; 3-sweep slice {s_cnt}; "
    f"Fermat slice {f_cnt}; neither {tot - s_cnt - f_cnt}"
)
check(
    "the two slices together hold under 1% of the odd primes below 20000",
    (s_cnt + f_cnt) < 0.01 * tot,
    f"-> {100 * (s_cnt + f_cnt) / tot:.2f}%",
)

# ---------------------------------------------------------------------------
banner("7. K = 4 as the unique base whose level-0 value carries D(K + D)")

# Reading 1: D = K - 1, the framework's K = D + 1 (llms.txt Eq(1)).
expr1 = sp.expand(sp.cyclotomic_poly(3, Ksym) - (Ksym - 1) * (Ksym + (Ksym - 1)))
check(
    "Phi_3(K) - D(K+D) with D = K-1 equals -K(K-4)",
    sp.simplify(expr1 - sp.expand(-Ksym * (Ksym - 4))) == 0,
    f"-> {sp.factor(expr1)}",
)
check(
    "its only positive root is K = 4",
    [r for r in sp.solve(sp.Eq(expr1, 0), Ksym) if r > 0] == [4],
)

# Reading 2: D held at 3.
expr2 = sp.expand(sp.cyclotomic_poly(3, Ksym) - 3 * (Ksym + 3))
check(
    "Phi_3(K) - D(K+D) with D = 3 equals (K-4)(K+2)",
    sp.simplify(expr2 - sp.expand((Ksym - 4) * (Ksym + 2))) == 0,
    f"-> {sp.factor(expr2)}",
)
check(
    "its only positive root is K = 4",
    [r for r in sp.solve(sp.Eq(expr2, 0), Ksym) if r > 0] == [4],
)

check("at K = 4: Phi_3(4) = 21 = D(K+D) = 3 * 7", phi(3, K) == D * (K + D) == 21)
check("sibling identity already in llms.txt: K(K+D) = 28", K * (K + D) == 28)
check(
    "ratio K(K+D) / D(K+D) = K/D",
    sp.Rational(K * (K + D), D * (K + D)) == sp.Rational(K, D),
)
check("13 = KD + 1 (llms.txt)", phi(6, K) == K * D + 1)
check("17 = K^2 + 1 (llms.txt)", phi(4, K) == K**2 + 1)

# ---------------------------------------------------------------------------
banner("8. The base-2 re-indexing: what the tower above level 0 does not add")

for k in range(1, 7):
    check(
        f"Phi_(3*2^{k})(4) = Phi_(3*2^{k + 1})(2)",
        phi(3 * 2**k, 4) == phi(3 * 2 ** (k + 1), 2),
        f"-> {phi(3 * 2**k, 4)}",
    )

check(
    "level 0 is the exception: Phi_3(4) = Phi_3(2) * Phi_6(2) = 7 * 3",
    phi(3, 4) == phi(3, 2) * phi(6, 2) == 21,
)
check(
    "and those two factors are K+D = 7 and D = 3 at K = 4",
    phi(3, 2) == K + D and phi(6, 2) == D,
)

# ---------------------------------------------------------------------------
banner("Summary")
passed = sum(1 for _, ok in CHECKS if ok)
total = len(CHECKS)
print(f"  {passed} of {total} checks passed")
if passed != total:
    print("  FAILED:")
    for lbl, ok in CHECKS:
        if not ok:
            print(f"    - {lbl}")
    raise SystemExit(1)
print("  all checks passed")
