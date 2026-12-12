# What the 21 invariant contrasts can store

The [shared-gate analysis](isotope-benchmark/SHARED_GATE.md) identifies 300 mixed differences that the projected fields cannot change and tests a charge correction and a pair bonus.

The [isotope benchmark](isotope-benchmark/) tests the pair response against 2,548 AME2020 bindings and shows why a positive penalty worsens the average error across 551 neutron gaps.

The [delta polynomial](DELTA_POLYNOMIAL.md) counts new cycles at every addition and recovers the filtered resonance weights using only the local response and graph incidence.

The [recursive quartet network](RECURSIVE_QUARTETS.md) derives the 21 invariant loop modes, tests which polarizations drive them and compares 128 spectra with shell positions.

The [packing and resonance test](PACKING_RESONANCE.md) compares seven shell closures with recursive tetrahedral counts and follows four circular inputs through all 144 internal coordinates.

The [six-link calculation](TETRAHEDRAL_DRIVE.md) tests when four synchronized rotations cancel at the center and checks whether their pair interactions can also bind carbon.

The [four-vortex impedance calculation](VORTEX_IMPEDANCE.md) derives the circular transfer, a phase reversal that swaps two local responses, and the maximum binding available through passive redistribution.

The [local and shared settlement test](RETAINED_SETTLEMENT.md) derives a binding inequality for four cells with conserved inventories and tests it against the carbon and oxygen mass difference.

The [receiver energy bound](RECEIVER_ENERGY.md) derives the interaction between four incoming cells, tests Gaussian overlaps at fixed size and compares the available binding with Be-8, C-12 and O-16.

The [four incoming cells calculation](FOUR_READS.md) tests which inputs one receiver can distinguish and how changing geometry versus arrival order affects a four-alpha kinetic energy term.

The [nuclear loading test](LOADING_SCALE.md) derives the pulse energy and tests conversions from the Paper XIII walk against seven shell counts and 551 AME2020 neutron gaps.

The [subgate pulse and stability test](GATE_PULSES.md) derives when the three subgates pulse together, measures growth of disturbances in the other chamber and compares the onset laws in Stages VII and IX.

The [nested gate calculation](NESTED_GATES.md) treats the entire fourth face as a gate. It derives its response to the three local subgates and finds the unique initial pattern on three faces that keeps the fourth faces empty in Stage IX.

The [three-arm resonance test](ARM_RESONANCE.md) checks all eight minimum paths and all 384 one-tile extensions in a two-chamber refinement. It separates center excitation from confinement to a path.

The [unfolded tetrahedron](UNFOLDED_FILL.md) gives a synchronized three-face filling rule and a conditional 16-tile minimum for connecting the three edges of a 64-tile fourth face to its center.

The [three-face balance and decay test](TIME_FACE.md) separates directional loss from flow through the Origin. It compares the sector boundary at 192 with changes in alpha-decay energy across five isotope chains at neutron number 126.

The [oxygen-16 configuration calculation](OXYGEN_CONFIGURATION.md) asks what four alpha clusters can form without assigning an arrival order. It proves a fixed-radius overlap maximum within a Gaussian model and checks the projected states numerically.

The [chamber reduction and gate sequence calculation](CHAMBER_REDUCTION.md) splits the nonlinear dynamics into blocks of size three or smaller and compares every order of twelve weak pulses. It separates what follows from the fill counts from what depends on the earlier pulse phases.

The [bottom-to-top calculation](AXIAL_READ.md) follows an incomplete lower face through the shared Origin and the two rings of intermediate face centers. It tests when a gate vacancy reverses the response to the order of loading.

The [circulating face calculation](CIRCULATING_FACE.md) finds an exact three-side response in Stage VII. A pulse on one side initially increases one neighbor and decreases the other. Reversing circulation reverses the selection.

The [three-side competition test](SIDE_COMPETITION.md) uses the Stage VII dynamics to distinguish the cost of loading a neighbor from the direction of flow after a pulse. It also tests a conditional static face correction on the 456 neutron gaps.

The [three-sweep calculation](THREE_SWEEPS.md) scores each grade on 456 neutron gaps. It derives a four-child cancellation, a three-entry rotation pattern and a ceiling on the Sn–Te contrast for any fixed normalized positive quadratic response.

The [odd-proton test](PAIR_RESPONSE.md) checks what happens halfway through each pair. Seven of eight steps after tin and lead exceed the limit for opposite pulses in one four-child block. The same calculation gives a sign test for the U-218 extrapolation.

The [cross-element walk comparison](WALK_TRANSFER.md) tests whether adding proton pairs after Sn-132 and Pb-208 changes the neutron gap in the same way. It includes a calculation with both target elements withheld and an extrapolation to U-218.

The [full Stage VII calculation](PARITY_RESPONSE.md) finds an exact frequency match and a family of minimum-energy states with different chamber imbalances. It measures the cost of moving central occupation at fixed imbalance and gives a half-period exchange test for any proposed conserved charge.

The proposed isobar correction gives a concrete test for the charge-storage problem. In the four-carrier Stage VII reduction, a charge displacement changes the **central versus lateral tile population**. That direction survives the full projector and belongs to grade two. The grade-one truncation discards it. The projector supplies a measurable direction. The energy coefficient and its physical sign still need a microscopic derivation.

The nuclear application also has an order-independent limitation. Under the proposed signed binary remainder rule, even an optimal choice of address sequence cannot reproduce the measured tin–tellurium contrast at the stated normalization. Both results use the same projector. [Proof 23, address geometry](../../proofs/recursive-triforce-closure/) · [Proof 26, Theorems 5–6](../../proofs/recursive-field-closure-response/PROOF_26.md) · [Proof 28, experimental sample](../../proofs/isobar-error-floor/)

## The projector and its normalization

Use the 64 addresses \((i,j,k)\) of a face, primary tile and secondary tile. Let \(R\) rotate the three nonzero digit labels simultaneously. Averaging a vector on each orbit and removing its mean gives

$$
P=\frac{I+R+R^2}{3}-\frac{\mathbf1\mathbf1^\top}{64}
=\frac{XX^\top}{192}.
$$

There are 22 invariant directions including the mean and 21 invariant contrasts. The columns of \(X\) are three-character Walsh sums. Since \(X^\top X=192I\), a one-column truncation contributes \((c_1^\top b)^2/192\) to the squared projection norm. Using the raw square increases that term by 192. The separate factor \(192\cdot21\) in the proposed residual is a modeling choice.

## The charge displacement occupies grade two

Use the two orthogonal polarization pairs \(A,B,V,U\) of the [resonant rotor calculation](../electron-configurations/resonant-face-pairs/RESONANT_ROTOR_CANDIDATE.md). Identify each inner amplitude with its central primary tile and each outer amplitude with its lateral primary tile. The field read tested here is the **change** in signed occupation \(b=\Delta(n_{\rm TetB}-n_{\rm TetA})\) relative to the quadrature state at zero imbalance. Begin with equal shares on the four children of every primary tile. This is a conditional read of the existing coarse amplitudes. The graph has no independent secondary amplitudes.

Define \(w_{ijk}=4\mathbf1_{i=j}-1\). It is independent of \(k\), has zero sum on every face and is fixed by every common tetrahedral permutation. Hence \(Pw=w\), \(\|w\|^2=192\), and \(w\) lies entirely in grade two. For any signed change of total \(Q\) and central-primary change \(I_c\),

$$
w^\top Pb=4I_c-Q,\qquad
\|Pb\|^2\ \ge\ \frac{(4I_c-Q)^2}{192}.
$$

This inequality survives all redistributions among secondary children that preserve the primary totals. It also survives arbitrary phase interference that preserves \(I_c,Q\).

The native low carrier is the lower eigenstate of the row-uniform outer and inner block with diagonal entries \(-2,-9.9\) and coupling \(-2\sqrt3\). Its inner probability is \(f=(1+79/\sqrt{11041})/2\). The high carrier has zero inner probability. At fixed \(M=n_A+n_B\) and \(R_{\rm occ}=n_V+n_U\), changing \(Q=n_B+n_U-n_A-n_V\) transfers \(Q/2\) from low to high. Orthogonality of the two polarizations on the inner sites implies \(I_c=fQ/2\), even for coherent superpositions.

The lower bound is attained with equal child shares and \(A,B\) real, \(V\) imaginary and \(U\) of opposite imaginary phase. These phases also minimize the original resonant energy at fixed occupations. The threefold average of each coordinate-axis carrier intensity is constant separately on central and lateral tiles, as the rotation cycles the three axes. Thus

$$
Pb=Q\frac{2f-1}{192}w,\qquad
\frac{\|Pb\|^2}{Q^2}=
\frac{79^2}{192\cdot11041}=0.002944045678\ldots .
$$

The squared projection is independent of how the two pairs share the charge on this minimizing branch. The verifier checks the equality against the inherited eigenvectors and the lower bound on 1,024 coherent and child-allocation cases.

## Conditional energy threshold after relaxation

For unequal pair occupations and \(|Q|<|M-R_{\rm occ}|\), the leading averaged resonance has relaxed energy \(\Gamma[(M-R_{\rm occ})^2-Q^2]/4\) with \(\Gamma=14.98719105\). Add a trial field cost \(+C\|Pb\|^2\), \(C\ge0\), in the **same native units**. The two minima are compatible, so re-minimizing at fixed \(Q\) gives

$$
E_{\rm rel}''(0)=-\frac{\Gamma}{2}
+2C\frac{79^2}{192\cdot11041}.
$$

The sign changes at \(C=1272.669711\) for this normalization. This value is a threshold, not a measured or independently supplied stiffness. The verifier minimizes the combined energy for three occupation ratios and four trial costs. The calculation is confined to the averaged four-carrier sector. The physical sign of a field-energy term requires a separate argument because the attached nuclear residual adds to binding energy.

There is a second test if more modes can move occupation between central and lateral primary tiles. Write \(a=f/2-1/4\), let \(\eta\) be an extra central transfer at fixed \(Q\), and suppose it costs \(k\eta^2/2\). For a redistribution that saturates the projection bound, minimizing

$$
\frac{k}{2}\eta^2+\frac{C}{12}(aQ+\eta)^2
$$

adds curvature \(a^2/(1/k+6/C)\). Free redistribution can screen the entire cost. In this extended model, even arbitrarily large \(C\) requires \(k>212.111618\) for a sign change at finite \(C\). Measuring the energy cost of central-to-lateral transfer at fixed total occupation would test whether this mechanism survives further relaxation. Neither stiffness was fitted to helium.

## Nuclear test with the bulk envelope eliminated

The [post-alpha benchmark](ALPHA_ISOBARS.md) tests all 12,262 same-mass pairs in the extended sample. It gives a sharp bound for the proposed excess walk and isolates the mass-132 signal using steps of two protons and two neutrons.

For the numerical convention in *An Isobar Residual from the Ordinary-Sector Contrast of the Recursive Field Closure Read*, take the signed binary difference of the two remainder occupancies, each on the same 64-address ledger. With \(z=Z\bmod64,\ n=N\bmod64\), let \(b=u_z-v_n\). Use the attached coefficient

$$
h=D A\|Pb\|^2,\qquad D=\frac{\sqrt5-2}{2}\frac{17^2}{13\cdot192\cdot21}.
$$

The formula is dimensionless as written. To reproduce the note's 0.15 MeV result the numerical value of \(h\) is read in MeV. No additional energy multiplier is used. With sequential filling, the sign and size of the tin–tellurium test follow directly from the bundled AME2020 mass excesses. The two rows are different observables.

| Contrast at \(A=132\) | AME2020 (MeV) | Sequential correction (MeV) |
| --- | ---: | ---: |
| \(B({}^{132}\mathrm{Te})-B({}^{132}\mathrm{Sn})\) | 7.076949 | 0.150333 |
| \(\Delta_{2n}({}^{132}\mathrm{Sn})-\Delta_{2n}({}^{132}\mathrm{Te})\) | 6.037450 | −0.226692 |

Here \(\Delta_{2n}(Z,N)=2B(Z,N)-B(Z,N-2)-B(Z,N+2)\). The common mass-only envelope cancels in both contrasts.

### An upper bound for any two binary packings

The maximum number of unequal bits in the two vectors is \(\min(z+n,128-z-n)\). The mean component has squared norm \((z-n)^2/64\). Orthogonal projection therefore yields

$$
0\le h\le DA\left[\min(z+n,128-z-n)-\frac{(z-n)^2}{64}\right].
$$

Even allowing proton and neutron placements to vary independently, the positive Te-minus-Sn binding contrast cannot exceed the Te upper bound **3.414697 MeV**. For two prefixes of the same ordering, the unequal bit count is \(|z-n|\) and the upper bound drops to **1.352993 MeV**. These limits concern the stated binary remainder mapping, coefficient and energy convention. A larger physical scale or a different ledger would define a different model.

### A sharper bound on the neutron-gap contrast for a common walk

At the six nuclides used here \(z>n\). Under a common nested prefix order the difference is a binary interval of size \(d=z-n\). If \(m\) of the 21 three-address orbits contain both occupied and empty addresses, each such orbit loses exactly \(2/3\) in squared norm on averaging. The singleton loses nothing. Thus

$$
\|Pb\|^2=d-d^2/64-2m/3.
$$

Changing \(N\) by two flips two bits without rollover, so the change of \(m\) has magnitude at most two. In a neutron gap the contribution from \(m\) has magnitude at most \(8AD/3\). The difference of the two neutron gaps is therefore within \(16AD/3\) of the result from \(DA(d-d^2/64)\) alone. This gives **[−0.457506, 0.458807] MeV** for every common nested ordering. The experimental 6.037450 MeV lies outside this interval. The script additionally checks 256 fixed-seed shuffled walks.

## How much can the correction improve the error floor?

For a fixed correction, subtract \(h\) from each measured binding and apply the median bound of Proof 28 to each isobar group. For neutron gaps subtract its second difference. These are best attainable errors for a freely chosen common offset at each mass number. They do not score a particular Paper XIII bulk envelope. The input is the 2,081-nuclide common sample through \(A=208\) and its 456 eligible even-even centers.

| Correction | Total binding MAE floor (MeV) | Neutron-gap MAE floor (MeV) |
| --- | ---: | ---: |
| None | 9.640004 | 0.513333 |
| Sequential grade one, normalized | 9.612894 | 0.517337 |
| Sequential full projection | 9.604019 | 0.521098 |

For an arbitrary walk, relax each correction independently to its allowed interval \([0,U_i]\). The resulting minimum of the sum of distances from a common \(g(A)\) to \([B_i-U_i,B_i]\) is attained at a median of all interval endpoints. This follows from twice the distance being the sum of the two absolute endpoint distances minus the interval length. Even this optimistic relaxation gives an MAE lower bound of **9.147944 MeV** for a common nested walk and **8.533842 MeV** for independent binary packings. Reordering alone has limited leverage at the proposed scale.

## Reproduction

From the repository root, with NumPy, SciPy and SymPy installed, run

~~~sh
OPENBLAS_NUM_THREADS=1 python research/isobar-contrast/verify_contrast.py
~~~

The script uses [the Proof 28 sample and constants](../../proofs/isobar-error-floor/data/SOURCES.md) and [the inherited resonance basis](../electron-configurations/resonant-face-pairs/verify_resonant_rotor_candidate.py). All calculations run locally.
