from link import *
sim(.565,T=80,control='mirror')
sim(.565,T=80,control='tighter',tol=2e-12)
sim(.565,T=80,control='isolate')
sim(.565,T=80,eps=0)
sim(.565,T=80,g=0)
