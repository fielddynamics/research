"""Check the zinc reference directly from archived mass rows."""
import csv
import json
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "test-03-shell-occupancy"
C = 17 * 0.51099895069 / 4


def main():
    with (SOURCE / "fill-masses.csv").open() as fp:
        rows = list(csv.DictReader(fp))
    with (HERE.parent / "test-02-shared-gates" / "shared-masses.csv").open() as fp:
        matched = {r["isotope"] for r in csv.DictReader(fp) if r["matched"] == "1"}
    expected = json.loads((SOURCE / "shell-fill.json").read_text())["binding"]
    assert len(rows) == 2548 and len(matched) == 2081
    zinc = next(r for r in rows if r["isotope"] == "Zn-64")
    offset = C * (10/11 + 24/11)
    assert abs(float(zinc["previous_MeV"]) - float(zinc["shell_MeV"]) - offset) < 1e-9
    for r in rows:
        for a,b in [("shell","zinc_offset"),("previous","offset_only")]:
            assert abs(float(r[b+"_MeV"])-float(r[a+"_MeV"])-offset) < 1e-9
    samples = {"all":rows,"matched":[r for r in rows if r["isotope"] in matched]}
    assert len(samples["matched"]) == 2081
    with (HERE / "reference.csv").open("w",newline="") as fp:
        writer = csv.writer(fp,lineterminator="\n")
        writer.writerow(["sample","cases","model","offset_MeV","MAE_keV_per_nucleon","MAPE_percent"])
        for sample,subset in samples.items():
            for key in ["previous","shell","offset_only","zinc_offset"]:
                shift = offset if key in ("offset_only","zinc_offset") else 0
                column = "shell_MeV" if key in ("shell","zinc_offset") else "previous_MeV"
                errors = [abs(float(r[column])+shift-float(r["AME2020_MeV"])) for r in subset]
                mae = mean(1000*e/(int(r["Z"])+int(r["N"])) for r,e in zip(subset,errors))
                mape = mean(100*e/float(r["AME2020_MeV"]) for r,e in zip(subset,errors))
                assert abs(mae-expected[sample][key]["MAE_keV_per_nucleon"]) < 1e-8
                assert abs(mape-expected[sample][key]["MAPE_percent"]) < 1e-8
                writer.writerow([sample,len(subset),key,f"{shift:.9f}",f"{mae:.9f}",f"{mape:.9f}"])
    print(f"Verified {offset:.9f} MeV per nucleus and both mass samples.")


if __name__ == "__main__":
    main()
