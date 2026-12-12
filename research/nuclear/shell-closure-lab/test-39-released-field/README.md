# Test 39 · Stored parity and time-averaged chamber balance

[Task](TASK.md) · [Exact verifier](verify_release.py) · [Rational certificates](certificates.json) · [Release measurements](release.csv) · [Time trace](trace.csv) · [Diagram](../test-40-resonant-step/transfer.pdf)

## Result

**Every state of the isolated linear cell has zero long-time mean signed chamber intensity.** Its parity power can remain nonzero indefinitely. Parity amplitude contains a sign in the wave itself. Squaring a pure parity wave gives identical power at all eight tips. A chamber imbalance in intensity depends on interference with other modes.

This tests the 36-coordinate Hamiltonian in [Test 35](../test-35-native-midpoint/) after the [Test 38](../test-38-facing-ports/) interaction ceases. There is no latent matter variable, nonlinear backreaction or external restoring force during release. The conclusion concerns signed optical occupation. It does not exclude binding in an enlarged model.

## Proof for any initial condition

Let $y$ solve $i\dot y=Hy$. The core parity vector $P$ obeys $HP=3P$. Thus $d=P^Ty/8$ evolves as $e^{-3it}d(0)$, conserving $8|d|^2$.

Take $D$ diagonal with entry $-p_s$ at the central triangle indexed by $s$ and zero elsewhere. Then $B=y^\dagger D y$ measures TetB minus TetA core intensity in the normal-sign convention. It is four times the repository's normalized intensity difference. The verifier also checks two other conventions. The port version assigns the same sign to all four sites of each port. The facet version assigns triangles to the parent tetrahedron instead, reversing the core signs because the normal is opposite the excluded corner.

For each convention the supplied rational coefficients give a real skew matrix

$$X=\sum_{j=1}^m c_j\,\mathcal L^{2j-1}(D),\qquad
\mathcal L(X)=HX-XH,\qquad HX-XH=D.$$

The verifier constructs the coefficients from a linear dependence of the even powers of $\mathcal L$ applied to $D$. It then verifies the last identity directly over the rationals. The exact matrix identity suffices even for degenerate eigenvalues. For any state and duration $T>0$,

$$\frac{d}{dt}\langle X\rangle=i\langle D\rangle,\qquad
\left|\frac1T\int_0^T B(t)\,dt\right|
\le\frac{2\|X\|_F}{T}\,\|y(0)\|^2.$$

The bounds below round the constant upward.

| Convention | Coefficients | Bound constant |
|---|---:|---:|
| Central triangles | 15 | 4.651 |
| All port tiles | 19 | 8.221 |
| Parent tetrahedron faces | 19 | 9.238 |

This controls any finite observation window, independent of release timing. A positive lower bound on a permanent signed excess is impossible. The statement concerns the signed mean, so it allows nonzero fluctuations.

## Release experiment

At the fixed end of the incoming pulse, remove the receiver's incident links and propagate its actual state under $H$. Instantaneous switching has an energy cost. The script verifies the total change against the removed cross term and evolves the isolated state unitarily.

| Full pair at release | Value in model units |
|---|---:|
| Receiver squared norm | 0.09966525 |
| Work of disconnecting the link | −0.00738788 |
| Conserved parity power | 0.01132729 |
| Initial signed core intensity | +0.00237473 |
| Sampled range over 200 units | −0.01492444 to +0.01445776 |
| Signed mean over 200 units from spectral integration | +0.00000428 |

Negative switching work means the external switching operation removes energy from the modeled system. The zero-mean result holds for **any** state left behind by a switch, including a gradual release.

## A necessary condition on future mechanisms

If instead $i\dot y=Hy+f(t)$, the extra terms in the derivative of $\langle X\rangle$ have magnitude bounded by $2\|X\|_F\|y\|\|f\|$. For bounded states, any transient term whose time-averaged magnitude tends to zero still gives zero mean bias. A model seeking a persistent optical bias needs a lasting change to the isolated equation or a continuing source. A separately conserved matter register would require its own observable and dynamics.

Run **python verify_release.py**. [Test 40](../test-40-resonant-step/) examines a continuing coherent source.
