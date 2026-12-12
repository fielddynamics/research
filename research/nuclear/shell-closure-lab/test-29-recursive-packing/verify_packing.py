"""Test 29. After Test 28 run with --plot for the illustrated report."""
from itertools import combinations
import json
from math import pi, sqrt
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-26-orbit-energies'))
import verify_energies as lab


def run():
    keys,_,_,names,obs,models,_=lab.dom.fill.setup()
    base=models['previous']
    index={name:i for i,name in enumerate(names)}
    def bind(name):
        return float(obs[index[name]])
    def save(name,rows):
        lab.sp.ch.table(HERE/(name+'.csv'),rows)
    def summary(folder):
        return json.loads((HERE.parent/folder/'results.json').read_text())
    alpha=bind('He-4')
    oxygen=bind('O-16')
    Q=oxygen-4*alpha
    epsilon=(sqrt(5)-2)/2
    w=epsilon*alpha
    # The 3:2 certificate gives a conditional lower limit after eliminating Be and C.
    rows=lab.read('test-26-orbit-energies/thresholds.csv')[:3]
    e=[float(r['baseline'])-float(r['observed']) for r in rows]
    d=(3*e[0]-5*e[1]+2*e[2])/2
    tested=summary('test-28-equilibrium-bound')
    assert abs(d-(tested['conditional_oxygen_lower']-Q))<1e-9
    alt=tested['pooled']['2,1']['violation_MeV']
    assert abs(alt-(2*e[0]-3*e[1]+e[2]))<1e-9
    # Removing the equal-inventory term subtracts C from each total binding.
    adjusted=[p+(m-1)*lab.C for m,p in enumerate(e,2)]
    assert abs((3*adjusted[0]-5*adjusted[1]+2*adjusted[2])/2-(d-lab.C/2))<1e-9
    fixed=summary('test-27-quartet-curvature')['first']['required']
    differences={'O_relative_to_four_alpha':Q,'Test_28_lower_limit_minus_observed':d,
                 'Test_27_required_third_difference':fixed,
                 'Test_02_relative_minus_observed':e[2],
                 'O_total_observed_minus_Test_02':oxygen-float(base[index['O-16']]),
                 'Zn_total_observed_minus_Test_02':bind('Zn-64')-float(base[index['Zn-64']]),
                 'excess_above_four_impedance_terms':Q-4*w}
    ratios=[]
    for key,value in differences.items():
        ratios.append(dict(quantity=key,MeV=value,pct_He=100*value/alpha,pct_four_He=25*value/alpha,
                      pct_O=100*value/oxygen,pct_O_threshold=100*value/Q,pi_times_over_He=pi*value/alpha))
    save('ratios',ratios)
    # Four-child mass partitions must conserve each species separately.
    examples=[('O-16',['He-4']*4),('S-32',['Be-8']*4),('Cr-48',['C-12']*4),
              ('Ge-64',['O-16']*4),('Zn-64',['O-16']*3+['C-16']),
              ('Zn-64',['O-16']*2+['N-16']*2)]
    partitions=[]
    for parent,children in examples:
        assert tuple(sum(keys[index[c]][i] for c in children) for i in (0,1))==keys[index[parent]]
        child=sum(map(bind,children))
        obs_gain=bind(parent)-child
        trial=epsilon*child*(1+1/(4*pi))
        partitions.append(dict(parent=parent,children=' '.join(children),child_binding=child,
                    parent_binding=bind(parent),measured=obs_gain,pct_gain=100*obs_gain/child,
                    four_terms=epsilon*child,pi_trial=trial,trial_minus_measured=trial-obs_gain,
                    pct_error=100*(trial-obs_gain)/obs_gain))
    save('partitions',partitions)
    chain=[]
    for child,nuclei in [('He-4',['He-4','Be-8','C-12','O-16']),
                         ('O-16',['O-16','S-32','Cr-48','Ge-64'])]:
        last=0
        for m,parent in enumerate(nuclei,1):
            assert tuple(m*x for x in keys[index[child]])==keys[index[parent]]
            gain=bind(parent)-m*bind(child)
            chain.append(dict(child=child,m=m,parent=parent,gain=gain,increment=gain-last,
                              child_contacts=m*(m-1)//2))
            last=gain
    save('increments',chain)
    # Direct graph and occupancy counts. Group consecutive cells into quartets.
    for size in (4,16,64):
        edges=[(int(r['a'],4),int(r['b'],4)) for r in lab.read('test-20-tetb-chamber/contacts.csv')
               if int(r['a'],4)<size and int(r['b'],4)<size]
        cuts=[(a,b) for a,b in edges if a//(size//4)!=b//(size//4)]
        assert len(edges)==2*(size-1) and len(cuts)==6
    # Cauchy lower bound for an even neutron excess of 4 distributed among 16 quartets.
    # For even q_i, q_i^2 >= 2 q_i, equality only at q_i=0,2.
    assert all(q*q>=2*q for q in (-4,-2,0,2,4))
    patterns=[]
    for i,j in combinations(range(16),2):
        p=[8]*4
        p[i//4]-=1
        p[j//4]-=1
        assert sum(p)==30
        patterns.append(tuple(sorted(p)))
    assert patterns.count((6,8,8,8))==24 and patterns.count((7,7,8,8))==96
    # Restricted two-choice model. Intercorner terms other than the
    # proposed imbalance must be identical for this comparison to hold.
    costs={p:sum((16-2*z)**2 for z in p) for p in set(patterns)}
    assert costs=={(6,8,8,8):16,(7,7,8,8):8}
    child_difference=partitions[4]['child_binding']-partitions[5]['child_binding']
    assert abs(child_difference-(bind('O-16')+bind('C-16')-2*bind('N-16')))<1e-10
    # Alpha second differences are model independent. The baseline uses
    # the existing multi-sector continuation at A=68.
    gaps=[]
    for name,i in sorted(index.items(),key=lambda t:keys[t[1]]):
        z,n=keys[i]
        if z+n not in [16,64] or z%2 or n%2:
            continue
        if (z-2,n-2) not in keys or (z+2,n+2) not in keys:
            continue
        l,h=keys.index((z-2,n-2)),keys.index((z+2,n+2))
        cost=lambda x:float(2*x[i]-x[l]-x[h])
        gaps.append(dict(center=name,Z=z,N=n,below=names[l],above=names[h],
                     separation=bind(name)-bind(names[l])-alpha,
                     next_separation=bind(names[h])-bind(name)-alpha,
                     curvature=cost(obs),baseline=cost(base)))
    save('closure',gaps)
    same=[index[k] for k in ['Ni-64','Zn-64','Ge-64']]
    summary_data=dict(impedance=epsilon,w_MeV=w,turn_trial=w/(2*pi),
                measured_excess_over_w=(Q-4*w)/w,
                Test28_gap_over_turn=d/(w/(2*pi)),gap_without_equal_contact=d-lab.C/2,
                alternative_certificate_lower_gap=alt,
                constant_gain_scale_ratio=partitions[3]['pct_gain']/partitions[0]['pct_gain'],
                zinc_measured_per_nucleon=bind('Zn-64')/64,paper_reference=8.756,
                quartet_minimum=8,same_corner=24,split_corner=96,
                same_corner_binding_advantage=child_difference,
                imbalance_crossover_MeV=child_difference/8,
                isobar_second_difference=[float(2*x[same[1]]-x[same[0]]-x[same[2]]) for x in (obs,base)])
    (HERE/'results.json').write_text(json.dumps(summary_data,indent=2)+'\n')
    print(summary_data)
    return partitions,gaps,ratios


def plot(parts,gaps,ratios):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from itertools import combinations
    plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42})
    navy,teal,red,gray,line='#122e46','#006c60','#b74613','#455f70','#bfced6'
    fig=plt.figure(figsize=(8.5,11))
    ax=fig.add_axes([0,0,1,1])
    ax.set(xlim=(0,612),ylim=(792,0))
    ax.axis('off')
    def text(x,y,s,size=10,color=navy,bold=False,align='left'):
        ax.text(x,y,s,fontsize=size,color=color,fontweight='bold' if bold else 'normal',
                va='center',ha=align)
    def rule(y):
        ax.plot([38,574],[y,y],c=line,lw=.7)
    text(38,32,'FIELD DYNAMICS     /     NUCLEAR SHELL CLOSURE LAB',9,teal,True)
    text(574,32,'TEST   29',9,gray,True,'right')
    rule(48)
    text(38,76,'From four helium nuclei to 64 cells',22,navy,True)
    text(38,105,'The same geometric pattern has six links between its four children at either scale.',11)
    text(38,121,'The binding gained per link changes, even when all four children have equal inventories.',11)
    ax.add_patch(Rectangle((38,142),536,55,fc='#e4f1ed'))
    delta=ratios[1]
    text(51,159,f"Test 28 bound    +{delta['MeV']:.6f} MeV above the oxygen threshold",11,teal,True)
    text(51,180,f"{delta['pct_He']:.4f}% of one helium binding    /    {delta['pct_four_He']:.4f}% of four    /    {delta['pct_O_threshold']:.3f}% of the 4α threshold",10)
    text(38,222,'01    A π estimate at two scales',13,navy,True)
    text(38,243,'Trial gain = ε × total child binding × (1 + 1/(4π)), with ε = (√5 − 2)/2.',10)
    text(38,258,'The π term was chosen after inspecting oxygen. Bars show relative binding in MeV.',9.5,gray)
    for i,(r,title) in enumerate(zip([parts[0],parts[3]],['4 He-4 → O-16','4 O-16 → Ge-64'])):
        y=286+i*52
        text(38,y+8,title,10.5,navy,True)
        for j,(val,c,k) in enumerate([(r['measured'],teal,'AME'),(r['pi_trial'],red,'Trial')]):
            text(157,y+j*17,k,9,c,True)
            ax.add_patch(Rectangle((188,y-5+j*17),val*4.95,10,color=c))
            text(195+val*4.95,y+j*17,f'{val:.3f}',9,c,True)
    rule(379)
    text(38,400,'02    Two ways to place the four extra neutrons in zinc-64',13,navy,True)
    text(38,420,'Begin at 32 protons and 32 neutrons. Replacing two protons by neutrons gives zinc-64.',10)
    for x,charges,desc,num in [(145,[6,8,8,8],'Both changes in one corner',24),
                                (435,[7,7,8,8],'Changes in separate corners',96)]:
        nodes=[(x-65,534),(x+65,534),(x,455),(x,507)]
        for a,b in combinations(nodes,2):
            ax.plot(*zip(a,b),c='#77919c',lw=1.3)
        for (xx,yy),z in zip(nodes,charges):
            c=teal if z==8 else red
            ax.scatter(xx,yy,s=920,c=c,edgecolors='white',linewidths=1.4,zorder=3)
            ax.text(xx,yy,{8:'O',7:'N',6:'C'}[z],fontsize=11,color='white',weight='bold',ha='center',va='center',zorder=5)
        text(x,569,desc,10,navy,True,'center')
        text(x,585,f'{num} of 120 quartet placements',9,gray,False,'center')
    text(38,607,'Letters denote 16-nucleon inventories. Counts enumerate assignments. Physical probabilities are unknown.',9,gray)
    rule(623)
    text(38,645,'03    How sharply does the binding change at a full count?',12,navy,True)
    text(38,666,'The difference between successive alpha separation energies is not constant at A = 64.',10)
    labels=['O-16','Ni-64','Zn-64','Ge-64']
    for i,name in enumerate(labels):
        r=next(r for r in gaps if r['center']==name)
        x=38+i*137
        text(x,692,name,10,gray,True)
        text(x,712,f"{r['curvature']:.3f} MeV",13,teal,True)
    rule(733)
    text(38,750,'Source    AME2020 atomic mass excesses and the frozen Test 02 baseline. The geometry is a model.',9,gray)
    text(38,765,'The Test 28 limit assumes the Be-8 and C-12 thresholds are matched. It is a model bound.',9,gray)
    for ext in ('pdf','png'):
        fig.savefig(HERE/('packing.'+ext),dpi=155)
    plt.close(fig)


if __name__=='__main__':
    results=run()
    if '--plot' in sys.argv:
        plot(*results)
