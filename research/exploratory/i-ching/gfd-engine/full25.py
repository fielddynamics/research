"""Put the complete frequency-10 vacuum solution on the real carrier."""
import numpy as np
from bound25 import solve
from field25 import ball
from probe25 import packets, read, compare


def acceleration(depth):
    x = solve(depth,10.)[0]
    xyz, _, h, p, z, mu = ball(depth)
    q = packets(h,p,z,True)
    # Measure initial velocity deviations if the full vortex tail is present.
    a = (x+z)[p]
    r = np.sqrt(np.mean(abs(a)**2,axis=1))
    proj = (a.conj()[:,:,None]*q[p]).real.sum(axis=1)
    rhs = h@q-mu*q
    rhs[p] += (q[p]*(r/(1-r))[:,None,None]
               +a[:,:,None]*(proj/(2*r*(1-r)**2)[:,None])[:,None,:])
    v = read(np.repeat(xyz@xyz[5]/np.sqrt(8),132),q,-1j*rhs)[1]
    t = np.arange(1,11)/10
    live, ref, d = compare(depth,reflected=True,profile=x,times=t,dt=.0003)
    err = np.max(abs(d[:,3]-d[:,4]))
    return dict(t=t.tolist(),initial=v.tolist(),acc=d[:,3].tolist(),integral=(d[-1,1]-v-np.sqrt(2)/6).tolist(),error=err)


def metadata():
    a,b = acceleration(3),acceleration(4)
    change = np.max(abs(np.array(a['acc'])-b['acc']))
    assert change < 2e-4 and max(a['error'],b['error']) < 4e-6
    for result in (a,b):
        assert np.all(np.array(result['acc'][:6]) < 0)
        assert np.array_equal(np.sign(result['acc'][6]), [-1,1,1,-1])
        assert np.all(np.asarray(result['integral']) < 0)
    # Four separate nonlinear finite differences against the tangent evolution.
    x = solve(2,10.)[0]
    def difference(epsilon):
        return compare(2, reflected=True, profile=x, times=np.array([.4,.7]),
                       dt=.0003,epsilon=epsilon,rtol=2e-12)[2][:,3]
    tangent = difference(None)
    err = np.max(abs(tangent-difference(1e-5)))
    assert err < 1e-4,err
    return dict(small=a,large=b,change=change,finiteDifference=err)


if __name__ == '__main__':
    import json
    print(json.dumps(metadata(),allow_nan=False))
