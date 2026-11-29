"""Draw the two diagrams for the 'Further algebra and relation to GFD' sections.

16: the Flower of Life as the identical-cube tiling seen along the 1-I body diagonal.
17: the eightfold flywheel as four vortex tubes through the Field Origin.
Run from this directory: python draw_gfd_relations.py
"""
import itertools as it
from pathlib import Path
import numpy as np

OUT = Path(__file__).parent / 'figures'
A_COL, B_COL, INK, MUTE, BG, GRID = '#2563a8', '#c2571a', '#1f2328', '#6b7280', '#ffffff', '#c9ced6'
FONT = "font-family='Helvetica, Arial, sans-serif'"


def text(x, y, s, size=15, col=INK, anchor='middle', weight='normal'):
    return f"<text x='{x:.1f}' y='{y:.1f}' {FONT} font-size='{size}' fill='{col}' text-anchor='{anchor}' font-weight='{weight}'>{s}</text>"


def svg(w, h, body, title):
    title = title.replace("'", '&#39;')
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' role='img' "
            f"aria-label='{title}'><title>{title}</title><rect width='{w}' height='{h}' fill='{BG}'/>{body}</svg>\n")


def flower():
    n = np.ones(3) / np.sqrt(3)
    e1 = np.array([1, -1, 0]) / np.sqrt(2); e2 = np.cross(n, e1)
    to2 = lambda p: np.array([p @ e1, p @ e2])
    r = np.sqrt(8 / 3)
    pts = np.array([c for c in it.product(range(-7, 8, 2), repeat=3)], float)
    P = np.unique(np.round([to2(p) for p in pts], 9), axis=0)
    centre = to2(np.ones(3))                                   # the cube at the origin: its 1 and I corners
    P = P - centre
    scale, cx, cy = 58, 360, 375
    xy = lambda p: (cx + scale * p[0], cy - scale * p[1])
    body = text(360, 38, 'The Flower of Life is the cube tiling seen along a body diagonal', 19, weight='bold')
    body += text(360, 62, 'Corners of identical cubes, viewed along the axis through a cube\'s 1 and I corners', 14, MUTE)
    near = [p for p in P if np.linalg.norm(p) <= 2 * r + 1e-6]
    for p in near:                                              # the flower: 19 circles
        x, y = xy(p)
        body += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{scale * r:.1f}' fill='none' stroke='{GRID}' stroke-width='1.3'/>"
    corners = {s: to2(np.array(s, float)) - centre for s in it.product([1, -1], repeat=3)}
    name = {(1, 1, 1): '1', (-1, -1, -1): 'I', (-1, 1, 1): 'e₁', (1, -1, 1): 'e₂', (1, 1, -1): 'e₃',
            (-1, -1, 1): 'e₁₂', (-1, 1, -1): 'e₁₃', (1, -1, -1): 'e₂₃'}
    ring = [s for s in corners if np.linalg.norm(corners[s]) > 1e-6]
    for s in ring:                                              # the seed: one cube's petals
        x, y = xy(corners[s])
        col = A_COL if np.prod(s) == 1 else B_COL
        body += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{scale * r:.1f}' fill='none' stroke='{col}' stroke-width='2.2' stroke-opacity='0.75'/>"
    x0, y0 = xy(np.zeros(2))
    body += f"<circle cx='{x0:.1f}' cy='{y0:.1f}' r='{scale * r:.1f}' fill='none' stroke='{INK}' stroke-width='2.4'/>"
    for p in near:
        x, y = xy(p)
        body += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='3' fill='{MUTE}'/>"
    for s in ring:
        x, y = xy(corners[s])
        col = A_COL if np.prod(s) == 1 else B_COL
        role = 'B' if np.prod(s) == 1 else 'E'
        body += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='16' fill='{BG}' stroke='{col}' stroke-width='2.5'/>" + text(x, y + 5, name[s], 13, col, weight='bold')
        dx, dy = corners[s] / np.linalg.norm(corners[s])
        body += text(x + 30 * dx, y - 30 * dy + 5, role, 13, col, weight='bold')
    body += f"<circle cx='{x0:.1f}' cy='{y0:.1f}' r='18' fill='{BG}' stroke='{INK}' stroke-width='2.5'/>" + text(x0, y0 + 5, '1, I', 12, INK, weight='bold')
    ly = 680
    body += text(40, ly, 'Grey: corners of the tiling project to a triangular lattice of spacing √(8/3); circles of that radius give the flower.', 13, MUTE, 'start')
    body += text(40, ly + 20, 'Colour: one cube is the seed. Its 1 and I corners sit at the centre; its six field corners alternate', 13, MUTE, 'start')
    body += text(40, ly + 40, f"between TetA's B corners (blue) and TetB's E corners (orange). Each petal passes through the centre.", 13, MUTE, 'start')
    (OUT / '16-flower-of-life-from-the-cube-tiling.svg').write_text(
        svg(720, 745, body, 'The Flower of Life as the identical-cube tiling seen along a body diagonal'))


def tubes():
    S = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)
    proj = lambda p, cx=360, cy=320, r=150: (cx + r * (0.95 * p[0] - 0.55 * p[1]), cy + r * (-0.95 * p[2] + 0.32 * p[1]))
    body = text(360, 38, 'The flywheel as four vortex tubes through the Field Origin', 19, weight='bold')
    body += text(360, 62, 'Each TetA stellation and its antipodal TetB stellation circulate the same way about their common axis', 14, MUTE)
    corners = list(it.product([1, -1], repeat=3))
    for a, b in it.combinations(corners, 2):
        if sum(x != y for x, y in zip(a, b)) == 1:
            p, q = proj(np.array(a, float)), proj(np.array(b, float))
            body += f"<line x1='{p[0]:.1f}' y1='{p[1]:.1f}' x2='{q[0]:.1f}' y2='{q[1]:.1f}' stroke='{GRID}' stroke-width='1.2'/>"
    for i, s in enumerate(S):                                   # the four tubes
        p, q = proj(s), proj(-s)
        body += f"<line x1='{p[0]:.1f}' y1='{p[1]:.1f}' x2='{q[0]:.1f}' y2='{q[1]:.1f}' stroke='{INK}' stroke-width='7' stroke-opacity='0.13' stroke-linecap='round'/>"
        body += f"<line x1='{p[0]:.1f}' y1='{p[1]:.1f}' x2='{q[0]:.1f}' y2='{q[1]:.1f}' stroke='{INK}' stroke-width='1.6'/>"
    def swirl(center, axis, col):
        a = axis / np.linalg.norm(axis)
        u = np.cross(a, [1, 0, 0] if abs(a[0]) < .9 else [0, 1, 0]); u /= np.linalg.norm(u); v = np.cross(a, u)
        th = np.linspace(0.2, 2 * np.pi - 0.5, 40)
        ring = [proj(center + 0.28 * (np.cos(t) * u + np.sin(t) * v)) for t in th]
        d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in ring)
        (x1, y1), (x2, y2) = ring[-2], ring[-1]
        ang = np.degrees(np.arctan2(y2 - y1, x2 - x1))
        head = f"<polygon points='0,0 -11,-5 -11,5' fill='{col}' transform='translate({x2:.1f},{y2:.1f}) rotate({ang:.1f})'/>"
        return f"<path d='{d}' fill='none' stroke='{col}' stroke-width='2.4'/>" + head
    for s in S:                                                  # same sense about +s at both ends
        body += swirl(0.72 * s, s, A_COL) + swirl(-0.72 * s, s, B_COL)
    for s in S:
        for sign, col in ((1, A_COL), (-1, B_COL)):
            x, y = proj(sign * s)
            body += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='9' fill='{BG}' stroke='{col}' stroke-width='2.5'/>"
    x, y = proj(np.zeros(3))
    body += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='11' fill='{INK}'/>" + text(x + 16, y + 26, 'Field Origin', 14, INK, 'start', 'bold')
    ly = 560
    body += f"<rect x='40' y='{ly - 12}' width='14' height='14' fill='{A_COL}'/>" + text(62, ly, 'TetA stellation: outward ring current j(s) = A₀ s·C', 14, INK, 'start')
    body += f"<rect x='40' y='{ly + 12}' width='14' height='14' fill='{B_COL}'/>" + text(62, ly + 24, 'TetB stellation: j(−s) = −j(s), the same circulation about the same axis', 14, INK, 'start')
    body += text(40, ly + 54, 'Four tubes, one per tetrad axis, rebuild the collective rotation: C = Sᵀ j_A / (4A₀), since SᵀS = 4I.', 13, MUTE, 'start')
    body += text(40, ly + 74, 'As in Helmholtz\'s theorem, each tube keeps its circulation and passes through the throat rather than ending.', 13, MUTE, 'start')
    (OUT / '17-flywheel-as-four-vortex-tubes.svg').write_text(
        svg(720, 660, body, 'The eightfold flywheel as four vortex tubes through the Field Origin'))


if __name__ == '__main__':
    flower(); tubes(); print('wrote figures 16 and 17')
