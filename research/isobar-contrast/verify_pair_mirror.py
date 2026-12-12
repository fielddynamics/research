"""Recheck the visual mirror hypothesis using the same AME2020 gap losses."""
import argparse
from pathlib import Path

import numpy as np

from verify_pair_response import LIGHT, HEAVY, all_gaps, data, mae, measured, predicted

K = np.arange(1, 10)
EARLY = K <= 8


def residuals(d, model="one_gate_face"):
    return np.array([1000*(measured(d, r, K)-predicted(r, K)[model])
                     for r in (LIGHT, HEAVY)])  # keV, measured loss minus trial


def angle(x, y):
    """Direction of the best orthogonal line through the zero-error origin."""
    theta = np.degrees(0.5*np.arctan2(2*x@y, x@x-y@y))
    axis = np.array([np.cos(np.radians(theta)), np.sin(np.radians(theta))])
    a = np.stack([x, y])
    np.testing.assert_allclose((axis@a)@(axis@a), np.linalg.eigvalsh(a@a.T)[-1])
    return theta


def report(label, x, y):
    common, opposite = (x+y)/2, (x-y)/2
    total = x@x+y@y
    np.testing.assert_allclose(total, 2*(common@common+opposite@opposite))
    print(f"{label}: {sum(x*y < 0)}/{len(x)} opposite, r={np.corrcoef(x,y)[0,1]:+.3f}, "
          f"opposite squared share={2*(opposite@opposite)/total:.3f}, "
          f"angle={angle(x,y):+.2f} deg, mirror MAE={mae(y+x):.2f}, "
          f"copy={mae(y-x):.2f}, zero Pb residual={mae(y):.2f} keV")


def tilt(x, y):
    # A vertical reflection at fixed k about a drifting midpoint, not a rotation.
    def fit(mask):
        return np.polyfit(K[mask], (x+y)[mask]/2, 1)

    line = fit(EARLY)
    error = x+y-2*np.polyval(line, K)
    cv = []
    for pair in range(4):
        held = (K-1)//2 == pair
        train = EARLY & ~held
        pred = 2*np.polyval(fit(train), K[held])-x[held]
        cv.extend(y[held]-pred)
        print(f"Omit pair {pair+1}: direction={angle(x[train], y[train]):.2f} deg")
    print(f"Midpoint = {line[0]:.3f} k {line[1]:+.3f} keV, train MAE "
          f"{mae(error[EARLY]):.2f}, omit a pair MAE {mae(np.array(cv)):.2f}, "
          f"step 9 absolute error {abs(error[-1]):.2f} keV")


def draw(path, x, y, dx, dy):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    navy, teal, orange, gray = "#15324B", "#00766E", "#BB4927", "#53677C"
    with plt.rc_context({"font.size": 10, "text.color": navy, "axes.labelcolor": gray,
                         "xtick.color": gray, "ytick.color": gray}):
        fig = plt.figure(figsize=(12, 6.35))
        fig.text(.044, .91, "How closely do tin and lead errors mirror each other?",
                 fontsize=18, weight="bold")
        fig.text(.045, .855, "Two-neutron gap loss   /   AME2020 minus the trial response   /   Errors in keV",
                 color=gray, fontsize=11)
        left = fig.add_axes([.08, .22, .44, .50])
        right = fig.add_axes([.60, .22, .36, .50])
        for ax in [left, right]:
            ax.spines[:].set_visible(False)
            ax.tick_params(length=0, pad=6)
            ax.set_axisbelow(True)
            ax.grid(lw=.6, color="#DBE4EC")
            ax.axhline(0, color=gray, lw=.8)
        left.set_title("A   Error added by each proton", loc="left", pad=14, weight="bold")
        left.axvspan(8.5, 9.38, color="#EFF3F7", zorder=-1)
        left.plot(K, dx, "-o", color=teal, label="After Sn", lw=2)
        left.plot(K, -dy, "--s", color=orange, label="After Pb, sign reversed", lw=1.8, ms=5)
        left.set(xlim=(.65,9.38), ylim=(-200, 208), xticks=K, xlabel="Protons added",
                 ylabel="Change in error (keV)")
        left.legend(frameon=False, ncol=2, loc="upper left", fontsize=9.5)
        right.set_title("B   Cumulative error pairs", loc="left", pad=14, weight="bold")
        right.set(aspect="equal", xlim=(-117, 167), ylim=(-125, 264),
                  xlabel="After Sn (keV)", ylabel="After Pb (keV)")
        right.axvline(0, color=gray, lw=.8)
        for deg, color, style in [(-45, gray, "--"), (angle(x[:-1],y[:-1]), teal, "-"),
                                  (angle(x,y), orange, "-")]:
            t = np.array([-120,170])
            right.plot(t, t*np.tan(np.radians(deg)), style, color=color, lw=1.4)
        right.scatter(x, y, c=[teal]*8+[orange], s=50, edgecolors="white", zorder=3)
        for i, (a,b) in enumerate(zip(x,y)):
            off = [(-14,-2),(6,-10),(6,-8),(5,3),(-12,-5),(6,2),(-11,5),(4,5),(7,-2)][i]
            right.annotate(str(i+1), (a,b), xytext=off, textcoords="offset points", fontsize=9)
        for j, (name, color) in enumerate([("Mirror   −45°", gray),
                                         (f"1–8       {angle(x[:-1], y[:-1]):.1f}°", teal),
                                         (f"1–9       {angle(x, y):.1f}°", orange)]):
            right.text(.53, .92-.075*j, name, color=color, transform=right.transAxes, fontsize=9)
        fig.text(.045, .082, "A   Perfect reflection would put both curves on top of each other. The ninth step is shaded.",
                 color=gray)
        fig.text(.045, .039, "B   Each number marks one proton count. Equal energy scales make the diagonal meaningful.",
                 color=gray)
        fig.savefig(path, dpi=180)
        plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", type=Path)
    args = parser.parse_args()
    d = all_gaps(data()[0])
    x, y = residuals(d)
    dx, dy = np.diff([x, y], axis=1, prepend=0.)
    for n in (8, 9):
        report(f"Cumulative 1-{n}", x[:n], y[:n])
        report(f"Increments 1-{n}", dx[:n], dy[:n])
    for parity in [0, 1]:
        mask = EARLY & (K % 2 == parity)
        report(f"Parity {parity}", x[mask], y[mask])
    for model in ["one_gate", "inverse_ratio_face"]:
        a, b = residuals(d, model)
        np.testing.assert_allclose(x-y, a-b, atol=1e-9)
        report(model, a[:8], b[:8])
    tilt(x, y)
    if args.figure:
        draw(args.figure, x, y, dx, dy)


if __name__ == "__main__":
    main()
