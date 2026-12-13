#!/usr/bin/env python3
"""
Forward test of the electron-configuration resonance rule  [O, post hoc]
=======================================================================

research/matter/research/gfd_electron_config.py fills shells in Madelung
order (70 of 83 elements match) and then applies a three-tier resonance rule
to a hand-listed set of 13 known exceptions, with each observed configuration
supplied (80 of 83). This script applies the same rule forward to every
transition metal of the 3d, 4d and 5d rows, so that it can also be wrong
where Madelung is right.

The rule is used exactly as that script defines it (its tier_score): of the
Madelung occupancy d^n and a promoted occupancy d^(n+p), the one on the higher
tier (T1 > T2 > T3 > off-resonance) is chosen; on a tie the Madelung filling
is kept, as the script does for ruthenium. The matter script is imported, not
changed.

Observed ground-state d counts are the NIST Atomic Spectra Database
configurations (Sc-Zn, Y-Cd, Hf-Hg).

    python3 -B forward_resonance_test.py
"""
import contextlib
import importlib.util
import io
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "matter", "research", "gfd_electron_config.py")

CHECKS = []


def check(label, ok, detail=""):
    CHECKS.append(bool(ok))
    print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f"   {detail}" if detail else ""))


def load_rule():
    spec = importlib.util.spec_from_file_location("gfd_electron_config", SRC)
    mod = importlib.util.module_from_spec(spec)
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
    return mod


# (first Z, first Madelung d count, observed d counts)
ROWS = {
    "3d": (21, 1, [1, 2, 3, 5, 5, 6, 7, 8, 10, 10]),    # Sc..Zn
    "4d": (39, 1, [1, 2, 4, 5, 5, 7, 8, 10, 10, 10]),   # Y..Cd
    "5d": (72, 2, [2, 3, 4, 5, 6, 7, 9, 10, 10]),       # Hf..Hg
}
SYMBOL = {21: "Sc", 22: "Ti", 23: "V", 24: "Cr", 25: "Mn", 26: "Fe", 27: "Co", 28: "Ni",
          29: "Cu", 30: "Zn", 39: "Y", 40: "Zr", 41: "Nb", 42: "Mo", 43: "Tc", 44: "Ru",
          45: "Rh", 46: "Pd", 47: "Ag", 48: "Cd", 72: "Hf", 73: "Ta", 74: "W", 75: "Re",
          76: "Os", 77: "Ir", 78: "Pt", 79: "Au", 80: "Hg"}


def forward(mod, promotions):
    rows = []
    for _, (z0, n0, obs) in ROWS.items():
        for k, o in enumerate(obs):
            n = n0 + k
            best, tier = n, mod.tier_score(n, 10)[0]
            for p in promotions:
                if n + p <= 10 and mod.tier_score(n + p, 10)[0] < tier:
                    best, tier = n + p, mod.tier_score(n + p, 10)[0]
            rows.append((z0 + k, n, best, o))
    return rows


def main():
    mod = load_rule()
    print("=" * 78 + "\n  Forward test of the resonance rule on 29 transition metals\n" + "=" * 78)
    one = forward(mod, (1,))
    two = forward(mod, (1, 2))
    print(f"\n  {'Z':>3} {'el':<3} {'Madelung':>9} {'rule (1e)':>10} {'rule (1-2e)':>12} {'observed':>9}")
    for (z, n, b1, o), (_, _, b2, _) in zip(one, two):
        print(f"  {z:>3} {SYMBOL[z]:<3} {'d%d' % n:>9} {'d%d' % b1:>10} {'d%d' % b2:>12} {'d%d' % o:>9}")

    mad = sum(n == o for _, n, _, o in one)
    r1 = sum(b == o for _, _, b, o in one)
    r2 = sum(b == o for _, _, b, o in two)
    wrong_moves = [SYMBOL[z] for z, n, b, o in one if n == o and b != o]
    fixed = [SYMBOL[z] for z, n, b, o in one if n != o and b == o]
    missed = [SYMBOL[z] for z, n, b, o in one if n != o and b != o]
    print()
    check("W1 Madelung alone is right for 19 of 29", mad == 19)
    check("W2 the rule, one-electron promotion, is right for 21 of 29", r1 == 21)
    check("W3 it fixes Cr, Cu, Nb, Mo, Rh, Ag, Au",
          fixed == ["Cr", "Cu", "Nb", "Mo", "Rh", "Ag", "Au"])
    check("W4 it wrongly moves five elements that follow Madelung: V, Co, Ta, W, Ir",
          wrong_moves == ["V", "Co", "Ta", "W", "Ir"])
    check("W5 it misses three exceptions: Ru, Pd, Pt", missed == ["Ru", "Pd", "Pt"])
    check("W6 allowing two-electron promotion gives 15 of 29", r2 == 15,
          "Pd is then fixed but Ti, Fe, Ni, Zr, Hf, Os and others move")
    print("\n" + "=" * 78 + f"\n  {sum(CHECKS)}/{len(CHECKS)} checks passed\n" + "=" * 78)


if __name__ == "__main__":
    main()
