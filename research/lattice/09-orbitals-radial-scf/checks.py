"""Independent verification of the functional derivatives, solver and scoring."""
import numpy as np
from scipy.integrate import quad
from score import read, truth
from radial import xc, spin_fills, fill, configurations, Grid, EV, MODELS
from ions import candidates


def verify():
    rng = np.random.default_rng(907)
    rho = (10.**rng.uniform(-4,2,size=(2,128))).astype(np.longdouble)
    for mode in MODELS:
        energy, potential = xc(rho, mode)
        for spin in range(2):
            inc=np.zeros_like(rho)
            inc[spin]=rho.sum(axis=0)*1e-6
            # Stay away from the boundary of the nonnegative density cone.
            inc[spin]=np.minimum(1e-4*rho[spin],inc[spin])
            deriv=(xc(rho+inc,mode)[0]-xc(rho-inc,mode)[0])/(2*inc[spin])
            np.testing.assert_allclose(deriv,potential[spin],rtol=3e-5,atol=5e-6)
        np.testing.assert_allclose(xc(rho[::-1],mode)[0],energy,rtol=3e-13)
    print("PASS  spin symmetry and 768 local potential derivatives")
    for u,d in rho.T[:36]:
        n=u+d
        f=.5*(3*np.pi**2*n)**(2/3)
        p=16*np.pi*u*d/n
        def cost(w):
            r=p/(f*f+w*w)
            return .5*(np.log1p(r)-r/(1+r))
        numerical=-quad(cost,0,np.inf,epsabs=1e-13)[0]/np.pi
        value=np.array([[u],[d]])
        kl=(xc(value,"KL")[0]-xc(value,"X")[0])[0]/n
        np.testing.assert_allclose(kl,numerical,rtol=1e-8,atol=1e-12)
    print("PASS  36 independent frequency integrations of the one-pole KL term")
    for z in (1,2,10,44,83):
        g=Grid(z,1400,max(55.,150./z))  # accommodate diffuse hydrogenic 5f states
        for l in range(4):
            e,u=g.levels(0.,l,2)
            np.testing.assert_allclose(e,-.5*z*z/np.arange(l+1,l+3)**2,rtol=.0001)
            np.testing.assert_allclose(u.T@u,np.eye(2),atol=1e-10)
            if l==0:
                np.testing.assert_allclose(g.r@(u[:,0]**2),1.5/z,rtol=4e-5)
    print("PASS  40 Coulomb eigenvalues, orthonormality and five 1s radii")
    for z in range(1,84):
        for cfg in list(configurations(z))+candidates(z):
            for d in spin_fills(cfg):
                if not all(0<k<=2*l+1 for (n,l),k in d.items()):
                    raise AssertionError("Pauli capacity")
        if not all(sum(cfg.values())==z for cfg in configurations(z)):
            raise AssertionError("electron ledger")
        if not all(sum(cfg.values())==z-1 for cfg in candidates(z)):
            raise AssertionError("ion ledger")
    print("PASS  83 electron inventories and enumerated ion counts")
    results=read("results.csv")
    assert len(results)==3*len(truth())==249
    assert len(read("exceptions.csv"))==39
    assert all(row["predicted"]==row["refined"] and int(row["fine_ion_hit"]) for row in results)
    assert max(abs(float(row["grid_change_IE_eV"])) for row in results)<.004
    for file in ("main.csv","fine.csv","ions.csv","ions_fine.csv"):
        for row in read(file):
            if row.get("charge") != "-1":
                assert float(row["residual_Ha"])<=2e-8
    print("PASS  249 neutral and cation choices stable, all IE shifts below 0.004 eV")
    assert all(float(row["eigen_eV"])>0 for row in read("anions.csv"))
    assert all(int(row["success"])==1 for row in read("anions.csv"))
    assert all(abs(float(row["grid_difference_A3"]))<.001 for row in read("polarizabilities.csv"))
    print("PASS  anion warning and dipole response grid controls")


if __name__=="__main__":
    verify()
