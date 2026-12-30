"""Offline release, propagation, Pascal orbit, contacts and static scan."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Geometry.html').read_text())
        def slide(key,v):
            p.locator('#'+key).fill(str(v))
        def check():
            assert not errors, errors
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        check()
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'/tmp/gfd-geometry-{width}.png',full_page=True)
        assert p.locator('#wave circle').count()==16 and '0.100252' in p.inner_text('#speeds')
        p.click('#reset')
        p.click('#play')
        p.wait_for_function('document.querySelector("#step").value>0')
        p.click('#reset')
        slide('step',32)
        assert '-0.9999' in p.inner_text('#readout')
        with p.expect_download() as x:
            p.click('#export')
        csv=x.value.path().read_text().splitlines()
        assert len(csv)==34 and all(len(line.split(','))==19 for line in csv)
        slide('power',12)
        p.select_option('#k','0.0125')
        assert '0.100252' not in p.inner_text('#speeds')
        assert '16' in p.inner_text('#coords')
        image=p.evaluate('document.querySelector("#cloud").toDataURL()')
        slide('depth',5)
        assert '58' in p.inner_text('#coords')
        assert image!=p.evaluate('document.querySelector("#cloud").toDataURL()')
        slide('depth',10)
        assert 'Untested' in p.inner_text('#coords')
        p.click('#rotate')
        p.click('#rotate')
        assert '0.0160' in p.inner_text('#radii')
        p.select_option('#dir','1,2,3')
        slide('elapsed',0)
        assert '0.0000' in p.inner_text('#radii') and p.locator('#dots i').count()==12
        slide('distance',5)
        assert '2.9e-11' in p.inner_text('#kernels')
        assert '4.058569' in p.inner_text('#beats') and '-306' in p.inner_text('#gains')
        check()
        p.close()
    b.close()
print('PASS offline geometry, 16 layers, orbit, power, clocks, contact spread, distance and CSV at desktop and mobile widths')
