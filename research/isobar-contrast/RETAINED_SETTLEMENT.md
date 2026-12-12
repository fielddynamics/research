# Four helium cells, one receiver and the 2/17 boundary

[Python verifier](verify_retained_settlement.py) · [Results](retained-settlement.json) · [Figure PDF](retained-settlement.pdf) · [Earlier energy bound](RECEIVER_ENERGY.md)

**Result.** A single coherent boundary receiving a contribution from each cell gives the observed signs for Be-8, C-12 and O-16 under one explicit interpretation of the impedance. Independent boundaries give three negative signs. Even perfect coherence supplies only 2.2% of the carbon binding increment and 10.7% of the oxygen increment. A separate inequality below rules out exact agreement at *any* overall energy scale within the specified model.

![Compact releases versus boundary coherence and the carbon to oxygen mass test](retained-settlement.png)

## 1. What does 11.8% from each cell mean?

[Coles notes, Paper XII](../../GFD_COLES_NOTES.md#L1091) call $\epsilon=(\beta_0+\beta_4)/f(0)=2/17$ a topological coupling impedance. The nearby number $1/2-\varphi^{-2}$ differs by about 0.33%. The notes do not specify a nuclear scattering matrix or a rule for adding four impedances.

**Test hypothesis.** Each isolated port sends a fraction $\epsilon$ of its squared drive into a boundary read. Let the four boundary vectors $d_i$ have $\|d_i\|^2=\epsilon$ and pairwise inner product $\epsilon\rho$ for distinct ports. The dimensionless coherence $\rho$ is an overlap of read directions. The boundary Gram matrix and the remaining receiver map $T$ satisfy

$$
D=\epsilon[(1-\rho)I+\rho\,\mathbf1\mathbf1^T],\qquad
T^TT=I-D,\qquad -1/3\le\rho\le1.
$$

For a vector of settled inputs $b$, the identity $\|Tb\|^2+\|\sum_i d_i b_i\|^2=\|b\|^2$ conserves the squared drive across the two outputs. We assign no additional energy to the diverted read. The boundary shares below concern drive, not lost mass or a dissipated percentage of binding energy.

For $n$ equal active inputs the diverted fraction is $\epsilon[1+(n-1)\rho]$. Independent directions give $2/17$ for any count. One common direction gives $n\epsilon$ because the *amplitudes* add before squaring and the input norm squared scales with $n$.

| Active cells | Shared boundary fraction | Fraction left for the receiver |
|---:|---:|---:|
| 1 | 2/17 | 15/17 |
| 2 | 4/17 | 13/17 |
| 3 | 6/17 | 11/17 |
| 4 | 8/17 | 9/17 |

The four-cell figure of **47.06%** requires equal, aligned inputs. For one shared boundary and unequal inputs the fraction is $\epsilon(\sum b_i)^2/\sum b_i^2\le n\epsilon$, with equality exactly for equal nonzero entries on the active set. This gives a concrete way for uneven filling to change the response at fixed total squared drive. Arrival order alone cannot change this statistic.

A different reading takes $\epsilon$ literally as a local **share decrement**. The unloaded value would be $1/2-2/17=13/34$, requiring drive $x=(13/34)/(21/34)=13/21$ by the odds law. This connects the two outer values of the coupling polynomial. The verifier tests this local change separately to avoid counting the same impedance twice.

## 2. Local settlement and collective feedback

The [earlier star](RECEIVER_ENERGY.md) allows inventory to move between cells. Here each incoming cell has an action $I_i=|z_i|^2$ and a scalar response $b_i\in[0,1)$ along a fixed local TetA/TetB direction. Set the drive to $x_i=xI_i$ with $x=I_i=1$ for the main test. For a Hamiltonian depending on $z_i$ only through $I_i$, the equation $i\dot z_i=(\partial E/\partial I_i)z_i$ gives $\dot I_i=0$ individually, even if the sharing changes with time. The independent phase symmetries are added assumptions. This is a retained inventory proxy. It does not derive persistent alpha identities from the Stage IX hopping Hamiltonian.

Use the [Proof 27](../../proofs/collective-tetrad-settlement/PROOF.md) cost $W(b)=-b-\ln(1-b)$. Four inputs give four local settlements and a fifth collective one, $q$, with $\|q\|<1$. At fixed inventories subtract the constant local drive energies $\sum x_i^2/2$. With inactive inputs set to zero, take

$$
E=\sum_{\rm active}[W(b_i)-x_i b_i]
 +\tfrac12\|Tb\|^2-q\cdot Tb+W(\|q\|).
$$

The receiver drive depends on $b$, so its quadratic term varies. Proof 27 uses a directional contrast space. Admitting a common mode with the same radial cost and using this particular intercell coupling are extensions. Write $P=\mathbf1\mathbf1^T/4$ and $T=\sqrt u(I-P)+\sqrt c P$, where $u,c$ are squared gains. For the boundary above,

$$u=1-\epsilon(1-\rho),\qquad c=1-\epsilon(1+3\rho).$$

Eliminating $q$ gives $q=Tb/(1+s)$ with $s=\|Tb\|$. Its minimized contribution is

$$H(s)=\tfrac12 s^2-s+\ln(1+s),\qquad H'(s)=s^2/(1+s).$$

The feedback on an active cell is $b_i/(1-b_i)=x_i-[s/(1+s)](T^TTb)_i$ at an interior solution. The local costs are strictly convex and $H$ is convex and increasing. Equal inputs on a common receiver therefore have a unique symmetric minimum. Unequal local solutions are allowed when the sharing geometry breaks that symmetry.

For $n$ equal active cells set $p_n=u+(c-u)n/4$ and $a_n=\sqrt{np_n}$. The work per cell $J_n$ and compact release $Q_n$ are

$$
J_n=\max_{0\le b<1}\{xb-W(b)-H(a_nb)/n\},\quad
\frac{b_n}{1-b_n}=x-p_nb_n\frac{a_nb_n}{1+a_nb_n},\quad
Q_n=nE_*(J_n-J_1).
$$

Use $E_*=28.295662378/J_1$ MeV, identifying the one-cell work from the unsettled reference with helium binding. This trial scale depends on the energy convention. No Be, C or O mass sets a parameter. A negative compact release puts that configuration above separation. Free separation itself has zero release. These minima do not calculate a Be-8 resonance position, width, capture process or equilibrium radius.

## 3. Numerical tests

All releases are in MeV relative to separated helium atoms. The [AME2020](https://doi.org/10.1088/1674-1137/abddaf) atomic excesses are 2424.91587, 4941.672, 0 and −4737.00217 keV in order of increasing mass.

| Assumption | Be-8 | C-12 | O-16 |
|---|---:|---:|---:|
| AME2020 | −0.09184 | 7.27475 | 14.43667 |
| Independent boundary reads | −1.18773 | −2.91174 | −4.99067 |
| **One shared boundary** | **−0.25564** | **0.16059** | **1.54392** |
| Subtract 2/17 in amplitude per coherent input | 0.30672 | 1.90763 | 5.02517 |
| Pure contrast, no common register | 0.90493 | 3.63885 | 7.47204 |
| Earlier full projected gains | −0.14392 | −0.51325 | −1.17081 |
| Earlier filtered projected gains | −0.10631 | −0.38524 | −0.88917 |
| Local drive 13/21, pure contrast | 0.91228 | 3.76946 | 7.79087 |
| Local drive 13/21, earlier full gains | −0.14937 | −0.53731 | −1.23516 |

The amplitude control uses $T=I-\epsilon\mathbf1\mathbf1^T$. The projected controls take $u,c$ from the contrast and common eigenvalues in [the earlier calculation](receiver-energy.json). That projection is at one energy. Its use as a static gain is conditional. Dropping the direct receiver term changes the earlier full-gain row to +0.59346, +1.70200 and +3.26073 MeV. That alternative binds the pair. It lies outside the theorem below.

**How coherent must the four reads be?** Along the equal-boundary family, $p_n=1-\epsilon[1+(n-1)\rho]$. Thus $J_1$ is fixed and $J_n$ increases strictly with $\rho$ for $n>1$. Oxygen crosses zero at 0.76165139 and carbon at **0.94736436**. The pair stays above threshold even at $\rho=1$. Both larger systems bind only above the carbon crossing. This is a required correlation under the hypothesis, not a measured coherence.

At fixed $u=1$ the verifier also finds compact zeroes at $c=0.41735713,0.55157969,0.63191666$ for two, three and four cells, respectively. The coherent value $9/17$ lies between the first two.


## 4. A scale-independent obstruction

**Proposition.** For nonnegative fixed gains and the full energy above, if the compact triple binds then $Q_4\ge2Q_3$. This holds for any positive common drive and energy scale.

**Proof.** If $c\ge u$, $p_n$ increases weakly with $n$. The function

$$
H(s)/s^2=\int_0^1 t\,\frac{st}{1+st}\,dt
$$

is increasing, with its continuous value at zero. Consequently $H(a_nb)/n$ is nondecreasing at fixed $b$ and no compact group has positive release.

For $0\le c\le u$ with $u>0$, put $A=a_1/a_3$, $B=a_4/a_3$. Direct substitution gives

$$A^2+B^2/2=1,\qquad 1/3\le A^2=(3u+c)/(3u+9c)\le1.$$

Also $A^3+B^3/2\le1$. Indeed $y^{3/2}+\sqrt2(1-y)^{3/2}$ is convex on $[1/3,1]$ and its endpoint values are $5/(3\sqrt3)$ and 1. For each $t\ge0$, the function $v\mapsto vt/(1+vt)$ is increasing and concave. Jensen's inequality with weights $A^2,B^2/2$ and arguments $As,Bs$ bounds the weighted mean by its value at $s$. Integrating the identity above yields

$$H(As)+\tfrac12 H(Bs)\le H(s).$$

Use the triple optimizer $b_3$ as a trial value for both $J_1$ and $J_4$ and set $s=a_3 b_3$. The identical local terms cancel to give

$$
2J_4+J_1\ge3J_3,\qquad Q_4-2Q_3=2E_*(2J_4+J_1-3J_3)\ge0.
$$

This also explains why adjusting only the identical local settlement cost fails whenever the symmetric minimizer remains valid. ∎

**Can uneven grouping escape?** Give each group its own receiver. At any fixed vector of local responses, an interpolation with nonnegative weights summing to one over partitions is an average of their energies. Its minimum cannot fall below the best pure partition. This includes continuous compression from separated cells to a shared read and asymmetric intermediate weights. If all pure partitions are accessible and the pair is unbound, a bound triple must use its common receiver. The compact quartet then beats both a triple plus a singleton and any partition into pairs or singletons. The inequality survives optimization over this family. The argument allows no extra phase-dependent interaction, deformation cost or spatial exclusion of the compact state.

The measured value is

$$
Q_4-2Q_3=2M_{\rm ex}({}^{12}\mathrm C)-M_{\rm ex}({}^{16}\mathrm O)
 -2M_{\rm ex}({}^{4}\mathrm{He})=-112.82957\ {\rm keV}.
$$

This is the energy release for $2\,{}^{12}\mathrm C\to{}^{16}\mathrm O+2\,{}^4\mathrm{He}$ with balanced electron counts. The shared-boundary model gives **+1.22275 MeV**. The wrong sign survives any positive rescaling. This excludes the specified static energy as a complete account of those masses. It leaves other interactions and the general alpha-cluster picture open.

## 5. What to measure in the underlying cell equations

For the proposed shared read, the off-diagonal of $T^TT$ must be $-2/17$ and its diagonal $15/17$. The earlier full projected kernel has **positive** off-diagonal $+0.031864$ before the attractive sign in its energy. Its common mode is stronger than its contrasts. These are different response definitions. A microscopic test should compute the boundary vectors in a loaded cell with a fixed phase convention and inventory, then evaluate their normalized cross products. The shared-boundary explanation of the signs fails if that calculation gives independent reads or coherence below the threshold. Even at perfect coherence the missing term must change the carbon–oxygen difference. Exchange or restrictions on the accessible four-cell shapes are specific candidates to test.

## Reproduce

Run the following in this directory with NumPy, SciPy and Matplotlib installed.

~~~sh
python verify_retained_settlement.py --plot
~~~

The verifier reads the prior projected gains and reference values from [the prior calculation](receiver-energy.json). It independently recomputes the mass differences, checks the boundary conservation identity at 101 coherences, tests 1,681 gain pairs, compares 104 independent local and receiver minimizations with the scalar reduction, and optimizes 40 asymmetric mixtures over all 15 partitions of four labeled cells. The numerical checks exercise the assumptions. The analytic argument establishes the continuous bound.
