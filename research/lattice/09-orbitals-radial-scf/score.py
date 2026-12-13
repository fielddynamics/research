"""Read saved energies first. NIST data are used for scoring only."""
from collections import defaultdict
from pathlib import Path
import csv
import re
import numpy as np
from radial import EV, MODELS, label, fill


def read(path):
    with Path(path).open() as f:
        return list(csv.DictReader(f))


def write(path,rows):
    with open(path,'w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def states(path):
    groups = defaultdict(list)
    for d in read(path):
        key=int(d["Z"]), d["model"], int(d.get("charge",1))
        if key[-1]>=0 and not np.isfinite(float(d["total_Ha"])):
            raise ValueError(d)
        groups[key].append(d)
    return groups


def truth():
    rows = read("nist.csv")
    cores = {}
    for i,d in enumerate(rows,1):
        assert int(d['Z'])==i
        text = d['shells']
        if text.startswith('['):
            core,tail = text.split('].')
            text=cores[core[1:]]+'.'+tail
        cores[d['atom']] = text
        cfg = {(int(n),'spdf'.index(l)):int(k or '1') for n,l,k in re.findall(r'(\d)([spdf])(\d*)',text)}
        assert sum(cfg.values())==i
        d['target']=label(cfg)
    return rows


def best(group):
    return min(group,key=lambda d:float(d['total_Ha']))


def element_table(results, pol, refs):
    """One row per Z, using only converged neutral, cation and response data."""
    index = {(r["Z"], r["model"]): r for r in results}
    polar = {(r["Z"], r["model"]): r for r in pol}
    records = []
    for ref in refs:
        z = int(ref["Z"])
        first = index[z, MODELS[0]]
        row = dict(Z=z, atom=ref["atom"], NIST_config=ref["shells"],
                   NIST_IE_eV=ref["IE_eV"], candidates=first["candidate_count"],
                   Madelung_exception=first["exception"],
                   NIST_polar_A3=polar.get((z, MODELS[0]), {}).get("ref_A3", ""))
        for model in MODELS:
            r = index[z, model]
            for name in ("IE_eV", "err_eV", "hit", "reference_penalty_eV", "outer_mean_pm"):
                row[model + "_" + name] = round(float(r[name]), 6)
            row[model + "_configuration"] = r["predicted"]
            volume = polar.get((z, model))
            row[model + "_polar_A3"] = round(volume["computed_A3"], 6) if volume else ""
        records.append(row)
    write("elements.csv", records)


def scores():
    primary = states('main.csv')
    primary.update(states('ions.csv'))
    finer = states('fine.csv')
    finer.update(states('ions_fine.csv'))
    large = states('box.csv')
    trials = {(int(r['Z']),r['model'],float(r['box'])):r for r in read('anions.csv')}
    response = {(int(r['Z']),r['model'],int(r['points'])):float(r['screened_A3']) for r in read('response.csv')}
    ref = truth()
    results,neg,pol = [],[],[]
    excess = []
    for z,r in enumerate(ref,1):
        target = r['target']
        mad = label(fill(z))
        atom = r['atom']
        for model in MODELS:
            group=primary[z,model,0]
            neutral,ion = best(group),best(primary[z,model,1])
            ie = EV*(float(ion['total_Ha'])-float(neutral['total_Ha']))
            cfg = neutral["configuration"]
            check = finer.get((z,model,0),[])
            oracle=[q for q in group if q["configuration"]==target]
            if not oracle:
                raise AssertionError((z,target))
            penalty=EV*(float(oracle[0]['total_Ha'])-float(neutral['total_Ha']))
            fine_cfg = best(check)['configuration'] if check else ''
            fine_ie = EV*(float(best(finer[z,model,1])['total_Ha'])-float(best(check)['total_Ha']))
            change = fine_ie-ie
            results.append(dict(Z=z,atom=atom,model=model,exception=int(mad!=target),
                                candidate_count=len(group),reference=target,madelung=mad,predicted=cfg,
                                hit=int(cfg==target),reference_penalty_eV=penalty,
                                refined=fine_cfg,outer_mean_pm=neutral['mean_r_pm'],
                                reference_eV=r['IE_eV'],IE_eV=ie,err_eV=ie-float(r['IE_eV']),
                                grid_change_IE_eV=change,fine_IE_eV=fine_ie,fine_error_eV=fine_ie-float(r["IE_eV"]),fine_ion_hit=int(ion["configuration"]==best(finer[z,model,1])["configuration"])))
            if check:
                # Compare relative energies of every configuration, removing core offsets.
                for a,b in zip(group,check):
                    assert a['configuration']==b['configuration']
                    excess.append(abs((float(a['total_Ha'])-float(group[0]['total_Ha'])
                                     -float(b['total_Ha'])+float(check[0]['total_Ha']))*EV))
            if z<=18:
                a,b = (trials[z,model,box] for box in [55.,90.])
                ea1 = (float(neutral['total_Ha'])-float(a['total_Ha']))*EV
                ea2 = (float(best(large[z,model,0])['total_Ha'])-float(b['total_Ha']))*EV
                neg.append(dict(Z=z,atom=atom,model=model,ref_eV=r['EA_eV'],EA55_eV=ea1,EA90_eV=ea2,
                                shift_eV=ea2-ea1,homo55_eV=a['eigen_eV'],homo90_eV=b['eigen_eV'],
                                tail90=b['outside_25_bohr'],success55=a['success'],success90=b['success']))
            if (z,model,1400) in response:
                value = response[z,model,1400]
                pol.append(dict(Z=z,atom=atom,model=model,ref_A3=r['polar_A3'],computed_A3=value,
                                relative_absolute_error=abs(value/float(r['polar_A3'])-1),
                                grid_difference_A3=value-response[z,model,800]))
    element_table(results,pol,ref)
    write("results.csv",results)
    write("affinities.csv",neg)
    write("polarizabilities.csv",pol)
    write("exceptions.csv",[r for r in results if r['exception']])
    print('Madelung',sum(1-r['exception'] for r in results if r['model']=='X'),'/ 83')
    print('max absolute change in configuration differences, eV',max(excess))
    for model in MODELS:
        rows = [r for r in results if r['model']==model]
        e=np.array([r['err_eV'] for r in rows])
        p=[r for r in pol if r['model']==model]
        q=[r for r in neg if r['model']==model and r['ref_eV']]
        print('\n',model,'IE MAE 83, H-Ar, 19-83, RMS, bias',
              *(round(i,6) for i in (abs(e).mean(),abs(e[:18]).mean(),abs(e[18:]).mean(),np.mean(e**2)**.5,e.mean())))
        print("fine IE MAE",np.mean([abs(r["fine_error_eV"]) for r in rows]),"max change",max(abs(r["grid_change_IE_eV"]) for r in rows),"ion switches",sum(1-r["fine_ion_hit"] for r in rows))
        print('H-Ar maximum IE grid change',max(abs(r['grid_change_IE_eV']) for r in rows[:18]))
        print('configurations',sum(r['hit'] for r in rows),'of 83, exceptions',
              sum(r['hit'] for r in rows if r['exception']),'of 13. Reversals on refinement',
              [r['atom'] for r in rows if r['refined'] and r['refined']!=r['predicted']])
        print('missed', [r['atom'] for r in rows if not r['hit']])
        print('nontrivial set',sum(r['candidate_count']>1 for r in rows))
        print('closed-shell polar MAPE, maximum grid change',np.mean([r['relative_absolute_error'] for r in p]),max(abs(r['grid_difference_A3']) for r in p))
        print('NIST anion targets',len(q),'min 90-box HOMO',min(float(r['homo90_eV']) for r in q),
              'positive',sum(float(r['homo90_eV'])>0 for r in q),
              'finite-box MAE at 55 and 90 (diagnostics only)',
              *(round(np.mean([abs(float(r['ref_eV'])-r[k]) for r in q]),6) for k in ('EA55_eV','EA90_eV')))
        for r in rows:
            if r['atom'] in ('Ru','Ce','Pt'):
                print(r['atom'],r['predicted'][-19:],r['reference_penalty_eV'],r['IE_eV'],r['reference_eV'])
    print('all optimizations successful',sum(int(r['success']) for r in trials.values()),'of',len(trials))
    print('min eigen across all anion trials',min(float(r['eigen_eV']) for r in trials.values()))


if __name__=='__main__':
    scores()
