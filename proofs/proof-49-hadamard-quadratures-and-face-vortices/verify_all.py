"""Run each proof and diagram suite in isolation with assertions enabled."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
checks = {
    "verify.py": 6,
    "checks.py": 9,
    "verify_minimum.py": 1,
    "verify_affine_eye.py": 3,
    "verify_extension.py": 3,
    "verify_diagrams.py": 3,
}
if __name__ == "__main__":
    for script, expected in checks.items():
        print(f"== {script} ==", flush=True)
        result = subprocess.run([sys.executable, "-E", script], cwd=root,
                                check=True, stdout=subprocess.PIPE, text=True)
        print(result.stdout, end="")
        if sum(line.startswith("PASS") for line in result.stdout.splitlines()) != expected:
            sys.exit(f"Unexpected check count for {script}")
    print(f"{sum(checks.values())} verification groups passed")
