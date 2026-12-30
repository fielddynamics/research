"""Exercise both layouts of the offline Study 23 viewer."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390,340):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-AQUAL.html').read_text())
        def check():
            assert not errors,errors
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        check()
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/aqual/view-{width}.png',full_page=True)
        assert 'Opposite signs' in p.inner_text('#test')
        assert '0.541381' in p.inner_text('#vote')
        p.select_option('#time','1')
        assert 'Same sign' in p.inner_text('#test')
        p.select_option('#drive','4')
        assert '0.666667' in p.inner_text('#vote')
        p.select_option('#mode','monopole')
        assert '0.0429950' in p.inner_text('#flux')
        p.select_option('#mode','dipole')
        p.locator('#radius').fill('56')
        assert '0.0523060' in p.inner_text('#read')
        for key in ('induced1','cubic','fixed'):
            p.select_option('#mode',key)
            assert 'NaN' not in p.inner_text('#read')
            check()
        p.click('#reset')
        assert '0.0059201' in p.inner_text('#read')
        check()
        p.close()
    b.close()
print('PASS offline AQUAL experiment, radius, snapshots, drive and narrow displays')
