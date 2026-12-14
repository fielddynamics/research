"""Reuse the repository benchmark, keeping generated files in this folder."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[2] / 'nuclear' / 'shell-closure-lab'
spec = importlib.util.spec_from_file_location(
    "test86", LAB / 'test-86-three-neighbor' / 'gate.py'
)
benchmark = importlib.util.module_from_spec(spec)
spec.loader.exec_module(benchmark)
# Test 86 resolves input files relative to LAB, output files relative to HERE.
benchmark.HERE = HERE
