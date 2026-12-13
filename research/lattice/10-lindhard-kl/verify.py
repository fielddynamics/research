"""Cross-check analytic limits, interpolation and functional derivatives."""
import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.special import beta, zeta as riemann_zeta
from atoms import correlation, MODELS
from lindhard import PI, NAMES, direct, Table, kernels, lindhard, pz81
from compare import read

def kernel_tests():
    u = np.geomspace(1e-12,1e10,130)
    l,w = kernels(u)
    assert np.all(l>=w) and np.all(w>0)
    assert_allclose(l+w,u**2/(1+u),rtol=2e-13)
    # Independent occupied-ball integral of the imaginary-frequency Lindhard function.
    for x in (.003,.3,1.,2.,9.,50.):
        for y in (.02,.4,3.,20.):
            f = quad(lambda k:k*np.log1p(4*x*k/((x-k)**2+y*y))/(4*x),0,1,
                     epsabs=1.e-13,epsrel=1.e-13)[0]
            assert_allclose(lindhard(np.array(x),np.array(y)),f,rtol=5e-12)
    print("PASS  24 independent Lindhard integrals and 130 kernel pairs")
    r = np.geomspace(.01,50,11)
    m = 0
    for z in (0.,.15,.5,.965,.99999,1.):
        v = direct(r,z)
        assert_allclose(v,direct(r,-z))
        assert_allclose(v,direct(r,z,40),atol=1e-11,rtol=0)
        h = 1.e-4
        derivative = (np.exp(h)*direct(r*np.exp(h),z)[:,0]-
                      np.exp(-h)*direct(r*np.exp(-h),z)[:,0])/(2*h)
        m = max(m,max(abs(derivative-v[:,1])))
    assert m<3e-10
    print("PASS  quadrature refinement and d(rs*RPA)/drs, max error",m)
    # One spin species has kF' = 2^(1/3) kF and half the response at fixed kF'.
    assert_allclose(direct(r,1.),0.5*direct(r/2**(4/3),0.),rtol=1e-9)
    print("PASS  exact polarized rescaling of both gas energies")


def limits():
    c0 = (1-np.log(2))/PI**2
    ex = np.log(2)/6-3*riemann_zeta(3)/(4*PI**2)
    coef = 2*3**.25*beta(.75,.5)/(5*PI)
    print("log coefficient",c0,"second-order exchange",ex)
    print("FKL shift / exchange",c0/ex,"constant error improvement",ex/(c0-ex))
    for z in (0.,1.):
        r = np.array([1e-9,1e-8])
        vals = direct(r,z,44)
        slope = (vals[1]-vals[0])/np.log(10)
        assert_allclose(slope,c0/(1+z),atol=1e-9,rtol=0.)
        c = vals[0]-c0/(1+z)*np.log(r[0])
        assert_allclose(c[1]-c[0],c0/(1+z),atol=2e-10,rtol=0)
        print("zeta",z,"constants RPA, FKL, RPA + exchange",*c,c[0]+ex)
        r = 1e16
        dilute = direct(r,z,56)*r**.75
        assert_allclose(dilute,-coef*np.array([1.,.25]),atol=7e-5,rtol=0)
        print("rs=1e16 scaled RPA, FKL",*dilute,"ratio",dilute[1]/dilute[0])
    print("PASS  density limits, dilute coefficient",coef)
    for z in (0.,1.):
        r = np.geomspace(.1,10.,201)
        p = pz81(r,z)
        d = direct(r,z)[:,1]
        print("zeta",z,"max relative error vs PZ81 over [0.1,10]",max(abs(d/p-1)))


def tables():
    r = np.geomspace(.01,50,29)
    for fn in ('gas.npz','refined.npz'):
        for name in NAMES:
            i = NAMES.index(name)
            table = Table(fn,name)
            maxerr = np.zeros(3)
            for z in (0.,.07,.31,.57,.83,.98,.999,.9999,1.):
                values = table.evaluate(r,z)
                h = 2e-5
                err = abs(values[0]-direct(r,z,32)[:,i])
                dx = (direct(r*np.exp(h),z,32)[:,i]-direct(r*np.exp(-h),z,32)[:,i])/(2*h)
                maxerr[0] = max(maxerr[0],max(err))
                maxerr[1] = max(maxerr[1],max(abs(values[1]-dx)))
                if z<1.:
                    step = min(1e-5,1e-4*(1-z))
                    dz = (direct(r,z+step,32)[:,i]-direct(r,z-step,32)[:,i])/(2*step)
                    maxerr[2] = max(maxerr[2],max(abs(values[2]-dz)))
            print(fn,name,"max energy, log-rs, spin derivative errors",*maxerr)
            assert np.all(maxerr<np.array([1.e-7,2.e-6,5.e-5]))
            assert np.all(np.isfinite(table.evaluate(r,1.)))
    rng = np.random.default_rng(10)
    d = 10.**rng.uniform(-5,3,size=(2,72))
    for name in MODELS:
        fn = correlation(name)
        e,v = fn(d)
        assert_allclose(fn(d[::-1])[0],e)
        assert_allclose(fn(d[::-1])[1],v[::-1])
        for spin in (0,1):
            delta = np.zeros_like(d)
            delta[spin]=1.e-4*d[spin]
            def density(q):
                return fn(q)[0]*q.sum(axis=0)
            approx = (density(d+delta)-density(d-delta))/(2*delta[spin])
            assert_allclose(approx,v[spin],rtol=2e-4,atol=2.e-5)
    print("PASS  432 spin-potential derivatives and spin exchange symmetry")


if __name__ == "__main__":
    kernel_tests()
    limits()
    tables()
