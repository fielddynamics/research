#!/usr/bin/env python3
"""Reject any text, script or Lean source that labels the tetrahedra the wrong way up.

The convention, which has no alternative in this repository:

  TetA is on top.  Tips (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1); xyz = +1; apex (1,1,1).
                   Region max(-v_a) <= 1, where v_a = n_a . x and n_a are the four tips.
  TetB hangs down. Tips are the negatives; xyz = -1; apex (-1,-1,-1). Region max(v_a) <= 1.

The directions n_a are TetA's tips. They are the inward normals of TetA's faces and the
outward normals of TetB's.

What is checked, wherever TetA or TetB is named:
  1. a region written as an inequality, max(v) <= 1 or max(-v) <= 1;
  2. a list of its corners or of its face normals;
  3. the parity class xyz = +1 or -1;
  4. the hull of the points n_a or -n_a;
  5. the Lean definitions of Proof 1, and the theorem TetA_on_top that pins them.

This is a check of the ways the two solids are defined in this repository. It does not
parse arbitrary prose or look at pictures. Run it with --self-test to see it reject
reversed samples.

Usage: python3 scripts/check_tetrad_labels.py [--self-test]
"""
import re
import subprocess
import sys
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SUFFIXES = {".md", ".tex", ".txt", ".py", ".lean", ".html"}

# Frozen texts that print the two inequalities, or the normals, the other way round. They are
# under journal review or already published, so they are not edited here. Do not add to this
# list to silence a new file: fix the file.
FROZEN = {
    "papers/letter-1-tetrad-frame-geometry/": "Letter 1, under review",
    "papers/letter-3-field-closure-of-tetrad-frame/research/": "the copy of Letter 1 kept with Letter 3",
    "papers/08-gfd-and-bimetric-gravity/": "Paper VIII, published preprint",
    "papers/09-complete-field-closure/": "Paper IX, published preprint",
    "papers/algebraic-papers-a-b-c/": "Papers A to C (TetA is upright there; Paper C writes 'normals' for inward normals)",
}
HISTORY = re.compile(r"(^|/)(old|archive|v[2-6]|not needed[^/]*)/", re.I)
SELF = "scripts/check_tetrad_labels.py"

TIPS = [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]

NAME = r"Tet([AB])\b"
SIGN = r"([+\-−–]?)\s*1?"
TRIPLE = re.compile(r"\(\s*([+\-−–]?)\s*(1?)\s*,?\s*([+\-−–]?)\s*(1?)\s*,?\s*([+\-−–]?)\s*(1?)\s*\)")
# TetA ... max ... first sign ... v or n, with only notation between the name and "max"
REGION = re.compile(
    NAME + r"((?:[^A-Za-z.;]|\\?(?:quad|qquad|text|mathrm|textbf|colon|left|region|is|the|with|where)\b){0,40}?)"
    r"\\?max(?:_\{?\w+\}?|\\limits|\\nolimits)*\s*(?:\\left)?\s*([({\s]*)([-−–]?)\s*[({]*\s*\\?(?:mathbf|bm)?\{?(?:v|n|proj)\w*"
    r"(?=.{0,60}?(?:<=|≤|\\le(?:q|qslant)?(?![a-z])))", re.S)
XYZ = re.compile(NAME + r"([^.;|\n]{0,60}?)\$?(?:xyz|x\s*y\s*z|s_xs_ys_z|\\sigma\s*=\s*xyz)\s*=\s*([+\-−–]?)\s*1")
HULL_TEX = re.compile(NAME + r"\s+is the convex hull of the four points\s+\$?([-−–]?)\\?mathbf", re.S)
HULL_LEAN = re.compile(NAME + r"\s*=\s*\{p \| ∃ w[^}]*?p = ∑ a, w a • (\(-)?(?:\w+\.)*Mcol a", re.S)
LEAN_DEF = re.compile(r"def\s+Tet([AB])\b[^\n]*:=\s*region fun _ => (true|false)")
BREAK = re.compile(r"\"\"\"|\n\w+ = |\n\s*\n|\n\s*[-*|#]|Tet[AB]\b")


def neg(sign):
    return sign in ("-", "−", "–")


def triples(text):
    """Corner triples such as (1,-1,-1), (+,-,-) or (+--) at the start of `text`, as (index, product)."""
    out = []
    for m in TRIPLE.finditer(text):
        s1, d1, s2, d2, s3, d3 = m.groups()
        if not all((s or d) for s, d in ((s1, d1), (s2, d2), (s3, d3))):
            continue
        p = 1
        for s in (s1, s2, s3):
            p *= -1 if neg(s) else 1
        out.append((m.start(), p))
    return out


def findings(path, text):
    """Yield (offset, message) for every reversed statement in `text`."""
    # 1. regions
    for m in REGION.finditer(text):
        is_a, flipped = m.group(1) == "A", neg(m.group(4))
        if is_a != flipped:
            want = "max(-v) <= 1" if is_a else "max(v) <= 1"
            yield m.start(), f"Tet{m.group(1)} is given the other region; it is {want}"
    # 2. corners and normals: read what follows each name, up to the next name or paragraph
    for m in re.finditer(NAME, text):
        rest = text[m.end():m.end() + 260]
        cut = BREAK.search(rest)
        rest = rest[:cut.start()] if cut else rest
        found = triples(rest)
        listed = found[:1]
        for prev, item in zip(found, found[1:]):  # a list, not triples scattered through a sentence
            if item[0] - prev[0] > 45:
                break
            listed.append(item)
        if len(listed) < 3 or found[0][0] > 150:
            continue
        lead = re.split(r"\n\s*\n|\n\s*[-*|#]|\.\s", text[max(0, m.start() - 70):m.start()])[-1]
        lead += " " + rest[:found[0][0]]
        normals = re.search(r"\b(face[- ]normals?|normals?|face directions?)\b", lead, re.I)
        inward = re.search(r"\binward\b", lead, re.I)
        parity = 1 if m.group(1) == "A" else -1
        want = -parity if (normals and not inward) else parity
        if len({p for _, p in listed[:4]}) == 1 and listed[0][1] != want:
            what = "outward face normals" if want != parity else "tips"
            yield m.start(), f"these are not Tet{m.group(1)}'s {what} (say 'inward' if you mean inward normals)"
    # 3. parity class
    for m in XYZ.finditer(text):
        if re.search(NAME, m.group(2)) or re.match(r"\$?\s*(?:form|are|is)\s+Tet[AB]", text[m.end():m.end() + 24]):
            continue
        if (m.group(1) == "A") == neg(m.group(3)):
            yield m.start(), f"Tet{m.group(1)} has xyz = {'+1' if m.group(1) == 'A' else '-1'}"
    for m in re.finditer(r"xyz\s*=\s*([+\-−–]?)\s*1\$?\s*(?:form|are|is)\s+" + NAME, text):
        if (m.group(2) == "A") == neg(m.group(1)):
            yield m.start(), f"Tet{m.group(2)} has xyz = {'+1' if m.group(2) == 'A' else '-1'}"
    # 4. hulls
    for rx in (HULL_TEX, HULL_LEAN):
        for m in rx.finditer(text):
            if (m.group(1) == "A") == bool(m.group(2)):
                yield m.start(), f"Tet{m.group(1)} is the hull of {'n_a' if m.group(1) == 'A' else '-n_a'}"
    # 5. Lean definitions
    for m in LEAN_DEF.finditer(text):
        if (m.group(1) == "A") != (m.group(2) == "false"):
            yield m.start(), f"Lean defines Tet{m.group(1)} as the other region"


def geometry():
    """The convention itself, computed rather than quoted."""
    dot = lambda n, p: sum(a * b for a, b in zip(n, p))
    cube = list(product((1, -1), repeat=3))
    tet_a = {p for p in cube if max(-dot(n, p) for n in TIPS) <= 1}
    tet_b = {p for p in cube if max(dot(n, p) for n in TIPS) <= 1}
    assert tet_a == set(TIPS) and (1, 1, 1) in tet_a, "TetA must be upright"
    assert tet_b == {tuple(-c for c in p) for p in TIPS}, "TetB must be its inversion"
    assert all(p[0] * p[1] * p[2] == 1 for p in tet_a) and all(p[0] * p[1] * p[2] == -1 for p in tet_b)


GOOD = [
    r"$$\text{TetA}:\ \max_a(-v_a)\le1,\qquad \text{TetB}:\ \max_a v_a\le1 .$$",
    r"\textbf{TetA}: \quad \max(-v_1,\, -v_2,\, -v_3,\, -v_4) \leq 1.",
    r"maps $\mathrm{TetA} = \{\max_i (-v_i) \le 1\}$ to $\mathrm{TetB} = \{\max_i v_i \le 1\}$",
    "TetA has tips (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1).",
    "the 4 with $xyz = +1$ form TetA, the 4 with $xyz = -1$ form TetB",
    "the four inward face normals of TetA are (+,+,+), (+,-,-), (-,+,-), (-,-,+)",
    "The outward face normals of TetA are (-,-,-), (-,+,+), (+,-,+), (+,+,-)",
    "with TetA the four with $xyz = +1$ and TetB the four with $xyz = -1$",
    "def TetA : Set (Fin 3 → ℝ) := region fun _ => false",
    "theorem TetA_eq_hull :\n    TetA = {p | ∃ w : Fin 4 → ℝ, (∀ a, 0 ≤ w a) ∧ ∑ a, w a = 1 ∧ p = ∑ a, w a • Mcol a} := by",
]
BAD = [
    r"$$\text{TetA}:\ \max_a v_a\le1,\qquad x$$",
    r"\textbf{TetA}: \quad \max(v_1,\, v_2,\, v_3,\, v_4) \leq 1.",
    r"\textbf{TetB}: \quad \max(-v_1,\, -v_2,\, -v_3,\, -v_4) \leq 1.",
    r"maps $\mathrm{TetA} = \{\max_i v_i \le 1\}$ to the other",
    "TetA = {max v_i <= 1} holds the four corners",
    "TetA has tips (-1,-1,-1), (-1,1,1), (1,-1,1), (1,1,-1).",
    "TetB $\\{(+++),(+--),(-+-),(--+)\\}$",
    "the four face normals of TetA are (+,+,+), (+,-,-), (-,+,-), (-,-,+)",
    "Read at TetA's four face directions `(1,1,1), (1,−1,−1), (−1,1,−1), (−1,−1,1)`",
    "with TetA the four with $xyz = -1$",
    "the 4 with $xyz = -1$ form TetA",
    r"TetA is the convex hull of the four points $-\mathbf{n}_a$",
    "def TetA : Set (Fin 3 → ℝ) := region fun _ => true",
    "theorem TetB_eq_hull :\n    TetB = {p | ∃ w : Fin 4 → ℝ, (∀ a, 0 ≤ w a) ∧ ∑ a, w a = 1 ∧ p = ∑ a, w a • Mcol a} := by",
]


def self_test():
    for sample in GOOD:
        assert not list(findings("sample", sample)), f"wrongly rejected: {sample!r}"
    for sample in BAD:
        assert list(findings("sample", sample)), f"not rejected: {sample!r}"
    print(f"Self-test: {len(GOOD)} correct samples accepted, {len(BAD)} reversed samples rejected.")


def main():
    geometry()
    self_test()
    if "--self-test" in sys.argv[1:]:
        return 0
    names = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                           cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8").split("\0")
    seen = named = 0
    errors = []
    for name in names:
        if Path(name).suffix.lower() not in SUFFIXES or name == SELF or HISTORY.search(name):
            continue
        if any(name.startswith(prefix) for prefix in FROZEN) or not (ROOT / name).is_file():
            continue
        text = (ROOT / name).read_text(encoding="utf-8", errors="replace")
        seen += 1
        if "Tet" not in text:
            continue
        if name.startswith("docs/"):  # preserved originals keep their published wording
            text = re.split(r"(?m)^## Original treatment", text)[0]
        named += 1
        for offset, message in findings(name, text):
            errors.append((name, text.count("\n", 0, offset) + 1, message))
    lean = (ROOT / "proofs/half-space-two-bounded-regions/lean/HalfSpaceTwoBoundedRegions.lean").read_text(encoding="utf-8")
    pin = re.search(r"theorem TetA_on_top[^\n]*:([^\n]*):= by", lean)
    if not pin or "Mcol 0 ∈ TetA" not in pin.group(1) or "Mcol 0 ∉ TetB" not in pin.group(1):
        errors.append(("proofs/half-space-two-bounded-regions/lean", 0, "the theorem TetA_on_top is missing or changed"))
    for name, line, message in sorted(set(errors)):
        print(f"{name}:{line}: {message}")
    print(f"{seen} files read, {named} mention the tetrahedra, {len(set(errors))} reversed labels.")
    print("Frozen, not checked: " + "; ".join(sorted(FROZEN.values())) + "; dated history folders.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
