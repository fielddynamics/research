#!/usr/bin/env python3
"""Frequency scan of the exact invariant free-field sector and figure for the note."""
import csv
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter


def peaks(amp, speeds):
    # One eigenvector of iN with eigenvalue +sqrt(3). Omit the common site phase.
    def ode(t, y):
        theta, velocity, u, v = y.reshape(4, -1)
        lift = np.sqrt(3)*np.sin(theta.real)
        return np.concatenate((velocity, -4*speeds**2*np.sin(theta.real)*np.cos(theta.real)**2,
                               -1j*(u-lift*v), -1j*(-lift*u-v)))
    start = np.tile(np.array([amp, 0., 1., 0.], complex)[:, None], (1, len(speeds)))
    ts = np.linspace(0, 2*np.pi/(np.sqrt(3)*amp), 4001)
    sol = solve_ivp(ode, (ts[0], ts[-1]), start.ravel(), t_eval=ts, method="DOP853",
                    rtol=1e-11, atol=3e-13, max_step=.1)
    if not sol.success:
        raise RuntimeError(sol.message)
    _, _, u, v = sol.y.reshape(4, len(speeds), -1)
    np.testing.assert_allclose(abs(u)**2+abs(v)**2, 1, rtol=0, atol=1e-8)
    return (abs(v)**2).max(axis=1)


def figure():
    speed = np.linspace(.7, 1.3, 121)
    scans = [peaks(a, speed) for a in (.1, .05)]
    np.savetxt("scan.csv", np.stack([speed]+scans, axis=1), delimiter=",", comments="",
               fmt="%.12g", header="speed,peak_0.10,peak_0.05")
    with open("transfer.csv", newline="") as src:
        for row in csv.DictReader(src):
            amp = float(row["window_amplitude"])
            if row["pattern"] in ("dual", "slow", "fast") and amp in (.1,.05):
                j = np.argmin(abs(speed-float(row["speed"])))
                np.testing.assert_allclose(scans[int(amp==.05)][j],
                                           float(row["sampled_peak_P6"]), atol=5e-8, rtol=0)
    print("PASS  reduced resonance scan reproduces all four overlapping full-cell runs")
    data = np.genfromtxt("traces.csv", delimiter=",", names=True)
    navy, sea, rust, slate = "#17364d", "#007778", "#c6532e", "#526a80"
    mpl.rcParams.update({"text.color":navy, "axes.labelcolor":navy, "axes.titlecolor":navy,
                         "axes.titleweight":"bold", "xtick.color":slate, "ytick.color":slate,
                         "font.size":10, "pdf.fonttype":42, "axes.titlepad":11})
    fig, ax = plt.subplots(1, 2, figsize=(10.6, 3.75))
    fig.subplots_adjust(wspace=.23, bottom=.18, left=.067, right=.985, top=.84)
    for panel in ax:
        panel.set_yticks([0,.25,.5,.75,1])
        panel.yaxis.set_major_formatter(PercentFormatter(1))
        panel.set_ylim(-.035, 1.045)
        panel.spines[:].set_visible(False)
        panel.tick_params(length=0, pad=6)
        panel.grid(axis="y", color="#dce6eb")
        panel.set_axisbelow(True)
    a,b = ax
    a.set_title("Transfer into the visible sector", loc="left")
    a.set(xlim=(0, data["time"][-1]), xlabel="Time in inverse hopping units")
    a.plot(data["time"],data["dual"],lw=2.3,color=sea,label="Matched")
    a.plot(data["time"],data["slow"],lw=1.8,color=rust,label="15% slower")
    a.plot(data["time"],data["central"],lw=2,color=slate,ls="--",label="Central")
    a.legend(fontsize=9, ncols=3, frameon=False, loc="lower center",
             bbox_to_anchor=(.5,.99), columnspacing=1.25, handlelength=1.6)
    b.set_title("Peak transfer over one exchange period", loc="left")
    b.set(xlim=(.7,1.3), xlabel="Small-signal field frequency / site gap")
    b.axvline(1, color="#8fa6b1", lw=1, ls=":")
    for curve, amp, col in zip(scans, (".10", ".05"), (sea,navy)):
        b.plot(speed, curve, lw=2.2, color=col, label="Initial phase 0"+amp)
    b.legend(fontsize=9, ncols=2, frameon=False, loc="lower center",
             bbox_to_anchor=(.5,.99), columnspacing=1.7)
    # Leave space between panel titles and legends.
    for panel in ax:
        panel.set_title(panel.get_title(loc="left"), loc="left", pad=27)
    fig.savefig("resonance.pdf")
    fig.savefig("resonance.png", dpi=175)


def instability_figure():
    data = np.genfromtxt("stability_traces.csv", delimiter=",", names=True)
    navy, sea, rust, slate = "#17364d", "#007778", "#c6532e", "#526a80"
    fig, ax = plt.subplots(1, 2, figsize=(10.6, 3.55))
    fig.subplots_adjust(wspace=.22, bottom=.19, left=.066, right=.983, top=.79)
    for panel in ax:
        panel.spines[:].set_visible(False)
        panel.tick_params(length=0, pad=5)
        panel.grid(axis="y", color="#dce6eb")
        panel.set_axisbelow(True)
    t = data["time"]
    a, b = ax
    a.set_title("Visible fraction after a small seed",loc="left",pad=27)
    for key, col, value in zip(["strong","middle","weak"],[sea,navy,rust],["10⁻³ rad","10⁻⁴ rad","10⁻⁵ rad"]):
        a.plot(t,data[key],color=col,lw=1.85,label=value)
    a.set(xlim=(0,45),ylim=(-.03,1.03),xlabel="Time in inverse hopping units")
    a.set_yticks([0,.25,.50,.75,1])
    a.yaxis.set_major_formatter(PercentFormatter(1))
    a.legend(fontsize=9, ncols=3, frameon=False, loc="lower center",
             bbox_to_anchor=(.5,1.), columnspacing=1.25,handlelength=1.6)
    b.set_title("Linear amplitude growth at unit load",loc="left",pad=27)
    v = np.linspace(.4,1.56,1201)
    k = 4*v**2-1/6
    # Roots of (s^2+4)(s^2+k)+2=0, positive real part.
    rate = np.sqrt((-(4+k)+np.sqrt((4-k)**2-8+0j))/2).real
    b.fill_between(v,0,rate,color="#d8efea")
    b.plot(v,rate,color=sea,lw=2)
    b.scatter([1,1.4],[np.sqrt((np.sqrt(4*(4-1/6)+2)-(8-1/6)/2)/2),0],
              color=[navy,rust],s=26,zorder=3)
    b.annotate("Matched", (1,.351),xytext=(1.058,.372),color=navy,fontsize=9)
    b.annotate("Detuned", (1.4,0),xytext=(1.345,.043),color=rust,fontsize=9)
    b.set(xlim=(.4,1.56),ylim=(-.012,.42),xlabel="Small-signal field frequency / site gap")
    fig.savefig("instability.pdf")
    fig.savefig("instability.png",dpi=175)


if __name__ == "__main__":
    figure()
    instability_figure()
