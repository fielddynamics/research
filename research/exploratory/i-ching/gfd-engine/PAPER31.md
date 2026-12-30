# Can electron mass confirm the simulated field closure?

**Paper IV's reverse calculation gives $9.1002450\times10^{-31}$ kg, 0.10032% below the paper's CODATA value.** This reproduces the paper's central-value comparison. The calculation gives the same result whether the simulator is running, paused or disconnected. Its success cannot distinguish the core dynamics tested here.

## Reconstructing the reverse calculation

[Paper IV, reverse equation](https://github.com/fielddynamics/research/blob/98013234489e4c24342d0beb82bc2d918c93041a/papers/04-hubble-tension-through-tetrad-topology/ArXiv%20submission/Nelson_Hubble_Tension_Tetrad.tex#L844-L881) takes a measured Hubble rate $H$ as input. Write $K=4$, $F=\sqrt{K/\pi}$ for the proposed frame correction, and $B=K^2=16$ for the assumed gravitational amplification at the closure boundary. Define the electromagnetic product $D=e^2/(4\pi\epsilon_0 c^2)$ in kg m. The paper combines

$$
a_0=\frac{cHF}{2\pi}=B\frac{Gm}{r^2},
\qquad mr=D .
$$

Therefore $r^3=BGD/a_0$ and $m=D/r$. Eliminating the radius gives the paper's formula

$$
m^3=\frac{H e^4 F}{2\pi B G (4\pi\epsilon_0)^2 c^3}.
$$

Here $H$ in the equations has units of inverse seconds. The conversion multiplies tabulated km/s/Mpc by $1000/(149597870700\times648000\times10^6/\pi)$. The [paper's validation script](https://github.com/fielddynamics/research/blob/98013234489e4c24342d0beb82bc2d918c93041a/papers/04-hubble-tension-through-tetrad-topology/APS%20submission/run_all_validations.py#L21-L92) supplies $G=6.67430\times10^{-11}$, $e=1.602176634\times10^{-19}$, $c=299792458$ and $\epsilon_0=8.8541878188\times10^{-12}$ in SI. For $H=70$ the resulting $a_0$ is $1.22135915\times10^{-10}$ m/s² and $r=2.82077017$ fm. The radius is a classical electromagnetic length, with no measured spatial surface assumed.

The reverse function never reads the electron mass or radius. Only after computing $m$ do we compare with $9.1093837139\times10^{-31}$ kg. Starting with the measured mass, converting to $H$, then inverting to the same mass is an algebraic identity. That round trip checks implementation accuracy. It supplies no additional evidence.

## How discriminating is the comparison?

These are the six rates tabulated by the paper. They provide sensitivity checks, with no new observations or fitting.

| Input | $H$ in km/s/Mpc | $m$ in $10^{-31}$ kg | Signed difference |
| --- | ---: | ---: | ---: |
| Planck | 67.4 | 8.986151 | −1.353% |
| BAO | 68.0 | 9.012737 | −1.061% |
| GW170817 | 70.0 | 9.100245 | −0.100% |
| TRGB | 72.5 | 9.207317 | +1.075% |
| SH0ES | 73.0 | 9.228434 | +1.307% |
| Masers | 73.9 | 9.266205 | +1.722% |

Propagating the paper's quoted $70\pm12$ endpoints through the cube root gives $[8.547316,9.593086]\times10^{-31}$ kg, holding other inputs fixed. The spread is about 6%. The central difference of 0.10% measures proximity. Predictive precision is limited by the input range. These endpoints alone carry no assigned confidence level in this test.

The exact CODATA match requires $H=70.211099$ with the paper's assumptions. Suppressing the [frame correction](https://github.com/fielddynamics/research/blob/98013234489e4c24342d0beb82bc2d918c93041a/papers/04-hubble-tension-through-tetrad-topology/ArXiv%20submission/Nelson_Hubble_Tension_Tetrad.tex#L550-L557) instead gives $H=79.224741$ for the same match. Both lie in that quoted interval. With $H=70$ and the paper's frame fixed, an exact fit would require $B=15.951894$. These inversions diagnose degeneracy. They were excluded from the mass prediction.

## What a physical read would have to establish

The [resolved engine](ORIGIN30.md) has 16 addresses per face. Exactly 32 tiles across the two chambers drive the Origin directly. Let $W$ map the 128 surface amplitudes to its four force components. For zero initial Origin and a unit surface field $z$, the leading Origin power is $t^2\|Wz\|^2+o(t^2)$ in model units. Testing the independent matrix reconstruction gives

$$
W_A W_A^T=W_B W_B^T=4I_4,\qquad WW^T=8I_4 .
$$

The maximum initial squared response is 8. The unaltered read embedded isometrically into six core axes preserves that norm. Two launches $(A000\pm A001)/\sqrt2$ occupy identical tiles at identical powers but yield coefficients 2 and 0. The signed Yang Hui shell gives zero direct Origin drive in each chamber since none of its addresses has $f=c$. Motion can produce a later response.

The distinct corner hypothesis in [the transfer audit](TRANSFER31.md) adds a rank-two read $D_c$ orthogonal to the original four. For the isometry $U$ and $Q=I-UU^T$, its six-row matrix satisfies

$$
(UW+D_c)(UW+D_c)^T=8UU^T+4Q.
$$

Thus the rank changes from four to six while the maximum initial squared response stays at 8. The largest response alone cannot discriminate these competing cores. The launch $(A001-A002)/\sqrt2$ can do so because its initial coefficient changes from zero to $1/2$.

These are benchmarks for the read operator. The coefficient 8 concerns a time derivative of amplitude in model units. Identifying it with gravitational amplification would require an additional physical argument. A count of channels, a fraction of filled volume and a rank carry different information. No void fraction, circulation or measured read appears in the paper's reverse formula.

An independent test would fix a rule translating a simulated boundary response into $B$ and $F$ before examining the mass target. It would check that rule across admissible launches, contact strengths and resolution, then predict $m$ with an independently chosen $H$. The mass constrains only $F/B$, so a second observable is needed to identify the factors separately. The engine currently supplies no such calibrated response law.

Run `python -B paper31.py` to obtain the numerical table, conditional inversions, no-frame control and native read checks.
