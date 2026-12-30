"""Run the four independent calculations concurrently and save the logs."""
import os,sys,subprocess
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).resolve().parent
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
def run(file):
    cmd=[sys.executable,'-B',file+'.py']
    if file=='match': cmd.append(str(Path(sys.argv[1]).resolve()))
    out=subprocess.check_output(cmd,cwd=root,env=env,text=True)
    (root/(file+'.txt')).write_text(out)
    print(file,'passed',flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(run,['current','sweeps','clock','trajectories','stability']+(['match'] if len(sys.argv)>1 else [])))
