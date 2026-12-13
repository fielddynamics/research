"""Extract central slices of actual computed modes and draw a one-page summary."""
from pathlib import Path
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,hsv_to_rgb
from scipy.ndimage import map_coordinates
from diamond import canonical

def extract(cache):
    data=dict(np.load(Path(cache)/'ball-240-24.npz'))
    n=int(data['n'])
    s,t=data['s'].T/np.sqrt(data['m'])
    p=data['p']/np.sqrt(data['pm'])
    s*=np.sign(s[0])
    t*=np.sign(t[0])
    p*=np.sign(p@data['pp'][:,0])
    def sample(points,polar,amp):
        rep,sign=canonical(points,polar)
        def code(q):return ((q[:,0]*(n+2)+q[:,1])*(2*n+3)+q[:,2]+n+1)
        keys=code(data['pp' if polar else 'points'])
        j=np.searchsorted(keys,code(rep))
        j[sign==0]=0
        assert np.all(keys[j[sign!=0]]==code(rep)[sign!=0])
        return sign*amp[j]
    # All (2(i+j),2(i-j),0) sites belong to one diamond plane.
    # (2i,2j,-2i-2j) samples the plane perpendicular to (1,1,1).
    i,j=np.mgrid[-40:41,-40:41].reshape(2,-1)
    xy=np.column_stack((2*(i+j),2*(i-j),0*i))
    orth=np.column_stack((2*i,2*j,-2*(i+j)))
    w=np.exp(2j*np.pi/3)
    orbital=sum(w**k*sample(np.roll(orth,-k,axis=1),True,p) for k in range(3))/np.sqrt(3)
    z=np.linspace(-6,6,361)
    x,y=np.meshgrid(z,z)
    samples=[sample(xy,False,s),sample(xy,False,t),sample(xy,True,p),orbital]
    out=[]
    for k,a in enumerate(samples):
        if k<3:
            row,col=(x+y)/.4,(x-y)/.4
        else:
            row=2*x/np.sqrt(6)/.2
            col=(-x/np.sqrt(6)+y/np.sqrt(2))/.2
        out.append(map_coordinates(a.reshape(81,81),[row+40,col+40],order=3))
    return out

def plot(images):
    ink,muted,teal,blue,orange='#152b40','#486077','#08766a','#3b57a5','#be5232'
    plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"text.color":ink,
        "axes.labelcolor":muted,"xtick.color":muted,"ytick.color":muted,"pdf.fonttype":42})
    fig=plt.figure(figsize=(10.2,11.4))
    def text(x,y,s,n=11,c=ink,w='normal'):
        fig.text(x,y,s,size=n,weight=w,color=c,va='center')
    text(.063,.952,'FIELD DYNAMICS     /     FLYWHEEL CLOSURE                                    MODEL STUDY     03',10,teal,'bold')
    text(.06,.900,'From four contacts to hydrogen modes',24,ink,'bold')
    text(.063,.856,'Graph eigenvectors on 7,237,689 sites using an assumed unit source and kinetic scale.',11.5)
    text(.063,.835,'Reference wavefunctions enter only after the solve. The grid spacing is 0.1 in reduced Bohr units.',10,muted)
    cmap=LinearSegmentedColormap.from_list('signed',['#fce4a2','#da6a35','#0e1b31','#128d98','#c3fff1'])
    for k,(title,sub) in enumerate([('1s','Central peak'),('2s','One radial node'),('2pₓ','Opposite signs'),('Circular 2p','Phase about [111]')]):
        x=.063+k*.224
        text(x,.79,title,12,ink,'bold')
        a=fig.add_axes([x,.584,.202,.185])
        z=images[k]/np.max(abs(images[k]))
        if k<3:
            a.imshow(np.arcsinh(18*z)/np.arcsinh(18),cmap=cmap,vmin=-1,vmax=1,origin='lower')
        else:
            rgb=hsv_to_rgb(np.stack([(np.angle(z)/(2*np.pi))%1,np.full_like(abs(z),.7),abs(z)**.74],-1))
            a.imshow(np.clip(rgb,0,1),origin='lower')
        a.set_axis_off()
        text(x,.567,sub,9.7,muted)
    text(.063,.527,'Each slice spans 12 Bohr units. The first three show signed amplitude in the xy plane. The last uses',9.7,muted)
    text(.063,.509,'hue for phase and brightness for amplitude in the plane normal to the silent leg. Each panel is rescaled.',9.7,muted)
    text(.063,.456,'Radial probability density',13,ink,'bold')
    text(.563,.456,'Three active contacts',13,ink,'bold')
    a=fig.add_axes([.102,.233,.378,.18])
    b=fig.add_axes([.622,.233,.302,.18])
    for ax in (a,b):
        for sp in ax.spines.values(): sp.set_visible(False)
        ax.grid(axis='y',color='#d9e3ea',lw=.8)
        ax.tick_params(length=0,labelsize=9)
    f=np.loadtxt('profiles.csv',delimiter=',',skiprows=1)
    r=f[:,0]
    for j,(c,label,target) in enumerate([(teal,'1s',4*r**2*np.exp(-2*r)),(orange,'2s',r**2*(2-r)**2*np.exp(-r)/8),(blue,'2p',r**4*np.exp(-r)/24)]):
        a.plot(r,f[:,2*j+1],color=c,label=label,lw=2)
        a.plot(r,target,color=ink,lw=.9,ls='--')
    a.set(xlim=(0,13),ylim=(-.005,.61),xlabel='Radius in reduced Bohr units')
    a.legend(frameon=False,ncol=3,handlelength=1,loc='upper right',fontsize=9)
    d=np.genfromtxt('measurements.csv',names=True,delimiter=',')
    rows=d[d['R']==24]
    h=rows['h']
    b.plot(h,rows['three_to_2p'],color=blue,marker='o',ms=5,lw=1.7)
    b.plot([0,.31],[0,.31*2*np.sqrt(6)/81],color=ink,ls='--',lw=1.1)
    b.set(xlim=(0,.315),ylim=(0,.020),xlabel='Grid spacing',ylabel='1s to 2p matrix element')
    text(.063,.156,'Dashed curves show hydrogen benchmarks.',9.5,muted)
    text(.063,.136,'Graph densities use a display width of 0.13.',9.5,muted)
    text(.563,.156,'Coupling shrinks with contact separation.',9.5,muted)
    text(.563,.136,'The dashed line is the continuum dipole limit.',9.5,muted)
    text(.063,.078,'A symmetric radial drive cannot select a 2p orientation. Keeping the three relative phases',11,ink,'bold')
    text(.063,.056,'selects a circular combination in the proposed drive model. The physical drive remains open.',11,ink,'bold')
    for ext in ('png','pdf'): fig.savefig('shells.'+ext,dpi=190)
if __name__=='__main__':
    plot(extract(sys.argv[1]))
