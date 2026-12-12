"""Exact triangular mesh checks. Only the optional plot needs matplotlib."""
import argparse
from collections import Counter, defaultdict, deque
from itertools import combinations, permutations
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def grid(n):
    # A unit tile is the unordered triple of its barycentric lattice vertices.
    def step(v, j, sign):
        return tuple(x + sign*(i == j) for i, x in enumerate(v))

    tiles = set()
    for sign, height in [(1, n-1), (-1, n+1)]:
        for x in range(height+1):
            for y in range(height-x+1):
                v = x, y, height-x-y
                t = tuple(sorted(step(v, i, sign) for i in range(3)))
                if min(min(w) for w in t) >= 0:
                    tiles.add(t)
    assert len(tiles) == n*n
    return tiles


def rotate(t):
    return tuple(sorted((z, x, y) for x, y, z in t))


def orbit(t):
    return frozenset([t, rotate(t), rotate(rotate(t))])


def neighbors(tiles, contact=2):
    hits = defaultdict(list)
    for t in sorted(tiles):
        for portion in combinations(t, contact):
            hits[portion].append(t)
    adj = {t: set() for t in tiles}
    for group in hits.values():
        for t, u in combinations(group, 2):
            adj[t].add(u)
            adj[u].add(t)
    return adj


def sides(t):
    return {i for i in range(3) if sum(v[i] == 0 for v in t) == 2}


def distance(adj, seeds):
    q = deque(seeds)
    d = dict.fromkeys(q, 0)
    while q:
        t = q.popleft()
        for u in adj[t]:
            if u not in d:
                d[u] = d[t]+1
                q.append(u)
    return d


def row(t):
    return sum(t[0])-min(v[0] for v in t)


def analyze(n, contact=2):
    tiles = grid(n)
    adj = neighbors(tiles, contact)
    assert Counter(map(row, tiles)) == {i: 2*i-1 for i in range(1, n+1)}
    center, = [t for t in tiles if rotate(t) == t]
    rim = {t for t in tiles if sides(t)}
    d = distance(adj, rim)
    depth = d[center]
    assert len(d) == n*n and all(d[t] == d[rotate(t)] for t in tiles)
    if contact == 2:
        assert depth == (2*n-1)//3
        assert len(rim) == 3*n-3
        # From the common tip, an edge-distance ball of radius 2r-2
        # within a side is exactly the triangular prefix of r rows.
        radial = distance(adj, [t for t in tiles if row(t) == 1])
        assert all((radial[t]+1)//2+1 == row(t) for t in tiles)
    return tiles, adj, center, d


def minimal_sets(adj, center, d):
    # At equality there is exactly one C3 orbit in each distance layer.
    # Rotating any link between consecutive orbits gives a link from
    # every member of the upper orbit, so descending paths exhaust the ties.
    def descend(t, path):
        path = path | orbit(t)
        if d[t] == 0:
            yield path
        for u in sorted(adj[t]):
            if d[u] == d[t]-1:
                yield from descend(u, path)
    return set(descend(center, frozenset()))


def register():
    outcomes = Counter()
    for order in permutations(range(4)):
        finish = [max(order.index(j)+1 for j in range(4) if j != i) for i in range(4)]
        assert sorted(finish) == [3, 4, 4, 4]
        outcomes[finish[0]] += 1
    assert outcomes == {3: 6, 4: 18}
    return dict(sorted(outcomes.items()))


def verify():
    out = {"time_face_first_visit_completion": register(), "meshes": []}
    for n in (2, 4, 8, 16, 32):
        tiles, adj, center, d = analyze(n)
        _, _, _, point = analyze(n, contact=1)
        out["meshes"].append(dict(side=n, outer=3*n*n, center_distance=d[center],
                                  min_extra=1+3*d[center], total=3*n*n+1+3*d[center],
                                  min_extra_allow_point_contact=1+3*point[center]))
    tiles, adj, center, d = analyze(8)
    candidates = minimal_sets(adj, center, d)
    for group in candidates:
        assert len(group) == 16 and {rotate(t) for t in group} == group
        assert set().union(*(sides(t) for t in group)) == {0, 1, 2}
        subgraph = {t: adj[t] & group for t in group}
        assert set(distance(subgraph, [center])) == group
        assert Counter(d[t] for t in group) == {0: 3, 1: 3, 2: 3, 3: 3, 4: 3, 5: 1}
    out["minimum_layouts"] = len(candidates)
    out["outer_rows"] = [3*r*r for r in range(1, 9)]
    out["edge_inward"] = [192+sum(d[t] <= k for t in tiles) for k in range(d[center]+1)]
    out["three_paths"] = [192+sum(d[t] <= k for t in next(iter(candidates)))
                          for k in range(d[center]+1)]
    # Select a layout for the figure with contacts as near the side midpoints as possible.
    def score(group):
        return (sum(sum(x*x for x in v) for t in group if sides(t) for v in t), sorted(group))
    chosen = min(candidates, key=score)
    out["illustrated_triangles"] = [dict(layer=d[t], vertices=t) for t in sorted(chosen)]
    return out, chosen, d



def draw(chosen, d):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import math

    ink, grey, teal, gold, red = "#122E42", "#DFE7EC", "#19847B", "#EDAD42", "#BC4938"
    fig = plt.figure(figsize=(12.8, 8.55), facecolor="white")
    fig.text(.042, .936, "How three faces fill around one shared tip", size=23,
             weight="bold", color=ink)
    fig.text(.043, .889, "A proposed row-by-row fill on the unfolded tetrahedron   /   64 tiles per face",
             color="#415970", size=13)
    h = math.sqrt(3)/2
    corners = ((.5, h), (0., 0.), (1., 0.))

    def mid(x, y):
        return tuple((a+b)/2 for a, b in zip(x, y))

    base = [mid(corners[(i+1)%3], corners[(i+2)%3]) for i in range(3)]
    faces = [(corners[i], base[(i+2)%3], base[(i+1)%3]) for i in range(3)]

    def paint(ax, verts, color):
        for t in sorted(d):
            pts = [tuple(sum(a*b for a, b in zip(v, component))/8 for component in zip(*verts))
                   for v in t]
            ax.fill(*zip(*pts), color=color(t), edgecolor="white", lw=.52)
        ax.plot(*zip(*list(verts), verts[0]), color=ink, lw=1.2, solid_joinstyle="round")

    def axes(x, y, w, height):
        ax = fig.add_axes((x, y, w, height))
        ax.set(xlim=(-.052, 1.052), ylim=(-.05, h+.061), aspect="equal")
        ax.axis("off")
        return ax

    for i, (r, caption) in enumerate([(1, "One shared tip"), (4, "Four rows"), (7, "Seven rows"), (8, "All sides full")]):
        x = .135+i*.243
        ax = axes(x-.115, .532, .23, .314)
        for face in faces:
            paint(ax, face, lambda t: teal if row(t) <= r else grey)
        paint(ax, base, lambda t: "#F9EFD8")
        if i == 0:
            for j, (a, b) in enumerate(corners):
                ax.text(a+(0, -.008, .008)[j], b+(.031, -.033, -.033)[j],
                        "P", ha="center", va="center", color=ink, weight="bold")
        if i == 3:
            ax.text(.5, h/3, "T", color=ink, weight="bold", fontsize=14, ha="center", va="center")
        fig.text(x, .495, f"{caption}  ·  {3*r*r}", color=ink, ha="center", size=12, weight="bold")
    fig.add_artist(plt.Line2D((.042, .958), (.45, .45), transform=fig.transFigure, color=grey))
    ax = axes(.03, .033, .345, .373)
    paint(ax, [(0.5, 0.), (1., h), (0., h)],
          lambda t: (red if d[t] == 5 else gold) if t in chosen else "#EFF2F4")
    fig.text(.405, .368, "Inside the fourth face", size=18, weight="bold", color=ink)
    fig.text(.405, .310, "Each gold arm starts on a different shared edge.\nThe three arms meet at one red tile.",
             size=12.5, linespacing=1.45, va="top", color=ink)
    fig.text(.405, .185, "192  +  3 × 5  +  1  =  208", color=ink, size=21, weight="bold")
    fig.text(.405, .127, "This is one of eight minimum layouts under 120° rotation\nand full-edge contact. The geometry leaves the order open.",
             va="top", linespacing=1.5, size=11.5, color="#415970")
    fig.savefig(HERE/"unfolded-fill.png", dpi=170)
    fig.savefig(HERE/"unfolded-fill.pdf")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    out, chosen, d = verify()
    assert out["minimum_layouts"] == 8 and out["three_paths"][-1] == 208
    (HERE/"unfolded-fill.json").write_text(json.dumps(out, indent=2)+"\n")
    if parser.parse_args().plot:
        draw(chosen, d)
    print("Verified rotation, face rows, shortest connections and historical vertex orders.")
