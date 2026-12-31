import os
os.environ['DRAIN_DEPTH']='4'
from lattice import simulate
for name,seed,g in [('wide_plus','plus',1),('wide_linear','plus',0)]:
    simulate(name,seed,0,contact=g,T=24,rtol=2e-11)
