"""Run each study in isolation so local modules cannot shadow each other."""
from pathlib import Path
import subprocess
import sys
import os
root = Path(__file__).resolve().parent
env = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
for folder in ['frobenius-closure','frobenius-scale','frobenius-action','frobenius-balance','exploratory-algebra','singer-routing','return-to-route','paired-core','clock-alignment','coherent-memory','origin-read','common-amplitude','free-read','sign-averaging','origin-controls','hexagram-controls','trigram-routes','tetb-transfer','native-transfer','pascal-selection','tetrad-comparisons','aperture-source']:
    print(folder, flush=True)
    subprocess.run([sys.executable, '-B','-m','unittest','-q'], cwd=root/folder, env=env, check=True)
for script in ['exploratory_algebra_50_tests.py','audit.py','orbit_read.py']:
    print(script, flush=True)
    subprocess.run([sys.executable, '-B',script], cwd=root/'exploratory-algebra',env=env,check=True)
