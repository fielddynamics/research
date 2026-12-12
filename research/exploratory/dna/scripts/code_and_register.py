"""The genetic code as a 64-address register.

Exploration, Gravity Field Dynamics (GFD). Pre-declared tests, each against a null.
  A1  Walsh spectrum of Rumer's split, bases encoded by two chemical bits
  A2  Rumer's antisymmetry as one translation of the register
  A3  Triforce pointing parity (40/24) against Rumer's split (32/32)
  A4  the closure-read rotation omega (21 orbits) acting on codons
  A5  the coarse-to-fine read: synonymous single-base changes by position
Run: python code_and_register.py
"""
import itertools
import numpy as np

rng = np.random.default_rng(7)
B = "UCAG"
AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"  # standard code, UCAG order
CODONS = [a + b + c for a in B for b in B for c in B]
CODE = dict(zip(CODONS, AA))
DOUBLETS = [a + b for a in B for b in B]
# two chemical bits per base: purine (A, G) and strong pairing, three hydrogen bonds (G, C)
BITS = {"U": (0, 0), "C": (0, 1), "A": (1, 0), "G": (1, 1)}
FOUR = {d for d in DOUBLETS if len({CODE[d + x] for x in B}) == 1}   # third base irrelevant
RUMER = {c: c[:2] in FOUR for c in CODONS}
X = np.array([sum((BITS[x] for x in c), ()) for c in CODONS])
FREQS = np.array(list(itertools.product([0, 1], repeat=6)))
LABELS = ["R1", "S1", "R2", "S2", "R3", "S3"]


def walsh(f):
    return np.array([(f * (-1) ** ((X @ k) % 2)).sum() for k in FREQS]) / 64


def doublet_split(chosen):
    return np.array([1 if c[:2] in chosen else -1 for c in CODONS])


def main():
    print(f"Standard code: {len(set(AA) - {'*'})} amino acids, {AA.count('*')} stop codons")
    print(f"Rumer: third base irrelevant in {len(FOUR)} of 16 doublets -> 32/32 codons\n")

    f = np.array([1 if RUMER[c] else -1 for c in CODONS])
    W = walsh(f)
    nz = [(k, w) for k, w in zip(FREQS, W) if abs(w) > 1e-12]
    print("A1 Walsh coefficients of Rumer's split (bits R = purine, S = strong):")
    for k, w in nz:
        name = "*".join(LABELS[i] for i in range(6) if k[i]) or "1"
        print(f"     {name:10s} {w:+.3f}")
    null = []
    for _ in range(20000):
        s = set(rng.choice(DOUBLETS, 8, replace=False))
        null.append(int((np.abs(walsh(doublet_split(s))) > 1e-9).sum()))
    null = np.array(null)
    print(f"   nonzero frequencies: {len(nz)}; random 8-of-16 doublet splits: median {np.median(null):.0f}, "
          f"P(<= {len(nz)}) = {(null <= len(nz)).mean():.4f}")

    sw = {"A": "C", "C": "A", "G": "U", "U": "G"}
    anti = all(RUMER[c] != RUMER["".join(sw[x] for x in c[:2]) + c[2]] for c in CODONS)
    print(f"\nA2 A<->C, G<->U on bases 1-2 (flip both chemical bits) always swaps Rumer's halves: {anti}")

    tri = list(itertools.product(range(4), repeat=3))
    pos = sum(1 for i, j, k in tri if ((j == i) + (k == i)) % 2 == 0)
    best = 0
    for perm in itertools.permutations(range(4)):
        m = {B[n]: perm[n] for n in range(4)}
        agree = sum(1 for c in CODONS
                    if (((m[c[1]] == m[c[0]]) + (m[c[2]] == m[c[0]])) % 2 == 0) == RUMER[c])
        best = max(best, agree)
    print(f"\nA3 Triforce pointing parity {pos}/{64 - pos} vs Rumer 32/32: "
          f"best agreement over 24 labellings {best}/64 (chance 32)")

    F4 = [(0, 0), (1, 0), (0, 1), (1, 1)]          # x + y*omega
    om = lambda p: (p[1], (p[0] + p[1]) % 2)        # multiply by omega

    def orbit_purity(label):
        res = []
        for perm in itertools.permutations(range(4)):
            lab = {B[i]: F4[perm[i]] for i in range(4)}
            inv = {v: k for k, v in lab.items()}
            R = lambda c: "".join(inv[om(lab[x])] for x in c)
            seen, n_pure, n_orb = set(), 0, 0
            for c in CODONS:
                if c in seen:
                    continue
                o = {c, R(c), R(R(c))}
                seen |= o
                if len(o) == 3:
                    n_orb += 1
                    n_pure += len({label[x] for x in o}) == 1
            res.append(n_pure)
        return max(res), n_orb

    aa_pure, n_orb = orbit_purity(CODE)
    ru_pure, _ = orbit_purity(RUMER)
    null_aa = []
    for _ in range(300):
        v = list(AA)
        rng.shuffle(v)
        null_aa.append(orbit_purity(dict(zip(CODONS, v)))[0])
    null_ru = []
    for _ in range(300):
        s = set(rng.choice(DOUBLETS, 8, replace=False))
        null_ru.append(orbit_purity({c: c[:2] in s for c in CODONS})[0])
    null_aa, null_ru = np.array(null_aa), np.array(null_ru)
    print(f"\nA4 omega on all three bases ({n_orb} orbits), best of 24 base labellings:")
    print(f"   same amino acid on a whole orbit: {aa_pure}/21; shuffled codes mean {null_aa.mean():.2f}, "
          f"P(>= obs) = {(null_aa >= aa_pure).mean():.3f}")
    print(f"   same Rumer half on a whole orbit: {ru_pure}/21; random splits mean {null_ru.mean():.2f}, "
          f"P(>= obs) = {(null_ru >= ru_pure).mean():.3f}")

    print("\nA5 single-base changes (stops excluded) that keep the amino acid:")
    for p in range(3):
        same = tot = 0
        for c in CODONS:
            if CODE[c] == "*":
                continue
            for x in B:
                if x == c[p]:
                    continue
                d = c[:p] + x + c[p + 1:]
                if CODE[d] == "*":
                    continue
                tot += 1
                same += CODE[d] == CODE[c]
        print(f"   base {p + 1}: {same}/{tot} = {same / tot:.3f}")


if __name__ == "__main__":
    main()
