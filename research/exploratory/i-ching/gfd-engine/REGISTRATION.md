# What crosses the parent boundary?

**The power and energy assigned to any prefix can be summed exactly. A parent amplitude loses both, and even both scalar records together cannot predict what the parent feels next.** The distinction matters for any proposed gravitational source.

## Three prefix reductions

Use one resolved cell with zero depth penalty. Within each chamber, write the 64 tiles in physical order $(f,c,u)$. The [six-line read](UNIFICATION.md) gives the third word digit $k=f\oplus c\oplus u$. For block size $n=1,4,16,64$, sum over contiguous groups of $n$ tiles, leaving the four origin coordinates separate. Thus the retained spatial records per chamber number 64, 16, 4 and 1. No new Hamiltonian for deeper scales is assumed.

For group $B$, the normalized amplitude is $a_B=\sum_{i\in B}z_i/\sqrt n$. Its lift $P_n z$ places the group mean on each member. The four-child combination uses the first Walsh row. Applying the other three rows captures the differences. At each step

$$
Q_B=\sum_{i\in B}|z_i|^2=|a_B|^2+\sum_{i\in B}|z_i-a_B/\sqrt n|^2.
$$

This is an exact positive power decomposition. For the linear energy, let $v=P_n z$, $w=z-v$ and write

$$
E=z^\dagger H z=v^\dagger Hv+w^\dagger Hw+2\operatorname{Re}(v^\dagger Hw).
$$

The cross term does not generally vanish. The following entries are retained power and the energy of the lifted mean field, both evaluated with the original matrix at zero contact.

| Launch | 64 | 16 | 4 | 1 |
|---|---:|---:|---:|---:|
| Either TIME vortex or either normalized real standing component | 1, 1.41348 | 0.80964, 1.61928 | 0, 0 | 0, 0 |
| Hidden loop eigenmode | 1, 5 | 0, 0 | 0, 0 | 0, 0 |
| Signed exchange, standard power | 6, 18 | 0, 0 | 0, 0 | 0, 0 |
| Single real word 102 | 1, 1 | 1/4, 0 | 1/16, −3/32 | 1/64, −3/64 |

For the vortex, the lifted energy at 16 exceeds the original energy. An energy difference at this scale cannot simply be interpreted as a positive rest mass. For word 102 the negative entries also illustrate the energy convention of the graph.

## A local energy account and its continuity law

Use the real symmetric matrix $H$ and the [engine contact energy](STATIONARY.md). Write $q_i=|z_i|^2$, $h=Hz$, $d_i=gr/(1-r)$ at a contact and zero elsewhere, $v_i=h_i+d_i z_i=i\dot z_i$. Split each contact's energy $4gF(r)$ equally between its two endpoints. One additive assignment is

$$
\epsilon_i=\operatorname{Re}(\bar z_i h_i)+2gF(r),\qquad
F(r)=-\log(1-r)-r-r^2/2,
$$

with the last term omitted off contacts. This shares each hopping term equally between its ends. The total is the native energy. Local assignments are conventional, and a shift $H\mapsto H+\lambda I$ adds $\lambda q_i$ with no change to the ray motion.

The outward power and energy currents on the graph are

$$
J_{ij}=-2H_{ij}\operatorname{Im}(\bar z_i z_j),\qquad
K_{ij}=-H_{ij}\operatorname{Im}(\bar v_i z_j+\bar z_i v_j).
$$

On a contact $(i,j)$, **add** $d_i(\dot q_i-\dot q_j)/2$ to $K_{ij}$ and the opposite correction to $K_{ji}$, including when $H_{ij}=0$. Indeed the assigned contact derivative at each end is $d_i(\dot q_i+\dot q_j)/2$ because $r^2=(q_i+q_j)/2$. Differentiating the hopping contribution gives $-\frac12d_i\dot q_i+\operatorname{Im}(\bar z_i(Hv)_i)$. Combining them yields

$$
\dot q_i=-\sum_j J_{ij},\qquad \dot\epsilon_i=-\sum_j K_{ij}.
$$

Both currents are antisymmetric, so internal terms cancel at every prefix. Summing each child record registers exactly the parent total. A stationary linear eigenstate of energy per power $\lambda$ has $\epsilon_i=\lambda q_i$ and $K_{ij}=\lambda J_{ij}$. The vortex therefore carries a persistent energy current in this convention, while its local energy is stationary. Its conjugate carries the opposite current with identical site energies.

## Can the parent detect hidden energy?

The [Yang Hui sign](QUOTIENT.md) $\chi$ on the 24 distinct-digit words sums to zero on every group of four. At fixed $f,c$, the two nonzero completions, when present, differ by a transposition. For $z_\pm=(\chi,\pm i\chi,0)/\sqrt{48}$ all coarser amplitudes vanish. The powers and assigned energies coincide site by site. Yet chamber A gains power at rate $\mp2$ at the initial instant. This signed plane remains closed even with the isolated optional contact term because each contact in a chamber has a common radius. The hidden motion by itself creates no coarse amplitude.

A different test gives the parent a background. Start with a real amplitude $t=1/4$ on indices 4 through 7 and 52 through 55 in chamber A, add the imaginary component $\pm i h\chi$ there across the entire chamber with $h=1/4$, and leave everything else empty. The conjugate pair agrees in all initial parent amplitudes, site powers and site energies. At $g=0$ the parent histories agree forever by linearity and invariance of the signed plane.

At positive $g$, one occupied signed tile of parent $(0,1)$ contacts another tile on the background, while the other contacts a tile outside it. Write $d(r)=gr/(1-r)$. The derivative of the **retained** parent power at the start is

$$
\frac{d}{dt}|a_{(0,1)}|^2
=\pm 2th\chi_6\left[d(\sqrt{h^2+t^2})-d(\sqrt{h^2+t^2/2})\right].
$$

The linear contribution from $\chi$ sums to zero. The two contact contributions have opposite signs with $\chi_6=-1$. At $g=1$ the slopes are **−0.01320115 and +0.01320115**. Thus hidden phase can become visible through the optional interaction. A scalar source determined solely from these initially identical energy and power records cannot reproduce both responses.

Run `python -B registration.py` for independent matrix and contact calculations, grouped continuity tests, the projection table and a central difference check in the live engine. The recursion here is an accounting identity on the existing tiles. An exterior field equation sourcing gravity from any of these records would require an additional dynamical argument.
