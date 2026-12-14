from common import *
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import Rectangle
from matplotlib.colors import LinearSegmentedColormap
from textwrap import fill
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
ink='#132f42';gray='#496375';green='#007769';orange='#b34316';blue='#336c9e';pale='#eef4f6';mint='#dbf3ee'
def read(file):
    with open(file) as f:return list(csv.DictReader(f))
def new(n,tag,t):
    global fig
    fig=plt.figure(figsize=(8.3,11.7),facecolor='white')
    label(.941,'FIELD DYNAMICS RESEARCH     /     TETRIX',9,green,True)
    label(.941,tag.upper(),9,gray,True,.935,'right')
    label(.879,t,20,ink,False,family='DejaVu Serif')
    label(.045,'COMPRESSION IN TETB      /      FIVE EXPLORATORY TESTS      •      14 DEC 2026',8,gray,True)
    label(.045,'%02d     /     05'%n,8,green,True,.935,'right')
def label(y,t,size=10,c=ink,b=False,x=.065,ha='left',family='DejaVu Sans'):
    fig.text(x,y,t,fontsize=size,color=c,weight='bold' if b else 'normal',ha=ha,family=family,linespacing=1.45,va='top')
def para(y,t):label(y,fill(t,90),10)
def save(name):
    fig.canvas.draw()
    for t in fig.texts:
        box=t.get_window_extent().transformed(fig.transFigure.inverted())
        assert box.x1<.994 and box.x0>.005,(t.get_text(),box)
    pdf.savefig(fig)
    fig.savefig(name+'.png',dpi=145)
    plt.close(fig)
def table(y,heads,rows,xs,delta=.032,best=(),fs=9):
    for i,r in enumerate([heads]+rows):
        top=y-i*delta
        fig.add_artist(Rectangle((.065,top-delta),.87,delta,transform=fig.transFigure,facecolor=ink if not i else mint if i in best else pale if i%2 else '#f9fafb',zorder=-1))
        for j,v in enumerate(r):label(top-delta*.27,str(v),fs,'white' if not i else green if i in best else ink,i in best or not i,xs[j],'right' if j else 'left')
def panel(pos):
    ax=fig.add_axes(pos)
    ax.tick_params(colors=gray,labelsize=8)
    ax.spines[['left','bottom']].set_color('#bacbd5')
    ax.grid(axis='y',color='#dfe8eb',lw=.6)
    ax.set_axisbelow(True)
    return ax
def line(ax,x,y,color,txt,style='-'):
    ax.plot(x,y,style,lw=1.8,label=txt,color=color)
    ax.axvline(192,c=gray,ls=':',lw=1)
    ax.set_xticks([0,64,128,192,256]);ax.set_xlim(0,256)
def legend(ax):ax.legend(loc='upper left',frameon=False,fontsize=8)
s=np.load('02-packing/state.npz')
pdf=PdfPages('Tetrix-compression.pdf',metadata={'Title':'Compression in TetB | Five tests','Author':'Field Dynamics Research'})
new(1,'01   /   Geometry','Does the lower chamber fill first?')
para(.826,'Only if the filling rule requires it. A strict layer order completes the three lower regions at 192 units. A compressible equilibrium with a vacancy cost crosses into the fourth region earlier. Both diagrams contain the same total load.')
cmap=LinearSegmentedColormap.from_list('fill',['#e2ebee','#7acebc','#005c58'])
xy=8*np.array([[float(t[k]) for k in ('x','y','z')] for t in read('01-height/addresses.csv')])
x=xy@np.array([1,-.3,-.7]); u=xy@np.cross([1,-.3,-.7],[1,1,1])
for j,profile in enumerate([low.astype(float),s['base'][192]]):
    left=.061+.447*j
    label(.737,['Strict layer order','Compressible equilibrium'][j],11,ink,True,left+.21,'center')
    ax=fig.add_axes([left,.468,.42,.24])
    y=layer+u*.035
    ax.axhspan(3.49,7.7,color=pale);ax.axhline(3.49,color=orange,ls='--',lw=.8)
    for i,k in zip(a,b):ax.plot(x[[i,k]],y[[i,k]],color='#b1c9d1',lw=.6,zorder=1)
    ax.scatter(x,y,c=profile,cmap=cmap,s=52,edgecolor='white',linewidth=.55,vmin=0,vmax=1,zorder=3)
    ax.set_xlim(-15,15);ax.set_ylim(-1,7.7);ax.axis('off')
    label(.46,['192 below   /   0 above','160.36 below   /   31.64 above'][j],10,green,True,left+.21,'center')
label(.421,'Each dot is one of 64 void centers. Darker green means higher occupancy. The dashed line marks half height.',8.4,gray)
table(.384,['From the base','1','2','3','4','5','6','7','8'],[['Centers added',27,9,9,3,9,3,3,1],['Centers filled',27,36,45,48,57,60,63,64],['Slots at four each',108,144,180,192,228,240,252,256]],[.08]+list(np.linspace(.365,.91,8)),.033,(3,))
label(.219,'How the eight intervals arise',12,green,True)
para(.187,'A depth-three Tetrix has eight height intervals. Mapping normalized height y to 13 + 8y puts their boundaries at 13 through 21. The centers sit at 13.25 through 20.25. A nonlinear map can also preserve the two ends and midpoint. The count alone leaves the physical traversal unresolved.')
save('01-height/packing')
new(2,'02   /   Equilibrium','Pressure opens the upper region early')
para(.825,'Assign each center a fraction q between zero and one. One full center represents four load units. Use one unit of potential per layer, and unit weights for compression and contact smoothing. All energy scales on this page are dimensionless.')
ax=panel([.13,.505,.79,.234])
for key,c,t in [('flat',gray,'No height bias'),('base',green,'Unit weights'),('soft',blue,'Weaker vacancy cost')]:
    line(ax,np.arange(256),4*s[key][:,~low].sum(1),c,t)
line(ax,np.arange(257),np.maximum(np.arange(257)-192,0),orange,'Strict order','--')
ax.set_ylabel('Load in upper region');ax.set_xlabel('Total load');legend(ax)
label(.427,'A direct obstruction to perfect bottom filling',12,green,True)
para(.391,'At load 192, the total occupancy is 48. The 48 lower centers can each hold strictly less than one under the logarithmic vacancy cost. Any finite-energy configuration must therefore put some load above the midpoint. This conclusion holds for every positive vacancy coefficient.')
table(.295,['Assumption','First upper load','Upper units at 192'],[['No gradient',1,'48.00'],['Unit weights',137,'31.64'],['No contact smoothing',144,'31.26'],['Vacancy weight 0.1',181,'7.05'],['Strict geometric order',193,'0.00']],[.08,.64,.91],.029,(2,))
label(.096,'The table reports the first integer load with positive upper occupancy. Actual nucleon locations are unknown.',8.3,gray)
save('02-packing/pressure')
new(3,'03   /   Transport','What makes 192 special?')
para(.827,'Count the contacts crossing from filled centers to empty ones. Weight that cut by the reciprocal sizes of the two sides. Among all height-ordered fills, including every choice inside tied layers, this balanced cut has its unique minimum at 192.')
cuts=read('03-transport/discrete.csv')
ax=panel([.125,.521,.8,.215])
slots=np.arange(4,256,4)
factor=4/slots+4/(256-slots)
ax.fill_between(slots,[float(r['normalized_min']) for r in cuts],[float(r['maximum']) for r in cuts]*factor,color='#bdede2',label='Range across tied choices')
line(ax,slots,[float(r['normalized_min']) for r in cuts],green,'Minimum at each load')
ax.scatter(192,.25,s=40,color=orange,zorder=5);ax.set_ylabel('Balanced cut');ax.set_xlabel('Load in complete quartets')
ax.text(165,.3,'192',color=orange,weight='bold');ax.legend(loc='upper center',frameon=False,fontsize=8)
label(.443,'Three contacts also occur at later boundaries',12,green,True)
table(.408,['Load','Contacts','Balanced cut','Dissipation share'],[[r['slots'],r['edges'],'%.4f'%float(r['normalized']),f"{100*float(r['fraction']):.2f}%" ] for r in read('03-transport/boundaries.csv')],[.08,.4,.64,.91],.028,(4,))
para(.162,'For unit conductance, the boundaries at 192, 240 and 252 each dissipate 18/77 of the total power. Removing the height rule also gives equal minimum balanced cuts at 64, 128 and 192. The special role of 192 requires an ordering assumption.')
save('03-transport/cuts')
new(4,'04   /   Resonance','The readout and the energy are distinct')
para(.828,'The archived pulsed clock again returned the three invariant counts 13, 17 and 21. For the energy test we gave each of the 85 voids one oscillator, joined each to its children, and stiffened it according to the mean occupancy beneath it.')
r=[t for t in read('04-resonance/summary.csv') if t['model']=='base'][:256]
ax=panel([.12,.525,.34,.189]);bx=panel([.572,.525,.34,.189])
f=[float(t['frequency_min']) for t in r];work=[float(t['work']) for t in r]
line(ax,np.arange(256),f,blue,'lowest frequency');ax.set_yscale('log')
line(bx,np.arange(256),work,green,'relaxation work')
bx.scatter(116,work[116],color=orange,s=20);bx.text(100,.79,'116',color=orange)
for a1 in (ax,bx):a1.set_xlabel('Total load')
label(.753,'Lowest frequency  /  log scale',10,blue,True,.12)
label(.753,'Static relaxation work',10,green,True,.57)
para(.45,'The lowest frequency rises as the reservoirs stiffen. Relaxation work peaks at 116 units. Neither curve selects 192. At the same total, strict and diffuse profiles have different middle-scale powers, zero and 3.129 respectively.')
label(.342,'A numerical connection to the Stage VII flywheel',12,green,True)
para(.299,'With the base held at one voltage and the tip grounded, a unit-current normalization gives total resistance 77/54. The first 27 contacts each carry 1/27 of the current. Their share of the total dissipation equals the core fraction in the unit-drive flywheel.')
label(.209,'(1/27) ÷ (77/54)  =  2/77  =  16/616',14,green,True)
para(.162,'Double only those base resistances and the share becomes 4/79. Changing the flywheel drive independently changes its core fraction. The exact match is conditional and does not establish a common mechanism.')
save('04-resonance/response')
new(5,'05   /   Nuclear masses','Does compression improve the forecast?')
para(.825,'Each calculation estimates total binding from three measured neighbors. The table gives mean absolute error in MeV per target. Two splits hold out bands of proton or neutron numbers. The last uses 46 later masses and three older neighbors each.')
paired=read('05-masses/paired.csv')
models={'completed':'Earlier completed read','work':'Compression response','work_species':'Response × imbalance²','reverse_species':'Reversed × imbalance²','flat_species':'Flat × imbalance²','surface_symmetry':'Surface symmetry control','imbalance':'Imbalance² only'}
table(.726,['Trial','By Z  /  1,728','By N  /  1,728','Later  /  46'],[[v]+['%.6f'%float(row['mae']) for row in paired if row['model']==k] for k,v in models.items()],[.08,.554,.74,.914],.031,(1,3))
label(.444,'What changed when we included both species?',12,green,True)
para(.41,'Weighting the drive by (N−Z)/A reduces the proton-split error by 6.01 keV relative to the earlier read. Reversing the potential saves 11.65 keV. A smooth surface symmetry term saves 6.60 keV. All three band-resampling intervals include zero.')
label(.31,'One later mass changes the interpretation',12,green,True)
para(.272,'The imbalance-only control looks strong on the later set. Omitting O-11 from the score changes the comparison to 0.262987 versus 0.245953 MeV for the earlier read. All 46 cases remain in the primary score. The additional controls were selected after inspecting the first results.')
para(.155,'The data support testing a composition-dependent response. They do not establish a preferred orientation, an instability at 192, or a prediction of binding energy from the geometry alone.')
save('05-masses/comparison')
pdf.close()
