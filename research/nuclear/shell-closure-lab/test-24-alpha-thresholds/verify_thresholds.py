"""Freeze coefficients before evaluating AME thresholds. No fitted energy."""
from fractions import Fraction as F
from math import sqrt
import hashlib
from pathlib import Path
import sys
import csv
import json
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path[:0] = [str(LAB / "test-20-tetb-chamber"), str(LAB / "test-21-junction-strength")]
import verify_chamber as ch

sys.path.insert(0,str(LAB/'test-03-shell-occupancy'))
import verify_shell_fill as fill


def read(path):
    with (LAB/path).open() as stream:
        return list(csv.DictReader(stream))


def forecast():
    inventory=read('test-23-species-packing/inventories.csv')
    rows={int(r['A']):r for r in inventory if r['Z']==r['N']}
    cuts=read('test-20-tetb-chamber/packing.csv')
    m=np.arange(1,11)
    bulk=fill.xiii(208)[4*m]
    charge=-fill.valley(2*m,2*m)
    contact=fill.contact(2*m,2*m)
    base=bulk+charge+contact
    def term(k,tag):
        if tag in ('all_bonds','outside_bonds'):
            return F(cuts[k][tag])
        return -F(rows[k][tag+'_mean'])
    records=[]
    for j in range(1,10):
        k=j+1
        records.append(dict(m=k,A=4*k,bulk=bulk[j]-k*bulk[0],
                        charge=charge[j]-k*charge[0],contact=contact[j]-k*contact[0],
                        base_combined=base[j],base_isolated=k*base[0],base=base[j]-k*base[0],
                        **{key:str(term(4*k,key)-k*term(4,key))
                         for key in ['interior','rewired','all_bonds','outside_bonds']}))
    ch.table(HERE/'forecast.csv',records)
    return records


if __name__=='__main__' and '--freeze' in sys.argv:
    forecast()
    print(hashlib.sha256((HERE/'forecast.csv').read_bytes()).hexdigest())
    sys.exit()
