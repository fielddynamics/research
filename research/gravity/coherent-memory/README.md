# 10 · When the signal comes back

[Four-page report](memory.pdf) · [Model](memory.py) · [Source response](response_memory.py) · [23 tests](test_memory.py) · [Test log](checks.txt)

Study 09 cleared the other three ports after each comparison. Here we retain their complex amplitudes and let them participate the next time the same comparison is used. The 21 directions and the two projectors come from [study 09](../clock-alignment/). There is one store for each comparison, and each store waits unchanged between uses. Both stores start empty. All transmissions have unit gain. These are experimental assumptions.

## Findings

- **[T] Exact within this circuit.** For every positive odd clock multiplier and each fixed triple of real storage signs, the uniform signal is the unique independent input that returns exactly after 21 steps, including its phase. The comparison signs and the clock residue determine whether one or 13 independent inputs leave storage empty. See pages 2 and 3.
- **[T] Comparing subspaces.** In the 13-dimensional case each store alone imposes four independent constraints. Testing one and then both reduces 21 dimensions to 17 and then 13. These are nested constraints at the same final time. They are distinct from the Field Origin image and the subspace fixed by swapping the second and third labels. Proof 35's signed TetB mask is invertible and has trace 13.
- **[T] A test of coherence.** The first derivatives of log power are 17 and 13 under the prescribed source masks on the uniform input. The second derivatives are −17 + Δ and −21 + 4Δ for a strictly positive Δ. This exact ratio of departures follows from the centered source vectors. It does not determine the gain, the physical clock, α or G.
- **[E] Control experiment.** At 333π, reversing all stored signs improves average power returned to the original label but increases worst-case signal error compared with resetting. Neither a physical reversal mechanism nor a relation between time and the 333 positions of a walk is assumed to have been observed.

## Reading the data

In [certificate.csv](certificate.csv), the three signs refer to ports 2, 3 and 4 in path order. The input sign at port 1 is fixed at minus. Each row represents a residue class of positive odd m modulo 18. The first 21 counts are kernel dimensions at individual endpoints. The next column counts inputs with exact amplitude return at step 21. The remaining columns give modular ranks, first restricted to the swap-fixed space, then for the separate stores, then on the image of E separately and jointly. Page 3 explains why one modular specialization suffices in combination with the analytic bounds. Reducing a minor to zero alone would give no such conclusion.

In [outcomes.csv](outcomes.csv), retained is the mean signal power over the 21 basis inputs. Correct is the part in the original label. Elsewhere is the part in other labels. Escaped is power discarded under reset or still held in storage under coherent operation. Worst error is the operator norm of the signal transfer minus the identity. These are numerical results for specified times. In [curvature.csv](curvature.csv), Δ equals signal_norm2 plus half store_norm2. The last four columns are computed independently by Taylor expansion. Floating-point errors matter near exact return.

## Reproduce

Keep the sibling clock-alignment directory beside this one. With Python 3.10 or later and NumPy, SciPy and SymPy, run from this directory

    python3 -B memory.py > results.txt
    python3 -B response_memory.py
    python3 -B -m unittest -v

The PDF builds with two runs of pdflatex memory.tex. The transcendence step uses the Gelfond–Schneider theorem, for which see A. Baker, *Transcendental Number Theory*, Cambridge University Press (1975).
