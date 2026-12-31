from ring import np, root, T, C, standing, positive, negative, P, modes, ring
import json
engine = root.parents[1]/'gfd-engine'
states = {'Positive TIME companion':positive,'Negative TIME companion':negative,'TIME gate':T,
          'Cuo Gua of TIME':C@T,'Standing TIME companion':standing}
seeds = {name: np.pad(z,(0,70)) for name,z in states.items()}
for m in [2,4,1,5,0,3]:
    seeds[f'Core wave   m = {m}']=np.pad(P@modes[:,m],(128,0))
    seeds[f'Fano wave   m = {m}']=np.pad(ring@modes[:,m],(0,70))
data = {name:[v.real.tolist(),v.imag.tolist()] for name,v in seeds.items()}
scripts = '\n'.join((engine/(name+'.js')).read_text() for name in ['engine','closure29','surface30','observe30','core31'])
page=(root/'view.template').read_text().replace('/*ENGINE*/',scripts).replace('/*SEEDS*/',json.dumps(data))

import subprocess
vectors=subprocess.check_output(['node',str(root/'static_views.js')],input=json.dumps(data['Positive TIME companion']),text=True)
preview=(root/'preview.template').read_text().replace('/*VECTORS*/',vectors)
page=page.replace('<main><header>',preview+'<main id=interactive><header>')
page=page.replace('launch();requestAnimationFrame(animate)',"launch();document.body.classList.add('running');requestAnimationFrame(animate)")
page=page.replace('c.roundRect(x-width/2,y-12,width,24,6);','if(c.roundRect)c.roundRect(x-width/2,y-12,width,24,6);else c.rect(x-width/2,y-12,width,24);')
for file in ['GFD-Stellated-Core.html','GFD-Core-Mobile.html']:
    (root.parent/file).write_text(page)
