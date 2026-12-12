#!/usr/bin/env python3
"""Present-state tests for four antisymmetrized equal-width Gaussian alphas."""
import argparse
import json
from itertools import permutations
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.spatial.transform import Rotation
from scipy.special import roots_legendre

from verify_alpha_isobars import data

SIGNS = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
WALSH = np.column_stack((np.ones(4,dtype=int),SIGNS))


def symbolic():
    h = sp.Matrix(WALSH)
    assert h.T*h == 4*sp.eye(4)
    x,y,z = sp.symbols("x y z", positive=True)
    coordinates = h*sp.diag(1,sp.sqrt(x/2),sp.sqrt(y/2),sp.sqrt(z/2))
    assert sp.simplify(coordinates.det()**2) == 32*x*y*z
    p,q,r = sp.symbols("p q r",positive=True)
    b = sp.Matrix([[1,q*r,p*r,p*q],[q*r,1,p*q,p*r],
                   [p*r,p*q,1,q*r],[p*q,p*r,q*r,1]])
    d = h.T*b*h/4
    assert d.is_diagonal()
    det = sp.prod(d.diagonal())
    assert sp.expand(det-((1+p*q)**2-r**2*(p+q)**2)*((1-p*q)**2-r**2*(p-q)**2)) == 0
    # The equal-pair slice of the reciprocal single-species overlap.
    s = sp.symbols("s",positive=True)
    J = (sp.sinh(s)/s)**2*(sp.exp(2*z)*sp.cosh(s)**2-1)/(2*z)
    inv = det.subs({p:sp.exp(-s),q:sp.exp(-s),r:sp.exp(-z)})*sp.exp(4*s+2*z)/(32*s*s*z)
    assert sp.simplify((inv-J).rewrite(sp.exp)) == 0
    a = sp.exp(-2*z)/sp.cosh(s)**2
    slope = sp.coth(s)-1/s+1/z-(2-sp.tanh(s))/(1-a)
    check = (sp.diff(J,s)-2*sp.diff(J,z))/(2*J)-slope
    assert sp.simplify(check.rewrite(sp.exp)) == 0
    assert sp.simplify(slope.subs(z,s).rewrite(sp.exp)) == 0
    assert sp.simplify(sp.diff(slope,z)+1/z**2-2*(2-sp.tanh(s))*a/(1-a)**2) == 0
    lam = sp.symbols("lam", positive=True)
    assert sp.limit(1/J.subs(z,lam*s**2),s,0) == 2*lam/(2*lam+1)


def overlap(xyz):
    """Squared normalized 16-body overlap. Last dimension holds x, y, z."""
    x,y,z = np.moveaxis(np.asarray(xyz,dtype=float),-1,0)
    # H4 eigenvalues using expm1 to avoid cancellations near zero.
    a,b,c = [-np.expm1(-v) for v in (x,y,z)]
    eig = (1+np.exp(-y-z)+np.exp(-x-z)+np.exp(-x-y),
           a*(2-b-c)+b*c, b*(2-a-c)+a*c, c*(2-a-b)+a*b)
    return (32*x*y*z*np.exp(-2*(x+y+z))/np.prod(eig,axis=0))**4


def gauge_check():
    v = SIGNS*np.sqrt([.2,.45,.35])
    gram = np.exp(-np.sum((v[:,None]-v[None,:])**2,axis=2)/4)
    cross = np.exp(-np.sum(v*v,axis=1)/4)[:,None]*np.column_stack((np.ones(4),v/np.sqrt(2)))
    target = overlap([.2,.45,.35])
    for order in permutations(range(4)):
        for transform in (np.eye(4), WALSH/2):
            m = transform[list(order)]
            value = (np.linalg.det(m@cross)**2/np.linalg.det(m@gram@m.T))**4
            np.testing.assert_allclose(value,target,atol=1e-13,rtol=0)


def grid(n):
    u,weights = roots_legendre(n)
    phi = np.arange(2*n)*np.pi/n
    angles = np.stack(np.meshgrid(phi,np.arccos(u),phi,indexing="ij"),axis=-1).reshape(-1,3)
    w = np.broadcast_to(weights[None,:,None]/(8*n*n),(2*n,n,2*n)).ravel()
    assert abs(w.sum()-1)<1e-12
    return Rotation.from_euler("ZYZ",angles).as_matrix(),w


def projected(xyz, mesh):
    v = SIGNS*np.sqrt(xyz)
    rotation,w = mesh
    # O(3) average implements the scalar even-parity projection. The common
    # Gaussian factors cancel between the norm and the closed-shell overlap.
    d = (v@rotation@v.T)/2
    norm = sum(w@np.linalg.det(np.exp(sign*d))**4 for sign in (-1,1))/2
    return float((32*np.prod(xyz))**4/norm)


def tests():
    symbolic()
    gauge_check()
    rng = np.random.default_rng(416)
    shapes = rng.dirichlet([1.,1.,1.],size=25000)
    t = 10**rng.uniform(-2,1,size=len(shapes))
    xyz = np.sort(shapes*t[:,None],axis=1)
    smoothed = xyz.copy()
    smoothed[:,:2] = smoothed[:,:2].mean(axis=1,keepdims=True)
    regular = np.repeat(t[:,None]/3,3,axis=1)
    assert np.all(overlap(xyz) <= overlap(smoothed)+2e-12)
    assert np.all(overlap(smoothed) <= overlap(regular)+2e-12)
    assert np.all(overlap(2*xyz)<overlap(xyz))
    assert overlap([.5,.5,0]) == 0
    coarse,fine = grid(14),grid(20)
    cases = {}
    errors = []
    for name,weights in {"regular":[1/3]*3, "stretched":[.2,.2,.6],
                         "flattened":[.45,.45,.1],"unequal":[.15,.3,.55],
                         "square":[.5,.5,0.]}.items():
        cases[name] = {}
        for value in [.25,1.,2.]:
            args = value*np.array(weights)
            raw = float(overlap(args))
            check = projected(args,coarse)
            f = projected(args,fine)
            errors.append(abs(f-check))
            assert raw <= f+1e-12 and f <= 1+1e-11
            cases[name][str(value)] = dict(intrinsic=raw, projected=f)
    assert max(errors)<1e-7
    # Binding energy differences from the same checked AME2020 inputs as the walk.
    binding,_ = data()
    b = np.array([binding[k,k] for k in (2,4,6,8)])
    q = b-np.arange(1,5)*b[0]
    carbon_chain = [q[2],q[3]-q[2]]
    be_chain = [2*q[1],q[3]-2*q[1]]
    np.testing.assert_allclose([sum(carbon_chain),sum(be_chain)],q[3],atol=1e-12,rtol=0)
    return dict(binding_MeV=b.tolist(),relative_to_free_alphas_MeV=q.tolist(),
                carbon_path_MeV=carbon_chain, two_Be8_path_MeV=be_chain,
                random_shape_count=len(shapes), projection_grid_max_change=max(errors),
                square_overlap=0., cases=cases)


def draw(path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    navy,gray,teal,orange = "#152F4B","#546B80","#00746E","#BB5129"
    with plt.rc_context({"font.size":10,"font.family":"DejaVu Sans","text.color":navy,
                         "axes.labelcolor":gray,"xtick.color":gray,"ytick.color":gray}):
        fig = plt.figure(figsize=(12.7,6.35))
        fig.text(.035,.907,"Four alpha clusters and the oxygen-16 closed shell",
                 weight="bold",fontsize=19)
        fig.text(.036,.846,"Equal-width Gaussian model    /    Squared overlap with the filled 0s and 0p shells    /    Before angular projection",
                 fontsize=10.8,color=gray)
        ax = fig.add_axes([.035,.213,.42,.51])
        ax.set_title("A   Shape at fixed center radius R = b",loc="left",pad=17,weight="bold")
        ax.set_aspect("equal")
        ax.axis("off")
        n=160
        pts=np.array([(i,j,n-i-j) for i in range(n+1) for j in range(n+1-i)],float)/n
        xy=pts@np.array([[0,0],[1,0],[.5,np.sqrt(3)/2]])
        values = np.zeros(len(pts))
        mask = pts.min(axis=1)>0
        values[mask] = 100*overlap(pts[mask])
        cmap = LinearSegmentedColormap.from_list("fill",["#e8eff1","#A2D7CE","#23928D","#133951"])
        cs=ax.tricontourf(*xy.T,values,levels=np.linspace(0,9.1,60),cmap=cmap)
        ax.tricontour(*xy.T,values,levels=[1,3,5,7,8.5],linewidths=.6,colors="white",alpha=.82)
        ax.set(xlim=(-.07,1.07),ylim=(-.093,.93))
        ax.scatter([.5,.5],[np.sqrt(3)/6,0],color=[orange,navy],edgecolors="white",s=62,zorder=5)
        ax.annotate("Regular tetrahedron\n9.02%",(.5,np.sqrt(3)/6),(.78,.695),weight="bold",
                    arrowprops=dict(arrowstyle="-",color=navy,lw=1.1),va="center")
        ax.text(.5,-.068,"Square   0%",ha="center",weight="bold")
        ax.text(.02,.73,"Each point gives\none shape.",color=gray)
        bar=fig.colorbar(cs,cax=fig.add_axes([.101,.169,.285,.018]),orientation="horizontal",
                         ticks=[0,3,6,9],format="%d%%")
        bar.outline.set_visible(False)
        bar.ax.tick_params(length=0)
        bx=fig.add_axes([.545,.232,.414,.49])
        bx.set_title("B   How overlap changes with separation",loc="left",weight="bold",pad=17)
        bx.spines[:].set_visible(False)
        bx.tick_params(length=0,pad=6)
        bx.set_axisbelow(True)
        bx.grid(axis="y",color="#dce4e9",lw=.7)
        radius=np.linspace(.0001,1.6,401)
        for shape,label,color,style in [([1/3]*3,"Regular tetrahedron",navy,"-"),
                                        ([.45,.45,.1],"Flattened tetrahedron",teal,"--"),
                                        ([.495,.495,.01],"Nearly planar",orange,"-.")]:
            bx.plot(radius,100*overlap(radius[:,None]**2*np.array(shape)),label=label,
                    color=color,ls=style,lw=2)
        bx.set(ylim=(-1,103),xlim=(0,1.6),xlabel="Center radius / Gaussian width  (R / b)",
               ylabel="Closed-shell overlap (%)")
        bx.legend(frameon=False,loc="upper right")
        fig.text(.036,.056,"Every nonplanar shape shown approaches the same closed shell as it contracts. A strictly planar state has zero overlap at every finite radius.",
                 color=gray,fontsize=9.6)
        fig.savefig(path,dpi=180)
        plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json",type=Path)
    parser.add_argument("--figure",type=Path)
    args = parser.parse_args()
    results = tests()
    if args.json:
        args.json.write_text(json.dumps(results,indent=2,allow_nan=False)+"\n")
    if args.figure:
        draw(args.figure)
    print("Symbolic, permutation, shape and projection checks passed.")
    print("Maximum projected change with grid refinement:",results["projection_grid_max_change"])
    print("O-16 binding relative to four alphas:",results["relative_to_free_alphas_MeV"][-1])
