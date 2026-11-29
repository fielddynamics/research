"""Run all preserved suites in isolated module namespaces."""
from pathlib import Path
import os, subprocess, sys
root=Path(__file__).resolve().parent
suites=[('atlas',root,['test_atlas.py','test_flywheel_recruitment.py','test_chapter_investigations.py','test_chapter_algebra_advanced.py','test_gfd_relations.py']),('collective',root/'studies/collective-flywheel-and-recruitment',[]),('settlement',root/'studies/twelve-direction-settlement',['test_twelve_direction.py'])]
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
failed=False
for label,work,args in suites:
    result=subprocess.run([sys.executable,'-m','pytest','-q',*args],cwd=work,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    (root/f'consolidated-{label}.log').write_text(result.stdout)
    print(f'--- {label} ---\n{result.stdout}',flush=True)
    failed |= result.returncode != 0
sys.exit(int(failed))
