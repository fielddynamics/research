"""Test the nested Triforce gates on the existing Stage IX graph and two refinements."""
import argparse
import json
from pathlib import Path

import numpy as np
import sympy as sp

from verify_arm_resonance import stage_ix, refine

HERE = Path(__file__).resolve().parent


def exact():
    _, h = stage_ix()
    np.testing.assert_array_equal(h, h.astype(int))
    H = sp.Matrix(h.astype(int))
    # Face i omits vertex i. Vertex 3 is the shared tip. The time face omits 3.
    # Primary tile j=i is the medial gate, j=3 is the corner at that tip.
    G = [0, 5, 10]
    P = [3, 7, 11]
    big_a, big_b = list(range(12, 16)), list(range(28, 32))
    sources = list(range(12))
    read = sp.eye(3).col_join(sp.ones(1, 3))
    pairs = sp.zeros(3, 12)
    for i in range(3):
        pairs[i, G[i]] = pairs[i, P[i]] = 1
        corners = [j for j in range(4*i, 4*i+4) if j != G[i]]
        assert H[G[i], corners] == -sp.ones(1, 3)
    assert H[big_b, sources] == -read*pairs
    assert read.T*read == sp.eye(3)+sp.ones(3)
    v = sp.Matrix([0,-1,1,0, 1,0,-1,0, -1,1,0,0] + [0]*24)
    w = sp.Matrix([0]*16 + list(v[:12]) + [0]*8)
    assert H*v == H*w == v+w
    ranks = {}
    for name, rows in [('both',big_a+big_b), ('opposite', big_b)]:
        obs = sp.zeros(0, 12)
        a = sp.eye(36)[rows, :]
        ranks[name] = []
        for _ in range(4):
            a = a*H
            obs = obs.col_join(a[:, sources])
            ranks[name].append(obs.rank())
        assert obs.rank() == 11 and obs*v[:12,:] == sp.zeros(obs.rows, 1)
    # All twelve inputs nonzero. The three local gates cancel the tip corners.
    x = v.copy()
    for g, p in zip(G, P):
        x[g], x[p] = 1, -1
    assert (H*x)[big_a+big_b,:].is_zero_matrix
    assert (H**2*x)[big_b,:].is_zero_matrix
    assert list((H**2*x)[big_a,:]) == [4, 4, 4, 6]
    assert list((H**3*x)[big_b,:]) == [-14, -14, -14, -18]
    return dict(transfer=(-H[big_b, sources]).tolist(), ranks=ranks,
                hidden_pattern=list(v[:12]), delayed_pattern=list(x[:12]),
                H2_A=list((H**2*x)[big_a,:]), H3_B=list((H**3*x)[big_b,:]))


def refinement_checks():
    records = []
    for k in (1, 4, 16):
        tiles, h = stage_ix()
        for n in (2, 4):
            tiles, h = refine(tiles, h, k)
            m = n*n
            # Unit norm per primary tile. Each child amplitude is 1/n.
            b = h[28*m:32*m, :12*m].reshape(4*m, 12, m).sum(axis=2)/n
            cols = b[:, [0, 5, 10]]
            np.testing.assert_array_equal(b[:, [3, 7, 11]], cols)
            assert not b[:, [1, 2, 4, 6, 8, 9]].any()
            corner, center = cols[:3*m], cols[3*m:]
            np.testing.assert_array_equal(corner.T@corner, n*np.eye(3))
            np.testing.assert_array_equal(center.T@center, (n-1)*np.eye(3)+np.ones((3, 3)))
            np.testing.assert_array_equal(cols.reshape(4, m, 3).sum(axis=1)/n,
                                          -np.vstack([np.eye(3), np.ones((1, 3))]))
            # Uniform refinement of the hidden coarse mode is not generally hidden.
            v = np.repeat([0,-1,1,0, 1,0,-1,0, -1,1,0,0], m)/n
            initial_a = h[12*m:16*m, :12*m] @ v
            assert np.any(initial_a)
            records.append(dict(kappa=k, dimension=len(h), central_gram=(center.T@center).tolist(),
                                hidden_lift_A_squared=float(initial_a@initial_a)))
    return records


def counts():
    # Same 3+1 rule at two scales. Capacity m per primary tile, not per face.
    rows = []
    for m in (4, 16):
        corners = 3*3*m
        sides = corners+3*m
        rows.append(dict(tile_capacity=m, corners=corners, sides=sides,
                         one_more_block=sides+m, all_fourth_corners=sides+3*m, full=16*m))
        assert sides+m == 13*m
    assert [r["one_more_block"] for r in rows] == [52, 208]
    return rows



def draw():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    ink, teal, gold, purple, violet, grey = "#112F46", "#247E7B", "#F4B24B", "#63549A", "#D6D0EF", "#E0E9EC"
    fig = plt.figure(figsize=(13, 7.3), facecolor="white")
    fig.text(.043, .919, "Three local gates feed a fourth face", color=ink, size=23, weight="bold")
    fig.text(.044, .862, "The three tips marked P fold to one vertex. Each face contains its own central triangle.",
             color="#405C71", size=13)
    net = np.array([[.5, np.sqrt(3)/2], [0., 0.], [1., 0.]])

    def parts(v):
        mid = (v.sum(axis=0)-v)/2
        return [np.vstack((v[i], np.delete(mid, i, axis=0))) for i in range(3)]+[mid]

    def panel(x, y, w, height):
        ax = fig.add_axes([x, y, w, height])
        ax.set(xlim=(-.06, 1.06), ylim=(-.075, .94), aspect="equal")
        ax.axis("off")
        return ax

    def paint(ax, v, color, label="", fg="white", size=13):
        ax.fill(*v.T, fc=color, ec="white", lw=1.7)
        if label:
            ax.text(*v.mean(axis=0), label, ha="center", va="center", color=fg,
                    fontsize=size, weight="bold")

    ax = panel(.017, .14, .498, .677)
    for i, face in enumerate(parts(net)):
        for j, tile in enumerate(parts(face)):
            if i == 3:
                paint(ax, tile, purple if j == 3 else violet, "G" if j == 3 else "T",
                      "white" if j == 3 else purple, 15)
            else:
                paint(ax, tile, gold if j == 3 else teal,
                      f"g{i+1}" if j == 3 else (f"p{i+1}" if j == 0 else ""),
                      ink if j == 3 else "white", 14)
        if i == 3:
            ax.plot(*np.vstack((face,face[0])).T, color=purple, lw=2)
    for v, offset in zip(net, [[0,.042],[-.023,-.035],[.023,-.035]]):
        ax.text(*(v+offset), "P", ha="center", va="center", weight="bold", color=ink, size=13)
    fig.legend(handles=[Patch(color=teal,label="Corner"), Patch(color=gold,label="Local gate"),
                        Patch(color=violet,label="Fourth face"), Patch(color=purple,label="Its center")],
               ncol=4, frameon=False, loc="center", bbox_to_anchor=(.266,.09),
               fontsize=10, handlelength=1.2, columnspacing=1.1)
    fig.text(.535, .752, "A possible filling sequence", size=16, color=ink, weight="bold")
    fig.text(.535, .696, "Assume 16 positions per small triangle and corners first.", color="#405C71", size=11)
    for j, (count, label, total) in enumerate([(9,"Nine corners",144),(12,"Three local gates",192),(13,"One more block",208)]):
        x = .526+j*.154
        a = panel(x, .431, .143, .221)
        for m, v in enumerate(parts(net)):
            for r, u in enumerate(parts(v)):
                col = grey
                if m != 3:
                    col = teal if r != 3 else (gold if count >= 12 else grey)
                elif count == 13 and r == 0:
                    col = purple
                paint(a, u, col)
        fig.text(x+.071, .393, str(total), ha="center", fontsize=16, weight="bold", color=ink)
        fig.text(x+.071, .349, label, ha="center", fontsize=10.5, color=ink)
    fig.text(.535, .262, "What 208 leaves open", size=14, color=ink, weight="bold")
    fig.text(.535, .211, "One corner of the fourth face is shown filled. Any of its three\ncorners could go first. Filling only the center preserves rotation\nbut reverses the corners-first rule.", va="top", linespacing=1.55,
             size=11, color="#405C71")
    fig.savefig(HERE/"nested-gates.png", dpi=170)
    fig.savefig(HERE/"nested-gates.pdf")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    args = parser.parse_args()
    results = dict(primary=exact(), refinements=refinement_checks(), counts=counts())
    (HERE/"nested-gates.json").write_text(json.dumps(results, indent=2, default=int)+"\n")
    if args.plot:
        draw()
    print("Verified local-to-fourth-face response, rank and refinement checks.")
