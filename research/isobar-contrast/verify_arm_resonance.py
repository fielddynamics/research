"""Can the 16-tile connection be a persistent resonance? Python 3.10 + NumPy."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path

import numpy as np
from verify_unfolded_fill import analyze, minimal_sets, orbit, sides, neighbors

HERE = Path(__file__).resolve().parent
V = np.array([p for p in product((-1, 1), repeat=3) if np.prod(p) == 1])*8


def children(t):
    a, b, c = np.array(t)
    u, v, w = (b+c)//2, (c+a)//2, (a+b)//2
    return [tuple(sorted(map(tuple, tri))) for tri in
            [(a, v, w), (b, w, u), (c, u, v), (u, v, w)]]


def edges(tiles):
    lookup = {t: j for j, t in enumerate(tiles)}
    assert len(tiles) == len(lookup)
    return [(lookup[t], lookup[u]) for t, row in neighbors(tiles).items() for u in row if t < u]


def stage_ix():
    tiles = []
    h = np.zeros((36, 36))
    for vertices in (V, -V):
        for j in range(4):
            labels = [i for i in range(4) if i != j]
            parts = children(vertices[labels])
            for i in range(4):
                if i == j:
                    h[len(tiles), -4:] = [-1, *(vertices[j]//8)]
                tiles.append(parts[3 if i == j else labels.index(i)])
    h[-4:, :-4] = h[:-4, -4:].T
    bonds = edges(tiles)
    assert len(bonds) == 96
    for i, j in bonds:
        h[i, j] = h[j, i] = -1
    np.testing.assert_array_equal(h[:-4, -4:].T @ h[:-4, -4:], 8*np.eye(4))
    return tiles, h


def refine(tiles, h, k):
    # Extend the repository's 36 -> 132 example by the identical local rule.
    fine = [u for t in tiles for u in children(t)]
    m = len(fine)
    g = np.zeros((m+4, m+4))
    e = np.zeros((m+4, len(h)))
    e[-4:, -4:] = np.eye(4)
    for u in range(m):
        e[u, u//4] = .5
        g[u, u] = h[u//4, u//4]
        g[u, -4:] = h[u//4, -4:]/2
    g[-4:, :-4] = g[:-4, -4:].T
    for u, v in edges(fine):
        if u//4 == v//4:
            g[u, v] = g[v, u] = -k
            g[u, u] += k
            g[v, v] += k
        else:
            g[u, v] = g[v, u] = 2*h[u//4, v//4]
    np.testing.assert_array_equal(e.T @ g @ e, h)
    return fine, g


def model(k):
    tiles, h = stage_ix()
    for _ in range(2):
        tiles, h = refine(tiles, h, k)
    lookup = {t: j for j, t in enumerate(tiles)}
    mesh, adj, center, dist = analyze(8)
    index = {t: lookup[tuple(sorted(tuple(np.array(v) @ V[:3]//8) for v in t))] for t in mesh}
    face = sorted(index.values())
    assert face == list(range(192, 256))
    groups = sorted(tuple(sorted(index[t] for t in group)) for group in minimal_sets(adj, center, dist))
    return h, face, groups, index[center]


def mirror_test():
    mesh, adj, center, dist = analyze(8)
    def mirror(t):
        return tuple(sorted((a, c, b) for a, b, c in t))
    blocks = {orbit(t) | orbit(mirror(t)) for t in mesh if t != center}
    valid = []
    for k in range(len(blocks)+1):
        for parts in combinations(blocks, k):
            s = {center}.union(*parts)
            if not any(sides(t) for t in s):
                continue
            seen, queue = {center}, [center]
            while queue:
                new = (adj[queue.pop()] & s)-seen
                seen.update(new)
                queue.extend(new)
            if seen == s:
                valid.append(len(s))
    assert min(valid) == 22
    return dict(minimum=min(valid), count_at_minimum=valid.count(min(valid)))


def exact_checks(h, face, groups):
    # A witness row has no off-diagonal inputs outside this face and exactly
    # one in the proposed support. It must light up for any nonzero input there.
    bonds = [set(np.flatnonzero(row))-{i} for i, row in enumerate(h)]
    local = {i for i in face if bonds[i] <= set(face)}
    def witnesses(s):
        return {i: int(next(iter(bonds[i] & s))) for i in sorted(local-s) if len(bonds[i] & s) == 1}

    counts = Counter()
    extra = Counter()
    examples = []
    for group in groups:
        s = set(group)
        w = witnesses(s)
        counts[len(set(w.values()))] += 1
        examples.append(dict(occupied=group, forced_empty_to_light=list(w.items())))
        for j in set(face)-s:
            extra[len(set(witnesses(s | {j}).values()))] += 1
    assert min(counts) > 0 and min(extra) > 0 and sum(extra.values()) == 384
    return dict(independent_sources_16=dict(sorted(counts.items())),
                independent_sources_17=dict(sorted(extra.items())), layouts=examples)


def addition_test(h, face, groups, center, k):
    # All 192 outer sites of A and a candidate inside T have unit amplitude.
    # Initially B and the four Origin coordinates are zero. Measure transfer
    # into the remaining empty A time-face sites, not decay out of the system.
    totals = {}
    for phase in (1, -1):
        changes, touching = [], []
        for group in groups:
            x = np.zeros(len(h))
            x[:256] = 1
            empty = sorted(set(face)-set(group))
            x[empty] = 0
            z = h[empty] @ x
            before = z @ z
            # Remove only the central tile. All three of its neighbors are
            # occupied, so every remaining empty row has unchanged input.
            x[center] = 0
            abrupt = (h @ x)[empty+[center]]
            np.testing.assert_array_equal(abrupt[:-1], z)
            assert abrupt[-1] == -3*k and abrupt @ abrupt == before+9*k*k
            x[center] = 1
            for r, j in enumerate(empty):
                after = z + phase*h[empty, j]
                after[r] = 0
                # Compare t^2 coefficients exactly after unit normalization.
                changes.append(int(208*(after @ after)-209*before))
                if np.any(h[j, list(group)]):
                    touching.append(changes[-1])
        assert len(touching) == 108
        totals[str(phase)] = dict(touching_decrease=sum(x < 0 for x in touching),
                                  touching_increase=sum(x > 0 for x in touching),
                                  decrease=sum(x < 0 for x in changes),
                                  equal=changes.count(0), increase=sum(x > 0 for x in changes),
                                  range=[min(changes)/(208*209), max(changes)/(208*209)])
    return totals



def spectral_test(h, face, groups, center):
    # Three independent uniform outer faces in A, no other initial fields.
    source = np.zeros((len(h), 3))
    source[:192] = np.repeat(np.eye(3), 64, axis=0)/8
    ev, u = np.linalg.eigh(h)
    gap = np.diff(ev)
    assert not np.any((gap > 1e-11) & (gap < 1e-9))
    clusters = np.split(np.arange(len(h)), np.flatnonzero(gap > 1e-10)+1)
    residues = np.array([u[:, m] @ (u[:, m].T @ source) for m in clusters])
    np.testing.assert_allclose(residues.sum(axis=0), source, atol=1e-12)
    gram = np.einsum('mij,mik->ijk', residues, residues)
    np.testing.assert_allclose(gram.sum(axis=0), np.eye(3), atol=1e-12)
    common = np.ones(3)/np.sqrt(3)
    turn = np.exp(2j*np.pi*np.arange(3)/3)/np.sqrt(3)
    matrix = gram[face].sum(axis=0)
    evals, basis = np.linalg.eigh(matrix)
    assert min(evals) > .01
    root = (basis / np.sqrt(evals)) @ basis.T
    best = max(float(np.linalg.eigvalsh(root @ gram[list(s)].sum(axis=0) @ root)[-1])
               for s in groups)
    readings = {}
    maps = []
    for name, v in zip(("common", "rotating"), (common, turn)):
        prob = (abs(residues @ v)**2).sum(axis=0)
        total = prob[face].sum()
        maps.append(prob[face]/total)
        shares = prob[np.array(groups)].sum(axis=1)/total
        readings[name] = dict(face_norm_sq=float(total), center_share=float(prob[center]/total),
                              layout_shares=shares.tolist(), best_share=float(max(shares)))
    assert readings["rotating"]["center_share"] < 1e-15
    assert abs(best-max(r["best_share"] for r in readings.values())) < 1e-7
    return dict(eigenspaces=len(clusters), best_any_input=best, **readings), maps


def plot(face, checks, maps):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import matplotlib as mpl
    from matplotlib.patches import Patch
    tiles, h = stage_ix()
    for _ in range(2):
        tiles, h = refine(tiles, h, 1)
    # Omitted vertex V[3]. Barycentric projection onto its opposite face.
    corners = np.array([[0., .8660254], [1., .8660254], [.5, 0.]])
    points = {i: ((np.array(tiles[i]) @ V[:3].T/64 + 1)/4) @ corners for i in face}
    cmap = mpl.colors.LinearSegmentedColormap.from_list("response", ["#edf3f6", "#64c6ba", "#075669", "#10293f"])
    maximum = max(max(m) for m in maps)*100
    norm = mpl.colors.Normalize(0, maximum)
    fig, axes = plt.subplots(1, 3, figsize=(13.2, 5.75))
    fig.subplots_adjust(left=.025, right=.975, top=.74, bottom=.19, wspace=.09)
    ink, grey, gold, red = "#132E44", "#e6edf1", "#edac39", "#bd3f33"
    fig.text(.04, .9, "Can three resonant paths stay isolated?", size=22, weight="bold", color=ink)
    fig.text(.04, .832, "Fourth face of TetA   /   64 tiles   /   two coupled chambers   /   internal coupling κ = 1",
             color="#456077", size=12)
    g = next(item for item in checks["layouts"] if len(item["forced_empty_to_light"]) == 3)
    witness = dict(g["forced_empty_to_light"])
    for j, ax in enumerate(axes):
        ax.axis("off")
        ax.set_aspect("equal")
        ax.set_title(["One minimum layout", "Three inputs in phase", "Inputs 120° apart"][j],
                     color=ink, fontsize=13, weight="bold", pad=11)
        for r, i in enumerate(face):
            color = (gold if i in g["occupied"] else red if i in witness else grey) if j == 0 else cmap(norm(maps[j-1][r]*100))
            ax.fill(*points[i].T, color=color, edgecolor="white", lw=.85)
        for a, b in witness.items() if j == 0 else []:
            ax.annotate("", xy=points[a].mean(axis=0), xytext=points[b].mean(axis=0),
                        arrowprops=dict(arrowstyle="->", color=ink, lw=1.6, shrinkA=0, shrinkB=0))
        if j:
            ax.scatter(*points[255].mean(axis=0), s=210, facecolor="none", edgecolor=ink, lw=1.2)
    axes[0].legend(handles=[Patch(color=gold, label="Occupied"), Patch(color=red, label="Forced response")],
                   loc="upper center", bbox_to_anchor=(.5, -.03), ncol=2, frameon=False)
    bar = fig.colorbar(mpl.cm.ScalarMappable(norm, cmap), cax=fig.add_axes([.42, .145, .46, .023]),
                       orientation="horizontal")
    bar.outline.set_visible(False)
    bar.set_label("Time-averaged share of fourth-face occupation per tile (%)   ·   Center circled", color=ink)
    fig.savefig(HERE/"arm-resonance.png", dpi=160)
    fig.savefig(HERE/"arm-resonance.pdf")
    plt.close(fig)


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    parser.add_argument("--check-repo", action="store_true", help="compare Stage IX against sibling verifier")
    args = parser.parse_args()
    if args.check_repo:
        import sys
        sys.path.insert(0, str(HERE.parent/"electron-configurations/resonant-face-pairs"))
        from verify_torsion_resonance import stage_ix_model
        indices = np.arange(16).reshape(4, 4).T.ravel()
        q = np.r_[indices, indices+16, 32:36]
        np.testing.assert_array_equal(stage_ix()[1], stage_ix_model()[0][np.ix_(q, q)])
    result = dict(mirror=mirror_test(), runs={})
    for k in (1, 4, 16):
        h, face, groups, center = model(k)
        assert center == 255
        checks = exact_checks(h, face, groups)
        if k == 1:
            result["support_checks"] = checks
        assert checks == result["support_checks"]
        spectrum, maps = spectral_test(h, face, groups, center)
        result["runs"][k] = dict(spectrum=spectrum, extra_tile=addition_test(h, face, groups, center, k))
        if args.plot and k == 1:
            plot(face, checks, maps)
        print(k, "maximum path share", spectrum["best_any_input"])
    (HERE/"arm-resonance.json").write_text(json.dumps(result, indent=2)+"\n")


if __name__ == "__main__":
    main()
