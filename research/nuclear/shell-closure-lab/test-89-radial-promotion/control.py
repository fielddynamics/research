"""Independent PySCF closed-shell control for the custom grid implementation."""
from radial import *
z=36
cfg=ref.g.fill_madelung(z)
mol=gto.M(atom="Kr 0 0 0",basis="unc-ano-rcc",verbose=0)
hf=dft.RKS(mol).sfx2c1e()
hf.xc="PBE"
hf.grids.level=3
hf.conv_tol=1e-10
target=hf.kernel()
assert hf.converged
print("Kr PySCF PBE X2C",target)
error=[]
for n in [1200,2400,4800]:
    r,w=grid(n)
    model=solve(z,cfg,radial_basis(z,r,True),r,w)[0]
    error.append(model-target)
    print(n,model,model-target)
print("Richardson extrapolation (Hartree)",(4*error[-1]-error[-2])/3)
assert abs((4*error[-1]-error[-2])/3)<1e-4
