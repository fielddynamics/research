"""Contrast bounds on the complete 12-complex-input winding subspace."""
import sys
from pathlib import Path
import json
import sympy as sp
import numpy as np
from scipy.optimize import root

HERE=Path(__file__).resolve().parent
PREV=HERE.parent/'test-42-neighbor-phases'
sys.path.insert(0,str(PREV))
import verify_phases as phase
from verify_phases import A,profiles,read,save,PD
if not __debug__:
    raise RuntimeError('Run without -O to check exact inequalities.')


def load(k):
    data=json.loads((PREV/(k+'.json')).read_text())
    return [sp.Matrix([[sp.Rational(v) for v in row] for row in mat]) for mat in data]


def certify(k,G):
    a,b,c,d=G
    C=a+3*b+3*c+d
    J=(c+d-a-b)/2
    u,v=b-a,d-c
    result=dict(core_rank=PD(C,False))
    if k=='filtered':
        result['ranks']=[PD(u+v+sg*2*J,False) for sg in [1,-1]]
        result['score_ceiling']='1/2'
        return result
    # Multipliers from a pilot numerical search, then rounded and checked exactly.
    for name,sg,x,y,m in [('positive',1,-3234,-3166,24),('negative',-1,-3914,-4086,29)]:
        rank=PD(m*C-8000*sg*J-x*u-y*v,False)
        assert rank==result['core_rank']
        assert x*x+y*y<5800**2
        result[name]=dict(rank=rank,dual=[x,y],perfect_step_bound=m/1000)
    Q=sp.Rational
    assert 2*Q(1,1999)<Q(32,1000)**2
    assert Q(29,1000)*8/(8-Q(58,10)*Q(32,1000))<Q(3,100)
    assert PD(3*sp.eye(12)-50*C,True)==12
    result['core_upper_bound']='3/50'
    result['bound_for_score_at_least_09995']='3/100'
    return result


def launch(angles):
    # Each neighbor is an equal-norm circular polarization. D_s is a proper rotation.
    a=np.array([2,-1,-1])/np.sqrt(6)
    b=np.array([0,1,-1])/np.sqrt(2)
    c=np.ones(3)/np.sqrt(3)
    t=np.array([angles[0],0,0,angles[1]])[:,None]
    z=(np.cos(t)*a+np.sin(t)*c+1j*b)*np.array(A)*np.array([1,1,-1,-1])[:,None]/np.sqrt(8)
    assert np.max(abs((z*z).sum(axis=1)))<1e-14
    assert np.max(abs((abs(z)**2).sum(axis=1)-.25))<1e-14
    return z.reshape(1,-1)


def run():
    result={}
    matrices={}
    for k in phase.src.kernels:
        G=load(k)
        result[k]=certify(k,G)
        matrices[k]=np.array([np.asarray(g,float) for g in G])
    def mismatch(t):
        a,b,c,d=profiles(matrices['full'],launch(t))[0]
        return np.array([b-a,d-c])*1000
    fit=root(mismatch,[-.16,-.016],tol=1e-11)
    assert np.max(abs(fit.fun))<1e-13
    print(fit.x,np.degrees(fit.x))
    rows=[]
    for offset in [None,0,-.001,.001,-.01,.01,-.1,.1,-1,1]:
        angles=np.zeros(2) if offset is None else fit.x+np.radians([offset,0])
        for k,G in matrices.items():
            y=profiles(G,launch(angles))
            a,b,c,d=y[0]
            J,score,var=read(y)
            C=a+3*b+3*c+d
            if k=='full' and offset==0:
                assert score[0]>.9999999 and abs(J[0])>1e-8
            if k=='filtered' and offset is None:
                # Every incident state is transverse to its corresponding bond.
                assert abs(C)<1e-15
                continue
            rows.append(dict(kernel=k,offset_degrees='untilted' if offset is None else offset,
                             angle1=float(np.degrees(angles[0])),angle4=float(np.degrees(angles[1])),
                             g1=float(a),g2=float(b),g3=float(c),g4=float(d),
                             score=float(score[0]),relative_jump=float(8*J[0]/C),
                             core=float(C),bias=float(a-3*b+3*c-d)))
    # A programmed time average need not resemble snapshots.
    w,V,groups=phase.star.spectrum('full')
    x=np.r_[np.zeros(36),np.kron(np.eye(4),np.asarray(phase.src.raw,float)/np.sqrt(192))@launch(fit.x)[0]]
    coeff=V.T@x
    amp=np.stack([V[:8,g]@coeff[g] for g in groups])
    target=profiles(matrices['full'],launch(fit.x))[0]
    np.testing.assert_allclose(phase.layers@(abs(amp)**2).sum(axis=0),target,rtol=0,atol=1e-14)
    freq=np.array([w[g[0]] for g in groups])
    delta=freq[:,None]-freq
    windows=[]
    for T in [8,80,800,8000,80000,800000,8000000,80000000]:
        kernel=np.exp(.5j*T*delta)*np.sinc(.5*T*delta/np.pi)
        y=phase.layers@np.einsum('gi,gh,hi->i',amp.conj(),kernel,amp).real
        J,score,var=read(y[None,:])
        windows.append(dict(duration=T,score=float(score[0]),relative_jump=float(8*J[0]/(y@[1,3,3,1]))))
    import csv
    with (HERE.parent/'test-34-four-gains/gains.csv').open() as f:
        ref={r['end']:r for r in csv.DictReader(f)}
    with (HERE.parent/'test-03-shell-occupancy/fill-masses.csv').open() as f:
        helium=float(next(r['AME2020_MeV'] for r in csv.DictReader(f) if r['isotope']=='He-4'))
    comparisons=[]
    for name in ('O16','Ge64','Zn64'):
        r=ref[name]
        gains=np.array([float(r['g'+str(i)]) for i in (1,2,3,4)])
        I=gains+helium
        J,score,_=read(I[None,:])
        assert abs(J[0]-float(r['jump']))<1e-8
        assert abs(score[0]-float(r['shape']))<1e-8
        assert min(I)>0
        mean=float(I@[1,3,3,1])/8
        comparisons.append(dict(end=name,shape=float(score[0]),J_MeV=float(J[0]),
              weighted_mean_MeV=mean,relative_jump=float(J[0]/mean),
              high_score_condition=int(score[0]>=.9995)))
    save(HERE/'comparison.csv',comparisons)
    save(HERE/'windows.csv',windows)
    save(HERE/'angles.csv',rows)
    (HERE/'bounds.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result)
    return rows,windows



def plot(rows,windows):
    import csv
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    with (HERE/'comparison.csv').open() as f:
        comps=list(csv.DictReader(f))
    ink,gray,teal,orange,blue='#132843','#475f73','#006d60','#ad4520','#28559a'
    plt.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
    fig=plt.figure(figsize=(8.5,11))
    page=fig.add_axes([0,0,1,1],xlim=(0,1),ylim=(0,1))
    page.axis('off')
    def txt(x,y,s,size=10,c=ink,b=False,ha='left'):
        page.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',ha=ha,va='center')
    def rect(x,y,w,h,c):
        page.add_patch(Rectangle((x,y),w,h,color=c,lw=0))
    txt(.066,.951,'NUCLEAR SHELL CLOSURE LAB      /      TESTS 41–43',10,teal,True)
    txt(.066,.902,'Four neighbors can make a small step',21,ink,True)
    txt(.066,.862,'Four winding fields feed a central receiver. Each field has 36 coordinates. The initial',10.5)
    txt(.066,.84,'state sets all phases and orientations. The five fields then evolve without an external drive.',10.5)
    txt(.066,.788,'01    How large can the two-level step be?',14,ink,True)
    txt(.066,.753,'Absolute change between the two pairs, as a percentage of the tip-weighted mean',10,gray)
    for i,(name,v,c) in enumerate([('Oxygen-16',float(comps[0]['relative_jump'])*100,blue),
                                   ('Germanium-64',-float(comps[1]['relative_jump'])*100,blue),
                                   ('Model ceiling',3,orange)]):
        y=.708-.047*i
        txt(.066,y,name,10,ink,True)
        rect(.319,y-.009,.49,.018,'#e9eef4')
        rect(.319,y-.009,.49*v/25,.018,c)
        txt(.924,y,(f'{v:.2f}%' if i!=2 else '< 3%'),11,c,True,'right')
    txt(.066,.565,'The bound applies to mean intensity profiles scoring at least 99.95%. Oxygen and germanium',9,gray)
    txt(.066,.545,'meet this condition. Zinc-64 scores 72.69%, so the same bound cannot be applied to zinc.',9,gray)
    txt(.066,.493,'02    What happens when the angles are chosen to match?',13,ink,True)
    txt(.066,.458,'One prepared state scores nearly 100%, with just 0.0264% relative change between pairs.',10)
    chart=fig.add_axes([.14,.272,.389,.146])
    subset=[r for r in rows if r['kernel']=='full' and r['offset_degrees'] in [0,.01,.1,1]]
    chart.bar(range(4),[100*r['score'] for r in subset],color=[teal,teal,blue,blue],width=.64)
    chart.set(ylim=(0,110),xticks=range(4),xticklabels=['0°','+0.01°','+0.1°','+1°'],
              yticks=[0,50,100],yticklabels=['0%','50%','100%'])
    chart.spines[:].set_visible(False)
    chart.tick_params(length=0,pad=5,labelsize=8,colors=gray)
    chart.set_axisbelow(True)
    chart.grid(axis='y',color='#d7e3eb')
    txt(.14,.433,'Shape score',9,gray)
    txt(.14,.226,'Offset from the selected first angle',9,gray)
    txt(.588,.391,'Two angles adjusted',11,ink,True)
    txt(.588,.359,'−9.39618° and −0.90838°',10,teal,True)
    txt(.588,.32,'Changing the first angle by',10)
    txt(.588,.296,'just +0.1° lowers the score',10)
    txt(.588,.272,'to 23.6%.',10)
    rect(.066,.073,.868,.106,ink)
    txt(.086,.155,'What the comparison excludes',11,'white',True)
    txt(.086,.126,'No constant multiplier converts these mean core intensities into the four measured',9.8,'white')
    txt(.086,.102,'binding increments for oxygen or germanium. A different energy law remains open.',9.8,'white')
    txt(.066,.042,'AME2020   /   Total binding increments include the helium reference. The model has no MeV calibration.',8,gray)
    for ext in ('png','pdf'):
        fig.savefig(HERE/('four-neighbors.'+ext),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    results=run()
    if '--plot' in sys.argv:
        plot(*results)
