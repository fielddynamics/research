"""Run analytic and two-cell checks. Python 3, NumPy, SymPy, SciPy and Matplotlib."""
import argparse
import csv
from math import exp
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
import identities
from model import (sv, B, H, ports, wc, O, PD, swap, parts, four_parts, V, maps, wave, axis,
                   power, hidden, gradient, standing)
from experiment import contact, hamiltonian, run

ROOT = Path(__file__).resolve().parent
CASES = [
    ("reference", {}),
    ("scalar response", dict(mode="global")),
    ("no compression term", dict(mode="linear")),
    ("full port, linear", dict(mode="linear", kind="full")),
    ("full port, resolved", dict(kind="full")),
    ("no link", dict(kind="none")),
    ("empty guest", dict(guest=0*wave)),
    ("empty host", dict(host=0*wave)),
    ("guest opposite winding", dict(guest=wave.conj())),
    ("guest quarter turn", dict(guest=1j*wave)),
    ("guest opposite phase", dict(guest=-wave)),
    ("port 0", dict(ring=0)),
    ("port 2", dict(ring=2)),
    ("port 3", dict(ring=3)),
    ("axis pair", dict(host=axis, guest=axis)),
    ("standing", dict(host=standing, guest=standing)),
    ("slower passage", dict(speed=.8)),
    ("faster passage", dict(speed=1.2)),
    ("empty host 01", dict(host=0*wave, ring=(0,1))),
    ("empty host 12", dict(host=0*wave, ring=(1,2))),
    ("empty host 123", dict(host=0*wave, ring=(1,2,3))),
    ("empty host 0123", dict(host=0*wave, ring=(0,1,2,3))),
    ("empty host 12 normalized", dict(host=0*wave, ring=(1,2), scale=1/np.sqrt(2))),
    ("empty host 123 normalized", dict(host=0*wave, ring=(1,2,3), scale=1/np.sqrt(3))),
    ("empty host 123 scalar", dict(host=0*wave, ring=(1,2,3), mode="global")),
    ("empty host 123 linear", dict(host=0*wave, ring=(1,2,3), mode="linear")),
    ("empty host 123 blocked O", dict(host=0*wave, ring=(1,2,3), block_origin=True)),
    ("reference blocked O", dict(block_origin=True)),
    ("empty host scalar O", dict(host=0*wave, kind="scalar_O")),
    ("empty host polar O", dict(host=0*wave, kind="polar_O")),
    ("empty host all O", dict(host=0*wave, kind="origin")),
    ("empty host polar O linear", dict(host=0*wave, kind="polar_O",mode="linear")),
    ("empty host polar O scalar gain", dict(host=0*wave, kind="polar_O",mode="global")),
    ("empty host polar O axis", dict(host=0*wave, kind="polar_O",guest=axis)),
]

def table(out, name, rows):
    with (out/name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def nonlinear_cell():
    # Inherited 33-site nonlinear gain with a pure T2 seed, compared with a split gain.
    parts33 = four_parts(33)
    a,b = maps(33)[1]
    p = (a@wave+1.e-4*b@wave)/np.sqrt(1+1.e-8)
    assert abs(power(p)-1) < 1.e-14
    assert np.max(abs(gradient(p,parts33,"global")[1]-sv.gain(np.vdot(p,sv.V@p).real/2)*sv.V@p)) < 1.e-14
    rows = []
    for mode in ["global","split"]:
        fn = lambda t,z: -1j*(sv.H0@z+gradient(z,parts33,mode)[1])
        sol = solve_ivp(fn,(0.,1.5),p,t_eval=np.linspace(0,1.5,301),
                        method="DOP853",rtol=2e-12,atol=2e-14)
        assert sol.success
        states = sol.y.T
        energy = [np.vdot(z,sv.H0@z).real+gradient(z,parts33,mode)[0] for z in states]
        assert np.ptp(energy)<1e-8 and max(abs(power(z)-1) for z in states)<1e-8
        if mode=="global":
            assert max(np.linalg.norm(sv.rhs(z)-fn(0,z)) for z in states)<1e-12
        ph = np.array([hidden(z,33) for z in states])
        peak = ph.sum(axis=(1,2)).max()
        assert (peak<1e-20) if mode=="global" else (peak>1e-8)
        ids = [i for (s,_,_),i in sv.outer.items() if s]+[i for (s,_),i in sv.inner.items() if s]
        rows.append(dict(gain=mode,peak_B=float((abs(sol.y[ids])**2).sum(axis=0).max()),
                         peak_hidden=peak,peak_E=ph[:,:,0].sum(axis=1).max(),
                         peak_T1=ph[:,:,1].sum(axis=1).max()))
    return rows

def derivatives():
    rng = np.random.default_rng(628)
    z = rng.normal(size=72)+1j*rng.normal(size=72)
    z /= np.linalg.norm(z)
    y = np.r_[z, -.43, 1.1]
    h = contact(1,"filtered")
    for mode in ["global","excess"]:
        e,dy = hamiltonian(y,h,mode)
        for _ in range(6):
            r = rng.normal(size=74)+1j*rng.normal(size=74)
            r[-2:]=r[-2:].real
            eps=1e-6
            diff = (hamiltonian(y+eps*r,h,mode)[0]-hamiltonian(y-eps*r,h,mode)[0])/(2*eps)
            exact = 2*np.vdot(r[:72],1j*dy[:72]).real+(r[-1]*dy[-2]-r[-2]*dy[-1]).real
            assert abs(exact-diff)<1e-7

def dark_envelope(y):
    a,b = [np.array(PD,float)@m.T@y[:36] for m in B]
    middle = (power(a)+power(b))/2
    radius = np.hypot((power(b)-power(a))/2,np.vdot(b,np.array(swap,float)@a).imag)
    return middle-radius,middle+radius

def summarize(tag,data,kw):
    q,p=data["q"],data["p"]
    ix=np.where((abs(q)>=8)&(q*p>0))[0]
    assert len(ix),tag
    k=ix[0]
    assert data["err_N"]<2e-7 and data["err_E"]<2e-7
    dark=data["dark"]
    totals=data["total"]
    full=kw.get("kind")=="full"
    lo,hi=dark_envelope(data["state"][k])
    if not full:
        assert np.ptp(totals[k:])<1e-8
        actual_B=dark[k:,1].sum(axis=1)
        assert actual_B.min() >= lo-1e-8 and actual_B.max() <= hi+1e-8
    if tag in ("scalar response","no compression term","empty host"):
        assert max(totals)<1e-18
    if tag=="reference":
        assert .09<totals[k]<.10
    x=sum(m@np.array(PD,float)@m.T@data["state"][-1,:36] for m in B)
    high=power(H@x/2)
    return dict(case=tag, hidden_freq0=power(x-H@x/2), hidden_freq2=high,
                origin_host_peak=data["origin"].max(), q_final=q[-1], momentum_final=p[-1], passage_time=data["t"][k],
                host_change_final=data["host"][-1]-data["host"][0],
                E_final=dark[-1,:,0].sum(),T1_final=dark[-1,:,1].sum(),
                hidden_final=totals[-1], hidden_min_after=totals[k:].min(),
                hidden_max_after=totals[k:].max(), B_lower="" if full else lo,
                B_upper="" if full else hi, norm_error=data["err_N"],energy_error=data["err_E"])

def execute(out):
    identities.run()
    derivatives()
    cell=nonlinear_cell()
    print(cell)
    table(out,"seed.csv",cell)
    rows, traces=[],{}
    for tag,kw in CASES:
        data=run(**kw,tol=2e-11)
        row=summarize(tag,data,kw)
        print(tag, 'hidden',row['hidden_final'],'host change',row['host_change_final'],flush=True)
        rows.append(row)
        traces[tag]=data
    table(out,"trials.csv",rows)
    assert np.ptp([rows[i]["hidden_final"] for i in (0,12,13)])<1e-6
    for tag in ("empty host 123 scalar", "empty host 123 linear"):
        assert max(traces[tag]["total"]) < 1.e-18
    for tag in ("empty host 12", "empty host 123", "empty host 12 normalized",
                "empty host 123 normalized"):
        assert traces[tag]["total"][-1] > 1.e-8
    polar = traces["empty host polar O"]
    assert np.max(traces["empty host scalar O"]["host"]) < 1e-18
    assert np.max(abs(polar["state"]-traces["empty host all O"]["state"])) < 1e-7
    assert polar["total"][-1] > 1e-5
    assert max(traces["empty host polar O axis"]["total"]) < 1e-18
    assert abs(polar["total"][-1]/2 - polar["dark"][-1,1].sum()) < 1e-13
    for tag,d in traces.items():
        if tag.startswith("empty host polar O"):
            assert np.max(abs(d["dark"][:,0,:]-d["dark"][:,1,:])) < 1e-10
            assert np.max(abs(d["state"][:,:36]@(B[0]+B[1]))) < 1e-10
            if tag.endswith(("linear","gain")):
                assert np.max(d["total"]) < 1e-18
    three = traces["empty host 123"]
    four = traces["empty host 0123"]
    assert np.max(abs(three["state"]-four["state"])) < 1e-7
    for i,offset in [(4,0),(0,36)]:
        assert np.max(abs(four["state"][:,offset:offset+36]@ports[i]@wc)) < 1e-9
    for tag in ("empty host 123 blocked O","reference blocked O"):
        assert max(traces[tag]["origin"]) == 0
    for tag in ("empty host 123","empty host 123 normalized","empty host polar O"):
        tighter = run(**dict(CASES)[tag],tol=1e-12)
        err = np.max(abs(tighter['total']-traces[tag]['total']))
        print(tag,"refinement error",err)
        assert err < 1e-7
    ref=traces['reference']
    check=run(tol=1e-12)
    for key in ["host","total","dark","q","p"]:
        err=np.max(abs(ref[key]-check[key]))
        print(key,'refinement error',err)
        assert err<1e-6
    # Conservative analytic bound on further change from Gaussian tails.
    k=np.where(ref["q"]>=8)[0][0]
    N=2
    q,p=ref['q'][k],ref['p'][k]
    bound=20*np.linalg.norm(V,2)*N*exp(-q*q/2)/(p*q)
    assert p>0 and bound<1.e-10
    print("Tail bound (excludes integration error)",bound)
    table(out,"history.csv",[dict(time=t, q=ref['q'][i],host=ref['host'][i],
        hidden=ref['total'][i],hidden_A=ref['dark'][i,0].sum(),hidden_B=ref['dark'][i,1].sum(),
        origin=ref['origin'][i],filtered_global=traces['scalar response']['total'][i],
        full=traces['full port, resolved']['total'][i],no_link=traces['no link']['total'][i],
        empty_host=traces['empty host']['total'][i],
        guest_only_three=three['total'][i],guest_only_B=three['dark'][i,1].sum(),
        guest_only_q=three['q'][i],polar_hidden=polar['total'][i],
        polar_B=polar['dark'][i,1].sum(),polar_q=polar['q'][i]) for i,t in enumerate(ref["t"])])
    print("All checks passed.")

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,default=ROOT)
    dest=p.parse_args().out
    dest.mkdir(parents=True,exist_ok=True)
    execute(dest)
