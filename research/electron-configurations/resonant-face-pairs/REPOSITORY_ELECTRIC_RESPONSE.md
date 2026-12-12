# Retained matter, electric read, and the surrounding rings

The repository already has a field-object model for this idea. Its matter note proposes an inward TetA vortex as the electron candidate. Retained vortices in TetB supply an outward TetA response and a positive radial electric read. The signed electric read, the neutral circulation, and the energy read are different observables. In particular the neutral response rings around retained matter are not a population of additional electrons. [Matter, inward/outward vortex response and charge](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/MATTER_VORTEX_CHARGE.md)

The hydrogen recruitment study supplies a separate applied calculation. With an imposed proton source and charge, a scalar Coulomb potential recruits an extended electron envelope on the inherited lattice. The same envelope contributes with opposite signs to the electric source and with positive rest-mass weight to the gravitational source. At large radius the electric monopole cancels for neutral hydrogen, while its total gravitational mass remains. This is the repository-specific physical hypothesis. The [electric winding benchmark](ELECTRIC_WINDING.md) provides a conventional spectroscopic test for its phase response. [Hydrogen recruitment](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-hydrogen-recruitment/README.md)

## Can the published matter model start a surrounding ring?

The existing matter note projects the circular retained-matter state onto each of four neutral TetA rings. Let \(w_i\) denote the response amplitudes of one such ring, and let \(S_i\) be the positive phase-coherence matrix of the projected matter load, with \(t_i=\operatorname{tr}S_i\). The existing candidate ring energy is

$$
E_i=h|\mathbf1^\mathsf{T}w_i|^2+
\tfrac12(\|w_i\|^2-\nu t_i)^2+
\zeta(t_i\|w_i\|^2-w_i^\dagger S_i w_i).
$$

Its exact equation in the specified canonical normalization is

$$
i\dot w_i=
\big[h\,\mathbf1\mathbf1^\mathsf{T}
 +(\|w_i\|^2-\nu t_i+\zeta t_i)I-\zeta S_i\big]w_i.
$$

The bracket is Hermitian. Thus \(d\|w_i\|^2/dt=0\) for each ring separately, even under a time-dependent Hermitian matter load \(S_i(t)\). An empty excess ring stays empty. An existing ring can change phase and shape under the matter load. To get the observed stationary norm \(\nu t_i\) starting from zero, the model needs a source or transfer term that changes the ring's occupation. Transfer from an existing surrounding field can preserve total neutral occupation while changing the individual ring norms.

For a rank-one load and the original zero-sum row, the three small-amplitude frequency shifts about the empty response are \(-\nu t_i\), \((\zeta-\nu)t_i\), and \(3h+(\zeta-\nu)t_i\). All are real. The negative frequency in the aligned channel gives no linear exponential growth in this first-order conservative equation.

Python reproduces the repository's stationary bond current magnitude \(0.233996\) at its published constants and verifies the empty and seeded cases under a rotating load. The stationary circulation and the formation of that circulation from an empty excess field are two different dynamical questions. [Ring response verifier](verify_matter_ring_response.py)

## The existing five optical doublets are the five orbital-current modes

The repository's EM04 calculation gives five complete optical exchange pairs with poles \(0\) and \(2\) in isolated H36. The basis constructed in the face-pair study identifies those exact spaces. If \(D\) is the matrix of the two \(d\)-type and three \(f\)-type dark angular profiles, and \(\tau=\operatorname{diag}(1,1,-1,-1,-1)\), the two spaces are spanned by

$$
Z_0=\begin{pmatrix}D\\D\tau\\0\end{pmatrix},
\qquad
Z_2=\begin{pmatrix}D\\-D\tau\\0\end{pmatrix}.
$$

The bare chamber imbalance \(Q=\operatorname{diag}(-I_{16},I_{16},0_4)\) sends \(Z_0\) to \(-Z_2\) and \(Z_2\) to \(-Z_0\). It measures coherent optical exchange on these modes. [EM04 exact optical-exchange doublets](https://github.com/fielddynamics/research/blob/main/research/em/paired-field-synthesis/studies/algebraic-exploration/tasks/EM04-native-charge-and-spectral-inventory.md)

### A scalar charge obstruction on the isolated cell

An inversion-odd conserved Hermitian quadratic read can only connect degenerate states of opposite chamber parity. The exact even/odd characteristic polynomials have common roots only at \(0,2\). At each root the \(d\) doublet and \(f\) triplet have opposite chamber parity, so the only possible terms are intertwiners between those two angular sectors. Even coordinate sign flips fix the \(d\) doublet and average the \(f\) triplet to zero. A tetrahedral **scalar** intertwiner between them must therefore vanish. The 24 real degrees of freedom in the unrestricted inversion-odd conserved quadratic family from EM04 reduce to zero when scalar covariance is required.

This calculation concerns the isolated linear H36 cell and a specific charge symmetry target. The separate excess-register model in the matter note has a conserved signed occupation by independent phase symmetries. The obstruction explains why importing that symmetry into the old optical amplitudes by a quadratic read is unavailable under the stated hypotheses.

### What a higher-order read can do

There is a more narrowly constrained signed quantity. At one of the common poles, let \(a=(a_x,a_y,a_z)\) be the complex \(d\) matching values with sum zero, and \(v\) the complex axial \(f\) coordinates. The quartic

$$
Q_4=\operatorname{Re}\sum_{\rm cyclic}
  (\bar a_y-\bar a_z)\,\bar v_x v_y v_z
$$

is invariant under tetrahedral spatial symmetry and even under complex conjugation. The axial permutation sign of the product of the three \(v\) coordinates is canceled by the cyclic antisymmetry in \(a\). The two conjugate factors also cancel the common time phase of a fixed-energy eigenspace. Chamber inversion reverses \(Q_4\) because the \(a\) and \(v\) coordinates have opposite chamber parity. For instance \(a=(1,-1,0)\) and \(v=(1,i,i)\) give \(Q_4=2\) in this normalization.

This conserved quantity is a continuous coherence on a degenerate eigenspace. As a robustness test, shift just the \(f\) sector by a tetrahedrally symmetric detuning \(\delta\). The same initial state then has \(Q_4(t)=2\cos(\delta t)\), which Python reproduces in the 36-coordinate cell. The read depends on the native degeneracy and gives no quantized electric charge or Gauss-law source. [Charge and doublet verifier](verify_charge_obstruction.py)

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
python verify_matter_ring_response.py
python verify_charge_obstruction.py
~~~
