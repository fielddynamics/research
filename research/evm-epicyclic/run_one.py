"""Fit one DE442s signal over the full span and validate on an independent grid."""

import argparse
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from epi.fit import fit  # noqa: E402
from epi.source import DAY, NAMES, signal, span  # noqa: E402

STEP_DAYS = {1: 2, 2: 4, 3: 1, 4: 4, 5: 4, 6: 4, 7: 16, 8: 16, 9: 16, 10: 4, 301: 0.25}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("sid", type=int)
    ap.add_argument("--target-m", type=float, default=0.2)
    ap.add_argument("--step-days", type=float)
    ap.add_argument("--secular-deg", type=int, default=16)
    ap.add_argument("--max-deg", type=int, default=16)
    ap.add_argument("--alpha", type=float, default=1.0)
    ap.add_argument("--dyn", type=float, default=1e-2)
    a = ap.parse_args()
    t0, t1 = span()
    step = (a.step_days or STEP_DAYS[a.sid]) * DAY
    n = int((t1 - t0) // step)
    t = t0 + np.arange(n + 1) * step
    t = t[t <= t1]
    clock = time.time()
    x = signal(a.sid, t)
    S = fit(t, x, target_km=a.target_m / 1000, secular_deg=a.secular_deg, log=lambda m: print(m, flush=True),
            max_deg=a.max_deg, alpha=a.alpha, dyn=a.dyn, verbose=True)
    fit_s = time.time() - clock
    rng = np.random.default_rng(7)
    th = np.sort(np.concatenate([rng.uniform(t0, t1, 200_000), [t0, t1]]))
    e = np.linalg.norm(S(th) - signal(a.sid, th), axis=1)
    print(f"{NAMES[a.sid]}: lines {S.omega.size} cols {S.ncols} deg>0 {(S.deg>0).sum()} "
          f"maxdeg {S.deg.max(initial=0)}  holdout max {e.max()*1e3:.3f} m rms {np.sqrt((e**2).mean())*1e3:.3f} m  "
          f"fit {fit_s:.1f}s  float64 bytes {S.ncols*24 + S.omega.size*8:,}")
    bins = np.linspace(t0, t1, 21)
    idx = np.digitize(th, bins) - 1
    print("max error per 15-yr bin (m):", " ".join(f"{e[idx==k].max()*1e3:.1f}" for k in range(20)))
