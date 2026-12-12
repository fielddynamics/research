# Test 50 · Orientation, cancellation and memory at reset

**Completed · Exact compression and numerical propagation**

[Task](TASK.md) · [Code](verify_cycle.py) · [Loads](loads.csv) · [Cancellations](landmarks.csv) · [3,540 trajectory rows](trajectory.csv) · [Figure](../test-51-address-memory/resets.pdf)

## Hypothesis and method

The [orientation study](https://github.com/fielddynamics/research/blob/main/research/3%20sweep%20understanding/research_notes/ORIENTATION_ROTATION_PRIOR.md) gives a real rotation with the same coupling trace as the complex phase gate of [Test 48](../test-48-mode-routing/). Does its rotation between visible and hidden components increase the mixed output at reset? Use both directions and the complete [885-transition clock](../test-47-closure-curves/).

Retain the [Test 49](../test-49-reset-symmetry/) energy convention. With $P$ the extended address projector, $W$ the symplectic Walsh transform and $T$ the rotation average, set

$$S=2P-I,\quad C=SWSW,\quad L=(2I-C-C^\top)T/3,\quad A=(C-C^\top)T.$$

Here $C$ is the prior orientation operator. Test 45 used reflections formed from $K$ after restricting the register. We verify the intersection with $K$ directly. The operator $A$ includes a factor of $\sqrt3$ relative to the prior's unit generator. Exact matrix identities give $A^\top=-A$, $A^2=-3L$, $L^2=L$ and $KL=LK=M$. Hence

$$U(\theta)=I+(\cos\theta-1)L+\frac{\sin\theta}{\sqrt3}A$$

is orthogonal. Its rotating space has rank four and lies wholly in the sector of Test 49. For the responsive mode $u$ and partner $v$ of Test 48, $Av=u$ and $\|Lv\|^2/\|v\|^2=1/3$. Only a third of the partner power participates in this particular rotation.

## Cancellation theorem for complete scalar quartets

For every tested load the verifier checks $MAy=-My$ and $\|Ly\|^2=4\|My\|^2/3$. At distinct count $h$, put $s=h/32-1$ and $\theta=\arccos s$. For orientation $d=\pm1$,

$$MU(d\theta)y=\left(s-d\sqrt{(1-s^2)/3}\right)My.$$

For nonzero initial mixed signal the zero requires $s=d/2$. The prefactor squared is bounded by $4/3$ by Cauchy–Schwarz. Thus the continuous maximum is **16.123111 keV** and the maximum on the integer discovery grid is **16.117748 keV**. The coincidence of the two coupling traces does not imply equal response curves.

| Direction | Zero at discovery | Coupling | Curve 1 steps | Curve 2 steps | Curve 3 steps |
|---|---:|---:|---:|---:|---:|
| Forward | 48 | 19 | 107 | 419–424 | 725 |
| Reverse | 16 | 15 | 16 | 352–353 | 652 |

## Reset comparison

For an actual evolving signal start from $y$ and propagate by the differences $d(\theta_t-\theta_{t-1})$ with the initial phase $\pi$. This changes the sign of the displayed projected amplitude relative to the absolute gate in the first period. A completed period acts by $I-2L$ in either direction. A **logical reset** restarts the clock while keeping the state. An **active reset** additionally applies the inverse completed rotation between periods. The two half-turns cancel in the latter protocol. Projected amplitudes at the three endpoints relative to the input are $(-1,+1,-1)$ and $(-1,-1,-1)$ respectively, prior to any final reset.

These protocols have identical squared outputs throughout. The visible contribution ends at **12.092333 keV** on every active placement. Dwell time affects the mean. Reversing orientation shifts the zero. A phase reference would be needed to discriminate the two resets, whereas a step-resolved read would distinguish the two orientations. The trajectory table stores the signed coordinate and its orthogonal rotating partner in units of the initial active amplitude.

## Summary and reproduction

The candidate orientation can transiently enhance or cancel the output. Its reset does not accumulate a larger endpoint power. This calculation concerns register coordinates. It supplies no Hamiltonian for a nucleus. Run **python test-50-orientation-cycle/verify_cycle.py** from the lab root after Tests 44–49. The script independently propagates both rotating coordinates and checks the closed form at every transition.
