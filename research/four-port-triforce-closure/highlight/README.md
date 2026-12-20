# What survives the substitution of the v4 engine?

This checks the Chapter 6 diagonal cycle against the [v4 model](https://github.com/fielddynamics/research/tree/main/research/four-port-triforce-closure/v4). Run `python check.py > results.txt` with Python 3 and SymPy in this folder. The [verification script](check.py) uses a local [model snapshot](model.py) to reproduce the [exact fractions](results.txt) and [21 shifted inputs](shifts.csv), keeping the engine fixed.

## The diagonal return theorem

Let $w=m-3\mathbf1/8$, $S=R_1R_2$, $E=(I+S)/2$, and $\mathcal G_X=(I-X)^{-1}$. On 64 addresses $\|w\|^2=15$. In the orthonormal station basis $w=\sqrt3 v$, where $v$ is the signed five-point vector of squared norm five. Thus the translated station matrix of $v$ has determinant $-2^{19}$ and that of $w$ has an additional factor $(\sqrt3)^{21}$. All normalized returns below are independent of this scaling.

For $A=CJ$ with $J=\sum_{j=1}^3 t_j D_j$, each input visits every station once. The product is $p=t_1 t_2^4 t_3^{16}$ and $A^{21}=pI$. The diagonal of $H=\sum_{j=0}^{20}A^j$ consists of ones, since a shorter nonempty walk cannot return to its starting point. Thus $\operatorname{tr}(EH)=17$ and $\operatorname{tr}(SH)=13$. For $p\ne1$, the common factor in $\mathcal G_A=H/(1-p)$ cancels. Using $H$ directly extends the ratio through the pole. The result holds for every nonzero input. The torsion mask supplies a geometrically specified example.

In the notation of the [two-stage reflections](../response-law/reflections.md), for $p\ne1$ the proposed highlight equation is

$$
\boxed{
\frac{\operatorname{tr}(E\mathcal G_A)}{\operatorname{tr}(S\mathcal G_A)}
\frac{|\langle w,A^{21}w\rangle|^2}{\|w\|^4}
=\frac{17}{13}|t_1|^2|t_2|^8|t_3|^{32}
=\frac{17}{13}q^{21}
}
$$

Here $q=|p|^{2/21}$ is the geometric mean intensity gain. The equal-gain choice is sufficient but unnecessary. The same return argument applies to an arbitrary station-diagonal matrix by replacing $p$ with its product of amplitudes.

## Testing the substitution

Define $r_X=\operatorname{tr}(E\mathcal G_X)/\operatorname{tr}(S\mathcal G_X)$ when defined. For any such X, write $a=\operatorname{tr}(E\mathcal G_X)$ and $b=\operatorname{tr}(D_2\mathcal G_X)$. Then $r_X=a/(a-b)$ and $r_X=17/13$ exactly when $a/17=b/4$. The signed v4 engine violates this balance. Moreover the matched and total normalized returns satisfy

$$
 P_{\parallel}=\frac{|\langle w,X^{21}w\rangle|^2}{\|w\|^4}
 \le P_{\rm all}=\frac{\|X^{21}w\|^2}{\|w\|^2}.
$$

Equality holds precisely when the output lies in the span of the input. Both equal $|p|^2$ in the diagonal model. In the numerical comparison, the matched circuit keeps the diagonal of the overlap in the station basis before every shift. The full circuit keeps all entries and uses the same parity, shift and initial state. The two tests use identical central-zero geometry.

| Quantity | Matched circuit | Full v4 |
|---|---:|---:|
| Trace ratio | 17/13 | 1.3009090090443 |
| Matched return | 4.516181786e-43 | 3.805508761e-30 |
| Total return | 4.516181786e-43 | 1.087818196e-26 |
| Ratio times matched return | 5.905776181e-43 | 4.950620631e-30 |
| Ratio times total return | 5.905776181e-43 | 1.415152492e-26 |

For the full step $X=CSM$ with $M=W_{\rm closed}^{\otimes3}|_V$, the mean responses are $a/17\approx1.0082160973$ and $b/4\approx0.9911304670$. Of the surviving intensity, the fraction aligned with the original input is

$$
\eta=\frac{P_{\parallel}}{P_{\rm all}}\approx0.000349829482.
$$

This is about 0.035% for the unshifted mask. The diagonal comparison uses $CS\operatorname{diag}(M)$ and gives $\eta=1$. Neither numerical calculation sets $q=\alpha$.

## Physical identification

With the additional scalar matter coupling of [Proof 35](../../../proofs/hadamard-gravity/) and the hypothesis $q=\alpha$, the proposed tree-level value is

$$
G_{\rm tree}=\frac{\hbar c}{m_e^2}\frac{17}{13}\alpha^{21}.
$$

To turn the diagonal identity into the gravitational proposal requires both a coupling to matter and a physical law fixing the geometric mean of intensity gains to the fine-structure constant. The relative comparison in the script uses the inverse fine-structure constant 137.035999177 and does not fit any parameter.
