# A signed torsion read and the native resonance spectrum

The \(d\) doublet and \(f\) triplet of the balanced orbital tile space have the same torsion norm under equal-weight refinement. Their contraction and fully antisymmetric part both vanish in the Euclidean label convention. This calculation identifies a connection-frame read that distinguishes them and checks whether the inherited Stage VII and Stage IX resonance operators turn that distinction into different pole sets. [Proof 30](../../../proofs/orbital-connection-refinement/)

## The connection read that distinguishes the patterns

Use the oriented orthonormal labels \(e_i\) of the Proof 30 dictionary. Write \(T^i\) for the lower-index two-form at upper slot \(i\), and let \(\star\) be the Euclidean Hodge star on that lower pair. Read the off-diagonal array

$$
B_{ij}=(\star T^i)_{ij},\qquad i\ne j,\qquad B_{ii}=0,
$$

with the first \(i\) held fixed and no summation over it. This reads the nonincident torsion slots by pairing an upper label \(i\) with the missing label \(j\). In fact, the oriented nonincident slot \(e_i\otimes(e_k\wedge e_l)\), where \((i,j,k,l)\) is even, maps to the \(ij\) entry with positive sign. The incident slots have zero read. Equal-weight refinement therefore gives \(B_{ij}=x_{ij}/2\) on off-diagonal coarse pairs.

The \(d\)-type modes have \(B^{\mathsf T}=B\), and the \(f\)-type modes have \(B^{\mathsf T}=-B\). Thus a signed quadratic observable on the connection slots is

$$
\mathcal I(T)=\langle B,B^{\mathsf T}\rangle
=\sum_{i\ne j}\overline{B_{ij}}B_{ji}.
$$

For a unit coarse orbital mode this gives \(+1/4\) for \(d\) and \(-1/4\) for \(f\). For any normalized proper-rotation-equivariant parent-local refinement the corresponding values are \(+|\gamma|^2\) and \(-|\gamma|^2\), where \(\gamma\) is the off-diagonal parent's central-child coefficient. The reader is expressed in the labelled tetrahedral frame. The same transpose commutes with the induced conjugation action on \(B\), including the common orientation sign on an odd relabeling.

This read is distinct from lower-pair Hodge chirality. The star maps these nonincident slots to incident slots, orthogonal to the original ones. Thus the self-dual and anti-self-dual projections each carry half of the torsion norm for both angular families. Under equal weights each contributes \(1/8\) of the coarse norm. The symmetry of the upper/missing-label array distinguishes the two patterns where total torsion norm, trace, axial part and Hodge weight give no difference.

## The native Stage VII resonance distinguishes phases

In the balanced angular space \(D\) of either chamber, the inherited Stage VII local generator is \(I\). Its registered cross operator is \(-\tau_D/2\) with \(\tau_D=+1\) on the \(d\) doublet and \(-1\) on the \(f\) triplet. Let \(g\) be the scalar gain supplied by the winding background, \(X\) the swap of the chamber labels and \(\omega_{\mathrm w}\) the winding background frequency. On \(D_A\oplus D_B\) the rotating-frame generator is

$$
H_{\mathrm{rot}}=(1-\omega_{\mathrm w})I
-\frac{g}{2}\,X\otimes\tau_D .
$$

The rank-one term from linearizing the gain is orthogonal to this subspace for the native circular background: \(H_0\) and \(V\) preserve the balanced space, and \(V p_{\mathrm w}\) is orthogonal to it. Thus the restriction applies to the full real-linear perturbation problem. [Native winding response](NATIVE_CORE_RESPONSE.md)

For a chamber-parity eigenvalue \(p=\pm1\) and a pair sign \(\sigma=\pm1\), the pole is \(1-\omega_{\mathrm w}-p\sigma g/2\). At one fixed chamber parity the two families differ by \(p g\), with \(E_f-E_d=p g\). Across both chamber parities the pole sets are **identical**, since \(\sigma\mapsto-\sigma\) only exchanges the parities. At the inherited branch \(g=1,\omega_{\mathrm w}=1.1\):

| Sector | Even chamber parity | Odd chamber parity |
| --- | ---: | ---: |
| \(d\) | \(-0.6\) | \(+0.4\) |
| \(f\) | \(+0.4\) | \(-0.6\) |

The diagonal chamber resolvent is also independent of \(\sigma\). For \(z=\nu-(1-\omega_{\mathrm w})\), its same-chamber entry is \(z/(z^2-g^2/4)\); its cross-chamber entry is \(-\sigma g/[2(z^2-g^2/4)]\). The two angular sectors therefore have the same same-chamber poles and residues, and the cross-chamber read differs by a sign. A further selection rule fixing the same chamber parity in both sectors would make the fixed-parity comparison relevant to energy selection.

The signed torsion read \(\mathcal I\) distinguishes the two families on a **single chamber**. The native generator uses that sign multiplied by chamber swap. Its projection onto an uncoupled single-chamber term proportional to \(\tau_D\) is zero. For example, a separate quadratic energy term \(\eta\mathcal I\) on normalized coarse modes would produce a \(d\)-minus-\(f\) shift of \(\eta/2\) for equal weights. This gives a specific operator coefficient to look for in a derived action. The native Stage VII model supplies no such shift.

The distinction survives finite-amplitude scalar feedback. Select one normalized \(d\) polarization and one normalized \(f\) polarization, swap them in both chambers, and also reverse their TetB signs. This isometry commutes with \(H_0\) and \(V\), preserving the gain read. The verifier compares the corresponding full nonlinear trajectories for a probe initially present in both chambers, with nonzero additional overlap.

## Additional native controls

The original Stage IX central port alone gives only the unsplit local pole \(1\) on these modes. Restoring Stage IX's inherited direct cross-tile bonds gives poles \(0,2\) in both sectors, with the same parity reversal. The matched-face lattice offers an independent no-fit check at zero Bloch wave vector. The rank-one filtered port sees zero on the balanced outer rows. The full Flower port has outer block \(2(J_3-I_3)/9\), which acts by \(-2/9\) on a row of sum zero. The intercell hopping adds the common magnitude \(2/9\) in both angular sectors. The projected site graph is a path with edge magnitudes \(1,2/9,1\), and the differing signs of the two local bonds can be removed by rephasing the sites.

| Inherited operator | Poles in each angular family |
| --- | --- |
| Stage IX central port only | \(1,1\) |
| Stage IX complete local cell | \(0,2\) |
| Zone-centre filtered Flower lattice | \(0,0,2,2\) |
| Zone-centre full Flower lattice | \(1\pm(\sqrt{82}\pm1)/9\), both signs independent |

The zone-centre result describes the inherited spatial matched-face lattice at that wave vector. Its hopping is a separate control from the nonspatial local resonance. [Native Bloch matrices](https://github.com/fielddynamics/research/blob/main/research/distributed-vortex-recruitment/research/gfd-hydrogen-recruitment/native_cell.py)

## Reproduction

With NumPy, SciPy and SymPy installed, run

~~~sh
python verify_torsion_resonance.py
~~~

The code checks the exact connection-slot operators and native symmetry. It then evaluates full Stage VII resolvents, finite-differences the 33-amplitude vector field at five existing gains and two winding orientations, compares two finite-amplitude trajectories, and diagonalizes the inherited Stage IX local and zone-centre controls. All gains and frequencies are in the native model's units. The [directional-throat result](DIRECTIONAL_THROAT.md) obtains a genuine lower-branch centroid difference by adding a directional contact that is absent from these native controls.
