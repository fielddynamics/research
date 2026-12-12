"""Test 16. Construct the unique equal-site-weight nonadditive residual."""
import csv
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path.insert(0, str(LAB / "test-13-mixed-asymmetry"))
import verify_asymmetry as a

f = a.f
FIXED = ("zero", "constant", "directional", "gate_3", "full_3", "current")


def grid():
    keys, z, n, names, obs, pred = f.masses({})
    for folder, tag in [("test-11-three-faces", "gate_3"),
                        ("test-12-dynamic-throat", "full_3"),
                        ("test-14-circulation", "current")]:
        pred.update(a.read(folder, keys, [tag]))
    mask = (z % 2 == 0) & (n % 2 == 0)
    keys = [key for key, keep in zip(keys, mask) if keep]
    z, n = z[mask], n[mask]
    base = pred["previous"][mask]
    # Separate-shell shifts disappear in every contrast. Remove them explicitly.
    corr = {tag: pred[tag][mask] - pred["zero"][mask] for tag in FIXED}
    return keys, z, n, np.array(names)[mask], obs[mask], base, corr, a.uncertainties(keys)


def system(keys):
    index = {k: i for i, k in enumerate(keys)}
    loc, ix, weights, _ = a.design(keys)
    with (LAB / "test-13-mixed-asymmetry/completion.csv").open() as stream:
        extra = [(int(r["Z"]), int(r["N"]), int(r["width"])) for r in csv.DictReader(stream)]
    sites = [(z, n, 2) for z, n in loc] + extra
    D = np.zeros((len(sites), len(keys)), dtype=int)
    for row, (z, n, width) in zip(D, sites):
        for (i, j), sign in a.STENCIL.items():
            row[index[z + width*i//2, n + width*j//2]] = sign
    assert D.shape == (403, 663) and (D[:400].sum(axis=1) == 0).all()
    np.testing.assert_array_equal(D[np.arange(400)[:, None], ix], np.tile(weights, (400, 1)))
    z, n = np.array(keys).T
    U = np.column_stack([np.eye(len(np.unique(x)), dtype=int)[np.unique(x, return_inverse=True)[1]]
                         for x in (z, n, z+n)])
    assert not (D @ U).any()
    return D, U, np.array(sites)


def projector(D):
    Q, R = np.linalg.qr(D.T.astype(float), mode="reduced")
    assert min(abs(R.diagonal())) > 1e-8
    return Q @ Q.T


def rms(x):
    return np.sqrt(np.mean(x*x))


def run():
    keys, z, n, names, obs, base, corr, sigma = grid()
    D, U, _ = system(keys)
    P = projector(D)
    local = projector(D[:400])
    A = U[:, list(a.independent(U.T))]
    assert A.shape[1] == 260
    np.testing.assert_allclose(P, np.eye(len(keys)) - projector(A.T), atol=1e-10)
    np.testing.assert_allclose(P @ P, P, atol=1e-10)
    np.testing.assert_allclose(P @ U, 0, atol=1e-10)
    # Exchange the local and wide rows after mixing the two groups.
    alternate = D.copy()
    alternate[:3] += D[-3:]
    np.testing.assert_allclose(P, projector(alternate[::-1]), atol=1e-10)
    np.testing.assert_allclose(np.sum((P-local)**2), 3, atol=1e-10)
    target = P @ (obs-base)
    np.testing.assert_allclose(D @ target, D @ (obs-base), atol=1e-9)
    np.testing.assert_allclose(target, np.linalg.lstsq(D, D @ (obs-base), rcond=None)[0], atol=1e-9)
    wide = target - local @ (obs-base)
    curves = {tag: P @ x for tag, x in corr.items()}
    errors = {tag: target-y for tag, y in curves.items()}
    marginal = np.linalg.norm(P*sigma, axis=1)
    upper = abs(P) @ sigma
    rows = [dict(isotope=names[i], Z=z[i], N=n[i], identifiable=int(P[i,i]>1e-10),
                 leverage=P[i,i], measured=target[i], wide_only=wide[i],
                 sigma_ind=marginal[i], sigma_max=upper[i],
                 **{k: v[i] for k, v in curves.items()}) for i in range(len(keys))]
    f.write(HERE / "map.csv", rows)
    result = dict(sites=len(keys), identifiable=sum(P.diagonal()>1e-10),
                  support_local=sum(D[:400].any(axis=0)), rms_independent_noise=rms(marginal),
                  rms_wide=rms(wide), wide_squared_fraction=wide@wide/(target@target),
                  rms={k:rms(e) for k,e in errors.items()},
                  mae={k:abs(e).mean() for k,e in errors.items()},
                  raw_contrast_rms={k:rms(D@e) for k,e in errors.items()})
    f.record(HERE, result)
    print(f.clean(result))
    if "--plot" in sys.argv:
        draw(n, z, P.diagonal()>1e-10, target, curves["constant"])


def draw(n, z, keep, target, model):
    import matplotlib.pyplot as plt
    from matplotlib.colors import TwoSlopeNorm
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 5.1), sharey=True, layout="constrained")
    limit = np.quantile(abs(target[keep]), .97)
    for ax, value, title in zip(axs, [target, model], ["Evaluated binding above Test 02",
                                                      "Constant sharing contribution"]):
        for m in (8, 20, 28, 50, 82, 126):
            ax.axvline(m, color="#d6dde3", lw=.65, zorder=0)
            if m < 100:
                ax.axhline(m, color="#d6dde3", lw=.65, zorder=0)
        sc = ax.scatter(n[keep], z[keep], c=value[keep], s=24, marker="s", lw=0,
                        cmap="RdBu_r", norm=TwoSlopeNorm(0, -limit, limit))
        ax.scatter(n[~keep], z[~keep], c="#394f62", marker="x", s=14, linewidths=.9)
        ax.set(title=title, xlabel="Neutron count N", xlim=(0,170), ylim=(0,114))
        ax.set_aspect("equal")
        ax.spines[["top","right"]].set_visible(False)
    axs[0].set_ylabel("Proton count Z")
    fig.colorbar(sc, ax=axs, shrink=.66, extend="both", label="Projected contribution (MeV)")
    fig.suptitle("What remains after removing separate Z, N and A contributions", fontsize=15)
    fig.supxlabel("Crosses mark sites with no contrast. Colors saturate at the 97th percentile of the observed magnitudes.", fontsize=9)
    for fmt in ("png", "pdf"):
        fig.savefig(HERE / ("interaction-map."+fmt), dpi=175)


if __name__ == "__main__":
    run()
