"""Exercise continuous simulation, a reproducible event and state export."""
import csv, json, os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in [1340,390,340]:
        p=browser.new_page(viewport={'width':width,'height':960})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Monitor.html').read_text())
        assert not errors,errors
        p.wait_for_function("parseFloat(document.querySelector('#time').textContent.slice(4))>.06")
        p.click('#event')
        assert p.inner_text('#time')=='t = 3.28'
        assert p.locator('#values b').all_inner_texts()[:3]==['3 / 3','2','0.01756']
        if os.getenv('CAPTURE'):
            p.mouse.move(1,1)
            p.screenshot(path=f'../scratch/close29/live-{width}.png',full_page=True)
        with p.expect_download() as dl:
            p.click('#state')
        state=json.loads(dl.value.path().read_text())
        assert len(state['x'])==132 and abs(state['time']-3.28)<1e-10
        with p.expect_download() as dl:
            p.click('#save')
        data=list(csv.DictReader(dl.value.path().read_text().splitlines()))
        assert len(data)==329 and data[-1]['winding']=='2'
        p.click('#step')
        assert p.inner_text('#time')=='t = 3.29'
        for key,v in [('launch','off'),('count','2'),('launch','tile'),('launch','whirl'),('g','0'),('launch','reverseWhirl')]:
            p.select_option('#'+key,v)
            p.wait_for_function("parseFloat(document.querySelector('#time').textContent.slice(4))>.02")
            assert not p.inner_text('#note')
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors,errors
        p.close()
        print('PASS monitor, controls and downloads',width,flush=True)
    browser.close()
