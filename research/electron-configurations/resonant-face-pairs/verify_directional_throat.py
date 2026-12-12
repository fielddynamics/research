#!/usr/bin/env python3
"""Project the winding coherence into the paired Origin and compare d/f poles."""

import argparse
from pathlib import Path

import numpy as np
from scipy.linalg import block_diag
import sympy as sp

from verify_face_pairs import PAIRS, TETRAHEDRON
from verify_mediated_exchange import full_generator, native_cell


def matching_labels():
    directions = np.array(TETRAHEDRON)
    return tuple(
        None if i == j else int(np.flatnonzero(directions[i] == directions[j])[0])
        for i, j in PAIRS
    )


def coherence_weights(axis):
    """Return the negative real-pair coherence divided by its matching mean."""
    axis = np.asarray(axis, dtype=float)
    axis = axis / np.linalg.norm(axis)
    directions = np.array(TETRAHEDRON)
    coherence = directions@(np.eye(3) - np.outer(axis, axis))@directions.T/2
    labels = matching_labels()
    flattened = coherence.ravel()
    means = np.array([
        -np.mean([value for label, value in zip(labels, flattened) if label == family])
        for family in range(3)
    ])
    weights = means/means.mean()
    np.testing.assert_allclose(weights, 3*axis**2, atol=1e-14)
    return weights


def analytic_weights(axis):
    axis = np.asarray(axis, dtype=float)
    axis = axis/np.linalg.norm(axis)
    matching = 3*axis**2
    radius = np.sqrt(np.sum((matching - 1)**2)/6)
    d = np.array([1-radius, 1+radius])
    f = (3-matching)/2
    return np.maximum(d, 0), np.maximum(f, 0)


def binding_pole(weights, detuning):
    weights = np.asarray(weights)
    # Rationalized to keep the small-weight result accurate near a dark contact.
    coupling_sq = (detuning + 1)*weights**2
    return -2*coupling_sq/(detuning + np.sqrt(detuning**2 + 4*coupling_sq))


def verify_compressions():
    """Check the two angular compression formulas for arbitrary matching weights."""
    m = sp.Matrix(sp.symbols("m1 m2 m3", real=True))
    centered = m - sum(m)*sp.ones(3, 1)/3
    project = sp.eye(3) - sp.ones(3)/3
    anisotropy = project*sp.diag(*centered)*project
    assert sp.trace(anisotropy).expand() == 0
    expected = centered.dot(centered)*project/6
    assert (anisotropy**2 - expected).applyfunc(sp.expand).is_zero_matrix

    tetra = [sp.Matrix(vertex) for vertex in TETRAHEDRON]
    triplet = sp.Matrix.vstack(*(tetra[i].cross(tetra[j]).T/2 for i, j in PAIRS))
    values = [0 if i is None else m[i] for i in matching_labels()]
    assert triplet.T*triplet == 8*sp.eye(3)
    expected = (sum(m)*sp.eye(3) - sp.diag(*m))/2
    assert (triplet.T*sp.diag(*values)*triplet/8 - expected).applyfunc(sp.expand).is_zero_matrix


def check_native_spectrum(cell, axis, detuning):
    chamber, _, basis, parity, central_a, central_b = cell
    matching = coherence_weights(axis)
    values = np.array([0 if label is None else matching[label] for label in matching_labels()])
    weight = basis.T@(values[:, None]*basis)
    np.testing.assert_allclose(weight@parity, parity@weight, atol=1e-13)
    analytic = analytic_weights(axis)
    for sector, target in zip((slice(0, 2), slice(2, 5)), analytic):
        np.testing.assert_allclose(np.linalg.eigvalsh(weight[sector, sector]), np.sort(target), atol=2e-13)

    generator = full_generator(chamber, basis, parity, central_a, central_b, detuning, weight=weight)
    embedding = block_diag(basis, basis, np.zeros((4, 0)), np.eye(10))
    assert embedding.shape == (46, 20)
    generator_reduced = embedding.T@generator@embedding
    np.testing.assert_allclose(generator@embedding, embedding@generator_reduced, atol=5e-13)
    energies = []
    for coordinates, target, sign in zip((np.arange(2), np.arange(2, 5)), analytic, (1, -1)):
        indices = np.concatenate([coordinates + 5*block for block in range(4)])
        block = generator_reduced[np.ix_(indices, indices)]
        measured = np.linalg.eigvalsh(block)
        low = binding_pole(target, detuning)
        expected = np.concatenate((low, -low, low-detuning, detuning-low))
        np.testing.assert_allclose(measured, np.sort(expected), atol=7e-13, rtol=1e-13)
        # A chamber pole can cross a different channel's high Origin pole.
        # Select the chamber branch by exchange parity rather than energy sorting.
        chamber_mode = np.eye(5)[:, coordinates]/np.sqrt(2)
        origin_mode = np.eye(5)[:, coordinates]
        zeros = np.zeros_like(chamber_mode)
        upper = np.block([
            [chamber_mode, zeros],
            [sign*chamber_mode, zeros],
            [zeros, origin_mode],
            [zeros, zeros],
        ])
        upper_block = upper.T@generator_reduced@upper
        np.testing.assert_allclose(generator_reduced@upper, upper@upper_block, atol=7e-13)
        lower_poles = np.linalg.eigvalsh(upper_block)[:len(target)]
        np.testing.assert_allclose(lower_poles, np.sort(low), atol=7e-13)
        energies.append(np.where(abs(lower_poles) < 1e-12, 0, lower_poles))
    binding = -energies[1]
    f_weights = np.sqrt(binding*(binding + detuning)/(detuning + 1))
    inferred = np.sort(1 - 2*f_weights/3)
    squared_axis = np.sort(np.asarray(axis, dtype=float)**2/np.dot(axis, axis))
    np.testing.assert_allclose(inferred, squared_axis, atol=3e-13)
    return energies


def draw_spectrum(path, detuning):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    limit = np.arccos(1/np.sqrt(3))
    angles = np.linspace(0, limit, 200)
    directions = [(np.sin(t)/np.sqrt(2), np.sin(t)/np.sqrt(2), np.cos(t)) for t in angles]
    levels = [np.array([np.sort(binding_pole(analytic_weights(h)[i], detuning))
                       for h in directions]) for i in (0, 1)]
    display_angle = np.degrees(angles)
    fig, (spectrum, gap) = plt.subplots(1, 2, figsize=(10.4, 4.7), gridspec_kw={"width_ratios": [3, 2]})
    ink, teal, ochre, grid = "#18334A", "#007C82", "#B85016", "#D9E1E5"
    fig.subplots_adjust(left=0.10, right=0.965, bottom=0.19, top=0.74, wspace=0.34)
    fig.text(0.10, 0.93, "Winding direction changes the throat spectrum", fontsize=18,
             fontweight="bold", color=ink, va="top")
    fig.text(0.10, 0.84, f"Paired Origin model  ·  Detuning {detuning:g}  ·  Energies in model units",
             fontsize=10, color=ink)
    for values, color, name, style in zip(levels, (teal, ochre), ("d doublet", "f triplet"), ("-", "--")):
        for j, level in enumerate(values.T):
            spectrum.plot(display_angle, level, color=color, ls=style, lw=2, label=name if j == 0 else None)
        spectrum.plot(display_angle, values.mean(axis=1), color=color, ls=":", lw=1.5)
    spectrum.set_title("Lower poles and group averages", loc="left", fontsize=11, fontweight="bold", color=ink)
    spectrum.set_ylabel("Energy relative to bare chamber level")
    spectrum.legend(frameon=False, loc="lower right", fontsize=9)
    separation = levels[1].mean(axis=1) - levels[0].mean(axis=1)
    gap.fill_between(display_angle, 0, separation, color=teal, alpha=0.15)
    gap.plot(display_angle, separation, color=ink, lw=2.3)
    gap.set_title("Difference between group averages", loc="left", fontsize=11, fontweight="bold", color=ink)
    gap.set_ylabel("Mean f − mean d")
    gap.set_ylim(bottom=0)
    for ax in (spectrum, gap):
        ax.set_xlim(0, display_angle[-1])
        ax.set_xticks([0, 25, display_angle[-1]], ["Cube axis", "25°", "Body diagonal"])
        labels = ax.get_xticklabels()
        labels[0].set_ha("left")
        labels[-1].set_ha("right")
        ax.grid(axis="y", color=grid, lw=0.8)
        ax.set_axisbelow(True)
        ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.10, 0.06, "Dotted lines show group averages. The f triplet has a repeated level along this path.",
             fontsize=9, color=ink)
    fig.savefig(path, dpi=220, metadata={"CreationDate": None, "ModDate": None}
                if path.suffix == ".pdf" else None)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", type=Path, help="Write the angle sweep to a PNG or PDF.")
    args = parser.parse_args()
    verify_compressions()
    cell = native_cell()
    print("detuning  winding          d lower poles            f lower poles             mean f - mean d")
    for detuning in (2, 18, 98):
        for label, axis in (("cube axis", (0, 0, 1)), ("body diagonal", (1, 1, 1))):
            d, f = check_native_spectrum(cell, axis, detuning)
            gap = f.mean() - d.mean()
            d_levels = ", ".join(f"{value:+.6f}" for value in d)
            f_levels = ", ".join(f"{value:+.6f}" for value in f)
            print(f"{detuning:8g}  {label:14}  {d_levels:22}  {f_levels:31}  {gap:+.8f}")
    for angle in np.linspace(0, np.arccos(1/np.sqrt(3)), 21):
        axis = (np.sin(angle)/np.sqrt(2), np.sin(angle)/np.sqrt(2), np.cos(angle))
        d, f = check_native_spectrum(cell, axis, 18)
        assert f.mean() - d.mean() >= -1e-13
    if args.figure is not None:
        draw_spectrum(args.figure, detuning=18)
    print("Exact compression, embedded spectrum, and direction sweep passed.")


if __name__ == "__main__":
    main()
