"""Independent check of all 24 orders using the analytic gap curvature."""
import csv
import json
from itertools import accumulate, permutations
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "test-03-shell-occupancy"
C = 17 * 0.51099895069 / 4


def correction(count, bounds):
    """Gap of the shell penalty, without rebuilding the absolute masses."""
    assert count % 2 == 0
    pair = count // 2
    if pair in bounds:
        j = bounds.index(pair)
        return C * (2 - 1 / (pair - bounds[j-1]) - 1 / (bounds[j+1] - pair))
    width = next(b-a for a, b in zip(bounds, bounds[1:]) if a < pair < b)
    return -2 * C / width


def main():
    with (SOURCE / "fill-differences.csv").open() as fp:
        rows = list(csv.DictReader(fp))
    expected = json.loads((SOURCE / "shell-fill.json").read_text())["sensitivity"]
    results = []
    for sample, size in [("n_even",502), ("n_odd",522), ("p_even",456), ("p_odd",473)]:
        species = "N" if sample.startswith("n") else "Z"
        subset = [r for r in rows if r["test"] == sample and r["away"] == "1"]
        assert len(subset) == size
        scores = []
        for widths in permutations((4,11,16,22)):
            ends = [0, 1, 4, *accumulate(widths, initial=10), 92]
            score = mean(abs(float(r["previous_MeV"]) + correction(int(r[species]),ends)
                             - float(r["AME2020_MeV"])) for r in subset)
            key = "widths_" + "_".join(map(str,widths))
            assert abs(score-expected[sample][key]) < 1e-9
            scores.append((score,widths))
        scores.sort()
        assert scores[0][1] == (4,11,16,22) and scores[0][0] < scores[1][0]
        for rank,(score,widths) in enumerate(scores,1):
            results.append([sample,size,rank,*widths,f"{score:.9f}"])
    with (HERE / "orders.csv").open("w",newline="") as fp:
        writer = csv.writer(fp,lineterminator="\n")
        writer.writerow(["sample","cases","rank","width_1","width_2","width_3","width_4","MAE_MeV"])
        writer.writerows(results)
    print("Checked 96 gap scores across four samples.")


if __name__ == "__main__":
    main()
