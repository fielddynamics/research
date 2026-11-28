"""Executable checks for the GFD engine synthesis (docs/06-engine-synthesis/).

What is being checked, and why it matters
-----------------------------------------
The synthesis makes six small arithmetic claims (listed in
verification/SYNTHESIS_CHECKS.md). They are the hinges of its argument: the
3+1 face-completion null model, the tetrahedral frame, the Hadamard-equivalent
four-port junction, the neighbour overlap matrix, the coupon-collector baseline
for the eight-address read, and the integrity of the 150-class traceability
index. If any of them were wrong, the chapter that leans on it would be wrong.
These tests recompute each one independently so the claims are not taken on
trust. A further test confirms that every relative link and diagram in docs/
resolves inside the repository.

Run from the repository root:  pytest tests/
"""

import csv
import itertools
import re
from fractions import Fraction
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
DOCS = REPO / "docs" / "06-engine-synthesis"


# 1. Face-completion null model (chapters 03 and 08) -------------------------

def test_first_visit_completion_times_and_time_face_null_model():
    """Every first-visit order of a tetrahedron's 4 vertices completes one face
    at step 3 and the other three tied at step 4; a designated (TIME) face is
    first in 6 of 24 orders and ties last in 18 (75%)."""
    faces = [frozenset(set(range(4)) - {v}) for v in range(4)]  # face opposite v
    designated = faces[0]
    first = tied_last = 0
    for order in itertools.permutations(range(4)):
        pos = {v: i + 1 for i, v in enumerate(order)}
        times = {f: max(pos[v] for v in f) for f in faces}
        assert sorted(times.values()) == [3, 4, 4, 4]
        if times[designated] == 3:
            first += 1
        else:
            tied_last += 1
    assert (first, tied_last) == (6, 18)
    assert Fraction(tied_last, 24) == Fraction(3, 4)


# 2. Tetrahedral frame (chapter 01) -----------------------------------------

def test_tetrahedral_frame_zero_sum_and_second_moment():
    """Four unit tetrahedral directions sum to zero and have second moment
    (4/3) I: one common mode plus three spatial contrasts, resolved exactly."""
    e = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    assert np.allclose(e.sum(axis=0), 0)
    assert np.allclose(e.T @ e, (4 / 3) * np.eye(3))
    gram = e @ e.T
    assert np.allclose(np.diag(gram), 1)
    assert np.allclose(gram[~np.eye(4, dtype=bool)], -1 / 3)


# 3. Four-port junction (chapter 06) ----------------------------------------

def test_equal_impedance_junction_is_hadamard_equivalent():
    """S = J/2 - I is orthogonal, symmetric and an involution, with common
    mode +1 and three directional modes -1; with D = diag(-1,1,1,1),
    -DSD is the normalized Hadamard matrix h4 = H4/2."""
    J = np.ones((4, 4))
    S = J / 2 - np.eye(4)
    assert np.allclose(S, S.T)
    assert np.allclose(S @ S.T, np.eye(4))
    assert np.allclose(S @ S, np.eye(4))
    assert np.allclose(sorted(np.linalg.eigvalsh(S)), [-1, -1, -1, 1])
    assert np.allclose(S @ np.ones(4), np.ones(4))
    D = np.diag([-1, 1, 1, 1])
    h4 = -D @ S @ D
    H4 = np.array([[1, 1, 1, 1], [1, 1, -1, -1], [1, -1, 1, -1], [1, -1, -1, 1]])
    assert np.allclose(h4, H4 / 2)
    assert np.allclose(h4 @ h4.T, np.eye(4))


# 4. Neighbour overlap matrix (chapter 05) ----------------------------------

def test_overlap_matrix_rank_and_central_branch():
    """Full overlap W has rank 4; the central branch Wc = v v^T / 54 with
    v = (1,1,1,6) has rank 1, and the two share the same central column."""
    W = np.array([[0, 2, 2, 1], [2, 0, 2, 1], [2, 2, 0, 1], [1, 1, 1, 6]]) / 9
    v = np.array([1, 1, 1, 6])
    Wc = np.outer(v, v) / 54
    assert np.linalg.matrix_rank(W) == 4
    assert np.linalg.matrix_rank(Wc) == 1
    assert np.allclose(W[:, 3], Wc[:, 3])


# 5. Coupon-collector baseline (chapter 03) ---------------------------------

def test_eight_address_coupon_collector_expectation():
    """Expected draws to see all 8 addresses under independent uniform draws
    is 8 H_8 = 761/35 = 21.742857..."""
    expected = 8 * sum(Fraction(1, k) for k in range(1, 9))
    assert expected == Fraction(761, 35)
    assert abs(float(expected) - 21.74285714285714) < 1e-12


# 6. Traceability index integrity -------------------------------------------

def test_coverage_csv_has_150_unique_classes_each_assigned_once():
    rows = list(csv.DictReader(open(HERE / "test_coverage.csv", newline="")))
    assert len(rows) == 150
    assert len({r["id"] for r in rows}) == 150
    assert len({(r["source_module"], r["class"]) for r in rows}) == 150
    for r in rows:
        assert (REPO / r["primary_synthesis"]).is_file(), r["primary_synthesis"]
        assert "301d5661ebd71b5966176eed6052e41abfc8260e" in r["source_url"]


def test_coverage_index_matches_csv():
    index = (HERE / "TEST_COVERAGE_INDEX.md").read_text()
    ids = re.findall(r"^\| (DFP-\d{3}) \|", index, flags=re.M)
    rows = list(csv.DictReader(open(HERE / "test_coverage.csv", newline="")))
    assert ids == [r["id"] for r in rows]


# 7. Links and diagrams resolve ---------------------------------------------

LINK = re.compile(r"\]\(([^)\s]+)\)|src=\"([^\"]+)\"")


def _local_links(md):
    for groups in LINK.findall(md.read_text()):
        target = groups[0] or groups[1]
        if target.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        yield (md.parent / target.split("#")[0]).resolve()


def test_all_relative_links_and_diagrams_resolve():
    files = (sorted((REPO / "docs").rglob("*.md")) + sorted(HERE.rglob("*.md"))
             + [REPO / "tests" / "README.md"])
    assert len(list(DOCS.glob("[0-9][0-9]-*.md"))) == 14
    missing = [(f.name, str(p)) for f in files for p in _local_links(f) if not p.exists()]
    assert not missing, missing
