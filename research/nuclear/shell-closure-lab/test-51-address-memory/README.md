# Test 51 · Address memory and the three-branch balance theorem

**Completed · Exhaustive cutoff scan and exact phase bound**

[Task](TASK.md) · [Code](verify_memory.py) · [Figure](resets.pdf) · [Placements](memory.csv) · [Summary](summary.csv) · [Parent bounds](parent-bounds.csv)

![Reset tests and the three-branch balance rule](resets.png)

## Hypothesis

What if each cell retains a phase determined by its first encounter during a coverage? A general address-dependent phase can violate the symmetry assumption of [Test 49](../test-49-reset-symmetry/). Here the phases act on the original load before the P read. This experiment is separate from [Test 50](../test-50-orientation-cycle/). No other amplitude mixing is interposed.

## Two retained masks

At each of the first two resets, reverse the sign on every address first encountered by the time the 32nd distinct pair was found. The third period reads the result. This assigns a product of two signs to each input cell. It is a reversible memory model chosen for testing, with the midpoint fixed by $f=17$. Preserve the [Test 49 mass scale and denominator](../test-49-reset-symmetry/).

The code also evaluates all $65^2$ cutoff pairs from zero through full coverage on each of 16 carbon and four oxygen placements. The optimized values are upper envelopes for the scan, with foreknowledge of the target.

| Largest carbon contribution | keV |
|---|---:|
| Two midpoint masks | 28.215444 |
| Best two cutoffs over all placements | 52.261118 |
| Any complex phase at every occupied address | 58.793758 |
| Observed shortfall | 112.829570 |

The completed oxygen control can now have a nonzero mixed component because the phase labels break the original equality. Its midpoint maximum is 10.524808 keV on the same carbon scale. These are alternatives for loading the register. The oxygen and carbon values are not summed.

## Exact balance of the returning modes

Let $F$ have the two orthonormal mixed vectors from [Test 48](../test-48-mode-routing/modes.csv) as columns. Then $M=FF^\top$. Define $Y_i$ as the diagonal indicator of the 16 cells with first base-four digit $i$. The verifier computes

$$F^\top Y_0 F=0,\qquad F^\top Y_i F=I_2/3\quad(i=1,2,3).$$

Thus **every** unit vector $m$ in the mixed subspace, including every complex superposition, has parent weights $(0,1/3,1/3,1/3)$. The two lines remain orthogonal on each nonzero parent. This is a property of these hexagram coordinates. The parents label subdivisions of the register. Interpreting them as physical faces or separate clusters would require further evidence.

For a unit vector $x$ with mixed fraction $w=\|Mx\|^2$, set $m=Mx/\sqrt w$. Write $p_i=\|Y_i x\|^2$ and $c_i=\|Y_i m\|^2$. Splitting the inner product into one prefix and its complement implies

$$\sqrt w\le\sqrt{p_i c_i}+\sqrt{(1-p_i)(1-c_i)}.$$

For $w$ at least the Test 44 target $w_*=0.9926244685$, the upper and lower limits for each active prefix are

$$p_i\in\left[\left(\sqrt{w_*/3}-\sqrt{2(1-w_*)/3}\right)^2,
\left(\sqrt{w_*/3}+\sqrt{2(1-w_*)/3}\right)^2\right].$$

Each active prefix must carry **25.51% to 41.65%** of the norm. Prefix zero can carry at most **0.738%**. The verifier constructs states attaining the individual bounds. They need not be attained simultaneously. This statement applies to a unit signal normalized by its own energy, such as a losslessly evolved stored contrast. It must not be applied directly to a raw signal normalized by its smaller initial P contrast.

## Why the address phases fall short

For each binary load $y$ use $Y=\operatorname{diag}(y)$ and let $n$ count occupied cells on which either mode is nonzero. With unit magnitude per occupied address, the contributing part of the signal has squared norm $n$. The largest squared singular value of the restricted read is $\lambda_{\max}(F^\top YF)$. Therefore

$$\frac{\|M\,\operatorname{diag}(e^{i\phi_j})y\|^2}{\|Ky\|^2}
\leq \frac{n\,\lambda_{\max}(F^\top YF)}{\|Ky\|^2}.$$

The largest bound over all carbon placements is $2/(58/15)=15/29$. It is sharp. For a nonzero parent missing quartet zero, use $Y(\sqrt{3}\,u_0+iw_0)/2$ with the integer mode vectors of squared lengths 12 and 36 from Test 48. This has unit modulus on all six supported cells and mixed power 2. Assign arbitrary unit phases to the other occupied cells, which neither mode sees.

## Summary and reproduction

Even complete local phase freedom falls short under the fixed conversion. The exact branch balance suggests a direct next test of amplitude transfer among the three nonzero prefixes, with all auxiliary inputs and energy denominators declared. The balance is necessary for full mixed return and does not by itself guarantee coherent alignment.

Run **python test-51-address-memory/verify_memory.py --plot** from the lab root after Tests 44–50. The code verifies the two Gram identities, the sharpness witnesses and all 84,500 masked placements.
