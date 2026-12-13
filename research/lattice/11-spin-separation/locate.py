"""Measure the FKL versus PZ81 functional change on La-Yb for fixed densities."""
from separate import (TEN, EV, Grid, solve, Table, label, configurations, candidates,
                      np, read, write, pz, pq_zero)

edges = [0,1,2,3,4,6,np.inf]


def local_terms(st, grid, table):
    d = st.rho
    n = np.maximum(d.sum(axis=0),1e-32)
    rs = np.cbrt(3/(4*np.pi*n))
    pe = pz(d)[0]
    fe = table(d)[0]
    unpolar = table.evaluate(rs,0.)[0]-pq_zero(rs)[0]
    spin = fe-pe-unpolar
    return EV*grid.vol*n*np.stack([unpolar,spin])


def integrate(z):
    table = Table(TEN/'gas.npz')
    grid = Grid(z,800)
    winners = [t for t in read(TEN/'scores.csv') if int(t['Z'])==z and t['model'] in ('FKL','PZ81')]
    a,b = winners
    assert (a['predicted'],a['cation'])==(b['predicted'],b['cation'])
    tgt = [a['predicted'],a['cation']]
    cfgs = [next(q for q in group if label(q)==k) for group,k in zip([configurations(z), candidates(z)],tgt)]
    assert cfgs[0][6,0]==2 and cfgs[1][6,0]==1
    assert all(cfgs[1].get(k,0)==v for k,v in cfgs[0].items() if k!=(6,0))
    ionizations = {}
    comparisons = []
    for name,model in (("PZ81","PZ81"),("FKL",table)):
        st = [solve(grid,cfg,model) for cfg in cfgs]
        ionizations[name] = EV*(st[1].total-st[0].total)
        delta = [local_terms(state,grid,table) for state in st]
        shift = delta[1]-delta[0]
        for lo,hi in zip(edges,edges[1:]):
            keep = (grid.r>=lo)&(grid.r<hi)
            comparisons.append(dict(Z=z,atom=a['atom'],density=name,lo_bohr=lo,hi_bohr=hi,
                baseline_eV=shift[0,keep].sum(),spin_eV=shift[1,keep].sum(),total_eV=shift[:,keep].sum(),
                orbital_6s_weight=(st[0].levels[1,6,0][1][keep]**2).sum()))
        comparisons.append(dict(Z=z,atom=a['atom'],density=name,lo_bohr=0,hi_bohr="all",
            baseline_eV=shift[0].sum(),spin_eV=shift[1].sum(),total_eV=shift.sum(),orbital_6s_weight=1.))
    for t in comparisons:
        t["relaxed_delta_eV"] = ionizations["FKL"]-ionizations["PZ81"]
    return comparisons


if __name__=="__main__":
    data=[row for z in range(57,71) for row in integrate(z)]
    write("radial_parts.csv",data)
    for m in ["PZ81","FKL"]:
        print("Densities from",m)
        for hi in edges[1:]+["all"]:
            part=[r for r in data if r["density"]==m and r["hi_bohr"]==hi]
            print("to",hi, *[round(np.mean([r[k] for r in part]),6) for k in
                            ("baseline_eV","spin_eV","total_eV","orbital_6s_weight")])
