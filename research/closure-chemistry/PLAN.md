# Closure chemistry: brainstorm and task list

*Companion to the [README](README.md). Status: exploratory [E]. Written after reading Proofs 26, 31 and 32, the [AQUAL consolidation](../aqual/), the [shell-closure lab](../../nuclear/shell-closure-lab/SHELL_ENERGIES.md) and the [atomic-properties](../atomic-properties/) and [electron-configurations](../electron-configurations/) folders.*

---

## 1. Where the existing work stops

| Source | What it gives | Where it stops |
|---|---|---|
| Proof 26 | A reversible three-sweep read on 64 addresses; invariant grades 1, 4, 16; a completed block keeps its inventory and loses its contrast | No energy scale; the grades are not tied to atomic or nuclear states |
| Proof 31 | A fixed Hamiltonian that performs the four-point read at one time | The links and the clock are designed, not derived |
| Proof 32 | Any correction built from shell loads is blind to the direction of a step | Names the missing direction without supplying it |
| AQUAL research | The energy $F$, the bound branch $F_1$, the settlement cost, the dual laws | Applied to gravity; its use for electrons is untested beyond two screening rules |
| Atomic folders | Capacities $2(2l+1)$, 76 of 83 configurations, two pre-registered screening tests | Screening taken from Clementi; the bound rule failed; no rule for energies |

A chemistry model needs four things from these: states, an occupation law, a clock, and a rule for what a closed shell shows. The brainstorm is organised by that list.

---

## 2. Brainstorm

Each idea is marked **tested** (in this folder), **open**, or **parked**.

### States (READ)

1. **The read is hybridisation.** $H_4/2$ is the $sp^3$ matrix. Bond directions are a read of the $s$ and $p$ modes. *Tested, D2.*
2. **The read is Grover's diffusion.** Four is the one size at which a single read locates a marked corner with certainty. A new uniqueness statement for $K=4$. *Tested, D7–D8.*
3. **The read is a Hurwitz unit.** $\omega=(1+i+j+k)/2$ is the read by left multiplication and the label turn by conjugation. The read is a square root of the turn in the spinor sense: $\omega^3=-1$. *Tested, D12–D18.*
4. **One space, three ladders.** Oscillator, Coulomb and $n+l$ closures are symmetric, harmonic and odd-degree polynomial spaces on $V$. *Tested, C1–C8.*
5. **The Coulomb shell sits in the Christoffel sector.** $(\tfrac32,\tfrac32)$ occurs in the 40 and not in the 24. *Tested, C9–C11.*
6. **Grades as shells.** The invariant grades 1, 4, 16 equal $n^2$ at $n=1,2,4$, and the radial model of Test 83 uses radii 1, 2, 4, 8. *Closed: a count only. The grades are $1$, $V$, $V\otimes V$ (K1–K5).*
7. **Chirality as the second root.** A labelled tetrahedron and its mirror image differ by an odd permutation, and the sign representation occurs only in the torsion sector (torsion proof). An enantiomer pair would then be the chemical image of TetA and TetB. *Parked: the torsion proof states that spatial parity is not a leg permutation, so this is an analogy until that gap closes.*

### Occupation and energy (SETTLE)

8. **A depth tower.** The bound law is the first iterate of a nesting map whose fixed point is the one-directional law. Intermediate depths are new laws. *Tested, A1–A16.*
9. **Fill is the share.** A subshell is a finite-capacity channel. Its fill fraction obeys the same function of particles per hole that $\mu$ obeys of $g/a_0$. *Tested as algebra, B1–B7.*
10. **Loads are a second cumulant.** Proof 32's obstruction says the even cumulants cannot see direction. The odd cumulants can. *Tested, B10–B13.*
11. **Screening by depth.** A core is a completed block and acts one way. Electrons of one shell act on each other both ways. *Tested post hoc, E4–E9: a band of depths improves on both earlier rules; helium's $5/16$ is out of reach.*
12. **Electronegativity is the share difference.** The reflection-odd descriptor in the data is $\sigma$, not the odds. *Tested post hoc, E10–E11.*
13. **Hardness is the load.** *Tested, E12: false.*
14. **The work potential as a shell energy.** $E(k)=C\,\varepsilon\,W_d(k/C)$ would give ionisation energies from one scale $\varepsilon$ per shell. *Open: needs the scale first. See N6.*

### Clock and scale

15. **The $s$–$p$ splitting is the read clock.** Pure Coulomb gives no read. Screening starts the clock. *Tested as algebra, D9–D11. Open against data, N3.*
16. **Closure-cycle time.** Counting time at the closure rate $c/r$ is Sundman's transformation, under which the atom is an oscillator on $V$. *Tested as algebra, G1–G5. The reading is open.*
17. **The atom is drainless.** The pointwise law would destroy the Rydberg series. *Tested, H1–H4.*
18. **$\alpha^2$ and the grades.** Hydrogen's levels are $\tfrac12\alpha^2 m_ec^2/n^2$, two factors of $\alpha$, where Proof 26's conditional response has 21. *Parked: Proof 26's gain $|t|^2=\alpha$ is an underived premise, and nothing here should be fitted to it.*

### What a closed shell shows (REGISTER)

19. **Unsöld is the pointer rule.** A closed shell shows a count and no shape. *Tested, F1–F4.*
20. **Coulson's relation is the constitutive law's Möbius map.** $s$-character $=\mu(-\cos\theta)$. *Tested, D3–D6.*
21. **Valence as contrast.** The nested loads of B8 give a contrast at each of three scales. The valence of an atom would be the contrast its open shell presents. *Open, N7.*
22. **The octet and the 18-electron rule.** $8=2\dim V$ and $18=2\dim\mathcal H_2(V)$, the $n=2$ and $n=3$ Coulomb shells. *Parked: counts with several readings.*
23. **Bonds as overlapping closures.** Rule 13 says closures overlap and ownership is single-valued. A shared pair would be one inventory registered in two closures. *Partly done: the bond in share variables, L1–L4. A two-centre closure is still open, N8.*
24. **Ring currents.** The vortex proof gives three vortices and three antivortices per axis. Hückel's $4n+2$ rule counts filled ring modes. *Partly done: ring closure and the ring operator, N9–N14 of Section N. Task N9 remains for the vortex proof's states.*

---

## 3. Task list

### Done in this folder

| ID | Task | Result | Checks |
|---|---|---|---|
| T1 | Compare the two work potentials term by term | Bound is the cubic truncation; depth tower and nesting map | A1–A11 |
| T2 | Limits, monotonicity and exchange defect of every depth | Deep field shared; tail exponent $d/(d+1)$; exchange only at the fixed point | A12–A16 |
| T3 | Statistical form of the law and of $F$ | Cumulant tower; Boltzmann minus Fermi | B1–B5 |
| T4 | Walsh contrast of an occupancy | $A(64-A)$; nested loads by grade | B6–B9 |
| T5 | Restate Proof 32 in that language | Loads are $L\kappa_2$; only the reflection-odd part sees direction | B10–B13 |
| T6 | Shell ladders on $V$ and $SO(4)$ content of 40 + 24 | Three ladders; $(\tfrac32,\tfrac32)$ in the 40 only | C1–C11 |
| T7 | Identify the four-point read | Hybrids, Coulson, Grover, Hurwitz, Hopf | D1–D22 |
| T8 | Screening by depth on the existing harness | Depths 5–12 beat the one-directional rule on both sets; helium fails | E1–E9 |
| T9 | Which fill descriptor tracks electronegativity and hardness | $\sigma$ for the first; none for the second | E10–E12 |
| T10 | Completed block against Unsöld | Same statement in two spaces | F1–F4 |
| T11 | Coulomb problem on $V$ | Oscillator in Sundman time; Hadamard point of the KS matrix | G1–G5 |
| T12 | Pointwise law inside an atom | Breaks the Rydberg scaling | H1–H4 |

| T13 | Pair energy and screening of two Slater shells | A race of two clocks; Catalan polynomial in the share variance; helium's 5/16 as a count | I1–I12 |
| T14 | Relation between the two laws by iteration | Bound law is the continued fraction of the one-directional law; Fibonacci ratios at $x=1$ | J1–J8 |
| T15 | Are the grades shells? (was N4) | No. Grades are $1$, $V$, $V\otimes V$; the $n=4$ match is a count | K1–K5 |
| T16 | Bond-orbital model in share variables | Minority share is the Catalan series; hybrid coupling is the read clock's link | L1–L4 |
| T17 | Proof 32's direction test (was N5) | Third-cumulant term passes the test; interpolation only | M1–M4 |
| T18 | The sixfold study's exact part, rebuilt | Agrees; pair map is a Patterson function; $K$ reads ring harmonics $\pm2$ and the bivector triple | N1–N18 |
| T19 | Screening rules with no fitted number | Helium exact; unnoded outer orbitals within 1.4%; nodeless race and second tower fail | E13–E19 |
| T20 | The follow-on note's claims, one by one | Operator algebra confirmed; three statements corrected; the sextic is not a GFD potential | O1–O11, P1–P8 |
| T21 | What the tensor is on the register | The unique sign vector of $S_4$; witness of Proof 23's obstruction; in Proof 26's top invariant grade | Q1–Q10 |
| T22 | What $K$ and its dual are in chemistry (was R4) | $K-\tilde K=iL$, the ring current; T–P equivalence; pairing theorem; Walsh pairs as bonds | R1–R7 |
| T23 | The flywheel's objects against the register | $2T$ is the flywheel's cycle frame and core-current kernel; Stage VII's $C$ is $\langle\mathbf L\rangle$ of a $p$ shell; legs and currents miss only the $e_g$ part, which the octahedral directions supply | S1–S8 |
| T24 | Polar and axial frames | Cut frame $T_2$, cycle frame $T_1$; equivariant map only without improper symmetry (optical-rotation condition) | T1–T3 |
| T25 | Transfer to the antipode on cube edges | Perfect at $\epsilon=0$; exact amplitude and bound with a chamber split | U1–U3 |
| T26 | Spin–orbit on the corner register (was S1) | $p$: $+\tfrac12,-1$; $t_2$ inverted; $s$, $f$ zero; no value of $\xi$ | V1–V4 |
| T27 | The resonance rule for electron configurations, applied forward | 21 of 29 transition metals against Madelung's 19; five wrong moves (V, Co, Ta, W, Ir) | W1–W6 |

Check labels E13–E19 are in [`compare_races.py`](compare_races.py); I–N are in [`explore_race_bond_ring.py`](explore_race_bond_ring.py); O–R are in [`explore_signed_read.py`](explore_signed_read.py); S–V are in [`explore_flywheel_bridge.py`](explore_flywheel_bridge.py); W is in [`forward_resonance_test.py`](forward_resonance_test.py).

### Next, in order of value

Tasks N2, N4 and N5 of the first list are settled (see T13, T15, T17 above and the notes below). The second round adds R1–R7. Their order of value is R1, R2, N1, N3, R3, then the rest.

**R1. Put exchange and orthogonality into the race.**
- Section I has the direct term only. The exchange integral of two Slater shells is also a finite sum of gamma integrals, so it should have a race form. Derive it, then repeat the comparison.
- Expected to repair lithium and sodium, where the direct-only functional misses by 7% and 14%. State that expectation before running it.
- Fails if the $3d$ row stays worse than the one-directional rule.

**R2. Pre-register the direct-plus-exchange functional on $Z=37$–54.**
- Same data step as N1. Register R1's rule next to depth 6 and the hybrid rule, so all three meet new elements together.

**R3. Find why the one-tick law works in radii.**
- The one-directional rule uses the ratio of radii and holds 10.5% and 9.4%. The same law in exponents gives 16.9% and 44.9%. Neither is derived.
- Candidate: for orbitals with nodes the outermost lobe races the inner shell, so its tick count is set by the lobe, not by $n$. Test on the hydrogenic mixtures of I12 before looking at data.

**R4. The signed read as a physical ring operator.** *Settled (T22): $K-\tilde K$ is the ring-current operator and equals $iL$ about the trigonal axis; $K$ is half the sum of it and the generator of the three-turn.*
- $K$ is first-neighbour minus second-neighbour circulation on the six-ring and reads harmonics $\pm2$. Find whether any standard observable has that form: the ring-current operator of London's model reads $\pm1$, so $K$ is not it.
- A clean "none" closes the reading.

**R5. Tie $K$ to the 19-site complex, or drop the wave proposal.** *No link found (T20, check O9). The graded first-order structure exists on the cube itself (R4, R5 of Section R). Recommended: drop the 19-site proposal.*
- The summary sheet proposes $D=d+\delta$ on the 19 sites as an evolution operator. $K$ lives on cube corners. A link needs a map from corner pairs to the complex under which $K$ is a piece of $D$. If none exists, the two are separate objects.

**S1. Spin–orbit coupling on the corner register.** *Settled (T26): the register carries the standard pattern, with the $t_2$ order inverted. It supplies no spin–orbit constant.*
- Section R gives $\mathbf L\cdot(1,1,1)$ on the $p$ and $d$ triples. Add spin, form $\zeta\,\mathbf L\cdot\mathbf S$ with the T–P sign, and check the known splitting of a $t_{2g}$ shell into $j_{\rm eff}=\tfrac12$ and $\tfrac32$ against the splitting of $p$ into $j=\tfrac12,\tfrac32$ with the order reversed.
- This is a check that the register carries the standard result, and it supplies the first operator in the model that involves spin.

**F1. A complete read of a $p$ shell on Proof 31's graph.**
- Section S shows that the four leg intensities, the current read and the six octahedral directions together fix a $p$ shell's density matrix. Proof 31's 15-site graph has exactly these sites (four $A$, four $B$, six $F$, the centre).
- Test whether its exact return $e^{-i\pi H}$ maps a prepared $p$ state to one whose site intensities and bond currents give back $\rho$, and whether the identical-chamber obstruction removes any of the three reads.

**F2. Transfer through the core with a chamber split.**
- Section U gives the exact bound on cube edges. Compute the same antipode transfer through the Field Origin only (the core-exchange graph), with on-site $\pm\epsilon$, and compare its mismatch law with $4g_A^2g_B^2/(g_A^2+g_B^2)^2$.

**F3. What chooses $m_l$.**
- In Section S the flywheel's chirality is the choice of $m_l$. Stage VII takes it as an input. Find whether any conservative term in the published models breaks time reversal, or whether an external field must; a clean "external only" closes the question.

**F4. Is the walk's gate the refinement's cavity? (pre-registered)**
- The 64-step walk of [`research/matter/`](../matter/) visits three corners and then the gate at each of its three levels, so its gate depths 0, 1, 2, 3 occur 27, 27, 9 and 1 times. The Hadamard flywheel and static AQUAL preprint (December 2026, not in this repository) traps two $e_g$-type modes in the central octahedral cavity of each refinement, and counts them by depth in its Proposition 1.
- Test: build both on the same recursive tetrahedron, and check whether the gate addresses are the cavity sites and the gate-depth counts follow from the cavity-mode counts. Stated before computing: a match needs a map between addresses and sites, not equal numbers. These gradings are distinct from Proof 26's 1, 4, 16 and must not be identified with them.

**F5. A candidate form for Proof 28's isotope term.**
- [Proof 28](../../proofs/isobar-error-floor/) needs binding to depend on $Z$ and $N$ separately; a curve in $A$ alone has a 9.640 MeV error floor on AME2020. Section U's exact bound on transfer between two chambers at different energies has the right shape for such a term. Nothing yet ties the chambers to protons and neutrons. Test against the Sn-132/Te-132 contrast of 6.037450 MeV before any wider fit.

**F6. A forward-tested resonance rule.**
- Section W shows the three-tier rule moves five elements that follow Madelung. Find whether any variant of the tiers fixes the exceptions without moving those five, and state it before testing it on the 4f and 5f rows.

**S2. Ring currents against measured anisotropy.**
- With $K-\tilde K$ as the current operator, compute the London ring-current susceptibility of the six-ring and compare its ratio to cyclobutadiene's and to the measured diamagnetic anisotropy of benzene. State the Hückel prediction first; the framework adds nothing to it unless a share law enters.

**S3. Does a share law set the $p$–$d$ mixing?**
- Section R writes the mixing as a share with $V_2=\lambda$ and $V_3=\epsilon$. Test on tetrahedral against octahedral complexes of one ion: intensities of $d$–$d$ bands scale with the mixing. Fix the comparison set before computing.

**S4. Formalise Section Q.**
- "The sign representation occurs once on the 64 addresses and lies in the pointing-positive 40" is a short finite statement that would strengthen Proof 23's Theorem 5 with an explicit witness. It is a candidate for Lean alongside N10.

**R6. Cubic hybrids against measured geometry.**
- N12 gives eight hybrids pointing at cube corners, of $s$, $p$, $d$, $f$ type. Kimball (1940) lists $sp^3d^3f$ for cubic eightfold coordination. Compare with known eight-coordinate compounds. This is a literature check, not a prediction.

**R7. Decide the future of the depth scan.**
- Section I suggests the good depths 5–12 imitate penetration. Test directly: fit a depth to the race law's own screening values and see whether 5–12 comes out. If it does, N1's depth registration should be withdrawn in favour of R2.

**N1. Pre-register the depth screening on new elements.**
- Add Clementi, Raimondi and Reinhardt's effective charges and Cordero's radii for $Z=37$–54, with sources, before any model is run on them.
- Fix in advance: depth 6 alone, and the hybrid rule alone. Criteria as in the two earlier pre-registrations.
- Fails if either rule does worse than the one-directional rule on the new elements.

**N2. Find what sets the depth.** *Settled differently (T13): the exact direct term is a race with tick counts set by the shell numbers, and lies outside the tower. See R7.*
- Candidates to state before testing: the number of binary digits of the register (6); the number of shells nested below the screened electron; the number of sweeps (3).
- A depth that varies with the shell number is a different model and needs its own registration.
- Until one is derived, the depth is a fitted integer and must be called that.

**N3. Test the read clock against measured splittings.**
- Take $ns$–$np$ splittings of the alkali atoms from NIST level tables.
- Proof 31 needs scalar modes at even and vector modes at odd multiples of one unit. Check whether the splittings of successive shells stand in ratios of odd integers within their uncertainties.
- A clean failure is informative: it says the clock is not common to the shells.

**N4. Decide whether the grades are shells.** *Settled (T15): they are not.*
- The invariant grades have ranks 1, 4, 16. Coulomb shells $n=1,2,4$ have the same dimensions.
- Test: build the grade spaces under Proof 23's $A_4$ dictionary and compare characters with $(0,0)$, $(\tfrac12,\tfrac12)$ and $(\tfrac32,\tfrac32)$ restricted to the tetrahedral group.
- The invariant spaces are fixed by one three-turn, so they carry no residual tetrahedral action. The comparison may need the full detail spaces of ranks 3, 12, 48 instead. If the characters disagree, record the coincidence as a count and drop it.

**N5. Give Proof 32 its missing direction.** *Settled (T17): the test is passed, and permits interpolation only. Evidence still needs frozen coefficients and another shell.*
- Proof 32, Section 6, states the test: take a proposed term's three differences in the order Ne–Ca, Mg–Ar, Si–S and dot them with $w=r\times t$.
- Apply it to the grade-resolved signed loads, the third cumulant at each of the three nested scales of B8.
- A nonzero result permits interpolation only. Evidence needs frozen coefficients and another shell.

**N6. An energy scale without fitting.**
- Use the depth-screened charge to compute quantum defects, hence the $s$–$p$ splitting, hence the read clock of N3. States, screening and clock would then come from one law.
- Compare with the conventional radial control of Test 89, not only with data.

**N7. Valence from contrast.**
- Compute the grade-resolved contrast of each open shell and compare with common valences across periods 2 and 3.
- State the null model first: $\min(k, C-k)$, which Test 87 already uses.

**N8. A two-centre closure.**
- Smallest case: $\mathrm H_2^+$. Two drainless closures, one shared inventory.
- The Coulson relation fixes angles once $s$-characters are known. The open step is a rule for the $s$-character from the splitting and the bond coupling. A tug of war between them is the natural candidate and is expected to fail for the hydrides of the second row against the third, where size, not splitting, controls the angle. Run it as a test that can fail.

**N9. Ring currents and Hückel's rule.** *Ring closure done (Section N). The mapping from the vortex proof's states remains.*
- Map the vortex proof's rotating states onto Hückel ring orbitals for benzene and cyclobutadiene. Check whether the vortex–antivortex pairing reproduces the $4n+2$ count.

**N10. Formalise the new algebra.**
- Section A (the nesting map, depth 1 and the fixed point) and B6 (contrast power) are short enough for Lean. They would extend the tug-of-war chain.

**N11. Reconcile the atomic readings.**
- The vortex-horizon synthesis applies the law at the atomic scale. Section H and Rule 16 say the atom is drainless. The author decides which governs. If Rule 16 does, the atomic transition acceleration becomes a statement about screening, not about the nucleus's own field.

### Rules for all of the above

- Tag every result. Identities are [T] with a script. Readings are [E]. Comparisons with data are [O], and post hoc ones say so.
- Register a rule before running it on new data.
- Do not fit $\alpha$, a depth or a gain to reach a known constant.
- A count with several readings is a count.
- Keep negative results in the tables.
