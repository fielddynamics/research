"""Rebuild the small AME2020 uncertainty input from the official mass list."""
import csv
import hashlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
DIGEST = "e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307"


def extract(source):
    raw = source.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == DIGEST
    parsed = {}
    for row in raw.decode("latin1").splitlines()[36:]:
        if not row.strip() or "#" in row[28:42]:
            continue
        key = (int(row[9:14]), int(row[4:9]))
        assert key not in parsed
        parsed[key] = row[28:42].strip(), row[42:54].strip()
    with (HERE.parent/"data"/"ame2020_mass_excess.csv").open() as fp:
        masses = {(int(r["Z"]),int(r["N"])):float(r["mass_excess_keV"]) for r in csv.DictReader(fp)}
    assert len(masses)==2550 and set(parsed)==set(masses)
    with (HERE.parent/"data"/"ame2020-tin-uncertainties.csv").open("w",newline="") as fp:
        out = csv.writer(fp,lineterminator="\n")
        out.writerow(["Z","N","mass_excess_keV","sigma_keV"])
        for z in (48,50,52):
            for n in (80,82,84):
                mass,sigma = parsed[z,n]
                assert float(mass)==masses[z,n] and float(sigma)>0
                out.writerow([z,n,mass,sigma])


if __name__=="__main__":
    extract(Path(sys.argv[1]))
