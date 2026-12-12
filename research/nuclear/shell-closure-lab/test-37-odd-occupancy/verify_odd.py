"""Test the signed third central moment of binary shell occupancy."""
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-36-shell-turn'))
import verify_turn as turn
from verify_turn import fill, save

if not __debug__:
    raise RuntimeError('Run without -O to enable verification.')


def moments(pairs):
    j=np.maximum(1,np.searchsorted(fill.P,pairs))
    a,b=fill.P[j-1],fill.P[j]
    u=fill.variance(pairs)
    return u,u*(1-2*(pairs-a)/(b-a))


def verify():
    for a,b in zip(fill.P,fill.P[1:]):
        for k in range(b-a+1):
            v=(np.arange(b-a)<k)-k/(b-a)
            u,t=moments(a+k)
            assert abs(u-(v**2).sum())<1e-10 and abs(t-(v**3).sum())<1e-10
            assert abs(t+moments(b-k)[1])<1e-10
            assert u>=abs(t)


def run():
    verify()
    seq,pred,_=turn.load()
    keys,z,n,names,y,m,refs=fill.setup()
    lookup={s.replace('-',''):i for i,s in enumerate(names)}
    lookup['empty']=len(keys)
    ix=np.array([[lookup[s] for s in r['path'].split()] for r in seq])
    # Only the even-even entries are used.
    assert not (np.r_[z,0][ix]%2).any() and not (np.r_[n,0][ix]%2).any()
    up,tp=moments(z//2)
    un,tn=moments(n//2)
    models={}
    trials=[]
    for name,sign in [('shared',0),('plus',1),('minus',-1)]:
        u,v=up+sign*tp,un+sign*tn
        penalty=fill.XI*(u+v-fill.share(u,v))
        b=np.r_[m['previous']-penalty,0.][ix]
        models[name]=turn.analyze(b)
        if not sign:
            np.testing.assert_allclose(b,np.r_[m['coupled'],0.][ix],atol=1e-10)
        for i,r in enumerate(seq):
            trials.append(dict(end=r['end'],mid=r['mid'],model=name,
                               **{k:float(x[i]) for k,x in models[name].items()}))
    save(HERE/'trials.csv',trials)
    y=pred['AME']
    rows=[]
    masks=dict(all=np.ones(len(seq),bool),
               omit_named=np.array([not {'O16','Zn64','Ge64'}.intersection(r['path'].split()) for r in seq]),
               magic=np.array([r['magic']=='1' for r in seq]))
    for tag,mask in masks.items():
        for name,r in models.items():
            err=lambda metric: np.abs(y[metric]-r[metric])[mask]
            rows.append(dict(sample=tag,model=name,n=int(mask.sum()),mae_J=float(err('J').mean()),
                             mae_within=float(((err('left')+err('right'))/2).mean()),
                             mae_d=float(err('d').mean()),sign_hits=int((y['J'][mask]*r['J'][mask]>0).sum())))
    save(HERE/'metrics.csv',rows)
    i=next(i for i,r in enumerate(seq) if r['end']=='O16')
    for name,sign in [('plus',1),('minus',-1)]:
        assert abs(models[name]['J'][i]-models['shared']['J'][i]-sign*fill.XI/3)<1e-10
    print(rows[:3])
    return seq,pred,models



def plot(seq,pred):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    ink,gray,teal,rust,blue='#142944','#465f73','#007362','#ae472e','#2756a2'
    plt.rcParams.update({'pdf.fonttype':42,'font.family':'DejaVu Sans'})
    fig=plt.figure(figsize=(8.5,11))
    page=fig.add_axes([0,0,1,1],xlim=(0,1),ylim=(0,1))
    page.axis('off')

    def text(x,y,s,size=10,c=ink,b=False,ha='left'):
        page.text(x,y,s,fontsize=size,color=c,weight='bold' if b else 'normal',ha=ha,va='center')

    def rect(x,y,w,h,c):
        page.add_patch(Rectangle((x,y),w,h,color=c,lw=0))

    text(.06,.95,'NUCLEAR SHELL CLOSURE LAB     /     TESTS 35–37',10,teal,True)
    text(.06,.902,'Can the Field Origin produce the step?',21,ink,True)
    text(.06,.862,'Each half of the [111] axis includes tips from both tetrahedra. Their signs differ.',11)
    text(.06,.811,'01    A layer switch and a chamber switch',13,ink,True)
    for j,(n,ch,t) in enumerate([(1,'B','−'),(3,'A','+'),(3,'B','−'),(1,'A','+')]):
        x=.40+.15*j
        col=teal if ch=='A' else rust
        text(x,.774,'Layer '+str(j+1),9,gray,False,'center')
        for k in range(n):
            page.scatter(x+(k-(n-1)/2)*.029,.741,s=90,c=col)
        text(x,.705,'Tet'+ch+'   '+t,10,col,True,'center')
        rect(x-.072,.649,.144,.033,'#e9eef6' if j<2 else '#d7e5fa')
        text(x,.666,'−' if j<2 else '+',14,blue,True,'center')
    text(.06,.741,'Outer tips',10)
    text(.06,.705,'Chamber sign',10)
    text(.06,.666,'Lower / upper half',10)
    text(.06,.609,'02    How much of the variation is in the step?',13,ink,True)
    text(.06,.575,'In the linear model, a single profile driven only at the Origin has an 80% ceiling.',10)
    names=['O16','Ge64','Zn64']
    for j,k in enumerate(names):
        i=next(i for i,r in enumerate(seq) if r['end']==k)
        score=pred['AME']['shape'][i]
        y=.532-.037*j
        text(.06,y,['O-16','Ge-64','Zn-64'][j],10,ink,True)
        rect(.19,y-.008,.60,.016,'#e8eef4')
        rect(.19,y-.008,.60*score,.016,blue)
        text(.935,y,f'{100*score:.3f}%',10,blue,True,'right')
    page.plot([.67,.67],[.441,.55],color=rust,lw=2)
    text(.67,.425,'80%',9,rust,True,'center')
    text(.06,.387,'03    A separate test of energy in MeV',13,ink,True)
    text(.06,.352,'The shell correction gets the signs right for these three shifts. Zinc has the largest miss.',10)
    for x,t in zip([.06,.33,.54,.73,.93],['End','Midpoint','Measured','Shared shell','Error']):
        text(x,.313,t,9,gray,True,'left' if x==.06 else 'right')
    for j,k in enumerate(names):
        i=next(i for i,r in enumerate(seq) if r['end']==k)
        a,b=pred['AME']['J'][i],pred['shared']['J'][i]
        y=.281-.032*j
        text(.06,y,['O-16','Ge-64','Zn-64'][j],10,ink,True)
        text(.33,y,['Be-8','Ni-56','Fe-56'][j],10,ink,False,'right')
        for x,v in zip([.54,.73,.93],[a,b,b-a]):
            text(x,y,f'{v:+.3f}'.replace('-','−'),10,ink,False,'right')
    rect(.06,.077,.88,.099,ink)
    text(.08,.151,'One filled position and one empty position',11,'white',True)
    text(.08,.122,'An added third moment distinguishes Be-8 from C-12. Across 516 sequences it',10,'white')
    text(.08,.098,'raises the mean absolute midpoint error from 1.101 to 1.174 MeV for the positive sign.',10,'white')
    text(.06,.041,'AME2020    /    The step score describes a shape. The energies use the inherited Test 02 and 03 models.',8.5,gray)
    for ext in ['pdf','png']:
        fig.savefig(HERE/('midpoint.'+ext),dpi=175)
    plt.close(fig)


if __name__=='__main__':
    seq,pred,models=run()
    if '--plot' in sys.argv:
        plot(seq,pred)
