"""Sequence as tuning: the vibrational frequencies a DNA sequence sets, and the genetic code.

Exploration, Gravity Field Dynamics (GFD).
Model: the linearised Peyrard-Bishop-Dauxois chain. Each base pair is an oscillator with
on-site stiffness 2 D a^2 (D, a from Campa & Giansanti 1998: A.T 0.05 eV, 4.2 /A;
G.C 0.075 eV, 6.9 /A), coupled to its neighbours by stacking k(1 + rho), k = 0.025 eV/A^2,
rho = 2, and mass 300 amu per base pair. Stacking free energies from SantaLucia (1998).
  S1  the frequency bands of A.T and G.C, and how far a mode spreads in a mixed sequence
  S2  the half of the code where the third base is irrelevant, against stiffness (three measures)
  S3  a codon and its reverse complement (the partner strand's reading)
Run: python sequence_tuning.py
"""
import numpy as np

rng = np.random.default_rng(3)
EV_A2 = 16.0218                 # N/m per eV/A^2
MASS = 300 * 1.6605e-27         # kg
K_ON = {"AT": 2 * 0.05 * 4.2 ** 2, "GC": 2 * 0.075 * 6.9 ** 2}
K_ST = 0.025 * (1 + 2)

B = "UCAG"
AA = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODONS = [a + b + c for a in B for b in B for c in B]
CODE = dict(zip(CODONS, AA))
DOUBLETS = [a + b for a in B for b in B]
FOUR = {d for d in DOUBLETS if len({CODE[d + x] for x in B}) == 1}
NN = {"AA": -1.00, "TT": -1.00, "AT": -0.88, "TA": -0.58, "CA": -1.45, "TG": -1.45,
      "GT": -1.44, "AC": -1.44, "CT": -1.28, "AG": -1.28, "GA": -1.30, "TC": -1.30,
      "CG": -2.17, "GC": -2.24, "GG": -1.84, "CC": -1.84}


def modes(seq):
    """Normal-mode frequencies (THz) and mode shapes of a base-pair chain."""
    n = len(seq)
    H = np.zeros((n, n))
    for i, b in enumerate(seq):
        H[i, i] = K_ON["GC" if b in "GC" else "AT"] + 2 * K_ST
        if i:
            H[i, i - 1] = H[i - 1, i] = -K_ST
    w2, v = np.linalg.eigh(H * EV_A2 / MASS)
    return np.sqrt(w2) / (2 * np.pi) / 1e12, v


def random_seq(n, gc):
    return "".join(rng.choice(list("GC")) if rng.random() < gc else rng.choice(list("AT"))
                   for _ in range(n))


def half_difference(chosen, fn):
    return np.mean([fn(d) for d in chosen]) - np.mean([fn(d) for d in DOUBLETS if d not in chosen])


def main():
    f_at, _ = modes("A" * 50)
    f_gc, _ = modes("G" * 50)
    print(f"S1 bands: A.T {f_at.min():.2f}-{f_at.max():.2f} THz, G.C {f_gc.min():.2f}-{f_gc.max():.2f} THz")
    for gc in (0.3, 0.5, 0.7):
        f, v = modes(random_seq(400, gc))
        ipr = (v ** 4).sum(0)
        print(f"   random 400 bp at {gc:.0%} G.C: {np.mean(f > 2.0):.0%} of modes in the G.C band, "
              f"median mode width {1 / np.median(ipr):.1f} bp")

    measures = [
        ("G.C pairs in the first two bases", lambda d: sum(x in "GC" for x in d), ""),
        ("stacking free energy of the first two bases", lambda d: -NN[d.replace("U", "T")], " kcal/mol"),
        ("mean chain frequency of the first two bases", lambda d: np.mean(modes(d * 30)[0]), " THz"),
    ]
    print("\nS2 third-base-irrelevant half minus the other half (null: 20,000 random 8-of-16 splits)")
    for name, fn, unit in measures:
        cache = {d: fn(d) for d in DOUBLETS}
        g = cache.get
        obs = half_difference(FOUR, g)
        null = np.array([half_difference(set(rng.choice(DOUBLETS, 8, replace=False)), g)
                         for _ in range(20000)])
        print(f"   {name}: {obs:+.3f}{unit}, P(random >= obs) = {(null >= obs).mean():.4f}")

    comp = {"A": "U", "U": "A", "G": "C", "C": "G"}
    rc = lambda c: "".join(comp[x] for x in reversed(c))
    same = sum(CODE[c] == CODE[rc(c)] for c in CODONS)
    print(f"\nS3 a codon and its reverse complement encode the same amino acid: {same}/64 "
          f"(the middle base is always complemented, and it is never synonymous)")


if __name__ == "__main__":
    main()
