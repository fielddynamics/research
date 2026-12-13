# Test 75 · Does TetA–TetB interference survive a cycle?

[Plan](TASK.md) · [Ten tests](test_cycle.py) · [Exact cycle means](cycle.csv)

## Hypothesis and observations

The proposed observable is the average of $|A+B|^2$ over a complete matched exchange cycle. The real cross term is identically zero in the prepared winding of [Test 64](../test-64-core-energy/). It contributes $1/4$ in the empty-core case. Either way, the in-phase sum has unit squared magnitude at every instant. This result uses the antipodal sign convention of Test 64.

## Derivation

Use one polarization of the [15-site graph](../../../hadamard-null-cone-vortex-flywheel/closure-audit/core-exchange/), remove the common carrier, and set $\theta=2gt$ with $\hbar=1$. The normalized basis is even corner, odd corner, core. Fix the initial coordinates to $(1,1,\kappa)/\sqrt2$. Thus the initial A amplitude is one and the B amplitude is zero. Here $\kappa$ is a relative complex preparation. Changing it changes the initial norm. The matched generator gives

$$
d=\cos\theta-i\kappa\sin\theta,\quad
A=(1+d)/2,\quad B=(1-d)/2,\quad
C=(\kappa\cos\theta-i\sin\theta)/\sqrt2 .
$$

The verifier checks the differential equation symbolically and compares the solution for three polarizations and four preparations with the full matrix exponential. The squared norm $1+|\kappa|^2/2$ and the unnormalized Hamiltonian expectation $\epsilon(1+|\kappa|^2/2)+2g\operatorname{Re}\kappa$ are conserved.

For $\kappa=1$, $\overline A B=i\sin\theta/2$. The imaginary part oscillates but the real part vanishes. In general $h=|\kappa|^2$ gives the exact cycle Gram matrix

$$
\left\langle \begin{pmatrix}|A|^2&\overline A B\\\overline B A&|B|^2\end{pmatrix}\right\rangle
=\frac18\begin{pmatrix}3+h&1-h\\1-h&3+h\end{pmatrix}.
$$

The mean real cross term $2\operatorname{Re}\langle\overline A B\rangle$ is $(1-h)/4$. It vanishes for every unit-modulus preparation. Pointwise cancellation requires additional conditions. For example $\kappa=i$ has zero mean cross term and nonzero instantaneous cross term.

## Controls and interpretation

- A fixed phase shift on one arm preserves the zero cycle overlap at $\kappa=1$. A relative delay changes the overlap of the carrier-removed envelopes to $(1-e^{-i\phi})/4$. This introduces a new operation. A physical time delay could also shift the carrier.
- Three equally spaced samples exactly integrate these degree-two trigonometric products. Two samples can miss the entire empty-core contribution. This rule requires the stated spectrum.
- $A+B=1$ is a consequence of the constant even mode. A lossless balanced combiner uses $(A\pm B)/\sqrt2$. Its two output powers sum to the incident corner power. The CSV reports both conventions.

**Conclusion.** A cross term in a detector observable does not establish additional binding energy. The graph gives no MeV calibration. An observable that could distinguish inventories would require different signals on the two paths.

Run **python -B test-75-cycle-coherence/test_cycle.py** from the lab root.
