"""Fit full-span epicyclic series for DE442s signals and save them (float64).

    python fit_signals.py --out fits 1 2 3 4 5 6 7 8 9 10
"""

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from epi import eras  # noqa: E402
from epi.fit import fit  # noqa: E402
from epi.source import DAY, NAMES, signal, span  # noqa: E402

# Sample step (days): ~4x faster than the shortest significant period.
STEP_DAYS = {1: 1, 2: 2, 3: 1, 4: 2, 5: 4, 6: 4, 7: 8, 8: 8, 9: 8, 10: 2, 301: 0.25}


def edge_epochs(t0, t1, step, zone_days=64, sub=8):
    """Extra samples at step/sub spacing within zone_days of both ends."""
    zone = max(zone_days * DAY, 8 * step)
    e = np.arange(step / sub, zone, step / sub)
    e = e[np.abs(e / step - np.round(e / step)) > 1e-9]  # skip grid points
    return np.concatenate([t0 + e, t1 - e])


def cheb_nodes(t0, t1, n=1600):
    """Chebyshev-Lobatto epochs: the natural nodes for a high-degree deferent."""
    return 0.5 * (t0 + t1) + 0.5 * (t1 - t0) * np.cos(np.pi * np.arange(n + 1) / n)


def save(path, S):
    np.savez(path, tc=S.tc, h=S.h, secular_deg=S.secular_deg, omega=S.omega,
             deg=S.deg, coef=S.coef)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sids", type=int, nargs="+")
    ap.add_argument("--out", type=Path, default=Path("fits"))
    ap.add_argument("--target-m", type=float, default=0.08)
    ap.add_argument("--eras", type=int, help="override the per-signal era count")
    ap.add_argument("--step-days", type=float, help="override the per-signal sample step")
    ap.add_argument("--only-eras", type=int, nargs="+", help="fit only these era indices (resume)")
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    k0, k1 = span()
    for sid in a.sids:
        step = (a.step_days or STEP_DAYS[sid]) * DAY
        E = a.eras or eras.ERAS[sid]
        c = eras.cores(k0, k1, E, step)
        total = time.time()
        for k in a.only_eras if a.only_eras else range(E):
            t0, t1 = eras.fit_interval(c, k, k0, k1, step)
            t = t0 + np.arange(round((t1 - t0) / step) + 1) * step
            clock = time.time()
            x = signal(sid, t)
            te = np.concatenate([edge_epochs(t0, t1, step), cheb_nodes(t0, t1)])
            print(f"{NAMES[sid]} ({sid}) era {k + 1}/{E}: {t.size} samples", flush=True)
            S = fit(t, x, target_km=a.target_m / 1000, verbose=True,
                    log=lambda m: print(m, flush=True), edge=(te, signal(sid, te)))
            secs = time.time() - clock
            rng = np.random.default_rng(1000 + sid + 17 * k)
            th = np.concatenate([rng.uniform(t0, t1, 50_000), [t0, t1],
                                 t0 + rng.uniform(0, 64 * DAY, 2000), t1 - rng.uniform(0, 64 * DAY, 2000)])
            e = np.linalg.norm(S(th) - signal(sid, th), axis=1)
            m = {"sid": sid, "name": NAMES[sid], "era": k, "eras": E, "fit_et": [t0, t1],
                 "lines": int(S.omega.size), "cols": int(S.ncols), "secular_deg": int(S.secular_deg),
                 "max_deg": int(S.deg.max(initial=0)), "fit_seconds": round(secs, 1),
                 "holdout_max_m": float(e.max() * 1e3),
                 "holdout_rms_m": float(np.sqrt((e**2).mean()) * 1e3)}
            print(json.dumps(m), flush=True)
            save(a.out / f"{sid}.{k}.npz", S)
            (a.out / f"{sid}.{k}.json").write_text(json.dumps(m, indent=1))
        (a.out / f"{sid}.eras.json").write_text(json.dumps(
            {"sid": sid, "eras": E, "cores_et": [float(v) for v in c],
             "overlap_days": eras.OVERLAP_DAYS, "step_days": step / DAY,
             "fit_seconds": round(time.time() - total, 1)}, indent=1))


if __name__ == "__main__":
    main()
