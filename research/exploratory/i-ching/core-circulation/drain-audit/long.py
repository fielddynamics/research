from lattice import simulate
for name,seed,g in [('long_plus','plus',1),('long_minus','minus',1),('long_linear','plus',0),('long_outer','outer',1)]:
    simulate(name,seed,0,contact=g,T=24,rtol=2e-11)
simulate('long_incoming_shift','outer',-1,T=24,rtol=2e-11)
