# Test 87 · Can half filling transfer between shells?

**Hypothesis.** Distance to the nearest closure, $m=\min(k,C-k)$, gives a useful half-shell change in slope. With $f=13+8k/C$ this is $m=C(4-|f-17|)/8$. For nuclei we count pairs or pair vacancies between empirical shell edges. For electrons in a maximum-spin determinant we count unpaired electrons. The interpretations require distinct physical assumptions.

## Method

The pilot fixed three dimensionless profiles before retrieval of the 4p table. [verify.py](verify.py) checks them against the archived B–Ne and Al–Ar rows. The transfer uses Ga and Kr first ionization energies as endpoints. With $t=(k-1)/5$ the profile is $t+\eta[\Delta m-(1-2t)]$ where $\Delta m=(1,1,1,-1,-1,-1)$ and $\eta$ is the mean of the two normalized least-squares training coefficients. Score the four interior elements. Compare linear interpolation and the mean of the two normalized empirical profiles.

## Observations

| First ionization, eV | Ge | As | Se | Br | MAE |
|---|---:|---:|---:|---:|---:|
| NIST | 7.8994 | 9.7886 | 9.7524 | 11.8138 | |
| Linear | 7.5994 | 9.1994 | 10.7995 | 12.3995 | 0.6305 |
| Half step | 8.0821 | 10.1649 | 9.8340 | 11.9168 | 0.1859 |
| Copy mean | 7.7789 | 9.7216 | 9.3935 | 11.6081 | 0.1880 |

The As to Se decrease is 0.036182 eV. The step predicts a 0.330893 eV decrease. The mean-error advantage over the empirical control is only 0.0021 eV on four values.

[The pilot](pilot.py) also repeats the Test 86 three-neighbor comparison across 1,732 nuclei. Replacing the parabolic load with the distance from [Test 19](../test-19-parity-transfer/) lowers MAE from 0.311398 to 0.298263 MeV with fixed symmetry strength. Refitting the symmetry and Wigner terms reduces the difference to 0.286767 versus 0.284976. Moving the maximum to one third or two thirds scores 0.288462 and 0.290993 respectively on the latter comparison. These retrospective tests reuse the same masses. Both symmetric loads remain subject to Proof 32.

**Finding.** The change of slope merits further testing. Its amplitude and the physics producing it remain open.

Run **OPENBLAS_NUM_THREADS=1 python3 -B verify.py** with NumPy and SciPy. [Output](checks.txt) · [Reference extract](nist_4p.csv) · [NIST ASD query](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=Ga%2CGe%2CAs%2CSe%2CBr%2CKr&units=1&format=2&order=0&at_num_out=on&sp_name_out=on&ion_charge_out=on&e_out=0&unc_out=on). Raw query SHA-256 2e2ca05a2d1145b1a419029bff69ed07f72256724d850759f0c5b7d139457762. Retain charges 0 through Z−31 for Test 89. The extract keeps NIST prefixes and blank uncertainties. The lower-period reference comes from [atomic properties](../../../atomic-properties/data/SOURCES.md).
