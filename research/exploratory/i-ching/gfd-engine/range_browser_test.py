"""Check the standalone lab on desktop and mobile, including live worker runs."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in [1370,390]:
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1010})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_default_timeout(80000)
        p.set_content(Path('GFD-Range.html').read_text())
        def ready():
            p.wait_for_function('!document.querySelector("#depth").disabled && !document.querySelector("#compare").disabled')
            assert not errors,errors
            assert p.evaluate('document.body.scrollWidth <= innerWidth')
        ready()
        assert '147 cells' in p.inner_text('#count')
        assert '5.33e-9' in p.inner_text('#scalar')
        assert 'opposite' in p.inner_text('#motionText')
        assert p.locator('#values tr').count()==11
        if os.getenv('CAPTURE'):p.screenshot(path=f'/tmp/gfd-range-{width}.png')
        p.click('#mode')
        assert 'mint' in p.inner_text('#scalar')
        p.click('#spin')
        p.click('#spin')
        p.click('#play')
        p.wait_for_function('document.querySelector("#time").value!="40"')
        p.click('#play')
        p.select_option('#depth','2')
        ready()
        assert '17 cells' in p.inner_text('#count')
        assert p.locator('#values tr').count()==2
        with p.expect_download() as dl:p.click('#save')
        assert len(dl.value.path().read_text().splitlines())==17*41+1
        p.select_option('#compare','phase')
        ready()
        assert 'Phase 90' in p.inner_text('#motionKey')
        p.select_option('#direction','-1')
        ready()
        p.close()
    print('PASS desktop and mobile lattice, scalar orbit, packet controls, rotation, time, CSV')
