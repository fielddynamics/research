# Test 34 · Four gains, one midpoint

[Task](TASK.md) · [Diagram](four-gains.pdf) · [Calculation](verify_gains.py) · [516 sequences](gains.csv) · [Shell comparison](groups.csv) · [A = 64 controls](controls.csv)

## Hypothesis

If the four layers in [Test 33](../test-33-diagonal-parity/) are associated with a switch halfway through four equal additions, the first two energy gains should be similar and the last two should be similar. The sign of the switch can change. Test whether a multiple of 16 at the endpoint or a conventional shell closure at the midpoint better tracks that shape.

## One identity

Take five successive positive bindings $B_0,\ldots,B_4$ spaced by two protons and two neutrons. Write $g_i=B_i-B_{i-1}-B_\alpha$. These alpha separation energies use the [AME2020 extract](../data/SOURCES.md). For oxygen the empty starting state sets $g_1=0$ by definition. Subtraction of atomic mass excesses conserves both proton and neutron inventory. No actual reaction history or survival of clusters is assumed.

The difference of mean gains is

$$J=\frac{g_3+g_4-g_1-g_2}{2}=\frac{B_0+B_4}{2}-B_2.$$

The helium reference and both intermediate odd steps cancel. Thus an especially bound midpoint favors a downward step, while a weak midpoint favors an upward step relative to the straight line through the ends. Changing the midpoint alone shifts the two inner gains oppositely. Flatness within each pair is an additional empirical condition.

Define $u=g_2-g_1$ and $v=g_4-g_3$. Exactly,

$$\sum_i(g_i-\bar g)^2=J^2+(u^2+v^2)/2,\qquad
-B_1+3B_2-3B_3+B_4=-J+(u+3v)/2.$$

This second identity links the signed [Test 33](../test-33-diagonal-parity/) weights to the simple step. The shape score is the fraction of variation in the four gains captured by the first term $J^2$. It uses the measured pair means and is invariant to additive offsets. A high score measures resemblance to a step. It supplies no prediction of its height.

## Observations

| Midpoint → end | Four gains, MeV | J, MeV | Shape | Rank |
|---|---|---:|---:|---:|
| Ni-56 → Ge-64 | 7.936, 8.000, 2.692, 2.566 | −5.339 | 99.965% | 1 |
| Sn-120 → Xe-128 | 4.816, 4.810, 1.851, 1.761 | −3.007 | 99.955% | 2 |
| Be-8 → O-16 | 0, −0.092, 7.367, 7.162 | +7.310 | 99.953% | 3 |
| Fe-56 → Zn-64 | 9.351, 7.613, 6.291, 3.956 | −3.359 | 72.688% | 234 |

Oxygen's last two gains differ by 0.204670 MeV. Germanium's differ by 0.125788 MeV. Upper bounds on the corresponding mass standard deviations are 0.0000353 and 0.005221 MeV. Neither pair is exactly equal. Each bound in the CSV sums absolute weights times marginal mass uncertainties after cancellation. Closely spaced ranks can move.

All complete even-even sequences were included. A midpoint counted as magic if either inventory was 2, 8, 20, 28, 50, 82 or 126. Among the 20 scores above 99%, all 19 downward steps had magic midpoints. The one rise was oxygen, which starts from the empty reference and passes through unbound Be-8. Excluding this special starting condition removes the only rising case above that threshold.

| Midpoint | End divisible by 16 | Above 99% | Median shape |
|---|---|---:|---:|
| Other | No | 0/372 | 61.8% |
| Other | Yes | 1/57 | 64.5% |
| Magic | No | 16/78 | 93.2% |
| Magic | Yes | 3/9 | 98.6% |

The sequences overlap. The score, 99% threshold and controls are exploratory. A smooth decline can also produce a large score, for example 80% for equally spaced linearly declining gains. For Ge-64 the FRDM2012 and HFB14 mass tables already give 98.98% and 97.03%, respectively. For Zn-64 they give 53.37% and 73.43%. Both models recover the direction in both cases.

## Finding

A magic midpoint tracks the strongest downward steps much more consistently than endpoint divisibility by 16. Germanium-64 has the inventory of sixteen alphas. Zinc-64 has two fewer protons and two more neutrons. Their different gains constrain a common packing model. A proposed TetB mechanism would need to derive the sign and size of the midpoint shift independently of these masses. The geometric weights alone cannot do so.

Run **python verify_gains.py --plot** from this folder. Only the four referenced mass and uncertainty tables and Matplotlib for the figure are needed.
