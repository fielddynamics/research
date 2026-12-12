#!/usr/bin/env python3
"""Verify the conserved hydrogen transition source and Maxwell energy ledger."""

import numpy as np
import sympy as sp
from scipy.constants import alpha, atomic_mass, c, e, epsilon_0, hbar, m_e, m_p
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.special import roots_legendre


DECAY_EXPONENT = sp.Rational(3, 2)
PROFILE_SCALE = 1 / (4 * sp.sqrt(2) * sp.pi)
DIPOLE_LENGTH = 256 / (243 * sp.sqrt(2))
COULOMB = e**2 / (4 * np.pi * epsilon_0)

# NIST ASD 2p levels above 1s, ordered by j=1/2, 3/2, in inverse centimetres.
# Neutral isotope masses in u are for 1H, 4He, 7Li, 9Be, 11B, 12C, 14N, 16O.
ION_DATA = (
    ("H I", 1.00782503223, 82258.9191133, 82259.2850014),
    ("He II", 4.00260325413, 329179.2939406, 329185.15110923),
    ("Li III", 7.0160034366, 740734.34169, 740764.0001941),
    ("Be IV", 9.012183065, 1316979.24398, 1317073.002568),
    ("B V", 11.00930536, 2057998.1095, 2058227.082266),
    ("C VI", 12.0, 2963878.2865, 2964353.25787),
    ("N VII", 14.00307400443, 4034761.9005, 4035642.2253),
    ("O VIII", 15.99491461957, 5270783.2108, 5272285.7548),
)


def coulomb_line(nuclear_charge, nuclear_mass):
    reduced_mass = m_e * nuclear_mass / (m_e + nuclear_mass)
    strength = nuclear_charge * COULOMB
    bohr = hbar**2 / (reduced_mass * strength)
    transition = 3 * reduced_mass * strength**2 / (8 * hbar**2)
    dipole = -e * bohr * float(DIPOLE_LENGTH)
    return bohr, transition / hbar, dipole


def check_source():
    radius, momentum = sp.symbols("r K", positive=True)
    ground = sp.exp(-radius) / sp.sqrt(sp.pi)
    excited_radial = sp.exp(-radius / 2) / (4 * sp.sqrt(2 * sp.pi))

    # For a scalar radial profile the Laplacian uses 2/r. For z times
    # a radial profile it uses 4/r after factoring out z.
    ground_laplacian = ground.diff(radius, 2) + 2 * ground.diff(radius) / radius
    excited_laplacian = excited_radial.diff(radius, 2) + 4 * excited_radial.diff(radius) / radius
    assert sp.simplify(excited_radial * ground_laplacian - ground * excited_laplacian
                       - sp.Rational(3, 4) * ground * excited_radial) == 0
    assert sp.integrate(4 * sp.pi * radius**2 * ground**2, (radius, 0, sp.oo)) == 1
    assert sp.integrate(4 * sp.pi / 3 * radius**4 * excited_radial**2, (radius, 0, sp.oo)) == 1
    profile = PROFILE_SCALE * sp.exp(-DECAY_EXPONENT * radius)
    assert sp.simplify(ground * excited_radial - profile) == 0
    radial_current = excited_radial * ground.diff(radius) - ground * excited_radial.diff(radius)
    assert sp.simplify(radial_current + profile / 2) == 0

    dipole = sp.integrate(4 * sp.pi / 3 * radius**4 * ground * excited_radial,
                          (radius, 0, sp.oo))
    assert sp.simplify(dipole - DIPOLE_LENGTH) == 0
    exponential_transform = sp.integrate(
        4 * sp.pi * radius * sp.exp(-DECAY_EXPONENT * radius) * sp.sin(momentum * radius)
        / momentum, (radius, 0, sp.oo))
    assert sp.simplify(exponential_transform
                       - 8 * sp.pi * DECAY_EXPONENT / (DECAY_EXPONENT**2 + momentum**2)**2) == 0
    static_transverse = (1 + 1 / (2 * DECAY_EXPONENT)) * PROFILE_SCALE
    assert sp.simplify(static_transverse * exponential_transform.subs(momentum, 0)
                       - sp.Rational(3, 4) * dipole) == 0
    print("Exact: normalized 1s and 2p_z states, continuity, dipole and Fourier transform.")


def form_factor(momentum):
    return (1 + (momentum / float(DECAY_EXPONENT))**2)**-2


def check_ion_series():
    print("\nSpectrum   Coulomb (nm)   NIST ASD (nm)   Error (ppm)   Lifetime (ps)")
    for z, (spectrum, isotope_mass, lower_j, upper_j) in enumerate(ION_DATA, start=1):
        nucleus = m_p if z == 1 else isotope_mass * atomic_mass - z * m_e
        bohr, omega, dipole = coulomb_line(z, nucleus)
        momentum = omega * bohr / c
        np.testing.assert_allclose(momentum, 3 * z * alpha / 8, rtol=1e-9)
        factor = form_factor(momentum)
        rate = omega**3 * dipole**2 * factor**2 / (3 * np.pi * epsilon_0 * hbar * c**3)
        wavelength_nm = 2 * np.pi * c / omega * 1e9
        centroid_nm = 1e7 / ((lower_j + 2 * upper_j) / 3)
        error = wavelength_nm / centroid_nm - 1
        assert abs(error) < 0.0011, spectrum
        print(f"{spectrum:8} {wavelength_nm:13.7f} {centroid_nm:15.7f} "
              f"{1e6 * error:13.1f} {1e12 / rate:15.4f}")

    neutral_helium_nm = 58.433436  # NIST strong ground-state singlet resonance
    _, helium_omega, _ = coulomb_line(2, ION_DATA[1][1] * atomic_mass - 2 * m_e)
    incorrect_transfer_nm = 2 * np.pi * c / helium_omega * 1e9
    print(f"Neutral He resonance: {neutral_helium_nm:.6f} nm. "
          f"Direct one-electron substitution gives {incorrect_transfer_nm:.6f} nm.")


def check_fourier_projection(bohr, omega):
    def direct_transverse_integral(momentum):
        # Choose k along x. The azimuthal average around x gives
        # <n_z^2> = (1-u^2)/2, where u = n_x.
        def radial_integrand(radius):
            half_angle, _ = quad(lambda u: 1 + radius * (1 - u**2) / 4, 0, 1,
                                 weight="cos", wvar=momentum * radius)
            return 2 * radius**2 * np.exp(-float(DECAY_EXPONENT) * radius) * half_angle

        integral, _ = quad(radial_integrand, 0, np.inf, epsabs=1e-10)
        return 2 * np.pi * float(PROFILE_SCALE) * integral

    zero = direct_transverse_integral(0)
    np.testing.assert_allclose(zero, 0.75 * float(DIPOLE_LENGTH), rtol=2e-12)
    for momentum in (omega * bohr / c, 0.3, 1.5, 3.0):
        numeric = direct_transverse_integral(momentum) / zero
        np.testing.assert_allclose(numeric, form_factor(momentum), rtol=2e-8)
    print("Direct current quadrature agrees with the transverse form factor at four momenta.")


def check_poynting_flux(omega, dipole, on_shell_factor):
    cosines, weights = roots_legendre(24)
    directions = np.column_stack((np.sqrt(1 - cosines**2), np.zeros_like(cosines), cosines))
    z_axis = np.array([0., 0., 1.])
    transverse = z_axis - cosines[:, None] * directions
    current = -1j * omega * dipole * on_shell_factor * transverse
    expected = omega**4 * dipole**2 * on_shell_factor**2 / (12 * np.pi * epsilon_0 * c**3)

    for dressing in (0.5, 1.0, 2.0):
        permittivity = epsilon_0 * dressing
        permeability = 1 / (permittivity * c**2)
        for radius in (1e-3, 3e-3):
            field = (1j * omega * permeability * np.exp(1j * omega * radius / c)
                     / (4 * np.pi * radius)) * current
            magnetic = np.cross(directions, field) / c
            flux = np.cross(field, magnetic.conj()).real / (2 * permeability)
            radial_flux = np.einsum("ij,ij->i", directions, flux)
            np.testing.assert_allclose(np.einsum("ij,ij->i", directions, field), 0,
                                       atol=np.max(np.abs(field)) * 2e-15)
            np.testing.assert_allclose(radial_flux, np.max(radial_flux) * (1 - cosines**2)
                                       / np.max(1 - cosines**2), rtol=3e-14)
            total = 2 * np.pi * radius**2 * (weights @ radial_flux)
            np.testing.assert_allclose(total, expected / dressing, rtol=2e-14)
    print(f"Outgoing coherent power: {expected:.8e} W (sphere integration and dressing checked).")
    return expected


def evolve_vacuum_bath(omega, bohr, rate, half_band, spacing, scaled_time):
    bins_per_side = round(half_band / spacing)
    detuning = spacing * np.arange(-bins_per_side, bins_per_side + 1)
    frequencies = omega + rate * detuning
    assert np.all(frequencies > 0)
    spectral_shape = (frequencies / omega) * (
        form_factor(frequencies * bohr / c) / form_factor(omega * bohr / c))**2
    couplings = np.sqrt(spacing * spectral_shape / (2 * np.pi))

    # H/(hbar A) after subtracting the carrier in the one-excitation sector.
    generator = np.diag(np.r_[0., detuning])
    generator[0, 1:] = generator[1:, 0] = couplings
    energies, modes = eigh(generator)
    state = modes @ (modes[0, :, None] * np.exp(-1j * energies[:, None] * scaled_time))
    atom = abs(state[0])**2
    photons = abs(state[1:])**2
    interaction = 2 * (state[0].conj() * (couplings @ state[1:])).real

    # Check both the small rotating-frame energy and the full lab-frame energy.
    excitation = atom + photons.sum(axis=0)
    rotating_energy = detuning @ photons + interaction
    field_energy = (frequencies / omega) @ photons
    lab_energy = atom + field_energy + (rate / omega) * interaction
    np.testing.assert_allclose(excitation, 1, atol=2e-12, rtol=0)
    np.testing.assert_allclose(rotating_energy, 0, atol=2e-11, rtol=0)
    np.testing.assert_allclose(lab_energy, 1, atol=2e-12, rtol=0)
    np.testing.assert_allclose(state[0, 0], 1, atol=2e-12, rtol=0)
    np.testing.assert_allclose(state[1:, 0], 0, atol=2e-12, rtol=0)

    error = np.max(abs(atom - np.exp(-scaled_time)))
    print(f"Vacuum bath ±{half_band:g} linewidths, spacing {spacing:g}: "
          f"survival error {error:.3e}, lab-energy residual {np.max(abs(lab_energy - 1)):.3e}, "
          f"rotating-energy residual {np.max(abs(rotating_energy)):.3e}.")
    return atom, field_energy, error


def main():
    check_source()
    bohr, omega, dipole = coulomb_line(1, m_p)
    transition = hbar * omega
    np.testing.assert_allclose(omega * bohr / c, 3 * alpha / 8, rtol=1e-9)
    on_shell_factor = form_factor(omega * bohr / c)
    check_fourier_projection(bohr, omega)
    power = check_poynting_flux(omega, dipole, on_shell_factor)
    rate = omega**3 * dipole**2 * on_shell_factor**2 / (3 * np.pi * epsilon_0 * hbar * c**3)
    np.testing.assert_allclose(power / transition, rate / 4, rtol=2e-14)
    print(f"Hydrogen line: {transition / e:.8f} eV, {2 * np.pi * c / omega * 1e9:.8f} nm.")
    print(f"On-shell power factor {on_shell_factor**2:.10f}, A={rate:.8e} s^-1, "
          f"lifetime={1e9 / rate:.8f} ns.")

    scaled_time = np.unique(np.r_[np.linspace(0, 0.12, 121), np.linspace(0, 4, 401)])
    _, _, coarse_error = evolve_vacuum_bath(omega, bohr, rate, 40, 0.25, scaled_time)
    atom, field, wide_error = evolve_vacuum_bath(omega, bohr, rate, 120, 0.25, scaled_time)
    refined_atom, refined_field, refined_error = evolve_vacuum_bath(
        omega, bohr, rate, 120, 0.125, scaled_time)
    assert refined_error < coarse_error / 2
    assert wide_error < 0.008 and refined_error < 0.008
    np.testing.assert_allclose(atom, refined_atom, atol=2e-5, rtol=0)
    np.testing.assert_allclose(field, refined_field, atol=2e-5, rtol=0)
    assert refined_field[-1] > 0.98
    print(f"At four lifetimes: atom={refined_atom[-1]:.8f}, "
          f"photon energy={refined_field[-1]:.8f} of the starting transition energy.")
    check_ion_series()


if __name__ == "__main__":
    main()
