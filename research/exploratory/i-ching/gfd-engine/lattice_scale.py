"""Nested open diamond lattices with resolved 132-component cells. See LATTICE_SCALE.md."""
from functools import lru_cache
import numpy as np
from scipy import sparse
from scipy.integrate import solve_ivp

from interface_audit import A, addresses, overlap, sections
from reference.gfd64.model import chi, contacts, full


@lru_cache(maxsize=1)
def ports():
    out = []
    for p in range(4):
        w = -overlap(sections(p))/9
        i,j = np.nonzero(w)
        out.append((addresses(p,0)[i],addresses(p,1)[j],w[i,j]))
    return out


def build(depth):
    """Coordinates, graph distances, sparse H, and flattened contact index pairs."""
    if not isinstance(depth,int) or depth<0:
        raise ValueError("Depth must be a nonnegative integer")
    coords = [np.zeros(3,dtype=int)]
    layers = [0]
    lookup = {tuple(coords[0]):0}
    # Each new shell is appended to the queue in port order.
    for x,d in zip(coords,layers):
        if d == depth:
            break
        for y in x + (-1)**d*A:
            if tuple(y) not in lookup:
                lookup[tuple(y)] = len(coords)
                coords.append(y)
                layers.append(d+1)
    n = len(coords)
    ijw = []
    counts = np.zeros(n,int)
    # Include every physical edge, including all edges closing loops.
    for a,(x,d) in enumerate(zip(coords,layers)):
        if d%2: continue
        for p,y in enumerate(x+A):
            b = lookup.get(tuple(y))
            if b is not None:
                src,dst,w = ports()[p]
                ijw.append((132*a+src,132*b+dst,w))
                counts[[a,b]] += 1
    layers = np.asarray(layers)
    assert np.all(counts[layers<depth]==4)
    h = sparse.kron(sparse.eye(n),sparse.csr_matrix(full()),format='csr')
    if ijw:
        i,j,w = map(np.concatenate,zip(*ijw))
        edge = sparse.csr_matrix((w,(i,j)),shape=h.shape)
        h = h+edge+edge.T
    pairs = (132*np.arange(n)[:,None,None,None]+
             np.array([0,64])[None,:,None,None]+contacts).reshape(-1,2)
    return np.array(coords),layers,h,pairs


def evolve(depth,times=(1.,2.),g=1.,rtol=5e-12,atol=5e-16):
    """Signed B launch at the central site. Returns xyz, layers, z[time,site,component]."""
    xyz,layers,h,pairs = build(depth)
    # Flattening is valid because every contact coordinate occurs exactly once.
    ids = pairs.ravel()
    def rhs(_,z):
        f = h@z
        a = z[ids].reshape(-1,2)
        r = np.sqrt((abs(a[:,0])**2+abs(a[:,1])**2)/2)
        assert r.max()<1
        f[ids] += (a*(g*r/(1-r))[:,None]).ravel()
        return -1j*f
    y = np.zeros(h.shape[0],complex)
    y[64:128] = chi/2
    sol = solve_ivp(rhs,(0,times[-1]),y,method='DOP853',t_eval=times,rtol=rtol,atol=atol)
    assert sol.success
    assert np.max(abs((abs(sol.y)**2).sum(axis=0)-6))<1e-8
    return xyz,layers,sol.y.T.reshape(len(times),len(layers),132)


def field_cost(z,h,pairs,g=1.):
    a = z.ravel()
    r = np.linalg.norm(a[pairs],axis=1)/np.sqrt(2)
    assert np.max(r)<1
    return np.vdot(a,h@a).real+4*g*(-np.log1p(-r)-r-r*r/2).sum()


def scan(depth,times=(1.,2.),**options):
    """Return positions, graph distances, phase-averaged local shifts, power per site."""
    from potential import response, template
    xyz,layers,z = evolve(depth,times,**options)
    v = template()[layers%2]
    u = np.array([response(a,v,options.get('g',1.))[:,0] for a in z])
    q = (abs(z)**2).sum(axis=2)
    _,_,h,pairs = build(depth)
    for state in z:
        g = options.get('g',1.)
        err = field_cost(state,h,pairs,g)-(18+48*g*(np.log(2)-.625))
        assert abs(err)<2e-8
    return xyz,layers,u,q


def run():
    from probe_audit import linear_matrix, pairs as native_pairs, sites
    xyz,_,h,pairs = build(2)
    assert np.array_equal(xyz,sites) and np.array_equal(pairs,native_pairs)
    assert (h-linear_matrix()).nnz==0
    rows = []
    print('Depth, cells, outer power fraction at 1 and 2, U at squared radius 8')
    for depth,n in enumerate([17,41,83,147,239,363],start=2):
        xyz,l,u,q = scan(depth)
        assert len(l)==n
        if rows:
            assert np.array_equal(xyz[:len(rows[-1][0])],rows[-1][0])
        rows.append((xyz,l,u,q))
        print(depth,n,q[:,l==depth].sum(axis=1)/6,u[:,5])
    # Compare identical sites in radius <= sqrt(24), away from both boundaries.
    a = (xyz**2).sum(axis=1)
    keep = np.flatnonzero(a<=24)
    delta = abs(rows[-2][2][:,keep]/u[:,keep]-1).max()
    print('Largest relative change for squared radii <=24, depth 6 to 7',delta)
    assert delta<1e-7
    print('Squared radius, count, average U at 1 and 2, ratio max/min at 1 and 2')
    for s in np.unique(a[keep]):
        w = u[:,a==s]
        print(s,w.shape[1],w.mean(axis=1),w.max(axis=1)/w.min(axis=1))
    # A 1/r tail would have constant r U, and a constant offset + 1/r
    # would give matching finite differences with respect to 1/r.
    r = np.sqrt([3,8,11])
    y = np.array([u[:,a==k].mean(axis=1) for k in [3,8,11]]).T
    k = np.diff(y,axis=1)/np.diff(1/r)
    print('r U (rows by time)',y*r,'finite differences vs 1/r',k)
    assert np.all(k[:,0]>2*k[:,1])
    assert np.all(y[:,0]*r[0]>10*y[:,2]*r[2])
    fine = scan(5,rtol=2e-13,atol=2e-17)[2]
    numerical = abs(fine[:,keep]/rows[3][2][:,keep]-1).max()
    print('Largest relative change at tighter tolerance on depth 5',numerical)
    assert numerical<1e-6


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    run()
