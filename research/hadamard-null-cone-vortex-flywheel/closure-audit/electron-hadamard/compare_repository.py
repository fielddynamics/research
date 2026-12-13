"""Run on a trusted checkout of the original research sources. See OSCILLATOR_SWEEPS.md."""
import ast
import importlib.util
from pathlib import Path
import sys
import numpy as np
import oscillator_sweeps as o


def module(name,path):
    spec = importlib.util.spec_from_file_location(name,path)
    obj = importlib.util.module_from_spec(spec)
    sys.modules[name] = obj
    spec.loader.exec_module(obj)
    return obj


class Array(np.ndarray):
    """Only the CPU array methods used by build_H and spectral(validate=False)."""
    device = 'cpu'

    def long(self):
        return self.astype(np.int64)

    def float(self):
        return self.astype(np.float32)


class CPU:
    @staticmethod
    def arange(n, device=None):
        return np.arange(n).view(Array)

    sign = staticmethod(np.sign)


def test_kernel(path):
    tree = ast.parse(path.read_text())
    tree.body = [f for f in tree.body if isinstance(f,ast.FunctionDef)
                 and f.name in ('build_H','spectral')]
    ns = dict(torch=CPU, device='cpu', N=16)
    exec(compile(tree,str(path),'exec'),ns)
    np.testing.assert_array_equal(ns['build_H'](64),o.H64)
    rng = np.random.default_rng(33)
    vectors = np.vstack([o.H64,rng.choice([-1,1],(512,64))]).astype('f').view(Array)
    bridges = np.stack([o.bridge27(True),o.bridge27(False),np.ones(64),
                        rng.choice([-1,0,1],64),np.zeros(64)]).astype('f')
    # Integer-scaled bridges avoid floating ambiguity at a zero margin.
    for b in bridges:
        np.testing.assert_array_equal(ns['spectral'](vectors,b[None,:]),
                                      o.spectral_tick(vectors,b))
    print('Kernel via NumPy CPU adapter: build_H and 2880 one-tick outputs match')


def test_clock(clock):
    e = clock.embed(4)
    worst = 0.
    for g in (0.25,1.,3.):
        a = clock.graph(-g*clock.S.T)
        d,v = np.linalg.eigh(a)
        y = (v*np.exp(-1j*np.pi*d/(2*g))) @ v.T @ e
        local = o.clock_read(e.T@y)
        worst = max(worst,np.max(abs(y-e@o.R2/2)),np.max(abs(o.sweeps(local)-o.H64/8)))
    print('Clock: worst return or 64-column error',worst)
    if worst>1e-12:
        raise ArithmeticError('clock mismatch')


def test_oscillator(osc):
    cell = osc.StellatedOctahedron(init_noise=0.)
    for _ in range(900):
        cell.step()
    x = np.array(cell.mu_A+cell.mu_B)

    def update(y):
        cell.mu_A,cell.mu_B = list(y[:4]),list(y[4:])
        cell.step(dt=1.)
        return np.array(cell.mu_A+cell.mu_B)

    np.testing.assert_allclose(x,update(x),rtol=0,atol=2e-14)
    eps = 1e-6
    jac = np.array([(update(x+d)-update(x-d))/(2*eps) for d in eps*np.eye(8)]).T
    a,b = x[0],x[4]
    u = 1+osc.GRAM*osc.transducer(b)
    r = osc.GRAM*(1-b*b)/(1-b+b*b)**2/(1+u)**2
    s = osc.GRAM*(1-b)**2/(1+2*(1+osc.GRAM*a)*(1-b))
    theory = np.kron([[0,r],[s,0]],o.M3/3)
    np.testing.assert_allclose(jac,theory,atol=2e-10,rtol=0)
    lam = np.sqrt(r*s)
    np.testing.assert_allclose(np.sort(np.linalg.eigvals(jac)),
                               np.sort(np.linalg.eigvalsh(o.CUBE))*lam/3,atol=2e-10,rtol=0)
    print('Isolated dt=1 target at x=1: a,b =',a,b)
    print('lambda =',lam,'lambda/3 =',lam/3,'max Jacobian error',np.max(abs(jac-theory)))


def test_engine(engine):
    cols = np.stack([engine.detail_mix(engine.tree_read(x)) for x in np.eye(64)])
    np.testing.assert_array_equal(cols,o.sweeps(o.H)/8)
    np.testing.assert_array_equal(engine.walsh(64),cols)
    print('Tree + detail_mix matches all 64 Walsh basis transfers')


if __name__=='__main__':
    root = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[3]
    test_oscillator(module('osc',root/'quantum compute/oscillator history/GFD oscillator v1/gfd_oscillator_3plus1.py'))
    test_clock(module('clock',root/'nuclear/shell-closure-lab/test-84-antipodal-clock/clock.py'))
    test_engine(module('engine',root/'3 sweep understanding/sweep_engine.py'))
    test_kernel(root/'spectral/spectral_kernel.py')
