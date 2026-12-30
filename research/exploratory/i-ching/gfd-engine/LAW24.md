# Study 24 · Is the oscillator law already in the contact force?

**Each resolved contact obeys the simple AQUAL response in its own conjugate drive.** The native hopping immediately gives a counterexample to using one scalar response for the whole contact vector. This conclusion uses the force already implemented in [records19.py](records19.py).

## What counts as a drive?

For a contact pair of complex records $z_e$ take $r_e^2=z_e^\dagger z_e/2$. Subtract the measured linear force $Hz$ from the right-hand side of $i\dot z$ to obtain the excess $N$. With the native barrier at unit strength, $N_e=r_e z_e/(1-r_e)$. Its quadratic subtraction fixes a natural conjugate variable. Adding the subtracted unit response back gives

$$
Y_e=z_e+N_e=\frac{z_e}{1-r_e},\qquad
x_e=\frac{\|Y_e\|}{\sqrt 2}=W'(r_e)=\frac{r_e}{1-r_e}.
$$

Hence $z_e=Y_e/(1+x_e)$ and $N_e=\mu(x_e)Y_e$, with $\mu(x)=x/(1+x)$. This matches the [Study 23](AQUAL23.md) flywheel half-gain and the 3+1 interior transducer at **equal local drive**. In contrast, the gain on the raw amplitude $z_e$ is $r_e/(1-r_e)$ and can exceed one. Reconstructing $Y$ from the force gives a constitutive identity. It provides no independent measurement of an external acceleration or potential gradient.

## A prediction independent of normalization

Let $X^2=\sum_e x_e^2>0$ over the 24 contacts in a cell, counting both chambers. Set $w_e=x_e^2/X^2$. The best single real multiplier on the whole vector and its remaining transverse component satisfy

$$
m=\frac{\mathrm{Re}(Y^\dagger N)}{\|Y\|^2}
=\sum_e w_e\mu(x_e),\qquad
D^2=\frac{\|N-mY\|^2}{\|Y\|^2}
=\sum_e w_e(\mu(x_e)-m)^2 .
$$

Every scalar radial law predicts $D=0$, even if allowed to choose a different scale at each time. Here $D=0$ exactly when all **active** contact magnitudes agree. For $k$ equally driven active pairs the common gain is $\mu(X/\sqrt{k})$. In general

$$
\mu(X/\sqrt{24})\le m\le\mu(X).
$$

The upper bound follows from $x_e\le X$, with equality for one active pair. For the lower bound apply Jensen's inequality to $f(t)=t\mu(\sqrt t)$, whose second derivative is $(3+\sqrt t)/[4\sqrt t(1+\sqrt t)^3]$ for $t>0$. Equality requires all 24 magnitudes equal. The bounds compare an RMS and a single-capacity norm convention.

## How the native trajectory breaks the equality

Take the 24 alternating Yang Hui addresses in the six-line I Ching encoding, with $z=(a\chi,b\chi,0)$ in two 64-address chambers and four Origin coordinates. The native isolated matrix restricts exactly to diagonal 3 and off-diagonal $-2$. Each chamber has twelve contact pairs with radii $|a|$ or $|b|$. Therefore

$$
i\dot a=(3+|a|/(1-|a|))a-2b,
\qquad i\dot b=(3+|b|/(1-|b|))b-2a .
$$

At $(a,b)=(0,1/2)$, $\dot a=i$ and $|b|=1/2+O(t^2)$ by power conservation. Immediately $x_A=t+O(t^2)$ and $x_B=1+O(t^2)$ for positive times. The weighted variance gives $D=t/2+O(t^2)$. Thus even exact symmetry within each chamber fails to protect a single scalar gain across the pair.

| Native experiment | Time | $\mu(X/\sqrt{24})$ | $m$ | $\mu(X)$ | $D$ |
|---|---:|---:|---:|---:|---:|
| Isolated alternating shell | 0 | .414214 | .500000 | .775991 | 0 |
| Same shell | .25 | .373588 | .411222 | .745009 | .069111 |
| Unit core [100] | 1 | .043211 | .048585 | .181167 | .007733 |
| Unit core [110] | 1 | .043247 | .048780 | .181297 | .014061 |
| Unit core [111] | 1 | .043302 | .049998 | .181493 | .010980 |
| Study 21 root, 0000 | 8.25 | .067569 | .069645 | .261995 | .009925 |
| Study 21 root, 0001 | 8.25 | .058742 | .060487 | .234148 | .008306 |

The core launches use the normalized real directions of the static child test in the balanced core lift. Here they evolve freely from zero contact population. The last two measurements keep the full tree hopping and read only the root. For 0001 the residual is about 13.6% of the excess force norm, $D/\sqrt{m^2+D^2}$. A projected three-dimensional field might discard this component. Such a projection needs its own work and compatibility tests.

## Reproduce

Run `OPENBLAS_NUM_THREADS=1 python -B law24.py`. The code evolves the native model before evaluating the oscillator response, checks the isolated two-amplitude reduction and budgets, repeats the isolated runs at a second tolerance, and verifies the full tree force at the root. Disabling the barrier on the same initial shell gives zero measured excess and a maximum local mismatch of $1/6$. With the barrier enabled all displayed runs match the local identity to within $2\times10^{-13}$.
