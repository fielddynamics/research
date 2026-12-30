"""Offline atlas and nonlinear controls on both desktop and mobile."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    for w in (1370,390):
        p=b.new_page(viewport={'width':w,'height':970})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_default_timeout(20000)
        p.set_content(Path('GFD-Source.html').read_text())
        def ready():
            p.wait_for_function("document.querySelectorAll('#outer tr').length===3")
            assert not errors,errors
            assert p.evaluate('document.body.scrollWidth<=innerWidth')
        def slide(name,n):
            p.locator('#'+name).evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',n)
        ready()
        assert p.locator('#atlas button').count()==64
        assert p.locator('#atlas .pos').count()==p.locator('#atlas .neg').count()==12
        assert p.inner_text('#gamma')=='0.038993'
        assert '5.298e-5' in p.inner_text('#outer')
        assert '0.122412' in p.inner_text('#probe')
        if os.getenv('CAPTURE'):p.screenshot(path=f'/tmp/gfd-source-{w}.png')
        p.click('#reset')
        ready()
        assert p.inner_text('#gamma')=='0' and 'every site' in p.inner_text('#shell')
        p.locator('#switch button').nth(2).click()
        ready()
        assert 'cancel' in p.inner_text('#shell')
        p.locator('#switch button').nth(4).click()
        ready()
        assert '0.010472' in p.inner_text('#local')
        p.locator('#atlas button').nth(12).click()
        ready()
        assert p.inner_text('#gamma')=='-0.038993'
        p.select_option('#strength','1')
        ready()
        assert '4.903e-5' in p.inner_text('#outer')
        slide('g',0)
        p.wait_for_function("document.querySelector('#probe').innerText.includes('0 rad')")
        slide('rho',0)
        p.wait_for_function("document.querySelector('#ports').innerText.includes('0.011747')")
        p.select_option('#seed','transfer')
        assert '18.000000' in p.inner_text('#grades')
        p.click('summary')
        ready()
        p.close()
    b.close()
print('PASS 64 masks, outer amplitudes, probe, vortex and parent controls on desktop and mobile')
