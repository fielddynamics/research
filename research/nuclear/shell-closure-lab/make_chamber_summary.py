"""Render the Tests 21–25 brief from the archived threshold and contrast tables."""
import csv
import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent


def rows(test, name):
    with next(ROOT.glob(f"test-{test}-*/{name}.csv")).open() as stream:
        return list(csv.DictReader(stream))


data = {row['isotope']: row for row in rows(24, "thresholds")}
be, oxygen = data["Be-8"], data["O-16"]
ratio = float(oxygen["interior"]) / float(be["interior"])
ceiling = float(oxygen["base"]) - ratio * float(be["base"])
observed = [float(t["observed"]) for t in (be, oxygen)]
record = json.loads(next(ROOT.glob("test-24-*/results.json")).read_text())
assert abs(ceiling - record["oxygen_ceiling_if_beryllium_unbound"]) < 1e-8
pair = next(r for r in rows(25, "identifiability")
            if (r["A"], r["Z1"], r["Z2"]) == ("62", "26", "28"))
residuals = [float(pair[k]) for k in ("contrast1", "contrast2")]
assert residuals[0] > 0 > residuals[1]
floor = abs(float(pair["minor"])) / 16

navy, green, orange, gray = "#122b43", "#036d68", "#b44617", "#40586d"
plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42, "text.color": navy})
fig = plt.figure(figsize=(8.5, 11))
page = fig.add_axes([0, 0, 1, 1])
page.set(xlim=(0, 612), ylim=(792, 0))
page.axis("off")


def text(x, y, s, size=10, color=navy, bold=False, align="left"):
    page.text(x, y, s, fontsize=size, color=color, weight="bold" if bold else "normal",
              ha=align, va="center")


def rule(y):
    page.plot([38, 574], [y, y], lw=.7, color="#bdcdd6")


text(38, 35, "FIELD DYNAMICS    /    NUCLEAR SHELL CLOSURE LAB", 9, green, True)
text(574, 35, "TESTS   21 – 25", 9, gray, True, "right")
rule(49)
text(38, 77, "What does packing inside TetB predict?", 21, navy, True)
text(38, 104, "Twelve interior junctions affect packing. Converting their response into nuclear binding", 11)
text(38, 120, "requires a rule for placing protons and neutrons. Uniform averaging fails two tests.", 11)
for y, number, title, a, b in [
    (154, "21", "Packing", "The first k addresses minimize the occupied–empty boundary at all 65",
     "counts only at equal costs. A different set of 12 links gives the same limit."),
    (201, "22", "Response", "Opposite face drives detect the interior in the first Laplacian moment.",
     "The two drives tested together access one of four invariant directions."),
    (248, "23", "Species", "At oxygen-16, equally optimal packings allow responses from 0 to 12.",
     "Uniformly averaging the labels gives 32/15 in dimensionless units.")]:
    text(38, y, number, 10, green, True)
    text(62, y, title, 10, navy, True)
    text(151, y, a, 9.7)
    text(151, y+14, b, 9.7)
rule(281)
text(38, 302, "24    Can one penalty explain both breakup thresholds?", 13, navy, True)
plot = fig.add_axes([76/612, 307/792, 234/612, 150/792])
plot.set(xlim=(-2, 5), ylim=(0, 22), xticks=[-2, 0, 2, 4], yticks=[0, 5, 10, 15, 20])
plot.axvspan(-2, 0, color="#e6f2f1")
plot.axvline(0, color=gray, lw=.8, ls=":")
plot.plot([-2, 5], [ceiling-2*ratio, ceiling+5*ratio], color=green, lw=2.2)
plot.scatter([0], [ceiling], color=green, zorder=4)
plot.scatter(*observed, color=orange, s=40, zorder=4)
plot.text(.22, 14.2, "AME2020", fontsize=8.5, color=orange, weight="bold")
plot.text(.30, 4.6, f"Limit   {ceiling:.3f}", color=green, fontsize=8.5, weight="bold")
plot.text(-1.83, 20, "Unbound", color=gray, fontsize=8)
plot.spines[["top", "right"]].set_visible(False)
plot.tick_params(colors=gray, labelsize=8)
plot.set_xlabel("Be-8 relative to two alpha particles (MeV)", fontsize=9)
plot.set_ylabel("O-16 relative to four (MeV)", fontsize=9)
text(335, 343, "Binding above separated alphas", 10, green, True)
for j, s in enumerate([
    "Changing the penalty moves both values",
    "along the green line. If Be-8 is unbound,",
    f"O-16 must fall below {ceiling:.3f} MeV.",
    "",
    f"AME2020 gives {observed[0]:.3f} MeV for Be-8",
    f"and +{observed[1]:.3f} MeV for O-16.",
    "",
    f"The oxygen shortfall exceeds {observed[1]-ceiling:.3f} MeV.",
    "This bound assumes the Test 02 baseline",
    "and the uniform interior penalty."]):
    text(335, 365+14*j, s.replace("-0.", "−0."), 9.5, navy, j == 7)
rule(535)
text(38, 558, "25    A sign reversal at mass number 62", 13, navy, True)
text(38, 581, "Each value is a six-mass contrast from AME2020 minus the Test 02 contrast, in MeV.", 10)
page.add_patch(Rectangle((38, 598), 536, 43, color="#eff4f6"))
for x, label, value in [(52, "Fe-62 center", residuals[0]), (310, "Ni-62 center", residuals[1])]:
    text(x, 619, label, 10, gray, True)
    text(x+114, 619, f"{value:+.6f}".replace("-", "−"), 15, orange if value < 0 else green, True)
text(38, 662, "Uniform averaging forces both corrections to equal (Z − N) times the same coefficient.", 10)
text(38, 677, "Both centers have more neutrons than protons. Their opposite signs leave a minimum", 10)
text(38, 692, f"error of {floor:.3f} MeV on at least one contrast, even with a free coefficient at this mass.", 10)
rule(714)
text(38, 732, "Scope    One 64-cell sector covers 472 of 2,548 nuclei. All comparisons are retrospective.", 9, gray)
text(38, 747, "No energy scale was selected. The tests establish limits on this model and give no global error rate.", 9, gray)
text(38, 763, "Sources    AME2020   /   Test 24 thresholds.csv   /   Test 25 identifiability.csv", 8.5, green, True)
fig.savefig(ROOT / "shell-lab-21-25.pdf", metadata={"Title": "TetB chamber packing | Tests 21–25"})
