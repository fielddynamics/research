from pathlib import Path
from playwright.sync_api import sync_playwright
from math import isclose
import csv
root=Path(__file__).resolve().parent
data=list(csv.DictReader((root/'measurements.csv').open()))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium')
    for width,height in [(1280,860),(390,844),(340,720)]:
        tab=b.new_page(viewport={'width':width,'height':height})
        errors=[]
        tab.on('pageerror',lambda e:errors.append(str(e)))
        tab.set_content((root.parent/'GFD-Stellated-Core.html').read_text())
        assert not errors,errors
        assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
        def compare(seed,step):
            row=next(x for x in data if x['seed']==seed and float(x['t'])==step/40)
            for name,sel in [('axial','#value'),('perimeter','#n0'),('triangles','#n1')]:
                assert isclose(float(row[name]),float(tab.inner_text(sel).replace('−','-')),abs_tol=5.1e-7)
        compare('positive',12)
        tab.screenshot(path=f'/tmp/hex{width}.png')
        tab.click('#spiral',force=True) if width==1280 else tab.click('#guide')
        assert tab.is_visible('#flag')
        tab.screenshot(path=f'/tmp/spiral{width}.png')
        tab.click('#play')
        tab.wait_for_function('document.getElementById("slider").value>14')
        tab.click('#play')
        tab.click('#reset')
        tab.select_option('#choice','Core wave   m = 2')
        compare('core2',0)
        tab.click('#axial')
        tab.select_option('#choice','Negative TIME companion')
        compare('negative',12)
        tab.select_option('#choice','Cuo Gua of TIME')
        compare('CuoTIME',12)
        assert not errors,errors
        print(width,'passed')
        tab.close()
    for width in (390,340):
        tab=b.new_page(viewport={'width':width,'height':830},java_script_enabled=False)
        tab.set_content((root.parent/'GFD-Core-Mobile.html').read_text())
        assert tab.is_visible('#preview') and not tab.is_visible('#interactive')
        assert tab.is_visible('svg.p0') and tab.locator('svg.p0 circle').count()>100
        tab.screenshot(path=f'/tmp/offline{width}.png')
        for name,idx in [('Axial',1),('Spiral guide',2),('Oblique',0)]:
            tab.locator('.tabs label').filter(has_text=name).click()
            assert tab.is_visible(f'.p{idx}') and tab.locator('svg:visible').count()==1
        print('scripts disabled',width,'passed',flush=True)
        tab.close()
    b.close()
