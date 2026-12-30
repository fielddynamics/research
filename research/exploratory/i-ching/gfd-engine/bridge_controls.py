"""Exact controls on the Pascal current coefficients and a nonlinear engine check."""
from fractions import Fraction
from itertools import permutations, product
import json
from pathlib import Path
import subprocess
import numpy as np
from reference.gfd64.model import full, f, c, u, chi, contacts, grid, index

ROOT = Path(__file__).resolve().parent
# Twice the Hamiltonian is integral, including the four origin columns.
H2 = (2*full()).astype(int)
assert np.array_equal(H2, 2*full())
LOOP = np.array([4,6,3,9,8,11,1,14,12,13,2,7])
I = np.array([64*side+(LOOP^(21*face)) for side in range(2) for face in range(4)])
J = np.roll(I,-1,axis=1)
E2 = np.zeros((132,36),int)
E2[:128,:32] = np.kron(np.eye(32,dtype=int),np.ones((4,1),int))
E2[128:,32:] = 2*np.eye(4,dtype=int)


def opposite(v):
    a = np.asarray(v,dtype=int)
    return np.r_[a,-a,np.zeros(4,int)]


a = opposite((f==c)&(u==f))
w = opposite((f==c)&(u!=f))
b = w-a
low = w+3*a
s = opposite(chi)


def currents(h2,x,y):
    return (-h2[I,J]*(x[I]*y[J]-x[J]*y[I])).sum(axis=1)


def check(name,h2,high,slow,shift,squares):
    # Compare both signed gaps, unnormalized current forms, and exact
    # squared peak separations for the equal-power launches.
    assert np.array_equal(h2,h2.T)
    delta = h2-H2
    assert not np.any(E2.T@delta@E2)
    assert not np.any(delta[128:])
    for p in permutations(range(4)):
        order = np.array([index[tuple(p[i] for i in v)] for v in grid])
        for swap in (0,1):
            perm = np.r_[order+64*swap,order+64*(1-swap),np.arange(128,132)]
            assert np.array_equal(delta[np.ix_(perm,perm)],delta)
    states = np.column_stack([high,slow,s])
    assert np.array_equal(states.T@states,np.diag([high@high,slow@slow,48]))
    assert np.array_equal(h2@states,2*states*(np.array([6,2,5])+shift))
    assert not np.any(currents(h2,high,slow))
    for x,square in zip((high,slow),squares):
        q = currents(h2,x,s)
        assert q[0]>0 and np.all(q==q[0])
        assert Fraction(int(q[0])**2,int((x@x)*(s@s)))==square
    print('PASS',name,'signed gaps +1 and -3, all 8 squared peak separations',*map(str,squares))


def relabelings():
    # Reinterpret the same 64 addresses with every ordering and polarity
    # of the six input lines. The physical tile atlas remains fixed.
    bits = np.array(list(product((0,1),repeat=6)),dtype=int)
    def sign(lines):
        digits = 2*lines[...,:3]+lines[...,3:]
        ch,sub,k = np.moveaxis(digits,-1,0)
        return chi[16*(ch^sub^k)+4*ch+sub]
    original = sign(bits)
    assert np.count_nonzero(original)==24
    expected = set()
    for order in permutations(range(3)):
        other = tuple(j+3 for j in order)
        for high,lowbit in product((0,1),repeat=2):
            mask = (high,)*3+(lowbit,)*3
            expected.add((order+other,mask))
            expected.add((other+order,mask))
    kept = set()
    dots = []
    for perm in permutations(range(6)):
        changes = sign(bits[:,perm][None,:,:]^bits[:,None,:])
        matches = np.flatnonzero(np.all(abs(changes)==abs(original),axis=1))
        for m in matches:
            kept.add((perm,tuple(bits[m])))
            dots.append(changes[m]@original)
    assert kept==expected and dots.count(24)==dots.count(-24)==24
    reversed_lower = sign(bits[:,[2,1,0,3,4,5]])
    assert abs(original)@abs(reversed_lower)==16 and original@reversed_lower==0
    print('PASS 46,080 line permutations and complements, 48 fixed supports, 24 of each sign')


def controls():
    check('reference',H2,b,low,0,[Fraction(3,8),Fraction(1,8)])
    # A purely diagonal, zero-quartet-mean change. All hoppings survive.
    diag = np.where(f==c,np.where(u==f,3,-1),np.where((u!=f)&(u!=c),1,-1))
    h2 = H2+2*np.diag(np.r_[diag,diag,[0]*4])
    check('onsite',h2,w-3*a,w+a,1,[Fraction(1,8),Fraction(3,8)])
    # Each parent pair has a two-by-two active block. Average the two
    # routings, retaining the original oriented geometric loop as detector.
    h2 = H2.copy()
    for side in (0,1):
        for face,channel in permutations(range(4),2):
            other = [k for k in range(4) if k not in (face,channel)]
            x = [64*side+index[face,face,k] for k in other]
            y = [64*side+index[face,channel,k] for k in other]
            assert np.array_equal(H2[np.ix_(x,y)],[[0,-4],[-4,0]])
            h2[np.ix_(x,y)] = -2
            h2[np.ix_(y,x)] = -2
    assert not np.any((h2-H2)@E2)
    check('equal routing',h2,b,low,0,[Fraction(3,32),Fraction(1,32)])


DRIVER = r"""
const {Engine}=require('./engine')
const {times,states}=JSON.parse(require('fs').readFileSync(0,'utf8'))
const data=states.map(([x,y])=>{
  const e=new Engine({mode:'fine',count:1,g:1,omega:0})
  e.x.set(x);e.y.set(y)
  return times.map(t=>{
    if(t>0)e.step(t-e.time)
    return {x:[...e.x],y:[...e.y],r:e.measure().maxR,
            loops:Array.from({length:8},(_,i)=>e.ring(0,i>>2,i&3))}
  })
})
console.log(JSON.stringify(data))
"""


def nonlinear():
    # Each nonlinear pair sees only the signed amplitude. Check the entire
    # trajectory in the actual engine, including the detuned peak times.
    assert np.array_equal(np.sort(contacts.ravel()),np.flatnonzero(chi))
    assert not np.any(np.r_[a[contacts],w[contacts]])
    modes = np.column_stack([b,low,s])/np.sqrt([32,96,48])
    states = [[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]]
    inputs = np.asarray(states,dtype=complex)/np.sqrt(2)
    inputs = np.vstack([inputs,[.5+.5j,-.5,.5j],np.sqrt(12)*np.array(states[:2])])
    v = 1/(np.sqrt(96)-1)
    peak_high = np.pi/(2*(1-v))
    peak_low = np.pi/(2*(3+v))
    times = np.array([0,.11,peak_low,.83,peak_high,2.5,3.])
    z = inputs@modes.T
    payload = dict(times=times.tolist(),states=[[row.real.tolist(),row.imag.tolist()] for row in z])
    results = json.loads(subprocess.check_output(['node','-e',DRIVER],cwd=ROOT,
                         input=json.dumps(payload).encode()))
    worst = np.zeros(3)
    observed = []
    for weights,trial in zip(inputs,results,strict=True):
        r = abs(weights[2])/np.sqrt(48)
        energy = np.array([6,2,5+r/(1-r)])
        ref = (weights*np.exp(-1j*np.outer(times,energy)))@modes.T
        loops = np.array([currents(H2,row.real,row.imag) for row in ref])
        actual = np.array([np.array(o['x'])+1j*np.array(o['y']) for o in trial])
        measured = np.array([o['loops'] for o in trial])
        observed.append(measured)
        errors = [np.linalg.norm(ref-actual,axis=1).max(),abs(loops-measured).max(),
                  max(abs(o['r']-r) for o in trial)]
        assert max(errors)<1e-9,errors
        worst = np.maximum(worst,errors)
    np.testing.assert_allclose(observed[0][4]-observed[1][4],np.sqrt(3/8),atol=1e-10,rtol=0)
    np.testing.assert_allclose(observed[2][2]-observed[3][2],-np.sqrt(1/8),atol=1e-10,rtol=0)
    assert np.max(np.abs(observed[-2:]))<1e-9
    print('PASS g=1 full Engine, 7 launches including mixed complex and resonant signs, 7 times')
    print('Max field norm error, loop error, radius error',*map('{:.3g}'.format,worst))


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run this audit with assertions enabled.')
    relabelings()
    controls()
    nonlinear()
