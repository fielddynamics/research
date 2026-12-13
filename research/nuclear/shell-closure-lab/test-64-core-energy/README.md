# Test 64 · Core exchange and nuclear binding

[Combined report](../reports/walsh-mev-63-64.pdf) · [Task](TASK.md) · [One-page figure](walsh-mev.pdf) · [Core verification](walsh_exchange.py) · [Energy verification](verify_energy.py) · [All windows](constraints.csv) · [Summary](summary.json) · [Mass sources](../data/SOURCES.md)

**Result.** The three-bit inversion of [Test 63](../test-63-walsh-binding/) almost reproduces oxygen's four-alpha gain using carbon and helium. The stronger hypothesis that a single local intensity at full exchange supplies the binding fails. With the empty state fixed at zero, its smallest possible worst error over He-4, Be-8, C-12 and O-16 is **2.188253 MeV**. This bound allows a free conversion scale, arbitrary complex polarization and a linear background. This is a bound on their joint description. It does not assign the entire error to oxygen.

![Parity sums, best oxygen approximation and spectrum of the 516 mass windows](walsh-mev.png)

## 1. Hypothesis and energy accounting

The [matched exchange graph](../../../hadamard-null-cone-vortex-flywheel/closure-audit/core-exchange/) has eight corners $s=(x,y,z)$, six core vertices and an origin. Write $p=xyz$. The eight Walsh characters are $1,s,ps,p$. For the corner-to-core incidence matrix $M$, the corner coordinate array $P$ and the six signed axis vectors $F$,

$$
MP=4F,\qquad M\operatorname{diag}(p)P=0,\qquad M^T F=P.
$$

Thus the $ps$ modes bypass the core and the $s$ modes exchange with it. In normalized coordinates ordered as $ps,s,F$, each of three polarizations has the same generator at matching,

$$
K=\epsilon I+2g\begin{pmatrix}0&0&0\\0&0&1\\0&1&0\end{pmatrix}.
$$

For a unit prepared state, up to a common phase, $\psi=(1,z,z)/\sqrt3$ with $z=e^{-2igt}$ in units $\hbar=1$. Then

$$
\|\psi\|^2=1,\qquad \psi^\dagger K\psi=\epsilon+4g/3.
$$

The relative phase changes where the intensity sits. Total energy stays constant. A time shift alone cannot supply the binding difference. Neither $g$ nor $\epsilon$ has a nuclear calibration here. The script verifies the invariant subspace exactly and checks both prepared and empty-core Fourier spectra by evolving the full 15-site matrix.

**Additional physical assumptions.** Label three hypothetical alpha-sized slots by $s$ and a fourth by $r=\pm1$. Let $k$ count the positive signs. Assume the fourth sign selects a phase $\theta_r$ and each measured binding $B_k$ is the uniform mean over all subsets at that count. This assigns no assembly history. The mass table gives no observation of individual subsets. The prepared corner amplitude is proportional to $(p+e^{-i\theta_r})s\cdot b$ for a complex vector $b$. Test the following binding functional with real $q,m,\lambda$,

$$
\mathcal B(s,r)=q+mk+\lambda |s\cdot b|^2(1+p\cos\theta_r).
$$

The sign and size of the conversion $\lambda$ are free. This is a proposed local intensity response. It does not follow from conservation of the graph energy. The primary test selects opposite extrema, $\cos\theta_r=\eta r$, $\eta=\pm1$.

## 2. A scale-independent test

Let $U=\sum_i |b_i|^2$ and $V=|\sum_i b_i|^2-U$. Positivity and Cauchy–Schwarz give $-U\le V\le2U$. The intensity before the phase factor contains a constant $U$ and three pair terms with coefficients summing to $V$. Multiplication by $rp$ sends each pair to its complementary pair and the constant to order four. Averaging over permutations within a fixed count preserves the sum of the coefficients at each order. Dividing by the order multiplicities $6,4,1$ gives

$$
w_2=\lambda(1+\eta)V/6,\qquad w_3=0,\qquad w_4=\lambda\eta U .
$$

At $\eta=-1$ the pair coefficient vanishes. At $\eta=1$ the ratio $w_2/w_4=V/(3U)$ lies between $-1/3$ and $2/3$ when defined. If $w_4=0$, full exchange requires $w_2=0$ as well. Equivalently, defining $A=3w_2+w_4$ and $C=3w_2-2w_4$,

$$
AC\le0,\qquad w_3=0 .
$$

This tests a stronger prediction than parity cancellation. For a circular polarization along a coordinate axis, such as $b=(1,i,0)$, $V=0$ and the pair response vanishes even at arbitrary phase.

| Endpoint | Pair $w_2$ | Triple $w_3$ | Quartet $w_4$ | $w_2/w_4$ |
|---|---:|---:|---:|---:|
| O-16 | +0.913772 | −0.007052 | −0.950835 | −0.9610 |
| Ge-64 | −0.667405 | −0.011910 | +0.659778 | −1.0116 |
| Zn-64 | −0.419835 | −0.037275 | −0.089441 | +4.6940 |

All coefficients are in MeV, ratios dimensionless. Each endpoint describes the entire preceding four-step sequence. Ge-64 passes through Ni-56 while Zn-64 passes through Fe-56.

**Direct oxygen check.** At $\eta=1$ the odd counts have zero intensity contribution. They determine a line through He-4 and C-12. The deviations of the empty state, Be-8 and O-16 from this line are respectively $+3.637374,-3.729214,+3.524544$ MeV. A single signed intensity would require the same weak sign for all three. At $\eta=-1$ the even counts themselves would be collinear. Their nonzero $w_2$ excludes that possibility.

## 3. Exact oxygen error floor

This follow-up quantifies the failure after the primary comparison. Set $Q_k=B_k-kB_\alpha$ using the **measured** helium value as a fixed reference for both data and model. Then

$$
Q=(0,0,-0.09184026,7.27474761,14.43666565)\ {\rm MeV}.
$$

Only $Q_0$ is fixed for the model. Allow its helium prediction to move. Let $e$ be its maximum absolute deviation at the four nonempty counts. The linear term subtracted from the data leaves $w_2,w_3,w_4$ unchanged.

* For a model with $w_4\ge0$, the constraint requires $C\le0$ and $w_3=0$. The combination $16(C-w_3)=2Q_0+6Q_1-18Q_2+10Q_3$ must be nonpositive. Each adjustable entry can move by at most $e$, hence $34e\ge10Q_3-18Q_2$ on the measured sequence.
* For $w_4\le0$, the constraint requires $A\le0$ and $w_3=0$. Now $16(A-2w_3)=6Q_0-8Q_1+2Q_4$ must be nonpositive, so $10e\ge2Q_4$.

The two lower bounds are $2.1882529641$ and $2.88733313$ MeV. The first is attained. Set $e=(10Q_3-18Q_2)/34$ and choose

$$
\widetilde Q=(0,-e,Q_2+e,Q_3-e,2Q_3).
$$

Take $\eta=1$ and $b=(1,1,1)$. Its mean intensities are $(18,0,2,0,18)$. Draw the line through the two odd entries of $\widetilde Q$ and choose $\lambda$ to cancel its intercept at $k=0$. Substitution gives all five entries exactly. The verifier checks this construction with rational numbers. This is a best approximation using the data. The forecast in Test 63 has a different task, predicting only the final mass from observed earlier masses.

## 4. Observations across all 516 sequences

| Input | Outside $AC\le0$ | Even orders rejected with allowance | Triple rejected with allowance | Either rejected |
|---|---:|---:|---:|---:|
| AME2020 binding | 446 | 416 | 435 | 501 |
| After [Test 02](../test-02-shared-gates/) subtraction | 416 | 362 | 441 | 494 |

Use Test 63's marginal upper bounds $s_j$ for the standard deviations of $w_j$. Count an even-order rejection when $A,C$ have the same strict sign and their absolute magnitudes exceed $3(3s_2+s_4)$ and $3(3s_2+2s_4)$ respectively. The triple check uses $|w_3|>3s_3$. These conservative checks allow unknown mass covariances. They omit model uncertainty, including any baseline uncertainty. Sequences overlap. The counts are descriptive and passing either check does not confirm the model.

The CSV includes residuals from the odd-count line and a separate conservative error floor for **all five entries allowed to move**, using only the even-order check. When $AC>0$ at least one of the two linear combinations must reach zero to enter the allowed region. Their absolute coefficient sums are 1 and $9/4$. The resulting lower bound is $\min(|A|,4|C|/9)$. The anchored oxygen calculation above uses more information.

## 5. Follow-up with two free phases

Write $\cos\theta_r=d+\eta r$, with $|d|+|\eta|\le1$. Then the formulas for $w_2,w_4$ stay unchanged while $w_3=\lambda dU/4$. Two consequences can be checked without setting a MeV scale.

1. For $w_4\ne0$, the ratio $4w_3/w_4=d/\eta$ cancels the polarization and conversion factor. Even its magnitude differs between O-16, Ge-64 and Zn-64. A common pair of sampling phases fails, including a relabeling of which phase comes first.
2. For each separate sequence solve $-1\le 6(w_2/w_4)\eta/(1+\eta)\le2$ together with $|\eta|(1+|4w_3/w_4|)\le1$. Here $|\eta|$ is the fraction of the maximum swing between the two readings. The largest possible absolute cosine is $|\eta|(1+|4w_3/w_4|)$ at that bound.

| Endpoint | $4w_3/w_4$ | Conservative range for magnitude | Maximum swing | Maximum absolute cosine |
|---|---:|---:|---:|---:|
| O-16 | +0.02967 | 0.02966–0.02967 | 25.75% | 0.2652 |
| Ge-64 | −0.07221 | 0.0577–0.0869 | 24.79% | 0.2657 |
| Zn-64 | +1.66703 | 1.6388–1.6958 | 7.64% | 0.2039 |
| Ne-20 | −7.27819 | 7.2774–7.2790 | 12.08% | 1.0000 |

Ranges propagate the threefold marginal bounds independently through the absolute ratio. Swing and cosine limits use central values. Under the complementary fraction convention $(1+\cos\theta)/2$, the oxygen readings must each fall between approximately **36.7% and 63.3%**. Exactly equal shares at both readings would force $w_4=0$. These are conditional bounds, not measurements of chamber populations. A different state preparation, additional modes or a nonlinear background can change them.

## Summary and next test

The Walsh transform isolates a small triple coefficient and a large pair response in oxygen. A scalar calibration of the fully exchanged intensity cannot account for both. The next useful input is an independently specified interaction or sampling rule that predicts **both** the ratio $4w_3/w_4$ and the pair coefficient before examining the endpoint. A quadratic background changes $w_2$ alone among the three orders, so it cannot rescue a universal phase ratio.

Run **python -B test-64-core-energy/verify_energy.py --plot** from the lab root after Test 63. Dependencies are NumPy, SciPy, SymPy and Matplotlib. The exact identities concern this specified finite model. No inference that nuclei contain literal permanently distinct helium units is required.
