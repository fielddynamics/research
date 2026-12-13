# Test 80 · Can relative turns give one oxygen correction?

[Plan](TASK.md) · [Ten exact checks](test_uniform.py) · [All 80 responses](responses.csv) · [Run Tests 78–80](../run_relative_phase_30.py) · [Research note](../reports/walsh-78-80.pdf)

## Hypothesis and comparison

A common phase response could explain the small carbon–oxygen difference if it gave the same normalized power on all 16 equivalent encodings of carbon. We also record four complete oxygen controls without assigning them an error. The placements are alternative inputs to the model, not independent measurements.

Use the [Test 44 atomic mass convention](../test-44-oxygen-screening/) with $Q_n$ the gain from $n$ helium atoms to the corresponding nucleus. The comparison is $2Q_3-Q_4=112.829570$ keV. The full oxygen gain is $Q_4=14.436665650$ MeV. Keep the [Test 49](../test-49-reset-symmetry/) scale $Q_3/64=113.66793140625$ keV and input denominator. Here the numerator measures **total stored power** with $K$, whereas Test 49 scored the mixed part alone. The required ratio is $t=722109248/727474761$. This is a retrospective diagnostic. No coefficient is calibrated on $t$.

## Matched paths

Send one [Test 75](../test-75-cycle-coherence/) path through the [Test 78](../test-78-relative-turn/) turn. Measure

$$
r(y)=\frac{\left\langle\|K(AI+BS^{\pm1})y\|^2\right\rangle}{\|Ky\|^2},
\qquad A=(1+d)/2,\quad B=(1-d)/2 .
$$

Here $d=e^{-i\theta}$ for a prepared winding and $d=\cos\theta$ for an empty core. Averaging over a full cycle gives the two amplitude Gram matrices $I_2/2$ and $\left(\begin{smallmatrix}3&1\\1&3\end{smallmatrix}\right)/8$. Before storage the prepared combination preserves mean power. The empty combination loses $\|(I-S)y\|^2/8$ on average. Ratios above one can occur because the denominator measures only stored input power.

| Carbon placement | Paths | Ratio | Conditional keV | Error, keV |
|---|---|---:|---:|---:|
| Fixed after averaging | Both cases | 1 | 113.667931 | +0.838361 |
| Aligned nonzero | Prepared | 105/116 | 102.889076 | −9.940494 |
| Aligned nonzero | Empty | 387/464 | 94.804934 | −18.024636 |
| Turn reaches alignment | Prepared | 105/94 | 126.969498 | +14.139928 |
| Turn reaches alignment | Empty | 387/376 | 116.993323 | +4.163753 |
| Turn stays misaligned | Prepared | 1 | 113.667931 | +0.838361 |
| Turn stays misaligned | Empty | 89/94 | 107.621765 | −5.207805 |

## Proof for arbitrary shared amplitudes

Allow any square-integrable complex functions $h=(h_0,h_+,h_-)^T$ shared by all placements. Combine $h_0I+h_+S+h_-S^{-1}$ before applying $K$ and averaging squared norm under the same probability measure. This includes arbitrary relative phases and delays in the coefficients. Every polynomial in $S$ reduces to this form since $S^3=I$.

For an aligned input $y$, put $V=(y,Sy,S^{-1}y)$. The [three angles](../test-79-phase-spectrum/) have Gram matrices $G_i$ related by simultaneous cyclic row and column permutations of

$$
G_0=V^TKV=\frac1{15}\begin{pmatrix}58&36&36\\36&47&37\\36&37&47\end{pmatrix}.
$$

The verifier checks all nine nonzero label pairs. Write $E_i=\langle h^\dagger G_i h\rangle$ and $\bar E$ for their three-angle average. The original denominators are $d_i=(58,47,47)_i/15$. The remaining seven carbon placements all have ratio $a=\langle|h_0+h_++h_-|^2\rangle$ because the three stored columns there coincide.

To remove every common scalar gain, seek $b\bar G-G_0-c\mathbf1\mathbf1^T$ whose first column vanishes. Subtracting the second row from the first gives $b=66/43$, then $c=170/129$. The remaining lower block is $\left(\begin{smallmatrix}11&-1\\-1&11\end{smallmatrix}\right)/15$. Its eigenvalues are $2/3$ and $4/5$. Taking the quadratic form and averaging proves

$$
\boxed{\frac{66}{43}\bar E-E_0-\frac{170}{129}a
=\frac23\left\langle|h_+|^2+|h_-|^2\right\rangle+
\frac1{15}\left\langle|h_+-h_-|^2\right\rangle.}
$$

If $E_i/d_i=a$ for all three angles, the left side vanishes by substitution. Positivity forces $h_+=h_-=0$ almost everywhere. Conversely any scalar $h_0$ gives uniform power. The argument applies to every common ratio, without using the oxygen number. If all four ratios lie within $\epsilon$ of a single value, the triangle inequality bounds the right side above by $(88/43)(47/15)\epsilon$. This quantifies how much placement dependence nonzero turn power requires.

## Conclusion

A scalar attenuation chosen to give $t$ would reproduce the target by construction. The matched sum has $A+B=1$, so the seven fixed placements alone miss by 838.361 eV. The theorem rules out repairing this uniformly by mixing the three turns before a fixed storage read. It does not cover a different observation rule, nonlinear dynamics or a mechanism selecting a specific placement. Any such selection must be derived independently of the gap to count as a prediction.
