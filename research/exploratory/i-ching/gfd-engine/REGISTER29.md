# Does stationary closure register independent directions?

**A repeated stationary trial drops the receiver rank from 21 to 20 while leaving every recorded occupation, complex parent sum and Origin history unchanged.** This holds for a numerical branch of the five-unit ring with unit contact strength. Directed currents can distinguish the trials.

## Two meanings of closure

For the native force, $F(z)=\mu z$ implies a stationary ray $e^{-i\mu t}z$. This condition applies to each field separately. A test of independent information asks how much of a new receiver column $b$ lies outside the span of earlier columns $A$. Its squared residual is $\|(I-AA^+)b\|^2$ with $A^+$ the pseudoinverse. Multiplying successive residual powers gives the squared exterior volume. A duplicate gives a zero residual. Evaluating that rule requires access to cross-correlations between fields, as in [Study 28](TREE28.md).

The exploratory matched launches after Study 28 had identical linear Origin records but different local profiles. Nonlinear contact could reveal the difference. Here we match local occupation throughout a stationary history, including the nonlinear contact.

## A signed phase invisible to the parents

Use the [five-unit ring](READ28.md) with offsets $(1,2,-2,-1)$, unit coupling and no clamp. Repeat a 264-coordinate unit in all five positions. Within a unit take $z_\pm=v\pm i w$ where $v$ is real and invariant under all permutations of the four labels. In each chamber $w$ is a real multiple of the alternating pattern $\chi$ and is zero at the Origins. The real Hamiltonian preserves both sectors at zero momentum. The two endpoints of each contact have equal $v$ and opposite $w$. Thus each chamber has one common contact radius $r=\sqrt{v_i^2+w_i^2}$ on its contacts. The resulting diagonal shift $D=r/(1-r)$ on occupied contacts, zero elsewhere, preserves both sectors.

We solve $(H+D)v=\mu v$ and $(H+D)w=\mu w$ jointly with $\|v\|=1$ per unit. Starting with zero-based linear eigenmodes 10 and 1 of the symmetric and alternating sectors, respectively, gives a mixed root with $\mu=1.56372282334$ and power 4.95063358 per unit. Each sign has total Origin power 0.10657647 over the ring. The two histories share the factor $e^{-i\mu t}$.

- Every four-child sum of $w$ vanishes. Complex parents at every coarser level and all 40 complex Origin components therefore agree for all times on the stationary branch.
- Conjugate initial fields have identical site powers, contact radii, [assigned energies](REGISTRATION.md) and individual real-basis contrast powers. The common time phase leaves these unchanged.
- The directed current $-2H_{ij}\operatorname{Im}(\bar z_i z_j)$ reverses. The largest absolute difference on the periodic unit Hamiltonian is 0.126056. The complex tile histories also differ.

## Complete the frame with stationary trials

Use the Singer receiver on chamber A of the second cell of unit 1. Select 19 linear seeds by pivoted QR after projecting their receiver columns off the two real directions of the mixed root. Continue each in the three-cycle invariant sector to a real nonlinear stationary state of norm 0.1 per unit. The code checks all 21 full equations with maximum relative residual below $6\times10^{-15}$ in this run, and verifies the five-unit lift directly. The maximum pair radius is 0.217803. The roots are numerical and their dynamical stability is untested.

For each trial divide its receiver reading by its full ring norm, leaving the physical solutions unchanged. Let $M$ collect these 21 readings. This measures the volume of prepared receiver columns, separate from the [propagator determinant](DET28.md). Different trials may have different frequencies. Multiplication by independent column phases preserves rank and volume.

| Last two trials | Rank | Smallest nonzero singular value | Sum of received powers | Squared volume |
|---|---:|---:|---:|---:|
| $z_+,z_-$ | 21 | 0.116532 | 1.269221 | $10^{-26.876741}$ |
| $z_+,z_+$ | 20 | 0.129147 | 1.269221 | 0 |

Using only the pair, removing the first reading's span from the second leaves power 0.03300445 for the conjugate and zero for the repeat. This is an external calculation with complex columns. All independently recorded occupations and parent and Origin histories match trial by trial, even before normalization. No statistic of those histories alone can implement that independence test on this family. A register carrying relative phase between trials or measuring directed currents remains open. These are separate stationary preparations, without a common evolving memory or a demonstrated material coupling.

Run `OPENBLAS_NUM_THREADS=1 python -B register29.py` to write `../scratch/close29/register29.json`. A null logarithm denotes zero volume.
