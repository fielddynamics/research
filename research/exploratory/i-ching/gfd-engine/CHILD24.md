# Recursive child dynamics and gravity

**A rotating state exists in the resolved cell. The recursive input makes a current, but very little of the corresponding stationary state.** The contact force contains the simple AQUAL function in a precise choice of drive. Across a lattice, we find a phase mode capable of transmitting a long-range response. A conservation law prevents a bounded, localized disturbance from maintaining the net source this mode would require in a closed system.

Open **GFD-Children.html** to replay the oscillator, connect neighbors, choose any of the 16 four-leaf inputs, and inspect the six tests. In the full Field Lab open **Experiments → Recursive children** for a live solver comparison and seven saved scans. The equations are unchanged. All numerical quantities are dimensionless except the rate differences expressed in parts per million.

## What the six tests found

| Test | Result | What it establishes |
|---|---|---|
| [Rotating state](STATE24.md) | 35.10% of power in unequal children | A prepared vortex can sustain itself in one isolated cell. Both signs are possible. |
| [Eliminate children](COST24.md) | 19.16% axial excess even after tuning away the quadratic | These constrained minima retain direction dependence. |
| [Local response](LAW24.md) | Exact $x/(1+x)$ per contact | One common multiplier misses 13.53% of the stationary rotor’s excess force norm. |
| [Spatial compatibility](LATTICE24.md) | 12 of 12 closed paths give nonzero integrals at time 1 | The interpolated chamber contrast fails a necessary gradient test. |
| [Clock universality](CLOCK24.md) | Best common shift still misses a clock by 327.80 ppm | The probes distinguish orientation. The measurements cannot be explained solely by a shared time change. |
| [Long-range response](GRAVITY24.md) | Positive phase stiffness, zero net phase source after averaging | A unit external phase drive excites the long-range channel. A bounded localized free disturbance has zero sustained net source under the stated boundary conditions. |

The calculations use different boundary conditions deliberately. An isolated cell checks existence. Open diamond clusters test transport. A periodic carrier tests the long-wavelength operator. A periodic slab checks the time-dependent source balance. Results on one background do not imply that the other backgrounds form spontaneously.

## Starting at six lines

Under the [I Ching and Yang Hui encoding](UNIFICATION.md), pair corresponding bits of two trigrams to obtain three digits $c,u,k$ in the four-element XOR group. The tile address is $(f,c,u)$ with $f=c\oplus u\oplus k$. Every chamber keeps the full $4\times16=64$ addresses. With two chambers and four Origin coordinates the cell has 132 complex amplitudes.

For trigrams $a,b$ count odd entries among the four reflected Yang Hui positions with rows $a,7-a$ and columns $b,7-b$. Each hit means one digit is absent. Exactly one hit selects the 24 distinct-digit words at maximum odd multinomial multiplicity 105. The orientation sign $\chi=\varepsilon_{cukf}$ is a separate convention. The two choices of remaining labels form one contact at ordered pair $(c,u)$, giving 12 marks per chamber. This encoding provides actual initial states and probes. The physics comes from testing their evolution in the Hamiltonian.

The four-leaf test uses the [Study 21 launch](RELAY21.md). Sites 11, 12, 14 and 15 each start with $\chi/4$ in chamber B. For bit $j$ set in the input, reverse the signs at channel $c=1-(j\bmod 2)$ of leaf $j$, numbering from the least significant bit. Launch power is 6. There is no intermediate reset, oscillator forcing or potential solve.

## Does a current mean the oscillator formed?

At the lower archive branch power $P=0.5268176211$, solve $Hz+N(z)=\omega z$ with the chosen quarter-turn symmetry. The nonuniform solution $a$ rotates at $\omega=-4.66663168$. The [uniform archive lift](AQUAL23.md) has energy −0.29802624. The resolved state has energy −2.46943575. Their powers agree. Because the isolated flow conserves energy, the uniform preparation cannot converge to this rotating state up to overall phase. In the simulation its squared overlap stays between 43.25% and 43.49% through time 12.

For the central vector $x$, use the two orthogonal profiles $a$ and $\bar a$. The fraction of total launch power $P_0$ captured by both is

$$
F=\frac{|a^\dagger x|^2+|a^T x|^2}{P P_0}.
$$

The viewer also gives the local fraction $FP_0/\|x\|^2$. Starting with the rotor and connecting 16 empty neighbors leaves 24.46% of launch power at the center by time 12. The original winding contains 17.78% of launch power. Boundaries are open and finite, so partial returns are expected.

**A stronger test adjusts the oscillator to each measured central power.** At time 8.25 of the synchronized launch, solve the stationary problem again with $P=\|x\|^2$. Then rotate the result onto each coordinate axis and include both windings. Project onto their rank-six span by singular value decomposition. This is a generous fit because a linear combination of nonlinear stationary states need not itself be stationary. The observation time was selected in [Study 22](SQUARE22.md) for its loop currents.

| Input | Center power | Two x windings | Six profiles | Signed square current / 6 |
|---|---:|---:|---:|---:|
| 0001 | 0.18108 | 2.05% | 2.77% | −0.000511 |
| 0010 | 0.18108 | 2.05% | 2.77% | +0.000511 |
| 0101 | 0.14299 | 6.35% | 7.86% | 0 |
| 0111 | 0.11345 | 3.26% | 7.33% | −0.000596 |

Both percentage columns use central power. **Across all 16 inputs the six-profile fraction stays below 7.87% at that snapshot.** This bounds the tested family at three axes and one time. Other branches and extended collective modes remain open.

There is a useful sign check. For 0001, let $p$ be the projection onto the two matched x windings and $q=x-p$. The normalized current is quadratic, so $J(x)=J(p)+J(q)+J_{\mathrm{cross}}$. The three terms are $+0.000006882$, $-0.000239786$ and $-0.000277788$. Even the sign of the projection alone disagrees with the observed loop. Interference matters. An even input such as 0101 can put more power in these modes and still give zero signed sum.

## The clock can read the axis

On the prepared vortex a mark $(c,u)$ belongs to the larger-radius class precisely when $c\oplus u$ equals the axis label, with x, y, z labeled 1, 2, 3. The four such marks have radius 0.098438 and a rate deficit of 213.74 ppm. The other eight have radius 0.074895 and a deficit of 539.63 ppm. The signed probe reads −115.97 ppm. We verified this prediction by rotating the state, rerunning all thirteen clocks for each axis and checking the full stationary equation again. Conjugation leaves the clock response unchanged. The marks identify an axis in this prepared family without identifying its handedness.

The equal-power stationary signed shell is a useful control. It has no current and identical contact strengths. Its force admits one common multiplier to numerical precision. Its marked and signed clocks still differ by about 935 ppm. **A common constitutive response alone is insufficient for common clock modulation.**

## Where the gravity argument stops

For a single contact let $r=\|z_e\|/\sqrt2$. In the native unit-strength model the nonlinear excess is $N_e=r z_e/(1-r)$. Adding the removed quadratic response back defines $Y_e=z_e+N_e$. This gives $N_e=\mu(x_e)Y_e$ with $x_e=\|Y_e\|/\sqrt2$ and $\mu(x)=x/(1+x)$. It is an exact change of variables. The [collective settlement proof](https://github.com/fielddynamics/research/blob/main/proofs/collective-tetrad-settlement/PROOF.md) uses one shared vacancy, a work term of the appropriate sign and a spatial gradient. None of those identifications follows from matching the scalar formula. The [angular geometry calculation](https://github.com/fielddynamics/research/blob/main/proofs/aqual-angular-geometry/PROOF.md) concerns an already compatible potential.

On the real periodic carrier, the long-range phase channel has stiffness $\beta=0.100395105$. For the full free perturbation $v$ around that carrier $z$, the spatially summed nonlinear phase source satisfies

$$
Q(t)=\sum z^T\operatorname{Im} R=-\frac12\frac{d}{dt}\|v\|^2,
\qquad
\frac1T\int_0^T Q(t)\,dt=\frac{\|v(0)\|^2-\|v(T)\|^2}{2T}.
$$

Here $R$ is the nonlinear remainder after linearization. Bounded perturbation power makes the right side tend to zero when there is no net boundary flux. Inferring the absence of an isolated static monopole on an infinite lattice also requires a localized mean source with regular zero-momentum limit. The measured slab balance error is below $1.3\times10^{-11}$. This is a constraint on a proposed phase mechanism. It does not exclude other fields or establish an acceleration scale, universal coupling or Newton’s constant.

**The next discriminating experiment** is to measure enclosed phase source and outward flux separately on increasing three-dimensional balls. A positive source near the core could be compensated by a distant return flow. Look for a radius interval with a persistent enclosed source and the same acceleration for independently prepared probes. Vary observation time and boundary radius independently so reflections cannot masquerade as a static field.

## Reproduce the audit

From the source directory with Python, NumPy, SciPy and Node installed, run

    export OPENBLAS_NUM_THREADS=1
    python -B team24_data.py
    python -B child24_data.py
    python -B capture24.py
    node child24_test.js --full
    python -B bundle.py
    node experiments.js --check

The two data scripts compare fresh results to the embedded values. Add --write to regenerate instead. The six supporting modules provide separate derivations. The JS replay compares 104,112 scalar values against Python and the analytic rotation, including budgets and all 16 leaf preparations. The maximum absolute difference was below $4.6\times10^{-9}$. With Playwright and Chromium installed, run python -B child24_browser_test.py and python -B research_browser_test.py. The release includes CSV files, the fitted profiles’ statistics and test logs in evidence. Archive references are in sources23.json.
