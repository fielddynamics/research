#!/usr/bin/env python3
"""Check the Walsh contrast, order-independent bounds and Stage VII charge read."""

import csv
from collections import defaultdict
from fractions import Fraction
from itertools import product
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import hadamard
from scipy.optimize import minimize_scalar
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "proofs/isobar-error-floor"))
sys.path.insert(0, str(ROOT / "research/electron-configurations/resonant-face-pairs"))
import verify_isobar_error_floor as sample
from verify_resonant_rotor_candidate import native, native_slice


ADDRESSES = list(product(range(4), repeat=3))
SCALE = (np.sqrt(5) - 2)/2 * 17**2 / (13*192*21)
TIN, TELLURIUM = (50, 82), (52, 80)


def projector():
    # Multiplication by omega in the digit basis (1,omega) has a symmetric
    # binary matrix. The dual acts by the inverse, hence has the same orbits.
    rotate = [0, 2, 3, 1]
    image = np.array([16*rotate[i] + 4*rotate[j] + rotate[k] for i, j, k in ADDRESSES])
    rotation = np.eye(64, dtype=int)[image]
    orbit_sum = np.eye(64, dtype=int) + rotation + rotation @ rotation
    walsh = hadamard(64, dtype=int)
    representatives = [a for a in range(1, 64) if a < min(image[a], image[image[a]])]
    basis = walsh @ orbit_sum[:, representatives]
    np.testing.assert_array_equal(basis.T @ basis, 192*np.eye(21, dtype=int))
    numerator = basis @ basis.T
    np.testing.assert_array_equal(numerator, 64*orbit_sum - 3)
    np.testing.assert_array_equal(numerator @ numerator, 192*numerator)
    grade_one = basis[:, representatives.index(16)]
    np.testing.assert_array_equal(grade_one, [3]*16 + [-1]*48)
    primary = np.array([4*int(i == j) - 1 for i, j, k in ADDRESSES])
    assert primary @ primary == 192 and primary @ grade_one == 0
    np.testing.assert_array_equal(numerator @ primary, 192*primary)
    assert np.all(primary.reshape(4, 16).sum(axis=1) == 0)
    print("Exact Walsh projector, 21 norms, grade-one and central/lateral grade-two checks passed.")
    return numerator/192, grade_one, primary


def binding_data():
    values = {}
    with sample.DATA.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            z, n = int(row["Z"]), int(row["N"])
            mass = Fraction(row["mass_excess_keV"])
            values[z, n] = float((z*sample.MASS_EXCESS_H_KEV + n*sample.MASS_EXCESS_N_KEV - mass)/1000)
    assert len(values) == 2081
    return values


def floor(values, upper=None):
    # A correction in [0,U] permits the target for g(A) to lie in [y-U,y].
    # For fixed h set y=B-h and U=0. The median endpoint minimizes interval L1.
    groups = defaultdict(list)
    for key, target in values.items():
        bound = upper[key] if upper is not None else 0.
        groups[sum(key)].append((target - bound, target))
    total = 0.
    for group in groups.values():
        center = np.median(group)
        total += sum(max(lo-center, center-hi, 0.) for lo, hi in group)
    return total/len(values)


def gaps(values):
    return {(z, n): sample.neutron_gap(values, z, n)
            for z, n in values if z % 2 == n % 2 == 0
            and (z, n-2) in values and (z, n+2) in values}


def audit_binding(projection, grade_one):
    binding = binding_data()
    sequential, first_grade, independent, nested = {}, {}, {}, {}
    prefix = np.tri(64, 64, k=-1, dtype=int)
    for z, n in binding:
        proton, neutron = z % 64, n % 64
        b = prefix[proton] - prefix[neutron]
        scale = SCALE*(z+n)
        energy = b @ projection @ b
        first_grade[z, n] = scale*(grade_one @ b)**2/192
        sequential[z, n] = scale*energy
        distance = abs(proton-neutron)
        nested[z, n] = scale*(distance-distance**2/64)
        max_difference = min(proton+neutron, 128-proton-neutron)
        independent[z, n] = scale*(max_difference-distance**2/64)
        assert -1e-12 <= first_grade[z, n] <= sequential[z, n]+1e-12
        assert sequential[z, n] <= nested[z, n]+1e-12 <= independent[z, n]+2e-12

    for label, correction in (("Mass only", dict.fromkeys(binding, 0.)),
                              ("Sequential grade 1", first_grade),
                              ("Sequential all", sequential)):
        residual = {k: binding[k]-correction[k] for k in binding}
        gap_residual = gaps(residual)
        assert len(gap_residual) == 456
        print(f"{label}: best possible MAE {floor(residual):.9f} MeV, "
              f"gap MAE {floor(gap_residual):.9f} MeV.")
    print(f"Any separate binary packing: MAE >= {floor(binding, independent):.9f} MeV.")
    print(f"Any common prefix ordering: MAE >= {floor(binding, nested):.9f} MeV.")
    np.testing.assert_allclose(floor(binding), 9.640003578, atol=1e-9, rtol=0)
    for label, values in (("AME", binding), ("Sequential", sequential)):
        gap = gaps(values)
        print(f"{label}: B(Te)-B(Sn)={values[TELLURIUM]-values[TIN]:.9f} MeV, "
              f"gap(Sn)-gap(Te)={gap[TIN]-gap[TELLURIUM]:.9f} MeV.")
    np.testing.assert_allclose(sequential[TELLURIUM]-sequential[TIN], 0.150332552,
                               atol=1e-9, rtol=0)
    observed = binding[TELLURIUM]-binding[TIN]
    np.testing.assert_allclose(observed, 7.076949008, atol=1e-9, rtol=0)
    print(f"Te-Sn upper bounds: separate={independent[TELLURIUM]:.9f}, "
          f"nested={nested[TELLURIUM]:.9f} MeV.")
    assert nested[TELLURIUM] <= independent[TELLURIUM] < observed
    # Nested prefix at both species, no rollover in the six required nuclides.
    def smooth(z, n):
        d = z % 64 - n % 64
        return SCALE*(z+n)*(d-d*d/64)

    def smooth_gap(z, n):
        return 2*smooth(z, n) - smooth(z, n-2) - smooth(z, n+2)

    smooth_difference = smooth_gap(*TIN) - smooth_gap(*TELLURIUM)
    radius = 16*132*SCALE/3
    print(f"Nested neutron-gap contrast in [{smooth_difference-radius:.9f}, "
          f"{smooth_difference+radius:.9f}] MeV.")
    assert smooth_difference + radius < gaps(binding)[TIN] - gaps(binding)[TELLURIUM]

    # Check the mixed-orbit identity and the neutron-gap bound on shuffled walks.
    rng = np.random.default_rng(132)
    for _ in range(256):
        ordering = rng.permutation(64)
        correction = {}
        for z, center in (TIN, TELLURIUM):
            for n in (center-2, center, center+2):
                b = (prefix[z % 64] - prefix[n % 64])[ordering]
                projected = projection @ b
                mixed = np.count_nonzero(abs(projected + b.mean() - b) > 1e-10)//3
                np.testing.assert_allclose(projected @ projected,
                                           b.sum() - b.sum()**2/64 - 2*mixed/3, atol=1e-12)
                correction[z, n] = SCALE*(z+n)*(projected @ projected)
        difference = sample.neutron_gap(correction, *TIN) - sample.neutron_gap(correction, *TELLURIUM)
        assert abs(difference-smooth_difference) <= radius + 1e-12


def check_coherent_states(modes, projection, primary, target):
    # The central-tile total is phase independent even for coherent carriers.
    slots = [[native.inner[side, i] if i == j else native.outer[side, i, j]
              for i, j in product(range(4), repeat=2)] for side in (0, 1)]
    rng = np.random.default_rng(21064)
    matter, reservoir = 0.7, 0.3
    quadrature = np.array([1., 1., 1j, -1j])
    reference = quadrature*np.sqrt([matter, matter, reservoir, reservoir])/np.sqrt(2)
    reference_density = abs(modes @ reference)**2
    uniform = np.full((16, 4), 0.25)
    for _ in range(256):
        m, p = rng.uniform(-0.45, 0.45, 2)*[matter, reservoir]
        charge = 2*(m+p)
        weights = np.sqrt([matter/2-m, matter/2+m, reservoir/2-p, reservoir/2+p])
        allocation = rng.dirichlet(np.ones(4), size=16)
        for phases in (quadrature, np.exp(2j*np.pi*rng.random(4))):
            density = abs(modes @ (weights*phases))**2 - reference_density
            signed = density[slots[1]] - density[slots[0]]
            for fractions in (uniform, allocation):
                profile = (signed[:, None]*fractions).ravel()
                projected = projection @ profile
                np.testing.assert_allclose(primary @ projected, charge*(primary @ target),
                                           atol=3e-14, rtol=0)
                assert projected @ projected >= charge**2*(target @ target)-1e-14
                if phases is quadrature and fractions is uniform:
                    np.testing.assert_allclose(projected, charge*target, atol=3e-15)
    print("1,024 coherent and fine-allocation checks passed.")


def audit_rotor(projection, grade_one, primary):
    _, carrier, modes = native_slice()
    gamma = carrier**2/native.CHI
    # Read each native primary tile as four equal shares of its occupation.
    # Stage VII uses the row label i for its inner site and three outer sites.
    profiles = []
    for column, side in enumerate((0, 1, 0, 1)):
        slots = [native.inner[side, i] if i == j else native.outer[side, i, j]
                 for i, j, k in ADDRESSES]
        profiles.append(abs(modes[slots, column])**2/4)
    profiles = np.array(profiles)
    np.testing.assert_allclose(profiles.sum(axis=1), 1, atol=1e-14)
    # The low carrier mixes the normalized row and inner modes with
    # diagonal offset 7.9 and hopping -2 sqrt(3). The upper carrier is core-dark.
    f_low = (1 + 79/sp.sqrt(11041))/2
    inner = [i for i, (face, tile, child) in enumerate(ADDRESSES) if face == tile]
    np.testing.assert_allclose(profiles[:, inner].sum(axis=1), [float(f_low), 0]*2, atol=2e-14)
    shift = float(f_low)/2 - 0.25
    target = primary*shift/48
    displacement = (profiles[0::2]+profiles[1::2])/2
    for direction in displacement:
        np.testing.assert_allclose(projection @ direction, target, atol=2e-15)
        np.testing.assert_allclose(grade_one @ direction, 0, atol=1e-15)
    weight = target @ target
    np.testing.assert_allclose(weight, float(sp.Rational(79**2, 192*11041)), atol=1e-16)
    threshold = gamma/(4*weight)
    print(f"Stage VII: grade 1 zero, grade 2 weight {weight:.12f}, Ccrit={threshold:.9f}.")
    check_coherent_states(modes, projection, primary, target)

    # Minimize at fixed Q, including the positive term during relaxation.
    for matter, reservoir in ((0.7, 0.3), (0.3, 0.7), (0.55, 0.45)):
        for coefficient in (0., threshold/2, threshold, 2*threshold):
            def relaxed(charge):
                def energy(m):
                    p = charge/2 - m
                    rotor = (np.sqrt(matter**2/4 - m**2)
                             - np.sqrt(reservoir**2/4 - p**2))**2
                    contrast = projection @ (2*m*displacement[0] + 2*p*displacement[1])
                    return gamma*rotor + coefficient*(contrast @ contrast)

                bounds = max(-matter/2, (charge-reservoir)/2), min(matter/2, (charge+reservoir)/2)
                solution = minimize_scalar(energy, bounds=bounds, method="bounded",
                                           options={"xatol": 1e-12})
                assert solution.success
                return solution.fun

            step = 0.01
            curvature = (relaxed(step)+relaxed(-step)-2*relaxed(0))/step**2
            np.testing.assert_allclose(curvature, 2*coefficient*weight-gamma/2, atol=3e-9, rtol=0)
    print("All twelve constrained curvature checks passed.")
    # Let an additional mode change central-tile occupation at cost k*eta^2/2.
    k, coefficient, coupling = sp.symbols("k C a", positive=True)
    charge, eta = sp.symbols("Q eta", real=True)
    work = k*eta**2/2 + coefficient*(coupling*charge+eta)**2/12
    optimum = -coefficient*coupling*charge/(6*k+coefficient)
    assert sp.simplify(work.diff(eta).subs(eta, optimum)) == 0
    curvature = sp.simplify(work.subs(eta, optimum).diff(charge, 2))
    assert sp.simplify(curvature - coupling**2/(1/k+6/coefficient)) == 0
    print(f"Extra redistribution stiffness must exceed {gamma/(2*shift**2):.9f} "
          "for a sign change at finite C.")


if __name__ == "__main__":
    projection, grade_one, primary = projector()
    audit_binding(projection, grade_one)
    audit_rotor(projection, grade_one, primary)
