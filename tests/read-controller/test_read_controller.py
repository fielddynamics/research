"""Tests of read sufficiency, temporal consistency, and physical reset constraints."""
import numpy as np
from scipy.linalg import expm, hadamard

def density(z):
    return np.outer(z, z.conj())

def test_pure_core_ledger_has_only_fourteen_local_degrees_of_freedom():
    """
    C11 | Numerical rank test.

    Purpose and method:
    Compute real Jacobian of z→zz† on normalized complex 8-space. Radial and global-
    phase directions disappear; rank 14, not 64. Uses generic deterministic state and
    centered finite differences.

    Acceptance:
    Normalized 8-complex pure-state Jacobian has 14 singular values >.5 and remaining
    <1e-8.

    Interpretation:
    64 real Hermitian coordinates do not mean 64 independent pure-state values.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    rng = np.random.default_rng(82)
    z = rng.normal(size=8) + 1j * rng.normal(size=8)
    z /= np.linalg.norm(z)

    def read(x):
        a = x[:8] + 1j * x[8:]
        r = density(a / np.linalg.norm(a))
        return np.r_[r.real.ravel(), r.imag.ravel()]
    x = np.r_[z.real, z.imag]
    eps = 1e-06
    j = np.column_stack([(read(x + eps * d) - read(x - eps * d)) / (2 * eps) for d in np.eye(16)])
    s = np.linalg.svd(j, compute_uv=False)
    assert s[13] > 0.5 and s[14] < 1e-08

def test_pure_and_incoherent_ledgers_same_populations_different_purity():
    """
    C12 | Counterexample.

    Purpose and method:
    A uniform coherent state and maximally mixed 8-state ensemble share diagonal
    populations. Purities 1 versus 1/8 and a common-mode Walsh measurement distinguish
    them; address counts alone cannot specify a physical density.

    Acceptance:
    Same diagonal, purities 1 and 1/8; distinct common-mode probabilities.

    Interpretation:
    The register must distinguish ensemble from coherent amplitude.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = np.ones(8) / np.sqrt(8)
    a = density(z)
    b = np.eye(8) / 8
    w = hadamard(8) / np.sqrt(8)
    np.testing.assert_allclose(np.diag(a), np.diag(b))
    np.testing.assert_allclose([np.trace(a @ a), np.trace(b @ b)], [1, 1 / 8])
    np.testing.assert_allclose([(w @ a @ w.T)[0, 0], (w @ b @ w.T)[0, 0]], [1, 1 / 8])

def test_rank_one_density_constraint_rejects_independent_ledger_edit():
    """
    C13 | Counterexample.

    Purpose and method:
    Change one diagonal of a pure-state density while preserving trace and Hermiticity.
    The resulting negative eigenvalue rejects arbitrary independent register edits as
    physical pure-state operations.

    Acceptance:
    Trace and Hermiticity preserved but minimum eigenvalue <−.02.

    Interpretation:
    Arbitrary register edits may violate positivity.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    r = np.ones((8, 8)) / 8
    delta = np.diag([0.05, -0.05, 0, 0, 0, 0, 0, 0])
    s = r + delta
    assert np.isclose(np.trace(s), 1) and np.allclose(s, s.T)
    assert np.linalg.eigvalsh(s)[0] < -0.02

def test_time_transport_recovers_common_snapshot_from_asynchronous_reads(native):
    """
    C14 | Native reconstruction.

    Purpose and method:
    Read one coordinate at a time from native H36 at specified times. With known
    dynamics, invert the transported rows to recover initial state; treating samples as
    simultaneous gives a biased record.

    Acceptance:
    Transport matrix condition <2; reconstructed state error <1e-12, naive record error
    >.04.

    Interpretation:
    A common-time read is possible given a known isolated generator.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    h = native[0]
    rng = np.random.default_rng(11)
    z = rng.normal(size=36) + 1j * rng.normal(size=36)
    z /= np.linalg.norm(z)
    times = np.linspace(0, 0.08, 36)
    r = np.vstack([expm(-1j * h * t)[i] for i, t in enumerate(times)])
    y = r @ z
    assert np.linalg.cond(r) < 2
    np.testing.assert_allclose(np.linalg.solve(r, y), z, atol=1e-12)
    assert np.linalg.norm(y - z) > 0.04

def test_reversing_asynchronous_order_changes_naive_record(native):
    """
    C15 | Native counterexample.

    Purpose and method:
    Read identical native coordinates over the same interval in forward and reversed
    order. Static permutation invariance does not imply dynamic snapshot equivalence;
    exact evolution yields different naive records.

    Acceptance:
    Forward and reversed asynchronous records differ by norm >.1.

    Interpretation:
    Static permutation independence does not justify live read-order independence.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    h = native[0]
    z = np.eye(36)[:, native[6][0]]
    times = np.linspace(0, 0.3, 36)

    def read(ts):
        return np.array([(expm(-1j * h * t) @ z)[i] for i, t in enumerate(ts)])
    assert np.linalg.norm(read(times) - read(times[::-1])) > 0.1

def test_passive_walsh_change_is_not_active_walsh_gate():
    """
    C16 | Operator counterexample.

    Purpose and method:
    A passive Walsh basis change transforms both state and Hamiltonian, conserving
    energy; applying the same matrix to the state alone changes energy in a noncommuting
    model. Tests the work cost of interpreting a read as a gate.

    Acceptance:
    Passive energy unchanged; active gate changes selected state energy from 0 to 3.5.

    Interpretation:
    A physical Walsh gate needs work accounting; passive coordinates do not.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    w = hadamard(8) / np.sqrt(8)
    h = np.diag(np.arange(8))
    z = np.eye(8)[:, 0]
    y = w @ z
    np.testing.assert_allclose(y @ (w @ h @ w.T) @ y, z @ h @ z, atol=1e-12)
    np.testing.assert_allclose(y @ h @ y, 3.5)

def test_reset_permutation_requires_work_for_noncommuting_inventory():
    """
    C17 | Illustrative countermodel.

    Purpose and method:
    Use a three-level inventory with unequal energies. Cyclic reset is reversible yet
    changes mean energy; commutator and per-basis work expose the separate conservation
    condition.

    Acceptance:
    Reversible cycle is unitary but work per level is 4,4,−8 in illustrative units.

    Interpretation:
    Reversibility alone is not conservation; 13/17/21 are not assumed physical energies.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    h = np.diag([13.0, 17.0, 21.0])
    u = np.roll(np.eye(3), 1, axis=0)
    np.testing.assert_allclose(u.T @ u, np.eye(3))
    np.testing.assert_allclose(np.diag(u.T @ h @ u - h), [4, 4, -8])
    assert np.linalg.norm(h @ u - u @ h) > 0

def test_nonselective_read_can_destroy_coherent_inventory():
    """
    C18 | Measurement countermodel.

    Purpose and method:
    Candidate projective address measurement is applied without retaining outcomes to a
    coherent state. It preserves populations but destroys off-diagonal terms and changes
    Walsh common power. This is a measurement countermodel, not assumed GFD physics.

    Acceptance:
    Same populations; common-mode power decreases from 1 to .25.

    Interpretation:
    Destructive projective read is not equivalent to passive recording.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    z = np.ones(4) / 2
    r = density(z)
    measured = np.diag(np.diag(r))
    w = hadamard(4) / 2
    np.testing.assert_allclose(np.diag(r), np.diag(measured))
    np.testing.assert_allclose([(w @ r @ w.T)[0, 0], (w @ measured @ w.T)[0, 0]], [1, 0.25])

def test_scalar_threshold_does_not_imply_resolution_selector():
    """
    C19 | Information counterexample.

    Purpose and method:
    Two 64-leaf unit snapshots share norm but occupy orthogonal Haar resolution sectors
    (coarse versus within-channel contrast). A scalar norm trigger cannot determine
    which read depth is complete.

    Acceptance:
    Both records have norm 1, but coarse projection norms 1 and 0.

    Interpretation:
    A norm threshold cannot specify read depth without additional observables.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    a = np.ones(64) / 8
    b = np.tile([1, -1, 1, -1], 16) / 8

    def coarse(x):
        return x.reshape(16, 4).sum(axis=1) / 2
    np.testing.assert_allclose([np.linalg.norm(a), np.linalg.norm(b)], [1, 1])
    np.testing.assert_allclose([np.linalg.norm(coarse(a)), np.linalg.norm(coarse(b))], [1, 0])

def test_local_commit_requires_consistent_epoch_even_if_counts_match():
    """
    C20 | Protocol counterexample.

    Purpose and method:
    Construct two complete conserved four-address epochs with disjoint occupied
    positions. Mixing samples from both epochs yields a full address ledger with twice
    the inventory, despite complete coverage. Detect need for common-time or version-
    consistent commit.

    Acceptance:
    Complete but mixed-epoch record contains 4 instead of 2 inventory units.

    Interpretation:
    Atomic commit requires consistent epochs, not just address coverage.

    Source: research/3%20sweep%20understanding/research_notes/NEXT_PROOF.md (pinned in CRITICAL_SOURCES.md).
    """
    before = np.array([1, 1, 0, 0])
    after = np.array([0, 0, 1, 1])
    mixed = np.r_[before[:2], after[2:]]
    assert before.sum() == after.sum() == 2 and len(mixed) == 4
    assert mixed.sum() == 4
