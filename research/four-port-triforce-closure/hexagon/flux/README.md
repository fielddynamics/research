# Directional power at a hexagonal port

**The ideal boundary fixes a directional response, but leaves the acceleration calibration open.** Read [the acceleration test and conditional mechanism](acceleration.md) for the exact counterexamples and the role of the sampling phase.

[Port model](port.py) · [30 tests](test_port.py) · [Test log](tests.txt) · [Frequency sweep](sweep.txt) · [Acceleration script](acceleration.py) · [Symbolic results](acceleration.txt)

This standalone folder requires Python 3 and SymPy. Run the commands from the folder.

```sh
python -m unittest discover -v
python port.py
python acceleration.py
```

See tests.txt for a recorded test run and sweep.txt for the six sites followed by a frequency sweep. The rational calculations are exact. Only the printed frequency table is rounded.

## What is being measured?

The six ordered boundary labels are pq, rq, rp, qp, qr, pr. Let A and B record the first and second labels. Put D=A-B and start with the prescribed outgoing field y0=D(0,1,1)^T after the B stage. Each pair averages by projection and reflects by keeping its mean and negating its difference. The result is the swap S_A=AA^T-I or S_B=BB^T-I. A full step is U=S_B S_A. The pairings, torsion seed, power normalization and order of encounter are model assumptions.

At B define power-normalized incoming a and outgoing b at the same vertex. At site zero the adjacent pair (y1,y0) within one outgoing vector gives (a,b) exactly because B swaps sites 0 and 1. For other sites use the actual B partner, which is k+1 for even k and k-1 for odd k. This differs from always taking the clockwise neighbor. For a nonideal invertible last stage the code infers the incident vector for the prescribed initial output using the inverse scattering matrix, then propagates forward. This is a prepared initial condition, not a forced time-harmonic steady state.

Use the proposed detection law

    P = 17 + 4 (|a|^2 - |b|^2)/(|a|^2 + |b|^2).

At zero total power there is no normalized reading. For normalized effort e=a+b and flow f=a-b, Re(e conjugate(f))=|a|^2-|b|^2. Thus the signed part is a normalized power flux. Interpreting it as the Chapter 6 polynomial requires identifying the occupied fraction with the incoming share. This is a candidate physical observable. It has not been shown that matter measures it. If a and b are instead two chamber displacement amplitudes, switching to common and difference coordinates gives a different response.

## Results

* Sites 0 and 5 give 13,17,21,13 for A then B. The opposite ends of these two matched links give the complementary ordering. Sites 2 and 3 go dark on the middle sample. With B then A the forward sites are 2 and 3.
* Applying the earlier independent offset-rejection rule to the incident tensor-amplitude row and outgoing stiffness row leaves site 0 for A then B or site 3 for B then A. This is conditional on those channel assignments. Interchanging the assignments selects the partner endpoint.
* At site 0 the first three incident/outgoing amplitude pairs are (0,-1), (-1,1), (1,0). The corresponding signed readings are 13,17,21. The net flux over a period is zero at every site for every initial difference field. The calculation describes local exchange without net generation.
* The global face parity response is 13,19,19,13. A directed single-site detector is sensitive to a face swap, so it evades the equal-readings theorem for exchange-invariant detectors. The ideal calculation does not imply recovery in the full tensor engine.
* Pure reciprocal link phases leave the sequence unchanged and restore the state after three iterations of the two-stage map up to a common factor. Nonreciprocal phases can split this return. Uniform attenuation before the receiver scales both local waves. A last-stage amplitude transmission $u$ changes the middle signed reading to $17+4(1-u^2)/(1+u^2)$ for real $u>0$.

The [adjacent-pair table](../verification.md) uses the next clockwise vertex at every site. This experiment uses the actual incident partner across the last face matching. On face B this is the next vertex for even sites and the previous vertex for odd sites. The odd-site rows therefore differ.

## Finite-frequency stress test

Replace each matched edge by a lossless equal-impedance spring junction with common-mode eigenvalue 1 and relative-mode eigenvalue (i h-1)/(i h+1), h=omega Z/(2 kappa). This is one candidate extension. It assumes identical springs, no dispersion between stages and equal lead impedances. For swap S the scattering matrix is (i h I+S)/(1+i h). Let U_h be the B matrix times the A matrix. Site zero has

    P0 = 13 + 8 h^2/(1+2 h^2)
    P1 = 17 - 4 h^2/((h^2+2)(2 h^2+1)).

The one-based second component (Python index 1) of U_h^3 y0 is

    -h^2 (3 h^2+2)/(1+i h)^6.

It starts at zero. For every real finite nonzero h the return cannot even be a scalar multiple of the seed. Independently, the monic polynomial gcd of all entries of (1+i h)^6 (U_h^3-I) is h. No finite positive h gives a full identity. The perfect-swap results are exact at the limiting matrix h=0. This conclusion is specific to the equal-spring model.

## Test index

| Tests | Checks |
|---|---|
| 01-08 | Geometry, uniform offsets, pair reflections, spectrum, symmetry and global controls |
| 09-14 | Directed measurements, reference selection and dark ports |
| 15-20 | Complex waves, conjugate variables, chamber basis, flux and seed orientation |
| 21-25 | Reciprocal phases, loss location and nonreciprocity |
| 26-30 | Frequency response, unitarity and exact return obstruction |
