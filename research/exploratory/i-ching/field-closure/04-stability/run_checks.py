"""Run all checks in a clean process, or add --upstream PATH to compare with GFD."""
from pathlib import Path
import os
import sys
import subprocess
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
for file in ('cell.py','sections.py','study.py','evolve.py'):
    print('\n'+file,flush=True)
    extra=sys.argv[1:] if file=='cell.py' else []
    subprocess.run([sys.executable,'-B',file,*extra],cwd=Path(__file__).parent,env=env,check=True)
print('All checks passed.')
