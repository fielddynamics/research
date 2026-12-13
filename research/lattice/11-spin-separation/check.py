"""Independent checks of the Hadamard contrast and scalar spin obstruction."""
from separate import read, TEN, np, MODELS, cross
from patterns import all_pairs
from lindhard import PI, direct, Table
from scipy.special import zeta as zeta_fn

h = np.array([[1,1],[1,-1]])
assert np.array_equal(h@h.T, 2*np.eye(2))
for file in ("elements.csv","refined.csv"):
    data = read(file)
    assert len(data)==83
    for t in data:
        y = np.array([float(t[m+"_IE_eV"]) for m in ("PP","PF","FP","FF")]).reshape(2,2)
        v = h@y@h.T/2
        np.testing.assert_allclose([float(t[k]) for k in ["base_eV","spin_eV","interaction_eV"]],
                                   [-v[1,0],-v[0,1],2*v[1,1]],atol=1e-12)
    assert sum(int(t['same_choices']) for t in data)==80
    print("PASS  83 Walsh decompositions on",file)
for file in ("states.csv","fine.csv"):
    data = read(file)
    assert len(data)==734
    assert max(float(t["residual_Ha"]) for t in data)<=2e-8
for refined in (False, True):
    p=all_pairs(refined)
    assert len(p)==284
    for t in p:
        assert int(t['delta_unpaired'])*float(t['spin_with_PZbase_eV'])<0
        assert int(t['delta_unpaired'])*float(t['spin_with_Fbase_eV'])<0
    print("PASS  284 fixed occupancy spin signs, both baselines, fine =",refined)
d=np.random.default_rng(110).uniform(.01,.2,(2,60))
for m in MODELS:
    fn=cross(m,TEN/"gas.npz")
    e,v=fn(d)
    np.testing.assert_allclose(v,fn(d[::-1])[1][::-1],atol=1e-12)
    for spin in [0,1]:
        a=np.zeros_like(d)
        a[spin]=1.e-6
        def energy(x):
            return x.sum(axis=0)*fn(x)[0]
        np.testing.assert_allclose((energy(d+a)-energy(d-a))/2.e-6,v[spin],atol=1.e-8)
print("PASS  240 mixed functional derivatives")
r=np.geomspace(.01,50.,21)
np.testing.assert_allclose(direct(r,1),.5*direct(r/2**(4/3),0),rtol=1e-9)
ex = np.log(2)/6-3*zeta_fn(3)/(4*PI**2)
assert ex > 0
print("PASS  scalar rescaling, required equal nonzero endpoint shift",ex)
print("absolute minimax lower bound (Ha)",ex/3)
d=read('radial_parts.csv')
for m in ('PZ81','FKL'):
    for z in range(57,71):
        part = [q for q in d if q["density"]==m and int(q["Z"])==z]
        assert len(part)==7 and part[-1]['hi_bohr']=='all'
        for f in ('baseline_eV','spin_eV','total_eV','orbital_6s_weight'):
            np.testing.assert_allclose(sum(float(q[f]) for q in part[:-1]),float(part[-1][f]),atol=1.e-10)
print("PASS  28 radial partitions")
# A separate same-spin correction matches the constants but can turn positive.
g = 2*ex/((1-np.log(2))/PI**2)
for z in (0.,.5,1.):
    r = np.array([1.e-9, 50., 1000., 1.e10])
    shift = np.zeros_like(r)
    for fraction in ((1+z)/2,(1-z)/2):
        if fraction:
            a = direct(r/fraction**(1/3),1.,44)
            shift += g*fraction*(a[:,1]-a[:,0])
    assert abs(shift[0]-ex)<1.e-8
    trial = direct(r,z,44)[:,0]+shift
    if z==1:
        assert trial[1]<0<trial[2]
    print("same-spin trial",z,"shift at 1e-9",shift[0],"energies at 50, 1000",trial[1:3])
assert 1-3*g/4 < 0
print("FAILURE OF TRIAL  fully polarized dilute ratio",1-3*g/4)
