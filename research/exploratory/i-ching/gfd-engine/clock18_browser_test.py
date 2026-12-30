"""Exercise both layouts of the offline Study 18 viewer."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Clocks.html').read_text())
        def check():
            assert not errors,errors
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        check()
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'/tmp/gfd-clocks-{width}.png',full_page=True)
        assert '3.94590' in p.inner_text('#metrics')
        ratio=p.locator('#metrics dd').last.inner_text()
        p.click('#half')
        assert '7.89180' in p.inner_text('#metrics')
        assert ratio==p.locator('#metrics dd').last.inner_text()
        p.click('#native')
        p.select_option('#radius','0.92568')
        assert '48.88%' in p.inner_text('#metrics')
        assert 'Partial' in p.inner_text('#event')
        assert '80.95%' in p.inner_text('tr.active')
        p.click('#reset')
        p.click('#play')
        p.wait_for_function('document.querySelector("#step").value>0')
        p.click('#play')
        p.locator('#step').fill('40')
        assert '1.000' in p.inner_text('#time')
        with p.expect_download() as download:
            p.click('#csv')
        lines=download.value.path().read_text().splitlines()
        assert len(lines)==162 and lines[1].startswith('0.92568,1,0,')
        assert '67.98%' in p.inner_text('#work')
        p.locator('#mark').fill('0')
        assert 'empty' in p.inner_text('#dimension')
        p.click('summary')
        assert '0.787906' in p.inner_text('#origin')
        p.locator('#phase').fill('6')
        assert '301.873' in p.inner_text('#local')
        assert 'faster' in p.inner_text('#pairNote')
        p.select_option('#pair','4')
        assert '688.55 parts per million slower' in p.inner_text('#pairNote')
        p.click('#quarter')
        assert '-7.576e-4' in p.inner_text('#motion')
        assert '-0.216799' in p.inner_text('#response')
        p.select_option('#wave','6')
        assert '-0.208903' in p.inner_text('#response')
        check()
        p.close()
        print('PASS',width,'clock controls, plots, data, CSV and layout')
    b.close()
