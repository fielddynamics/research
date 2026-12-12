# Test 35 · What can the Field Origin drive?

[Task](TASK.md) · [Exact verifier](verify_native.py) · [Result](results.json) · [All projected gains](reads.csv) · [Combined figure](../test-37-odd-occupancy/midpoint.pdf)

## Question

Can the native 36-coordinate linear dynamics generate the two levels in [Test 34](../test-34-four-gains/) from a source at the Field Origin? This requires a specific identification. We assume that four measured changes of binding can be represented by the four layer means of **one** core profile. The data themselves compare different nuclei. A theory in which each nucleus has its own state needs a further map between those states.

## Distinguish the two signs

For a tip $s=(x,y,z)$ with each coordinate equal to ±1, write $p=xyz$ and $h=\mathrm{sign}(x+y+z)$. Order the layers as in [Test 33](../test-33-diagonal-parity/).

| Height | Count | Chamber | $p$ | $h$ |
|---:|---:|---|---:|---:|
| −3 | 1 | TetB | −1 | −1 |
| −1 | 3 | TetA | +1 | −1 |
| 1 | 3 | TetB | −1 | +1 |
| 3 | 1 | TetA | +1 | +1 |

Each half contains both chambers. Exactly $2h=x+y+z-p$. In the eight-tip inner product normalized by eight, the ideal step therefore has three quarters of its squared norm in the polar directions and one quarter in parity. These fractions alone give no MeV conversion.

For a lift constant on the four layers with values $g_1,\ldots,g_4$, define $u=g_2-g_1$, $v=g_4-g_3$ and $J=(g_3+g_4-g_1-g_2)/2$. The three equal polar coefficients are $b=J/4$. The parity coefficient is

$$d=\frac{-g_1+3g_2-3g_3+g_4}{8}=\frac{u+v-J}{4}.$$

For varying tips the same formula gives the mean of the three polar coefficients and the exact parity coefficient from layer means. The signed weights now act on **gains**. Acting directly on four total bindings as in Test 33 is a different observable. A perfect two-level step requires $d=-b$.

## Conditional 80% bound

The verifier rebuilds the [coupled-origin Hamiltonian](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) from tile intersections and independently recovers the polar and parity resolvents of the [native Walsh read](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/NATIVE_WALSH_READ.md). There are 36 coordinates and 128 undirected couplings. With $E$ embedding the central triangles and $O$ embedding the four Origin coordinates,

$$HEp=3Ep,\qquad O^TEp=0,\qquad E^THO=-[1,x,y,z].$$

Hence starting from zero, no time history of linear forcing on $O$ can populate the isolated parity amplitude. More strongly, the exact span of all $H^jO$ stabilizes in dimension 15, with core projection exactly the four-dimensional span of $1,x,y,z$. Even if the observed profile is the squared magnitude of such an amplitude its expansion has degree at most two in the signs. It has zero parity. The code checks this with an exact quadratic form on the entire reachable span. The projected response to a source on the core itself along $h$ has resolvent $(3G_1+G_3)/4$ and zero-frequency value $-1/12$ in the model's dimensionless units. That source is distinct from forcing at the Origin.

For either readout $d=0$ implies $u+v=J$. For any nonconstant profile the [Test 34 shape](../test-34-four-gains/) satisfies

$$S=\frac{J^2}{J^2+(u^2+v^2)/2}\le\frac{J^2}{J^2+J^2/4}=\frac45\quad (J\ne 0).$$

For $J=0$ the score is zero. A straight line through the four layers attains equality for nonzero $J$. In the AME2020 comparison 162 of 516 sequences exceed 80% at central values. The stronger zero-parity condition can fail even below 80%.

| Endpoint | Shape | $b$ in MeV | $d$ in MeV |
|---|---:|---:|---:|
| O-16 | 99.953% | +1.82754 | −1.90167 |
| Ge-64 | 99.965% | −1.33481 | +1.31956 |
| Zn-64 | 72.688% | −0.83967 | −0.17888 |

## Implication

The common Origin drive alone cannot produce these gain profiles under the stated map. A pre-existing core state, direct forcing away from the Origin, a different readout or nonlinear transfer could change the bound. For example, equal drive on the four positive-parity core sites has overlap four with the unnormalized parity vector. With independent amplitudes on those four sites and the four Origin channels the reachable core projection has full rank eight. This shows how to escape the bound, while leaving the physical source, relative phase and energy scale undetermined. An arbitrary source per nucleus would supply no prediction.

Run **python verify_native.py** after Test 34. [Test 36](../test-36-shell-turn/) evaluates energy rules separately.
