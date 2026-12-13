"""Replot frozen Test 86 forecasts. No coefficients are refitted."""
from pathlib import Path
import argparse
import json
import re
import numpy as np
import pandas as pd
import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.lines import Line2D
from matplotlib.ticker import MultipleLocator

HERE = Path(__file__).resolve().parent
NAVY = "#102F46"
BLUE = "#006FA1"
ORANGE = "#CC5126"
JADE = "#037766"
GRAY = "#506677"
GRID = "#D8E2E6"
LIGHT = "#EDF4F5"
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':NAVY,
    'axes.labelcolor':NAVY,'xtick.color':GRAY,'ytick.color':GRAY,'pdf.fonttype':42})
MODELS = ['zero','sym','basic_null','basic_shell','basic_both','combined']
LABELS = ['Three neighbors alone','Add symmetry energy','Add Wigner correction',
          'Add shell sharing','Add middle grade too','Test 85  ·  up to 11 inputs']

def load():
    x = pd.read_csv(HERE/'forecasts.csv')
    earlier = pd.read_csv(HERE.parent/'test-85-walsh-forecast/local_forecasts.csv')
    old = earlier.query("sample == 'overall'")[['isotope','combined','observed']]
    x = x.merge(old, on='isotope', validate='1:1', suffixes=('','_old'))
    assert len(x)==len(old)==1957
    np.testing.assert_allclose(x.observed_old,x.observed,rtol=0,atol=1e-8)
    m = pd.read_csv(HERE.parent/'data/ame2020_mass_excess.csv')
    m['isotope'] = m.element+(m.Z+m.N).astype(str)
    d = m.set_index('isotope').mass_excess_keV/1000
    m['B'] = m.Z*d['H1']+m.N*d['n1']-m.mass_excess_keV/1000
    b = m.set_index('isotope').B
    np.testing.assert_allclose(x.isotope.map(b),x.observed,rtol=0,atol=1e-8)
    np.testing.assert_allclose(x.plus_1.map(b)+x.plus_2.map(b)-x.minus.map(b),x.zero,rtol=0,atol=1e-8)
    np.testing.assert_allclose(x.observed-x.zero,x.D_observed,rtol=0,atol=1e-8)
    x['err'] = x.basic_shell-x.observed
    x['D_predicted'] = x.basic_shell-x.zero
    np.testing.assert_allclose(x.D_predicted-x.D_observed,x.err,rtol=0,atol=1e-8)
    x['abs_error_MeV']=abs(x.err)
    x['abs_error_percent']=100*x.abs_error_MeV/x.observed
    x['observed_B_per_A']=x.observed/x.A
    x['forecast_B_per_A']=x.basic_shell/x.A
    x['err_keV_per_nucleon']=1000*x.err/x.A
    scores=pd.read_csv(HERE/'scores.csv').set_index(['sample','model'])
    for sample,rows in [('primary',x[x.stencil=='h2']),('all',x)]:
        for k in MODELS[:-1]:
            e=abs(rows[k]-rows.observed)
            ref=scores.loc[(sample,k)]
            np.testing.assert_allclose([len(e),e.mean(),e.median(),(e<=1).sum()],
                [ref.n,ref.MAE,ref['median'],ref.within_1MeV],rtol=0,atol=1e-8)
    return x.sort_values(['A','Z'])

def isotope(name):
    return re.sub(r'(\d+)', r'-\1',name)

def mae(q,k='basic_shell'):
    return abs(q[k]-q.observed).mean()

def header(title,sub,page):
    f=plt.figure(figsize=(12,9),facecolor='white')
    f.text(.064,.952,'FIELD DYNAMICS RESEARCH     /     NUCLEAR SHELL CLOSURE LAB',color=JADE,size=10,weight='bold')
    f.text(.95,.952,f'TEST 86     /     {page:02d}',ha='right',size=10,weight='bold',color=GRAY)
    f.text(.064,.893,title,size=23,weight='bold')
    f.text(.064,.855,sub,size=12,color=GRAY)
    return f

def label(f,x,y,t):
    f.text(x,y,t,size=12,weight='bold')

def tidy(ax):
    for s in ax.spines.values(): s.set_visible(False)
    ax.tick_params(length=0,pad=6,labelsize=10)
    ax.set_axisbelow(True)
    ax.grid(axis='y',color=GRID,lw=.75)

def note(ax,x,y,txt,dx,dy,c):
    ax.annotate(txt,(x,y),xytext=(dx,dy),textcoords='offset points',
        fontsize=10,color=c,weight='bold',ha='left',va='center',
        arrowprops=dict(arrowstyle='-',color=c,lw=1,shrinkA=3,shrinkB=3),
        bbox=dict(facecolor='white',edgecolor='none',pad=1.7,alpha=.93))

def curve(q):
    f=header('How close is the nuclear binding curve?',
        f'Three measured neighbors per forecast   /   {len(q):,} nuclei   /   {q.Z.nunique()} elements   /   A = 16–259',1)
    ax=f.add_axes([.091,.468,.86,.30])
    label(f,.064,.797,'Binding energy per nucleon  ·  MeV')
    tidy(ax)
    ax.set(xlim=(12,262),ylim=(7.05,9.05),yticks=np.arange(7.2,8.9,.4))
    ticks=[16,40,60,80,100,120,140,160,180,200,220,240,259]
    ax.set_xticks(ticks)
    ax.scatter(q.A,q.observed/q.A,s=7,color='#A8C5D5',alpha=.42,lw=0,zorder=1)
    top=q.groupby('A')[['observed','basic_shell']].max()
    for k,col in [('observed',BLUE),('basic_shell',ORANGE)]:
        ax.plot(top.index,top[k]/top.index,color=col,lw=2.6 if k=='observed' else 1.6,
            ls='-' if k=='observed' else (0,(4,2)),zorder=2)
        r=q.loc[(q[k]/q.A).idxmax()]
        ax.scatter(r.A,r[k]/r.A,color=col,s=52,edgecolors='white',linewidth=.9,zorder=4)
        dx,dy=(43,10) if k=='observed' else (-85,11)
        note(ax,r.A,r[k]/r.A,f'{isotope(r.isotope)}   {r[k]/r.A:.4f}',dx,dy,col)
    ax.legend(handles=[Line2D([],[],color=BLUE,lw=2.6,label='AME2020'),
        Line2D([],[],color=ORANGE,lw=1.8,ls='--',label='Shell forecast'),
        Line2D([],[],ls='',marker='o',color='#A8C5D5',label='Evaluated nuclei',ms=5)],
        ncol=3,frameon=False,bbox_to_anchor=(1.01,1.16),loc='upper right',fontsize=10,
        labelcolor=NAVY,columnspacing=1.4)
    f.text(.064,.409,'Each line takes its own highest B/A at each mass number. The two peaks occur at different nuclei.',size=10.5,color=GRAY)
    label(f,.064,.355,'Error in total binding  ·  forecast minus AME2020  ·  MeV')
    er=f.add_axes([.091,.155,.86,.175])
    tidy(er)
    er.set(xlim=ax.get_xlim(),ylim=(-3.4,5.7),yticks=[-3,-1,0,1,3,5],xticks=ticks)
    er.axhspan(-1,1,color=LIGHT,zorder=-2)
    er.axhline(0,color=NAVY,lw=.8)
    er.scatter(q.A,q.err,s=9,lw=0,alpha=.65,c=np.where(q.err>0,ORANGE,BLUE))
    for n,dx,dy in [('Na25',35,0),('Si28',35,0)]:
        r=q[q.isotope==n].iloc[0]
        note(er,r.A,r.err,f'{isotope(n)}   {r.err:+.2f}',dx,dy,ORANGE if r.err>0 else BLUE)
    er.text(.995,.93,f'{(q.abs_error_MeV<=1).mean():.1%} within ±1 MeV',ha='right',va='top',transform=er.transAxes,color=JADE,weight='bold')
    er.set_xlabel('Mass number  A = Z + N',labelpad=7)
    f.text(.064,.05,f'Mean absolute error   {mae(q):.3f} MeV per nucleus     /     {1000*mae_per(q):.2f} keV per nucleon     /     {q.abs_error_percent.mean():.3f}% of total binding',weight='bold',size=11)
    f.text(.064,.022,'Source   AME2020 and Test 86, step-two squares. Coefficients were estimated on other elements. Errors use all nuclei.',size=9,color=GRAY)
    return f

def mae_per(q):
    return (q.abs_error_MeV/q.A).mean()

def detail(x,q):
    f=header('What the correction adds',
        'The three neighboring masses supply most of the curve. The model estimates the remaining interaction.',2)
    label(f,.064,.80,'Mean absolute error  ·  total MeV')
    ax=f.add_axes([.26,.534,.209,.235])
    ax.set_xlim(0,2.32)
    for i,(k,name) in enumerate(zip(MODELS,LABELS)):
        v=mae(q,k)
        col=JADE if k=='basic_shell' else (BLUE if k=='combined' else '#7993A3')
        ax.barh(-i,v,.51,color=col)
        ax.text(-.08,-i,name,ha='right',va='center',size=10,weight='bold' if k=='basic_shell' else 'normal')
        ax.text(v+.06,-i,f'{v:.3f}',va='center',size=10,weight='bold',color=NAVY)
    ax.axhline(-4.5,lw=.8,color=GRID)
    ax.axis('off')
    label(f,.547,.80,'Where the shell forecast misses')
    bands=[(16,40),(41,80),(81,192),(193,259)]
    for x0,txt in zip([.55,.704,.838],['Mass number','Nuclei','MAE (MeV)']):
        f.text(x0,.750,txt,weight='bold',color=GRAY,size=10)
    for i,(a,b) in enumerate(bands):
        u=q[q.A.between(a,b)]
        for x0,v in zip([.55,.704,.838],[f'{a}–{b}',f'{len(u):,}',f'{mae(u):.3f}']):
            f.text(x0,.704-.045*i,v,fontsize=12)
    f.text(.55,.518,'Same 1,732 targets in both comparisons.',color=GRAY,fontsize=10)
    label(f,.064,.456,'The six nuclei in Proof 32  ·  total binding in MeV')
    focus=q.set_index('isotope').loc[['Ne20','Mg24','Si28','S32','Ar36','Ca40']]
    xx=[.068,.229,.39,.548,.712,.891]
    for pos,txt in zip(xx,['Nucleus','AME2020','Forecast','Error','Observed D₂','Forecast D₂']):
        f.text(pos,.416,txt,ha='left' if pos==xx[0] else 'right',color=GRAY,size=10,weight='bold')
    for j,(name,r) in enumerate(focus.iterrows()):
        y=.38-.034*j
        if j%2==0:
            f.add_artist(plt.Rectangle((.06,y-.008),.886,.032,color=LIGHT,transform=f.transFigure,zorder=-1))
        for i,(pos,txt) in enumerate(zip(xx,[isotope(name),f'{r.observed:.3f}',f'{r.basic_shell:.3f}',f'{r.err:+.3f}',f'{r.D_observed:.3f}',f'{r.D_predicted:.3f}'])):
            f.text(pos,y,txt,ha='left' if not i else 'right',size=11,color=BLUE if i==3 else NAVY,weight='bold' if i==3 else 'normal')
    for i,txt in enumerate([
        'D₂ is the mixed difference left after subtracting the three-neighbor estimate. Its signed error equals the total binding error.',
        'Proof 32 bounds the largest miss for one shared rule. These are Test 86 forecasts with coefficients fitted by element band.',
        f'Including the 225 alternative neighborhoods raises the mean error to {mae(x):.3f} MeV across {len(x):,} nuclei in {x.Z.nunique()} elements.',
        'Source   M. Wang et al., AME2020, Chin. Phys. C 45, 030003 (2021)   /   doi.org/10.1088/1674-1137/abddaf']):
        f.text(.064,.152-i*.037,txt,color=GRAY,fontsize=10 if i<3 else 9)
    return f

def build(dest):
    dest.mkdir(exist_ok=True,parents=True)
    x=load()
    q=x[x.stencil=='h2']
    assert len(q)==1732 and q.A.nunique()==244
    a=curve(q)
    a.savefig(dest/'binding-curve.png',dpi=160)
    with PdfPages(dest/'binding-curve.pdf',metadata={'Title':'Nuclear binding curves and three-neighbor forecasts'}) as report:
        report.savefig(a)
        report.savefig(detail(x,q))
    cols=['isotope','Z','N','A','stencil','fold','plus_1','plus_2','minus','observed','basic_shell',
          'err','abs_error_MeV','abs_error_percent','observed_B_per_A','forecast_B_per_A','err_keV_per_nucleon',
          'D_observed','D_predicted','zero','sym','basic_null','basic_both','combined']
    x[cols].rename(columns={'observed':'AME2020_MeV','basic_shell':'shell_forecast_MeV','err':'signed_error_MeV',
         'zero':'neighbors_only_MeV','sym':'symmetry_MeV','basic_null':'symmetry_Wigner_MeV',
         'basic_both':'shell_plus_middle_MeV','combined':'Test85_combined_MeV'}).to_csv(
         dest/'isotope-errors.csv',index=False,float_format='%.10f')
    fields=['isotope','Z','N','A','stencil','observed','plus_1','plus_2','minus']+MODELS
    html=(HERE/'curve_template.html').read_text()
    data=x[fields].to_json(orient='records',double_precision=11)
    (dest/'binding-curve.html').write_text(html.replace('__DATA__',data))
    print('Verified all 1,957 targets, their three-neighbor inputs and archived scores.')
    return x

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path,nargs='?',default=HERE.parents[3]/'proofs/shell-reflection-obstruction/figures')
    build(parser.parse_args().output)
