# Hexagrams, phase timing and the GFD cell

[Eleven-page report](GFD-hexagram-closure.pdf) based on [fielddynamics/research at c44bf55](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758). This project tests a modern mathematical model. It makes no historical attribution of a gravity theory to the authors of the I Ching.

- [Binary register](cube/README.md) develops the parity selector, a rank-optimal equivariant encoding, the cell observability test and the two-read inverse. The [64-row atlas](cube/atlas.csv) uses three-character binary and address strings. Preserve leading zeros when importing. The [source concordance](cube/upstream.csv) is the original [GFD comparison data](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/pascal-synthesis/concordance.csv).
- [Clock tests](clock/README.md) derive a conditional phase threshold and its dependence on which descendants are sampled. One time unit is the time convention of the unit-coupling model. The tests do not provide a physical clock calibration.
- [Study 22 input](native/README.md) gives the exact five-coordinate invariant equations and a uniform bound, followed by an intentionally prepared time-reversal control.

## Why the GFD register has 64 addresses and the cell model has 60 amplitudes

The register starts with six binary lines. Splitting them into two trigrams gives $8^2=64$ ordered pairs. Pairing corresponding lines gives $4^3=64$ three-digit words. Each address appears exactly once in the [atlas](cube/atlas.csv).

The [Study 19 cell](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/native-transfer) has 12 lateral and four central amplitudes in each chamber, plus four at the origin. [Study 21](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/tetrad-comparisons) adds two incidence records at each of 12 contacts. [Study 22](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source/source.py) specifies a nonlinear response on those records.

$$2(12+4)+4+2(12)=36+24=60.$$

No four hexagrams were deleted. The four origin coordinates are already included. We compare these two spaces in two distinct ways.

### A field on all 64 addresses

Assign one complex amplitude to each word. Our [proposed map](cube/README.md) copies 24 distinct-letter words to the aperture and two sets of 12 repeated-letter words to the laterals. It sends the four all-equal words to the origin in a rotated basis. The final 12 words $ijj$ supply eight central sums with one relation. Hence the map has rank $24+24+4+7=59$. Five independent address combinations are invisible to it. One independent cell combination lies outside its image. This accounts for the difference $64-60=5-1$.

For this map $J$, the 64-component equation

$$i\dot X=J^*\big[KJX+N(JX)\big]$$

reproduces the Study 22 motion on the image of $J$. The [checks](cube/check.py) lift the ordinary TetB input onto words $iji$ and the signed half-capacity state onto the distinct triples. Both have zero component in the hidden subspace. The equation leaves the five hidden modes constant by choice. The visible dynamics alone cannot determine their law. The orbit and timing conclusions apply to the tested model and this lift. They need separate verification for any law that couples hidden modes back to visible ones.

### A density with 64 real coordinates

The existing [density register](https://github.com/fielddynamics/research/blob/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/DENSITY_REGISTER_AND_THREE_SNAPSHOT_THEOREM.md) takes the eight central amplitudes $z$ and forms $\rho=zz^\dagger$. An $8\times8$ Hermitian matrix has eight real diagonal entries and 28 complex off-diagonal entries, giving 64 real coordinates. A pure density obeys the additional rank-one constraint for nonzero $z$.

Can a snapshot of these 64 coordinates predict its own evolution? In unit model time, set the central TetA amplitude at tip 0 to $1/\sqrt2$ and the lateral TetA amplitude at $(0,1)$ to $\pm i/\sqrt2$. Set all other amplitudes to zero. Both states have unit norm and exactly the same $\rho$. The link coefficient is $-1$, so

$$\frac{d}{dt}\operatorname{tr}\rho=2\operatorname{Im}(\bar z_{A,0}(-1)y_{A,01})=\mp1.$$

The [exact check](cube/results.txt) gives opposite rates. A closed evolution for this density alone would need the same derivative at identical densities. For these preparations the missing information is the relative phase across the central–lateral link. This is a limitation of an instantaneous central density read. It leaves open a closure law with additional exchange data or a restricted preparation.

## Reproduction

Use Python 3.11 or later with NumPy, SciPy and SymPy. From this directory run

    python -B run_checks.py

All checks run offline. The symbolic and integer checks are exact. Floating-point output may vary slightly. The scripts compare with the 64 original entries and exercise the proposed encoding, the earlier half-capacity instability, the weighted-profile contrast, ordinary and deliberately reversed trajectories. Numerical integration tolerances, regime limits and logs are included with each section. The file cube/atlas.csv can be regenerated with python -B cube/check.py --atlas.

Optionally compare the original Hamiltonian, word sign and triangle against a local checkout of the GFD repository with the gravity dependencies available.

    python -B run_checks.py --upstream /path/to/research

Build the report using Pandoc and pdfLaTeX with python make_report.py. Optional visual inspection with PyMuPDF and Pillow uses python review_pages.py.
