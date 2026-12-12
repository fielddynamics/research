#!/usr/bin/env python3
"""Rebuild the bundled sample from the four normalized source tables."""

import argparse
import csv
from pathlib import Path


def read_rows(directory, name):
    with (directory / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def nuclide(row):
    return int(row["Z"]), int(row["N"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    masses = {
        nuclide(row): row["mass_excess_keV"]
        for row in read_rows(args.source_dir, "ame2020_mass_excess.csv")
    }
    frdm = {nuclide(row) for row in read_rows(args.source_dir, "FRDM2012.csv")}
    hfb = {nuclide(row) for row in read_rows(args.source_dir, "HFB14.csv")}
    benchmark = set()
    for row in read_rows(args.source_dir, "paper_xiii_benchmark.csv"):
        z = int(row["Z"])
        benchmark.add((z, int(row["A"]) - z))

    with args.output.open("w", encoding="utf-8", newline="") as destination:
        writer = csv.writer(destination, lineterminator="\n")
        writer.writerow(("Z", "N", "mass_excess_keV", "paper_xiii"))
        for z, n in sorted(masses.keys() & frdm & hfb):
            if z + n <= 208:
                writer.writerow((z, n, masses[z, n], int((z, n) in benchmark)))


if __name__ == "__main__":
    main()
