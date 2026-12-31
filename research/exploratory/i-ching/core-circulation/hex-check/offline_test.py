from pathlib import Path
from playwright.sync_api import sync_playwright
from math import isclose
import csv
root=Path(__file__).resolve().parent
data=list(csv.DictReader((root/'measurements.csv').open()))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium')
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
