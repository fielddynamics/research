"""Run the experiments without overwriting the reference results."""
import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
PROGRAMS = [
    ("test-01-independent-pairs", "verify_isotope_benchmark.py"),
    ("test-02-shared-gates", "verify_shared_gate.py"),
    ("test-03-shell-occupancy", "verify_shell_fill.py"),
    ("test-04-shell-order", "verify_order.py"),
    ("test-05-zinc-reference", "verify_reference.py"),
    ("test-06-tin-asymmetry", "verify_tin.py"),
    ("test-07-particle-hole", "verify_direction.py"),
    ("test-08-exchange-bound", "verify_exchange.py"),
    ("test-09-tetrahedral-phase", "verify_tetrahedral_phase.py"),
    ("test-10-third-turn-bound", "verify_third_turn.py"),
    ("test-11-three-faces", "verify_faces.py"),
    ("test-12-dynamic-throat", "verify_throat.py"),
    ("test-13-mixed-asymmetry", "verify_asymmetry.py"),
    ("test-14-circulation", "verify_circulation.py"),
    ("test-15-spectral-counts", "verify_counts.py"),
    ("test-16-interaction-map", "verify_map.py"),
    ("test-17-element-transfer", "verify_transfer.py"),
    ("test-18-missing-masses", "verify_recovery.py"),
    ("test-19-parity-transfer", "verify_parity.py"),
    ("test-20-tetb-chamber", "verify_chamber.py"),
    ("test-21-junction-strength", "verify_weights.py"),
    ("test-22-boundary-response", "verify_response.py"),
    ("test-23-species-packing", "verify_species.py"),
    ("test-24-alpha-thresholds", "verify_thresholds.py"),
    ("test-25-chamber-transfer", "verify_domain.py"),
    ("test-26-orbit-energies", "verify_energies.py"),
    ("test-27-quartet-curvature", "verify_curvature.py"),
    ("test-28-equilibrium-bound", "verify_equilibrium.py"),
    ("test-29-recursive-packing", "verify_packing.py"),
    ("test-30-origin-neighbors", "verify_neighbors.py"),
    ("test-31-two-input-screen", "verify_screen.py"),
    ("test-32-alpha-steps", "verify_steps.py"),
    ("test-33-diagonal-parity", "verify_axis.py"),
    ("test-34-four-gains", "verify_gains.py"),
    ("test-35-native-midpoint", "verify_native.py"),
    ("test-36-shell-turn", "verify_turn.py"),
    ("test-37-odd-occupancy", "verify_odd.py"),
    ("test-38-facing-ports", "verify_ports.py"),
    ("test-39-released-field", "verify_release.py"),
    ("test-40-resonant-step", "verify_resonance.py"),
    ("test-41-tetrahedral-star", "verify_star.py"),
    ("test-42-neighbor-phases", "verify_phases.py"),
    ("test-43-polarization", "verify_tilt.py"),
    ("test-44-oxygen-screening", "verify_screening.py"),
    ("test-45-hexagram-return", "verify_return.py"),
    ("test-46-quartet-modes", "verify_modes.py"),
    ("test-47-closure-curves", "verify_curves.py"),
    ("test-48-mode-routing", "verify_energy.py"),
    ("test-49-reset-symmetry", "verify_symmetry.py"),
    ("test-50-orientation-cycle", "verify_cycle.py"),
    ("test-51-address-memory", "verify_memory.py"),
    ("test-52-midpoint-controls", "verify_midpoints.py"),
    ("test-53-pi-100k", "verify_periods.py"),
    ("test-54-bbp-core", "verify_core.py"),
    ("test-55-native-settlement", "verify_settlement.py"),
    ("test-56-chamber-phase", "verify_phase.py"),
    ("test-57-face-intensity", "verify_intensity.py"),
    ("test-58-quadrature-stability", "verify_stability.py"),
    ("test-59-boundary-ports", "verify_boundary.py"),
    ("test-60-return-window", "verify_window.py"),
    ("test-61-phase-drift", "verify_drift.py"),
    ("test-62-intensity-lock", "verify_lock.py"),
    ("test-63-walsh-binding", "verify_binding.py"),
    ("test-64-core-energy", "verify_energy.py"),
    ("test-65-walsh-keys", "verify_keys.py"),
    ("test-66-walsh-energy", "verify_energy.py"),
    ("test-67-quadratic-mixing", "test_quadratic.py"),
    ("test-68-four-mask-orbit", "test_four.py"),
    ("test-69-flat-mask-orbit", "test_rotating.py"),
    ("test-70-two-layer-bounds", "test_layers.py"),
    ("test-71-common-response", "test_common.py"),
    ("test-72-third-channel", "test_sweeps.py"),
    ("test-73-stored-rank", "test_rank.py"),
    ("test-74-turn-power", "test_turn.py"),
    ("test-75-cycle-coherence", "test_cycle.py"),
    ("test-76-quartet-phase", "test_phase.py"),
    ("test-77-joint-read", "test_joint.py"),
    ("test-78-relative-turn", "test_relative.py"),
    ("test-79-phase-spectrum", "test_spectrum.py"),
    ("test-80-uniform-shift", "test_uniform.py"),
]


def check_links():
    count = 0
    for page in ROOT.rglob("*.md"):
        for ref in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            if "://" in ref or ref.startswith("#"):
                continue
            target = page.parent / ref.split("#")[0]
            if not target.exists():
                raise FileNotFoundError(f"{page.name} links to missing {ref}")
            count += 1
    return count


def main(draw):
    print(f"Checked {check_links()} local links.")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "research/nuclear/shell-closure-lab"
        inputs = work.parents[1] / "isobar-contrast"
        inputs.mkdir(parents=True)
        graph = Path("hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py")
        (work.parents[1]/graph).parent.mkdir(parents=True)
        shutil.copyfile(ROOT.parents[1]/graph, work.parents[1]/graph)
        ports = graph.with_name("solve_closure.py")
        shutil.copyfile(ROOT.parents[1]/ports, work.parents[1]/ports)
        beat = graph.parent / "research-loop/experiments/internal_beat.py"
        (work.parents[1]/beat).parent.mkdir(parents=True)
        shutil.copyfile(ROOT.parents[1]/beat, work.parents[1]/beat)
        for name in ["delta-polynomial.csv", "loading-gaps.csv"]:
            shutil.copyfile(ROOT.parents[1] / "isobar-contrast" / name, inputs / name)
        shutil.copytree(ROOT / "data", work / "data")
        env = dict(os.environ, OPENBLAS_NUM_THREADS="1", MPLBACKEND="Agg",
                   MPLCONFIGDIR=str(Path(tmp) / "mpl"), XDG_CACHE_HOME=tmp,
                   PYTHONDONTWRITEBYTECODE="1")
        total = 0
        figures = 0
        for folder, script in PROGRAMS:
            src, dst = ROOT / folder, work / folder
            dst.mkdir()
            shutil.copyfile(src / script, dst / script)
            if folder == "test-64-core-energy":
                shutil.copyfile(src / "walsh_exchange.py", dst / "walsh_exchange.py")
            if folder == "test-53-pi-100k":
                for extra in ("mpfr_digits.py", "chudnovsky.cpp"):
                    shutil.copyfile(src / extra, dst / extra)
            cmd = [sys.executable, script]
            if draw and list(src.glob("*.pdf")):
                cmd.append("--plot")
            result = subprocess.run(cmd, cwd=dst, env=env, stdout=subprocess.PIPE, text=True)
            if result.returncode:
                print(result.stdout)
                result.check_returncode()
            outputs = [p for p in src.iterdir() if p.suffix in {".csv", ".json"}]
            if not outputs:
                raise RuntimeError(f"No reference results for {folder}")
            for ref in outputs:
                if ref.read_bytes() != (dst / ref.name).read_bytes():
                    raise ValueError(f"Numerical result differs from {ref.relative_to(ROOT)}")
            if draw:
                for ref in src.iterdir():
                    if ref.suffix in {".pdf", ".png"}:
                        header = b"%PDF-" if ref.suffix == ".pdf" else b"\x89PNG"
                        if not (dst / ref.name).read_bytes().startswith(header):
                            raise ValueError(f"Invalid figure {ref.name}")
                        figures += 1
            total += len(outputs)
            print(f"PASS  {folder}  ({len(outputs)} numerical files)")
        if draw:
            for script, pdf in [("make_summary.py", "shell-lab-11-15.pdf"),
                                ("make_chamber_summary.py", "shell-lab-21-25.pdf"),
                                ("make_energy_summary.py", "shell-lab-26-28.pdf")]:
                shutil.copyfile(ROOT / script, work / script)
                subprocess.run([sys.executable, script], cwd=work, env=env, check=True)
                if not (work / pdf).read_bytes().startswith(b"%PDF-"):
                    raise ValueError(f"Invalid summary PDF {pdf}")
                print(f"PASS  {pdf} regenerated.")
        print(f"{total} numerical files matched byte for byte. {figures} figures regenerated.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true", help="Also render and check figure formats.")
    main(parser.parse_args().plot)
