# Test 31 · Can one saturation law explain the three changes?

[Task](TASK.md) · [Figure](origin-neighbors.pdf) · [Python](verify_screen.py) · [Mass differences](changes.csv) · [Interval certificate](intervals.csv) · [Results](results.json)

## Hypothesis

The proposed [Stage X capture dynamics](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/BOUND_FIELD_CAPTURE.md) motivate asking how the occupancy of TetB changes the binding of the next input. For a shared current $J=x(1-u)(1-v)$ and relaxation rates proportional to $J-u$ and $J-v$, equilibrium requires $u=v=\mu$. The unique physical root for $x\ge0$ is

$$\mu=x(1-\mu)^2,\qquad \mu(x)=1-\frac{2}{1+\sqrt{1+4x}}.$$

As a trial, interpolate between Paper XIII's total count proxy and a balanced two-species product. Write $A=Z+N$, $D=N-Z$ and $x_t=A^2-tD^2=(1-t)A^2+4tZN$. They agree at equal counts. For fixed $p=0$ (one collective contribution) or fixed $p=1$ (one per nucleon), ask whether

$$B=V_{\rm charge}+f(Z)+g(N)+w(A)+kA^p\mu(x_t)$$

works with a common $0\le t\le1$ and any real scale $k$ in MeV. Both the species interpretation and the conversion into binding are extra hypotheses. Crossing the Field Origin, permanent retention and disposal of excess energy would require separate dynamical evidence.

## Observation

Use [Test 30](../test-30-origin-neighbors/)'s centered one-step mixed difference $Y_1=X_1[B-V_{\rm charge}]$. For each row subtract the starting value from the ending value. All additive $f,g,w$ cancel. The centers are labels for sets of measured neighbors.

| Change | Raw change | Charge adjusted | Upper bound on mass SD |
|---|---:|---:|---:|
| C-16 → O-16 | +1.650952 | +1.455653 | 0.017544 |
| Fe-64 → Ni-64 | +0.078701 | +0.062847 | 0.010926 |
| Ni-64 → Zn-64 | −0.052950 | −0.062969 | 0.010597 |

Units are MeV per proton-neutron pair. Both signed differences at mass 64 persist under the conventional charge coefficients, Test 02 equal-count correction and individual ±1% coefficient shifts. The standard deviation bound sums absolute mass weights times marginal uncertainties after shared terms cancel. It excludes model uncertainty.

## Conditional exclusion and proof

**No member of this family reproduces all three signs.** For $t=0$ all three model changes vanish. For positive $t$, the following signs apply to the changes in $X_1[A^p\mu(x_t)]$ before scaling. Blanks are unnecessary to the proof.

| Power | Range | C → O | Fe → Ni | Ni → Zn |
|---|---|---:|---:|---:|
| 0 | (0,1] | | + | + |
| 1 | (0,0.660] | | + | + |
| 1 | [0.660,0.667] | − | + | |
| 1 | [0.667,1] | − | | − |

Each row requires opposite signs of $k$ in its two populated columns. Zero also fails. At the measured central values the largest absolute error in these three **changes** must therefore reach at least 0.062847 MeV per pair (rounded). This bound concerns a contrast of several masses. It does not give an individual binding error.

To verify the signs, subtract the total-count term at $t=0$ and divide by positive $t$. For $s_t=\sqrt{1+4x_t}$ rationalization gives

$$\frac{\mu(x_t)-\mu(x_0)}{t}=\frac{-8D^2}{(1+s_t)(1+s_0)(s_t+s_0)}.$$

This extends continuously to zero and is nonincreasing in $t$. Each mass term can therefore be enclosed by its endpoint values. Integer square roots bound each radical between successive multiples of $10^{-22}$. The verifier uses rational arithmetic, reverses bounds for negative weights, bisects until each sign is strict, and checks full coverage. The CSV stores outward-rounded bounds multiplied by $10^{19}$.

Run **python verify_screen.py --plot** after Test 30. The certificate covers each power separately. A sum of both terms, shell-dependent coupling, a new charge term or another energy functional would require another test. A proton shell term depending on $Z$ alone cancels identically. A candidate involving a shell must also depend on the neutron environment to survive this test.
