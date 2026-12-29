"""Run all three studies using only local code. Python 3.11+, NumPy, SciPy, SymPy."""
import os
import subprocess
from pathlib import Path
import sys

root=Path(__file__).resolve().parent
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
for path in ['time/verify.py','capacity/check.py','inventory/verify.py']:
    print('\n'+path,flush=True)
    subprocess.run([sys.executable,'-B',path],cwd=root,env=env,check=True)
print('\nAll checks passed.')
