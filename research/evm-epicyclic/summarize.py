"""Render the README results tables from fit, quantize and evaluation JSON.

    python summarize.py --fits fits --packed packed --results results.json

EVM reference numbers are copied from fielddynamics/evm
benchmarks/results/{planet-full-span,de442s-all-targets,full-state-benchmark}.md
(same kernel, same span).
"""

import argparse
import json
from pathlib import Path

# EVM packed Fourier bytes and holdout max (m) per NAIF target
EVM = {
    199: (1_147_232, 0.2075), 299: (614_752, 0.1295), 399: (1_147_232, 0.6212),
    4: (481_632, 0.1767), 5: (481_632, 0.3444), 6: (481_632, 0.2202),
    7: (481_632, 0.7567), 8: (481_632, 0.6824), 10: (452_928, 0.08003),
    301: (1_660_576, 0.8413), 9: (481_632, 0.6618), 1: (1_147_232, 0.2075),
    2: (614_752, 0.1295), 3: (614_752, 0.1274),
}
EVM_TOTAL = 10_289_248
EVM_WORST_PAIR = 1.247
NAMES = {1: "Mercury", 2: "Venus", 3: "Earth-Moon bary", 4: "Mars", 5: "Jupiter",
         6: "Saturn", 7: "Uranus", 8: "Neptune", 9: "Pluto", 10: "Sun", 301: "Moon (geocentric)"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fits", type=Path, required=True)
    ap.add_argument("--packed", type=Path, required=True)
    ap.add_argument("--results", type=Path, required=True)
    a = ap.parse_args()
    res = json.loads(a.results.read_text())
    lines = ["| Signal | Eras | Epicycles | Columns | Fit time | Packed bytes | Decoded holdout max |",
             "| --- | ---: | ---: | ---: | ---: | ---: | ---: |"]
    total_fit = 0.0
    for sid in (9, 8, 7, 6, 5, 10, 4, 2, 1, 3, 301):
        q = json.loads((a.packed / f"{sid}.json").read_text())
        eras = json.loads((a.fits / f"{sid}.eras.json").read_text())
        fits = [json.loads((a.fits / f"{sid}.{k}.json").read_text()) for k in range(eras["eras"])]
        secs = sum(f["fit_seconds"] for f in fits)
        total_fit += secs
        lines.append(f"| {NAMES[sid]} | {eras['eras']} | {sum(f['lines'] for f in fits):,} | "
                     f"{sum(f['cols'] for f in fits):,} | {secs / 60:.1f} min | {q['bytes']:,} | "
                     f"{q['holdout_max_m']:.3f} m |")
    lines.append(f"| **Total** | | | | **{total_fit / 60:.0f} min** | **{res['total_bytes']:,}** | |")
    t = ["| Target (NAIF) | Local reference | EVM bytes | EVM max | Epicyclic local max | Epicyclic SSB max |",
         "| --- | --- | ---: | ---: | ---: | ---: |"]
    for k, v in res["targets"].items():
        b, m = EVM[int(k)]
        t.append(f"| {k} | {v['local_ref']} | {b:,} | {m:.3f} m | {v['local_max_m']:.3f} m | {v['ssb_max_m']:.3f} m |")
    out = "\n".join([
        "## Results",
        "",
        f"| | EVM (current) | Epicyclic |",
        "| --- | ---: | ---: |",
        f"| Total bytes, all 14 targets | {EVM_TOTAL:,} | **{res['total_bytes']:,}** |",
        f"| Worst error over all {res['pairs_evaluated']} reference pairs | {EVM_WORST_PAIR} m | **{res['worst_pair_m']:.3f} m** ({res['worst_pair']}) |",
        f"| Sampled epochs | 29,469 | {res['epochs']:,} |",
        "",
        "### Per signal",
        "",
        *lines,
        "",
        "### Per target (all 14 NAIF IDs rebuilt from the 11 signals)",
        "",
        *t,
    ])
    print(out)


if __name__ == "__main__":
    main()
