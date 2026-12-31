# Does rotating the TIME register produce common acceleration?

**The two senses of rotation change probe motion. The change depends on the probe even after averaging both senses and subtracting the equal-phase source.** At t = 2 the two signed Pascal probes have the same vacuum centroid but opposite signs of this residual.

## Source and probes

Use the five-cell corner engine with a real center source at A012, A031 and A023 for m = 0. For m = +1 and −1, replace its phases by successive steps of ±120° in that order. Initial magnitudes are 0.75/√3 on all three tiles. For these particular sources there are no direct bonds between occupied tiles. Equal occupations give equal initial power 0.5625 and equal energy 0.71238554 within 10⁻¹³. The angular preparations can still excite different subsequent field profiles.

Follow the [Study 33 probe protocol](ACCELERATION33.md). Place one weak perturbation in the neighbor on port 0. A001 is outside the signed Pascal shell. A012 and A013 are inside it, with opposite signs. Integrate the complete nonlinear field with positive and negative perturbations of magnitude 10⁻⁵. Average the squared linear responses from two orthogonal phase choices, then normalize. The power centroid projected inward has site coordinates (1, 0, 4/3, 4/3, 4/3) in bond lengths. Subtract the corresponding vacuum centroid and estimate the second time derivative using a centered five-point stencil at spacing 0.01. The empty-field tangent limit has zero contact derivative.

Positive values mean greater inward curvature than the same probe in vacuum. A negative value alone does not show outward travel. Probe power can change as the perturbation exchanges power with the background. The normalized centroid describes an extended, possibly distorted wave.

## Acceleration and clock contrast

The candidate log contrast is ln(N₁/N₀) for the contact probe of [Study 33](CLOCKS33.md), with 0 the center. The reference probe gives zero at all sampled points. A positive log contrast would favor inward motion in a static clock-gradient model with positive speed squared. This field evolves in time. The comparison tests that simple prediction.

| m | t | Contact log contrast | A001 excess | A012 excess | A013 excess |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | +.074391 | +.00081333 | −.00071808 | −.00060064 |
| +1 | 1 | +.060049 | +.00029636 | −.00031733 | −.00021473 |
| −1 | 1 | +.062814 | +.00083775 | −.00054898 | −.00066968 |
| 0 | 1.5 | +.067729 | −.00329154 | +.00085171 | +.00116373 |
| +1 | 1.5 | +.058530 | −.00224978 | +.00052007 | +.00085429 |
| −1 | 1.5 | +.055919 | −.00421017 | +.00117437 | +.00156741 |

The sign split reverses between these two times for each sector. Reversing the preparation flips the central +X to +Y current in the rotating runs at all four sample times. Both have positive contact gradients throughout those samples.

## What changes with rotation

For each observable Y the rotation-even change is [Y(+1)+Y(−1)]/2 − Y(0). The rotation-odd part is [Y(+1)−Y(−1)]/2. The even change compares initial phase preparations at equal power, energy and occupation. It includes the subsequent change in all field components. No operation isolates core circulation alone.

| t | Even log change | Even A001 | Even A012 | Even A013 |
|---:|---:|---:|---:|---:|
| 1 | −.012960 | −.00024628 | +.00028493 | +.00015844 |
| 2 | +.028286 | +.00012724 | +.00003003 | −.00012493 |

A012 and A013 match in vacuum to better than 10⁻¹² on the sample stencil. Their opposite signs at t = 2 show that averaging away handedness leaves channel dependence. This test cannot rule out a smaller common term in addition to those differences or a different long-wavelength limit.

## Audit

Run `node force34.js` for all measurements and assertions. The JSON contains each source's clock predictions, the three probes at t = 0.5, 1, 1.5 and 2, both contrasts and the numerical checks. Separate one-cell launches recover the [clock track](CLOCK34.md) contact rates at t = 1 and their means through 8 within 10⁻¹⁰. The A001 versus A012 sign split at t = 1 and 1.5 persists with stencil spacings 0.01 and 0.02. Halving the weak amplitude changes acceleration by less than 10⁻⁶. In the positive sector rotating the probe quadrature basis by π/4 changes acceleration by less than 10⁻⁶, and g = 0 gives zero log-gradient response and a residual acceleration below 10⁻⁷.
