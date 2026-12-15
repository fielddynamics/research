# 09 · When the two flywheel clocks disagree

[Illustrated report](alignment.pdf) · [32 checks](test_clock.py) · [clock calculation](clock.py) · [mask response](response.py)

Study 08 found three missing circulation channels. Here we test both interfaces of the Stage IX graph against the fixed return of Proof 31, and propagate the mismatch into the 21-direction experiment of Proof 35. The original proof is unchanged.

## Results

- **[T] Common clock.** With the specified energy offsets, the unfiltered spatially uniform circulation block has shifted frequencies a and b with ab = 1. A minus sign on the entire block at an odd multiple m of pi would require ma and mb both even, although their product is odd. At unit hopping neither interface has even a single matching mode at zero Bloch momentum. See the exact polynomials in full.txt and filtered.txt. This conclusion does not rule out engineered offsets, alternative unit ratios or specially prepared modes at other couplings.
- **[T] Recurrence.** At unit hopping in the uniform sector, 333 is the first odd return index improving on 9. The exact comparison uses integer bounds on the square root of 82. The octal walk reaches coverage after 332 transitions or 333 positions. No physical conversion of positions into clock intervals is established. The first improvement changes to 811 and 809 at hopping 0.999 and 1.001 respectively.
- **[T] Conditional selection.** With fresh auxiliary ports and strictly contractive recovery of the three cycle coordinates, the dimensions of the lossless input spaces after successive bare updates are 14, 8, 3 and 1. The remaining coherent amplitude is uniform. See survivor.csv. Its 21-step log-intensity slopes are exactly 17 and 13 under Proof 35's masks and a common scalar gain. A nonuniform diagonal counterexample has the same unperturbed return on a different preparation.
- **[E] Open.** The detector deliberately retains a single port and resets the others. Whether the cell itself retains memory between comparisons remains open. An independent physical model must also choose the two masks, relative time and energy conventions and transmission law.

## Exact reconstruction

In clock.py the 72-coordinate path basis is ordered B1,A1,B2,A2. The four local circulation-port Gram matrices are (3I - s_i s_i^T)/8 with s_i tetrahedral sign vectors. Their pairwise traces are 9/32 on the diagonal and 5/32 elsewhere. For unit phases z_i, projecting the port-weighted sum back gives the weighted sum of the four Gram matrices. Subtracting its squared Frobenius norm from 3 and including both directions of the interface yields the leakage formula on page 3.

In frequency coordinates the lost comparison components form the projector K = (H tensor I) W2 Y^T Y W2 (H tensor I), with W2 = W tensor W and Y the last three rows of the study 08 encoder. H is the normalized tetrahedral Walsh matrix. The first addition acts on slots b,c. For the second, swap a,b in the projector and conjugate it back through the first ideal addition. The program restricts both projectors to the normalized 21 orbit sums. The constant input on these orbits transforms to (64 e_zero - 1)/(8 sqrt(63)) at the addresses.

The projected power table reports squared singular values and their mean after 21 steps. Values near numerical zero in projected.csv are approximate. The counterexample and derivative checks in response.py use rational arithmetic for rational parameters. Each square-root intensity mask is expanded through second order in its source parameter.

## Reproduce

Use Python 3.10 or later with NumPy, SciPy and SymPy. These commands run independently from this folder.

    python3 -B clock.py
    python3 -B response.py
    python3 -B -m unittest -v

The first command regenerates the timing CSVs and both polynomials. Its terminal output is saved in results.txt. The second generates response.csv. The third runs the tests recorded in checks.txt. The PDF builds with two runs of pdflatex alignment.tex. paired.py and native_cell.py are included from [study 08](../paired-core/).

## Source trail

- [Proof 31](../../../proofs/hadamard-vortex-return/), Theorem 1 and the chosen return time in section 3.
- [Proof 35](../../../proofs/hadamard-gravity/), the 21 directions and the masks in Theorem 2.
- [Optical interface](../../hadamard-null-cone-vortex-flywheel/README.md), section 3, for the two kernels and the free dimensionless hopping strength.
- [Three sweeps](../../3%20sweep%20understanding/README.md), section 6, and [octal walk](../../hadamard-null-cone-vortex-flywheel/PI_WALK_FWHT.md) for the position convention.
- [Antipodal clock](../../nuclear/shell-closure-lab/test-84-antipodal-clock/README.md) for the distinct mirrored one-input clock and its rescaling freedom.
