# Does the Origin split fix the transmission ratio?

**Equal weighting gives 17/13. The native two-cell power ratio varies with time.** Even allowing an arbitrary common extra nonnegative power, the ratio at half a time unit is strictly below 17/13 for both interfaces and every port.

## Which objects have dimensions 17 and 13?

Apply the counting prescription in Paper 07 v7 (lines 1015 and 1065–1068) to the [Study 26 Origin](SYMMETRY26.md). Let $V$ be its four coordinates, $D$ the spatial triplet and $C$ a separate scalar copy. The spaces of general maps $V\to V$ and $V\to D$ have dimensions 16 and 12. Appending $C$ to each gives 17 and 13. This interpretation assumes unconstrained maps and an additional scalar. The scalar already inside $V$ does not supply a second independent copy. These dimensions also differ in meaning from the [signed trace 13 on 21 contrasts](NORM_AUDIT.md).

For a quadratic weight $Q=\mathrm{diag}(a,b,b,b)$ on each output column, give the additional scalar the same weight $a$ as the Origin scalar. The ratio of traces is

$$\frac{4(a+3b)+a}{12b+a}.$$

The actual coupling Gram matrix $W^T W=8I$ gives 17/13. The negative third Origin moment $-W^T(L+B)W=\mathrm{diag}(24,8,8,8)$ gives 9/5. Both respect the split. These are two local quadratic forms. A transmitted power needs a propagation experiment.

## Four unit launches and one receiver

Use the [two-cell Hamiltonian](transmission.py) with one link at unit coupling, zero detuning and zero contact strength. This also gives the linearization at zero amplitude. Launch each left Origin basis state separately. Let $K(t)$ be the right-from-left Origin block of $\exp(-itH)$. Sum the four received scalar powers into $S$ and the twelve spatial powers into $P$. With an extra common power $c\ge0$ the ratio is

$$R_c=\frac{S+P+c}{P+c}=1+\frac{S}{P+c}\le R_0.$$

The exact first nonzero block for port $p$ is

$$K(t)=\frac{it^3}{9}(-1,T_p)^T(1,T_p)+O(t^4),$$

where $T_p$ is the tetrahedral sign row in the reference model. All sixteen entries have leading power $t^6/81$. The leading amplitude matrix has **rank one**. An input orthogonal to $(1,T_p)$ has no transmission at this order. Adding $c=t^6/81$ matches one leading entry by construction.

| Interface | $R_0$ through order two | $R_{t^6/81}$ through order two | Certified $R_0$ at $t=1/2$ |
|---|---|---|---|
| Resolved | $4/3-(229/360)t^2$ | $17/13-(1541/2028)t^2$ | [1.175860596556, 1.175860596557] |
| Uniform | $4/3-(1753/4320)t^2$ | $17/13-(116549/219024)t^2$ | [1.211716278795, 1.211716278796] |

Each expansion has remainder $O(t^4)$ since powers are even. The finite-time bounds exclude the target for every common $c\ge0$ at that time. This tests a specific weak transmission observable. A prescribed static stiffness, a different collective measurement or a selected observation time would require its own derivation.

## Verification

Run `OPENBLAS_NUM_THREADS=1 python -B rank27.py`. The script takes integer powers of $36H$ at all four ports. For $M_n=(H^n)_{RL}/n!$ each entry's eighth-order power coefficient is $M_4^2-2M_3M_5$ using entrywise products. At $t=1/2$ it sums through degree 49 in exact arithmetic. Symmetry bounds the spectral norm of $H/2$ by the maximum absolute row sum 8.5. Unitarity in the integral remainder bounds each amplitude error by $\epsilon=8.5^{50}/50!<10^{-18}$. The per-entry power error is at most $\epsilon(2+\epsilon)$. The script propagates these bounds through the ratio before rounding outwards.
