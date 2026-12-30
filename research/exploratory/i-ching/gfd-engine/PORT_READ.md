# Can a port supply the missing component?

**Three independently driven resolved ports suffice to reach any state of one 132-amplitude linear cell.** One or two ports leave a calculable part of the signed energy-5 mode inaccessible. In both cases a corrected local preparation and an average over the four face currents reproduce the normalized BBP signal.

The experiment uses the existing interface matrices. It treats the neighbouring amplitudes as independent complex controls, an additional assumption beyond autonomous propagation. The proof concerns the end cell with the entrance orientation used in [the chain](CHAIN_PHASE.md), unit hopping, zero rotation and zero contact strength.

## A rank certificate covering every local mode

Take the isolated cell matrix h. For a nonempty subset U of the four port labels, stack the engine blocks mapping the target to each neighbouring cell into V. The driven equation is

    i ż = h z + Vᵀ u(t).

The unreachable space consists of vectors orthogonal to all columns of hʲ Vᵀ. Equivalently V exp(−iht) must annihilate such a vector throughout a time interval. This follows from the nullspace of the finite-time control Gramian, since its quadratic form is the integral of the squared norm of that signal. Analyticity gives the powers criterion for any interval of positive length.

[port_read.py](port_read.py) checks all 15 nonempty port subsets. It stacks rows of (36V)(2h)ʲ for j starting at zero. A nonzero minor modulo 1,000,003 certifies the same rank lower bound over the rationals. For each rank deficit the code constructs that many independent exact eigenvectors in ker V. Because each remains invisible under every power, these vectors exhaust the deficit even after arbitrarily many additional powers.

| Number of ports | Powers tested | Reachable dimensions | Invisible at E=2 | Invisible at E=5 | Fraction of S₅ power blocked |
|---:|---:|---:|---:|---:|---:|
| 1 | 0–24 | 126 | 3 | 3 | 9/13 |
| 2 | 0–11 | 130 | 1 | 1 | 3/8 |
| 3 | 0–7 | 132 | 0 | 0 | 0 |
| 4 | 0–7 | 132 | 0 | 0 | 0 |

The invisible space is orthogonal to S₁ and C₂ in every case. For the original launch (S₁+S₅−4i C₂)/√18, the maximum squared overlap of a normalized reachable state is 25/26 at one port, 47/48 at two and 1 at three or four. These are geometric limits under arbitrary independent controls. They impose no upper bound on the effort needed to approach a launch in finite time.

## Detector audit after disconnection

Let P project onto the entire unreachable space, ℓ=‖P S₅‖² and B=(I−P)S₅/(1−ℓ). Thus ⟨S₅,B⟩=1. After isolation, use a normalized state proportional to S₁+B−4i C₂. With D the chamber power difference and ΔJ_f the face current difference, the four outputs are

    T_f = √2 [2ΔJ_f + D(t) − D(0)] / D(0)
        = 4 cos(t) + √2 [cos(4t)−1] − 4 k_f cos(3t).

| Available ports | k on an available face | k on an absent face |
|---|---:|---:|
| 1 | −3/4 | 1/4 |
| 2 | −1/5 | 1/5 |
| 3 or 4 | 0 | 0 |

The k values sum to zero, so the mean of the four outputs equals the desired signal at **all times**. The script checks the exact imbalance and ring matrices on these three modes. It also calls the live JavaScript solver for all 15 preparations at 17 regular samples over two cycles plus four off-grid times. The largest absolute discrepancy of the averaged signal was 2.27 × 10⁻¹⁴ or less. A single face can retain a large gap-3 contribution even when averaging is exact.

This is a test of local control and readout. No autonomous preparation, unique control waveform, or damping rate follows from the rank certificate. A fourth neighbour offers no gain in reachable dimension, though the effort needed to steer the system can change.

Run `OPENBLAS_NUM_THREADS=1 python -B port_read.py` from the source folder.
