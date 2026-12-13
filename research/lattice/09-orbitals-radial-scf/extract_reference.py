"""Build the scoring table from NIST files. Normal calculations use the included CSV."""
import csv
import re
import sys
from pathlib import Path

ASD = ("https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=H-Bi&units=1&format=2"
       "&order=0&at_num_out=on&sp_name_out=on&ion_charge_out=on&shells_out=on"
       "&conf_out=on&level_out=on&ion_conf_out=on&e_out=0&unc_out=on")
CC = "https://cccbdb.nist.gov/"


def extract(root):
    def raw(name):
        return (root / name).read_text(encoding='latin1')
    ids = dict(re.findall(r'<td>([A-Z][a-z]?)</td>\s*<td><a href="elecaff2x.asp[?]casno=(.*?)">[^<>]+ atom</a>', raw('ea')))
    pol = dict(re.findall(r'<td>([A-Z][a-z]?)</td>\s*<td>\w+ atom</td>.{1,160}?charge=0">([\d.]+)</a>',raw('polar'),re.S))
    with open('nist.csv','w',newline='') as out:
        writer = csv.writer(out,lineterminator='\n')
        writer.writerow(['Z','atom','shells','level','IE_eV','marker','IE_unc_eV','polar_A3','EA_eV','EA_CAS'])
        for row in csv.reader(raw('conf.csv').splitlines()):
            if len(row)<11 or row[2]!='="0"':
                continue
            z,label,_,shells,_,level,_,lo,ie,hi,unc = [r.strip('="') for r in row[:11]]
            atom = label.split()[0]
            ea, cas = '', ''
            if int(z)<=18:
                number = re.search(r'Experimental Electron Affinity is ([0-9.]+)',raw('ea'+atom))
                if number:
                    ea, cas = number.group(1), ids[atom]
            writer.writerow([z, atom, shells, level, ie, lo+hi, unc, pol.get(atom,'') if int(z)<=18 else '', ea, cas])


if __name__ == '__main__':
    extract(Path(sys.argv[1]))
