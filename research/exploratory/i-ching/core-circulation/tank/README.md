# GFD think tank • What makes the hourglass waist carry current?

**The native model has a way to amplify a small chamber difference and a way for neighboring cells to supply one. It still lacks demonstrated sustained transport in one direction.** The best next experiment is to reverse the interface orientation independently of the signed TIME seed and measure which one controls the direction of integrated flow.

This exploratory follow-up to Study 36 combines four specialist audits with a longer baseline and a tangent calculation. The signed Pascal background, load and real perturbations are chosen preparations. No rotational force, external sink, gravitational law or stochastic source was added. All times and powers are in simulation units.

![Long-time comparison](comparison.png)

## What changes the previous conclusion

At load 0.40 the original measurement ended at time 160. No samples on its 0.05 grid passed the joint test. A separate search at zeros of the core power derivative found three short alignments before 160. Their inlet and outlet magnitudes were only 1.16–3.81 × 10⁻⁸. None passed at 10⁻⁶. This corrects an inference that the absence of sampled events meant the pathway was closed.

The same real A012 launch first passes on that grid at 211.95. Through time 500 the JavaScript engine and an independent Python integration agree on every sampled direction. Using 0.005 steps between measurements through 300 gives 248 forward and 220 reverse samples. The longest run of a common direction spans 40 samples, about 0.2 model time. These are correlated observations of instantaneous flow. The signals need not track one packet through the core.

| Isolated cell, load 0.40 | A → B samples | B → A samples |
|---|---:|---:|
| Through 160 at spacing 0.05 | 0 | 0 |
| Through 500 at spacing 0.05, two solvers | 116 | 105 |
| Through 1,000 at spacing 0.05, JS only for second half | 167 | 168 |

Over the full recorded baseline, average signed waist current was 0.00118 and mean absolute current 0.0390. Reducing the initial odd amplitude tenfold changes the signed mean to −0.000257. The last 500 units are exploratory. A near balance of sample counts alone would not prove zero integrated flow.

## How the difference grows

Write S for inversion exchanging both chambers and the two three-site caps. A single A012 perturbation of 10⁻⁴ is a sum of an even perturbation 5×10⁻⁵(A012+B012) and an odd perturbation 5×10⁻⁵(A012−B012). All launches are rescaled to conserve the initial power budget 48r². An isolated exactly even state stays even. An arbitrarily small odd seed is an independent dynamical question.

We evolved the exactly even trajectory in its 67-dimensional complex subspace and differentiated the field equations in the complementary odd subspace. Write U,V for the orthonormal embeddings of these subspaces. In reduced coordinates the linear matrices are UᵀHU and VᵀHV. On each contact let x be the even pair, h the odd perturbation, and ρ = ‖x‖/2. The odd force derivative is

    δN = ρh/(1−ρ) + x Re(x†h)/[4ρ(1−ρ)²].

The extension at zero is zero. The coefficient varies with the evolving symmetric field. This is a directional derivative of the trajectory, so its gain is neither actual extra energy nor an asymptotic growth exponent.

| Time | Gain along unperturbed signed shell | Gain along evolving even field |
|---|---:|---:|
| 80 | 1.14 | 1.15 |
| 160 | 1.32 | 28.25 |
| 200 | 1.12 | 1,069 |
| 240 | 1.34 | 32,362 |

Through 200 the full finite perturbation tracked the predicted odd norm within 0.37%. The RMS waist prediction error divided by RMS measured waist was 0.23%. Reducing the seed tenfold improved both comparisons. The linear approximation deteriorates with saturation. Tightening the tangent integration tolerance changed gain by less than 3×10⁻⁹ in relative terms through 265. This is evidence for delayed amplification by the evolving background. The calculation does not isolate swirl from every other time-dependent change to that background.

## What the four specialists established

1. [Stability spectrum](../tank-spectrum/README.md). At the exploratory load 0.565, both inversion sectors already contain growing modes with axial support. A fast-growing odd mode has negligible axial projection. Rank candidates by actual current overlap as well as growth.
2. [Interface test](../tank-interfaces/README.md). Sending a signal out and back through the four geometric links mixes the two inversion sectors. From a real, chamber-symmetric perturbation at load 0.565 the 5-, 17- and 41-cell runs recorded 18/5, 9/19 and 14/14 forward/reverse alignments in 1,600 samples. Reflecting the link assignment reverses the waist current. The isolated symmetric control cannot do this. These runs use a different launch from the 0.40 baseline.
3. [Conservation and linear obstruction](../tank-referee/README.md). The isolated linear axial spectra in the two inversion sectors share no frequency. Their signed waist current averages to zero at infinite time. A prepared beat keeps the waist and both cap currents positive for 160 units with essentially zero inlet and outlet.
4. [Independent replication](../tank-replication/README.md). Agreement on sampled flags, finer sampling and event searches distinguish genuine weak passages, alignment duration and numerical sensitivity. The event search is not an exhaustive enumeration.

## Decision for the next study

Keep the load and power fixed. Independently reflect the TIME record and reverse the interface orientation. Compare the four combinations with the reflected initial fields and no artificial detuning. Include contact-off and no-neighbor controls. Record the scalar and rotating parts of the waist separately. Resolve short events and integrate the signed currents through each cut and the direct bypass. Report running means over repeated windows and several boundary depths. In a bounded isolated system persistent net flow through the core requires a return path. An irreversible sink requires an accounting of where the power goes. No clock or gravitational acceleration was inferred here.
