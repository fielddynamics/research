"""Editable idealized geometry plates and data-derived diagrams for Chapters 10–11."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from flywheel_recruitment import *
from matplotlib.ticker import MultipleLocator
OUT=Path(__file__).parent/'figures'
OUT.mkdir(exist_ok=True)
C='#23394f'; BLUE='#28679a'; TEAL='#158879'; PURPLE='#8056a3'; BG='#fbfaf6'
def svg(name,body):
    (OUT/name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 680" role="img"><rect width="640" height="680" fill="{BG}"/>{body}</svg>')
def circ(x,y,r,stroke=C,fill='none',sw=2):return f'<circle cx="{x:.5f}" cy="{y:.5f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def title(t,sub):return f'<g fill="{C}" text-anchor="middle" font-family="sans-serif"><text x="320" y="38" font-size="22" font-weight="bold">{t}</text><text x="320" y="61" font-size="12">{sub}</text></g>'
body=title('10 · Eightfold collective flywheel','Idealized planar register diagram')+'<g transform="translate(320 355)">'
body+=circ(0,0,275,TEAL,'none',3)+circ(0,0,168,TEAL,'none',2)
for i in range(8):
    # The outer arc and bowed boundary reproduce the repeated curved blade motif.
    a=np.pi/4;R=168;r=88; x=R*np.sin(a); y=-R*np.cos(a)
    body+=f'<g transform="rotate({45*i+11})"><path d="M0 {-R} A{R} {R} 0 0 1 {x:.6f} {y:.6f} Q {90:.4f} {-156:.4f} 0 {-r} Z" fill="{BLUE if i%2==0 else TEAL}" fill-opacity=".60" stroke="{C}" stroke-width="1.4"/><path d="M0 -22 L0 -70" stroke="{C}" stroke-width="3"/></g>'
body+=circ(0,0,80,TEAL,'none',18)+circ(0,0,22,C,TEAL,2)+'</g>'
body+=f'<text x="320" y="657" text-anchor="middle" font-family="sans-serif" font-size="12" fill="{C}">Eight repeated curved blades; core and outer boundary</text>'
svg('12-eightfold-collective-flywheel.svg',body)
body=title('11 · Radial vortex recruitment','Idealized two interleaved six-arm families')+'<g transform="translate(320 355)">'
for i in range(12):
    body+=f'<g transform="rotate({30*i+7})">'
    rr=[(62,12),(103,20),(160,34),(237,42)] if i%2==0 else [(62,12),(103,20),(160,34)]
    for x,r in rr:
        body+=circ(0,-x,r,TEAL if i%2 else BLUE,'none',3)
        if r>=20:body+=circ(0,-x,r-5,TEAL if i%2 else BLUE,'none',1.5)
    body+='</g>'
body+=circ(0,0,48,C,'#ded7bb',2)+'</g>'
body+=f'<text x="320" y="657" text-anchor="middle" font-family="sans-serif" font-size="12" fill="{C}">Radial chains regularized; radii are illustrative, not fitted</text>'
svg('13-radial-vortex-recruitment.svg',body)
# Scientific diagrams: no assumption that blade angles represent cube symmetry.
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none'})
fig,ax=plt.subplots(1,2,figsize=(10,4.1),layout='constrained')
z=circular([1,1,1]);j,_=current_read(z,1,1);q2=abs(S@z)**2
ax[0].bar(np.arange(8),16*j,color=[BLUE]*4+[PURPLE]*4);ax[0].axhline(0,color=C,lw=.8);ax[0].set_xticks(range(8),['A1','A2','A3','A4','B1','B2','B3','B4']);ax[0].set_ylabel('Signed winding / A₀');ax[0].set_title('Opposite registers reverse signed winding')
for w,label,col in [(0,'Empty core',BLUE),(-4/15,'Stage VII witness ratio',TEAL),(.8,'Larger core amplitude',PURPLE)]:
    t=np.linspace(0,3,150);m=0;f=rho**2/81*((39*w*w-16/3)*(3-t)/2+16)
    ax[1].plot(t,f,label=label,color=col)
ax[1].set_xlabel('(sᵢ · C)²');ax[1].set_ylabel('Full-interface source norm²');ax[1].set_title('Core loading reverses angular preference');ax[1].legend(fontsize=8)
fig.savefig(OUT/'14-winding-recruitment-duality.svg');plt.close(fig)
fig,ax=plt.subplots(1,2,figsize=(10,4.1),layout='constrained');ts=np.geomspace(.001,.15,30);z=circular([1,2,3]);
for fil,col,order,coef in [(True,TEAL,4,637/2916),(False,BLUE,2,2/81)]:
    ys=[early_power(z,fil,t) for t in ts];ax[0].loglog(ts,ys,'o',ms=3,color=col,label='Filtered' if fil else 'Full');ax[0].loglog(ts,coef*ts**order,'--',color=col,lw=1,label=f't^{order} leading law')
ax[0].set(xlabel='Dimensionless time',ylabel='Total neighbour norm²',title='Core-mediated activation delay');ax[0].legend(fontsize=8)
angles=np.linspace(0,2*np.pi,360);a=np.array([1,0,0]);zz=circular([0,0,1]);# polar angle measured from axis C
ax[1].plot(angles*180/np.pi,np.sin(angles)**2, color=TEAL,label='Coherent dipole power');ax[1].axhline(1,color=BLUE,ls='--',label='Isotropic comparator');ax[1].set(xlabel='Angle from circulation axis (degrees)',ylabel='Normalized leading angular power',title='Coherent source is not a spherical monopole');ax[1].xaxis.set_major_locator(MultipleLocator(90));ax[1].legend(fontsize=8)
fig.savefig(OUT/'15-recruitment-onset-and-angular-response.svg');plt.close(fig)
