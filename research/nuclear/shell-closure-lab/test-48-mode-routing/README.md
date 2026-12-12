# Test 48 · How the three curves divide mode energy

**Completed · Exact grade decomposition and conditional energy comparison**

[Task](TASK.md) · [Python](verify_energy.py) · [PDF](closure-curves.pdf) · [Mode vectors](modes.csv) · [Address coverage](coverage.csv) · [Quartet loads](quartets.csv) · [All steps](energy.csv) · [Energy comparison](summary.csv)

![Three coverage curves and their conditional energy responses](closure-curves.png)

## Hypothesis and definitions

Does the signed coupling sweep determine how much energy enters the two mixed modes of the extended register P? Apply the [three-sweep construction](https://github.com/fielddynamics/research/blob/main/research/3%20sweep%20understanding/research_notes/FACE_CHANNEL_SUBCHANNEL.md) to the [Test 45](../test-45-hexagram-return/) matrices. Drive the read with [Test 47](../test-47-closure-curves/). The response at each step evaluates the same input snapshot. We do not repeatedly multiply the previous step's output by another projection.

Let $E_d$ average cells with the same first $d$ address digits, and let $T$ average the threefold XOR rotation. The mutually orthogonal projectors $D_d=(E_d-E_{d-1})T$ resolve face, channel and subchannel contrasts of ranks 1, 4 and 16. The global mean is separate. With $A(z)=D_1+zD_2+D_3$, the real signed trace is $17+4s$ at $z=s$. The complex phase lift below has the same **real part** of its trace. The constant line removed by the P read is the common line of Test 45, which differs from the global mean. The following identities explicitly use both definitions.

## Result 1 · Only one of the two P modes responds to the sweep

Let $K$ be the rank-17 contrast projector and $M$ the rank-two mixed projector from Test 45. Exact rational multiplication gives

$$D_1 M=0,\quad G=2 M D_2 M,\quad H=M-G,\quad S=D_3-D_2.$$

The verifier checks $G^2=G$, $H^2=H$, $GH=0$, and $\operatorname{tr}G=\operatorname{tr}H=1$ by the projector identities. In addition $D_3 H=H$ and $G D_2 G=G D_3 G=G/2$. The fixed line is entirely fine detail. The responsive line is half channel and half fine detail in squared norm.

Take a unit vector $u$ in $G$ and put $v=Su$. Since $S^2 u=u$, $GSG=0$ and $KSG=0$, its partner $v$ is a unit vector orthogonal to the entire P contrast register. As $D_2u=(u-v)/2$ and $D_3u=(u+v)/2$,

$$\boxed{A(z)u=\frac{1+z}{2}u+\frac{1-z}{2}v.}$$

This is an exact two-output relation within the specified representation. A unit input in $H$ remains unchanged. The identity does not select an input, establish a physical clock, or identify the partner with a physical chamber.

## Result 2 · The same coupling curve permits two energy readings

For a pure responsive input use $\mu=h/64$, $s=2\mu-1$. The energy observable here is squared norm relative to that input.

| Read | Visible along $u$ | Partner along $v$ | Difference from unit norm |
|---|---:|---:|---:|
| Signed amplitude $z=s$ | $\mu^2$ | $(1-\mu)^2$ | $2\mu(1-\mu)$ |
| Phase $z=e^{i\theta}$, $\cos\theta=s$ | $\mu$ | $1-\mu$ | 0 |

For the phase lift, $|1+e^{i\theta}|^2/4=(1+\cos\theta)/2$. This conserves norm on the invariant contrast space. The signed read retains only the real component in this realization. At $f=17$ it assigns 25% to each output and omits 50% in quadrature. The full phase lift assigns 50% to each output. There is no evidence for heating or dissipation from the missing quadrature. Other lifts are possible.

### What the walk actually samples

The two lines occupy disjoint 12-cell supports in the [mode table](modes.csv). In base-four address $abc$, both require $a,b$ distinct and nonzero. The responsive line uses $c=a$ or $c=b$. Its partner uses the other two digits. Each occupied cell carries exactly $1/12$ of its line's squared norm. The following is a different observation protocol from the phase gate. It collects the squared weights of distinct visited addresses of the fixed input $u$.

| Curve | Step at $f=17$ | Responsive weights sampled | All 12 sampled | Steps still to full closure |
|---|---:|---:|---:|---:|
| 1 | 54 | 3/12 | 219 | 113 |
| 2 | 374 | 4/12 | 466 | 169 |
| 3 | 681 | 5/12 | 801 | 84 |

This gives a discriminating test. A controller driven solely by count predicts the same phase at all three midpoints. A read accumulating the actual responsive-mode weights gives three different results. Neither the responsive line nor the partner nor the fixed line requires the last new address on any curve. The trend over three periods alone gives no extrapolation rule.

## Result 3 · Consequence for the oxygen comparison

Retain the [Test 46](../test-46-quartet-modes/) assumption that energy removed from a single measured carbon budget equals the mixed return power times $Q_3$. This is an exploratory conversion. The factor $1/64$ comes from a separate three-projection experiment. We apply it once to the mixed signal at the selected instant. Multiplying it once per coverage or adding three copies of $Q_3$ would introduce a different model.

For the isolated mode $u$, the assumed contribution would be $Q_3\mu/64$ for the phase lift and $Q_3\mu^2/64$ for the signed read. Neither reaches the observed 112.829570 keV exactly at any of the 885 discrete steps. Both end at 113.667931 keV. This comparison uses a specially prepared state.

For every scalar quartet load $y$ the fine detail vanishes. Since $MD_1=0$ and $M$ is inside the invariant contrasts, $MA(z)y=zMy$. The denominator stays fixed at $\|Ky\|^2$. For three equal quartets the largest initial fraction is $5/47$ across 16 placements. Ten placements give zero. For four equal quartets every placement gives zero. The maximum conditional contribution from the carbon load is therefore

$$\frac{7.27474761\ \mathrm{MeV}}{64}\frac{5}{47}=12.092333\ \mathrm{keV}.$$

An arbitrary phase on the channel grade preserves this value at the maximizing placement. The signed gate multiplies it by $s^2\le1$. No choice of observation step or nonnegative normalized time average can raise this bound. It applies to P, equal scalar quartets and the specified energy conversion.

## Summary and reproduction

Sweeping the middle grade can route an already prepared mixed mode. For a scalar quartet input the same phase cannot increase its mixed weight. A mechanism that transfers population **between grades**, or changes the load, would be required to evade this particular bound while retaining the energy conversion. An independent dynamical measurement would need to specify which component is observable and how the reset carries forward the state.

Run **python test-48-mode-routing/verify_energy.py --plot** from the lab root with the saved Test 44 and Test 47 tables. The verifier imports the Test 45 projectors and checks the grade and support identities for the exact register.
