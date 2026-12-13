# Test 74 · A cyclic read and the order of measuring power

[Plan](TASK.md) · [Ten Python tests](test_turn.py) · [All 40 readouts](turns.csv) · [Report for Tests 72–74](../reports/walsh-72-74.pdf)

## Hypothesis and result

Can the 120-degree plane in [Test 72](../test-72-third-channel/) be read with one scalar probe in three orientations? Yes. An explicit cyclic map produces three side signatures proportional to permutations of $(2,-1,-1)$. They sum to zero and have positive squared norm. Their mean amplitude loses all side information. Recording the three components first retains it. This uses the threefold **label rotation**, not a permutation of the three commuting Walsh sweeps. A time evolution realizing these snapshots is an extra hypothesis.

## Construction without masses or denominators

Write $e_p=o_p/4$ for the four orthonormal parent indicators. With $P=\mathbf1\mathbf1^T/3$ and $D=I_3-P$ define a three-row linear read

$$
A_0=\left[\frac{\mathbf1}{\sqrt3}\;\middle|\; D\right]
\begin{bmatrix} e_0^T\\ e_1^T\\ e_2^T\\ e_3^T\end{bmatrix}.
$$

The first column reads the distinguished parent on the equal-component axis. The other three columns are the centered nonzero parent coordinates. Since $P+D=I_3$, the rows are orthonormal. The map is a contraction with no fitted gain. Write $a$ for the first row. For the lab's rotation $R$, the three rows are exactly $a,aR,aR^2$. A carbon load fills twelve cells of one parent, so the read has the following outputs independent of which quartet was omitted.

| Parent | Three components | Power in mean component | Power in contrasts |
|---|---|---:|---:|
| 0 | $(\sqrt3,\sqrt3,\sqrt3)$ | 9 | 0 |
| 1 | $(2,-1,-1)$ | 0 | 6 |
| 2 | $(-1,2,-1)$ | 0 | 6 |
| 3 | $(-1,-1,2)$ | 0 | 6 |

Each side pair has inner product $-3$, giving cosine $-1/2$. The side signals can be read as samples of $2\cos(2\pi k/3)$ with cyclic shifts. Their three-point Fourier transforms have zero DC and two conjugate nonzero frequencies. For a real signal the conjugate pair carries two real coordinates.

## What is being squared?

For $s=Ax$ and $\bar s=(s_1+s_2+s_3)/3$, orthogonality gives

$$
\|s\|^2=3\bar s^2+\sum_i(s_i-\bar s)^2,\qquad AT=PA .
$$

On a side load the squared mean is zero, while the mean of the squares is 2. The table reports the **sum** of squares, 6, in the normalization of a three-row read. If each snapshot represents an equally long time interval and the observable is time-averaged power of a single probe, divide both powers in the identity by three. Cyclic reuse of a scalar probe does not multiply the available energy. The joint three-row convention is passive since $A_0A_0^T=I_3$.

## Energy check and control

The geometry-only map gives the same power for every omission inside each parent. The [Test 49](../test-49-reset-symmetry/) denominators take two distinct values per parent. This rules out agreement at all sixteen placements for **any** map that sees only the four parent totals, at any single nonzero global scale. Under the inherited calibration the four distinct geometry-only carbon values are 94.7233, 170.5019, 176.3813 and 217.6620 keV. All use the original raw power divided by stored contrast and so need not lie below the unit conversion scale.

For comparison, momentarily design the map from all sixteen denominators. Use unit directions $b_0=\mathbf1/\sqrt3$ and $b_i=\sqrt{3/2}\,D_{\cdot i}$ for the other three. Let $C$ have columns $\sqrt{d_{pj}}b_p$ and set $A_1=C(Z^TZ)^{-1}Z^T$. This is the [Test 73](../test-73-stored-rank/) raw construction in a cyclic output basis. It also has rows $a_1,a_1R,a_1R^2$, with joint operator norm below one. Now every carbon ratio is one, because that condition was used to construct $C$. It returns $Q_3/64=113.66793140625$ keV, **838.36140625 eV above** the 112.829570 keV comparison. That is the earlier Test 44 difference. No new independent estimate of the energy scale was obtained.

## Conclusion

The natural next observable is the variance across the three orientations **before** averaging and storage. A model has to justify measuring it, specify the omitted-quartet dependence and fix the conversion to MeV independently. Rotation labels alone do not imply an oscillation frequency.

Run **python -B test-74-turn-power/test_turn.py** from the lab root with SymPy. The CSV uses omission 4 for completed parents.
