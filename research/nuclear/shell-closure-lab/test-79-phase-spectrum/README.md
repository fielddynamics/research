# Test 79 · What a pair of ordered measurements can see

[Plan](TASK.md) · [Ten exact checks](test_spectrum.py) · [Twenty placements](angles.csv)

## Hypothesis

Does joint orientation explain the difference in stored power between equal and unequal nonzero labels? Can two ordered reads recover the sign lost in a single intensity measurement?

## Observations

Apply the [relative turn](../test-78-relative-turn/) to the [Test 49 loads](../test-49-reset-symmetry/). For carbon, $p$ is the parent and $j$ the omitted quartet. After averaging the common rotation there are three different states among the nine placements with both labels nonzero. Each occurs three times. The seven other carbon placements and four complete oxygen controls stay fixed under the turn after this average.

| Relative state | Stored power $D$ | Mixed power $N$ | Ordered contrast $\Delta$ |
|---|---:|---:|---:|
| Equal labels | $58/15$ | $0$ | $0$ |
| $j=\rho p$ | $47/15$ | $1/3$ | $-2/5$ |
| $j=\rho^{-1}p$ | $47/15$ | $1/3$ | $+2/5$ |

For instance, turning the state $(1,2)$ forward reaches alignment. Turning it backward leaves it misaligned. The ordered contrast is $58/15-(47/15+1/3)=2/5$. A simultaneous reversal of the direction convention reverses its sign.

## Derivation

Use the real storage projector $K$ and mixed projector $M$ of [Test 72](../test-72-third-channel/). On the normalized plane $U$ of Test 78 their compressions are $\mathrm{diag}(14/15,1/2)$ and $\mathrm{diag}(0,1/2)$ respectively. Put $G=(S-S^T)/\sqrt3$. Since $G^3=-G$,

$$
e^{\phi G}=I+\sin\phi\,G+(1-\cos\phi)G^2,\qquad e^{2\pi G/3}=S.
$$

This is one smooth interpolation. For the aligned input $y$ at $(1,1)$ set $m=(I-UU^T)Ty$. Projection of $Ty$ on the two joint modes gives

$$x(\phi)=e^{\phi G}Ty=m-\frac{c}{9}\cos\phi-\frac{\sqrt3\,z}{9}\sin\phi.$$

The [Test 77 decomposition](../test-77-joint-read/) now has $\|x\|^2=4$, $f^Tx=(10-4\cos\phi)/3$ for the common mode $f$, and $z^Tx=-8\sin\phi/\sqrt3$. Substituting gives

$$
N=\|Mx\|^2=\frac49\sin^2\phi,\qquad
D=\|Kx\|^2=4-\frac{(10-4\cos\phi)^2}{270}-N
=\frac{152}{45}+\frac8{27}\cos\phi+\frac{26}{135}\cos2\phi .
$$

The first and second cosine harmonics agree at all three discrete angles. The samples alone cannot identify their separate coefficients. The chosen interpolation and the quadratic read determine those coefficients.

## Direction and limits

Both powers are even in $\phi$. With $\alpha=2\pi/3$ define the diagnostic $L=D+N$. The mixed space lies inside storage, so the sum gives the mixed contribution extra weight and must not be interpreted as a conserved energy.

$$
\Delta=L(\phi+\alpha)-L(\phi-\alpha)
=-\frac{\sqrt3\sin\phi}{270}(80+16\cos\phi).
$$

The bracket stays positive. Ordered storage alone also distinguishes the two discrete orientations, by $\mp11/15$. Along the smooth interpolation its corresponding factor is $8/27-(52/135)\cos\phi$, which changes sign. Adding the mixed measurement resolves this ambiguity. The result identifies a mathematical orientation relative to a specified turn. It leaves the physical clock, the selection of a placement and any conversion to MeV open.
