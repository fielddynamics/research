"""Offline verification of the three sections."""
from pathlib import Path
import os
import sys
import subprocess
import argparse
root=Path(__file__).resolve().parent
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
ap=argparse.ArgumentParser()
ap.add_argument('--upstream',type=Path)
args=ap.parse_args()
assert (root/'cube/cell.py').read_bytes()==(root/'native/cell.py').read_bytes()
def run(path,*extra):
    print('\n'+path,flush=True)
    subprocess.run([sys.executable,'-B',path,*extra],cwd=root,env=env,check=True)
if args.upstream: run('cube/cell.py','--upstream',str(args.upstream.resolve()))
for script in ('cube/check.py','clock/verify.py','clock/profile.py','native/check.py','native/reverse.py'):
    run(script)
print('All three sections passed.')
