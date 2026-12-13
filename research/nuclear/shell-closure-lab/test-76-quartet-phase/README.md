# Test 76 · Can the two paths distinguish the omitted quartet?

[Plan](TASK.md) · [Ten tests](test_phase.py) · [All placements](alignment.csv)

## Hypothesis

Load the two matched core paths with distinct three-component amplitudes. One reads the parent label and the other reads the quartet digit. These are separately centered digit totals. This assignment is a new model assumption. The graph does not prescribe it. Test an unshifted, full-cycle, in-phase combination with identical coupling to each path.

## Construction

Use the [Test 74](../test-74-turn-power/) triangle $v_i=e_i-\mathbf1/3$ for nonzero digits and $v_0=0$. Use each digit marginal divided by four, the normalization of the individual parent indicators. The fixed axis is deliberately excluded for this contrast test. For a raw load $y_{pj}$ in parent $p$ omitting quartet $j$, direct summation over the actual 64 addresses gives

$$
a=3v_p,\qquad b=-v_j.
$$

The second minus sign follows from the missing quartet. The sum over all four digits vanishes. The two maps have orthogonal input spaces. Their **outputs** can still interfere because both are sent to the same three-component detector. When $p,j$ are nonzero, $\|a\|^2=6$, $\|b\|^2=2/3$, and $a\cdot b=1-3[p=j]$. A zero label or complete parent gives zero cross signal.

## Results

Integrate $\|A(\theta)a+B(\theta)b\|^2$ over a cycle and divide by $2\pi$. For $h=|\kappa|^2$, the [Test 75](../test-75-cycle-coherence/) Gram matrix gives the detector score

$$
S_h=\tfrac{3+h}{8}(\|a\|^2+\|b\|^2)+\tfrac{1-h}{4}\,a\cdot b .
$$

| Nonzero labels | Prepared score | Empty-core cross term | Empty-core score | Test 71 denominator |
|---|---:|---:|---:|---:|
| Equal | 10/3 | −1/2 | 2 | 58/15 |
| Different | 10/3 | +1/4 | 11/4 | 47/15 |

The prepared case has no alignment sensitivity. The empty-core score is lower for equal labels by $3/4$. To reproduce a common positive ratio to the stored denominator, it would have to be higher, since the denominator is larger by $11/15$. A sign reversal of the second arm changes the ordering but still fails to equalize the ratios. All values are dimensionless. A normalized plus port divides both scores by two and preserves the ordering.

Every completed parent has $b=0$ so its cross term vanishes, even though its first arm need not vanish. Omitted index 4 in the CSV denotes a completed control.

## Frequency control

Keeping the common carrier removed, compare prepared $A(\theta)$ with $B(n\theta)$. For $n=2$ and $4$, their oscillatory pieces have different frequencies. Their cycle overlap is $1/4$ from the constant parts alone. At $n=4$, three equally spaced samples instead report zero because the frequency difference is a multiple of three. The rotation labels do not by themselves establish the continuous spectrum.

## Conclusion

A relative orientation signal exists in this model. Its sign and calibration matter. Test 77 considers all passive linear readouts confined to separate digit totals, including their common and fixed-axis components.

Run **python -B test-76-quartet-phase/test_phase.py** from the lab root.
