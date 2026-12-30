"""Exercise both layouts of the offline Study 17 viewer."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Persistent.html').read_text())
        def check():
            assert not errors,errors
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        check()
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'/tmp/gfd-persistent-{width}.png',full_page=True)
        assert '−5' in p.inner_text('#ring') and '12 / 12' in p.inner_text('#turn')
        p.click('#reverse')
        assert '+5' in p.inner_text('#ring')
        p.select_option('#mu','10')
        p.click('#play')
        p.wait_for_function('document.querySelector("#step").value>0')
        p.click('#play')
        p.locator('#step').fill('40')
        assert '1.000' in p.inner_text('#time')
        assert '59.95' in p.inner_text('#result')
        p.locator('#radius').fill('970')
        assert 'no minimum' in p.inner_text('#result')
        p.locator('#sample').fill('40')
        assert '99.642' in p.inner_text('#retention')
        with p.expect_download() as dl:
            p.click('#csv')
        assert len(dl.value.path().read_text().splitlines())==42
        p.select_option('#branch','pattern')
        p.locator('#wave').fill('6')
        assert 'unstable' in p.inner_text('#verdict')
        assert 'Opposite' in p.inner_text('#motion')
        p.locator('#cycle').fill('4')
        assert 'Same' in p.inner_text('#motion')
        check()
        p.close()
    b.close()
print('PASS circulation, conjugation, time, trapping, energy, cycles, CSV and responsive layouts')
