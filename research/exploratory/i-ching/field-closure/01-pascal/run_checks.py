"""Run all three computations offline. Set GFD_UPSTREAM to compare with an existing checkout."""
import os,subprocess,sys
from pathlib import Path

root = Path(__file__).resolve().parent
env = {**os.environ, 'OPENBLAS_NUM_THREADS':'1', 'OMP_NUM_THREADS':'1'}
for file in ('pascal/verify.py', 'native/check.py', 'bridge/check.py'):
    extra = []
    if file == 'native/check.py' and 'GFD_UPSTREAM' in env:
        extra = ['--upstream', str(Path(env['GFD_UPSTREAM']).resolve())]
    print('Running',file,flush=True)
    subprocess.run([sys.executable,'-B',file,*extra],cwd=root,env=env,check=True)
print('All three computations passed.')
