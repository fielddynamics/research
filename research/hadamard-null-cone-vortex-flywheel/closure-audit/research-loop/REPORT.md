# Can the recursive time face recover and register circulation handedness?

Three experiments follow the frequency-matching result. The first calculates which directional information survives the actual winding read. The second finds a native scalar reference with which the winding can beat, then tests intensity-only phase recovery in the full nonlinear model. The third tests a candidate interaction built from the resulting mismatch signal. All runs, code hashes and numerical outputs are bundled with this note.

## 1. The winding band survives the recursive read

On the 16 addresses of a time face, the isolated winding mode has lateral entries \(q_i/3+q_j\) and zero diagonal entries, where \(q_i=\mathbf s_i\cdot\mathbf z\). This is the row-closed eigenmode of the actual local Stage VII chamber generator. Using the two-digit Walsh projectors gives the following exact results.

| Read | Fraction of winding norm squared | Coherent rank | Intensity rank on the real polarization matrix |
|---|---:|---:|---:|
| Uniform | 0 | 0 | 0 |
| One contrast | 2/3 | 3 | 4 |
| Two contrasts | 1/3 | 3 | 6 |

The two-contrast intensities determine all six independent entries of \(\operatorname{Re}(\mathbf z\mathbf z^\dagger)\). They leave the handedness ambiguous, since complex conjugation preserves them and reverses the circulation. Coherent signed data at two times a quarter-period apart determine both quadratures and recover handedness. The script also checks that the three-direction coherent read can invert a relative rotation if a calibrated complex cross-response is available.

[Run and exact rank results](runs/20261211T191916Z-registration-read-f88ubvnv/results.json) · [Repository time-face factorization](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/research/hadamard-null-cone-vortex-flywheel/vertex-research/VERTEX_FACTORIZATION.md)

## 2. A native scalar beat reads the missing quadrature

I used the even scalar singlet of the existing full Stage VII matrix as a prepared weak reference. Its carrier frequency is 1.184200917 in model units. The balanced nonlinear winding state has frequency 1.1. To first order the scalar singlet leaves the nonlinear overlap gain unchanged: its mixed overlap with the winding triplet is exactly zero. Its carrier is thus an eigenmode of the frozen gain-one operator, without adding a new state coordinate.

For one filtered address with amplitudes \(p_i\) and \(r_i\) in the scalar and winding modes, the measured intensity contains the complex beat coefficient \(\bar p_i r_i\) at the difference frequency. Four intensity samples one quarter of a beat period apart recover both quadratures. The scalar singlet's 16-address array is \(vJ+(w-v)I\). Its one-contrast projection is exactly zero; its two-contrast projection is \((w-v)(I-J/4)\). Thus the deeper read provides the linear reference even though the shallower read carries more of the winding norm.

I ran the full 33-amplitude nonlinear equation with both handednesses at three reference amplitudes. At reference amplitude 0.005, the beat recovered both handednesses to approximately \(2.2\times10^{-8}\) in the tested setups. The result uses a prepared scalar excitation with known spatial profile and the native beat frequency. The pure winding sector is invariant under the registered scalar-overlap dynamics, so the calculation does not supply spontaneous generation of that reference from an empty scalar sector.

[Full-model beat results](runs/20261211T192026Z-internal-beat-ubko161_/results.json)

## 3. A candidate use of the beat for registration

If the two time faces share the prepared scalar reference \(p_i\), write their winding records as \(a_i,b_i\). Averaging the squared intensity mismatch over one beat gives exactly

\[
\overline{\sum_i (I_{A,i}-I_{B,i})^2}
=\sum_i(|a_i|^2-|b_i|^2)^2+2\sum_i |p_i|^2|a_i-b_i|^2.
\]

The second term is a coherent mismatch cost. Since the two-contrast read has rank three and the selected reference is nonzero on the addresses, its minimum identifies equal directional phase records. Its small-amplitude form is an isotropic quadratic form on the relative triplet; under conservative evolution that form alone preserves the spatial Gram, as the earlier native vertex did. The first term depends on the individual address intensities. Including it breaks that accidental conservation for the test preparation. The example moved from 25% occupation outside the best common orientation to a minimum of 22.55% and a maximum of 28.94%. Norm and energy were conserved to numerical tolerance. This is a candidate reduced interaction tested for what information it can use. It has no demonstrated microscopic source and does not produce settling in the tested conservative evolution.

One possible derivation of such a mismatch cost would be to eliminate a common record shared by two time faces. If both faces pay a quadratic cost for differing from that record, elimination gives a positive squared mismatch. The unresolved physical issue is whether the native vertex actually constrains these address intensities or a different pair of canonically coupled quantities. A physical settling law would also need to account for where mismatch energy and angular momentum go.

[Mismatch calculation](runs/20261211T192141Z-beat-mismatch-gpqtri_h/results.json) · [Earlier conservation result](../flywheel-frame/REPORT.md)

## Continue or reproduce

`frontier.json` records the current question, assumptions, and the latest successful or failed run for each experiment. `python run_cycle.py <experiment>` reruns a named calculation and writes a new timestamped record with input SHA-256 hashes, stdout, stderr, and structured results. An agent advances the research by choosing and registering the next falsifiable test, evaluating the result against its premises, and updating the frontier. The Python runner executes that test and captures its record. It does not generate research questions or schedule future agent turns.
