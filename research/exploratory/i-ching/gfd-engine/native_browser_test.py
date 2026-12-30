"""Exercise the actual standalone event and occupancy experiment in two layouts."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    for width in [1320,390]:
        p=b.new_page(viewport={'width':width,'height':900})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_default_timeout(16000)
        p.set_content(Path('GFD-Native-Clock.html').read_text())
        p.wait_for_selector('#trajectory')
        assert not errors,errors
        assert p.inner_text('#signedPeak')=='0.785398'
        assert p.inner_text('#totalPeak')=='0.443143'
        assert '332 of 332' in p.inner_text('#check')
        assert '1.51%' in p.inner_text('#score')
        assert '301' in p.inner_text('#reading')
        if os.getenv('CAPTURE'):p.screenshot(path=f'/tmp/native-{width}.png',full_page=True)
        for case,value in [('pulse','None'),('contact','0.787906'),('tileContact','0.777731'),('pair','0.783005'),('transfer','0.785398')]:
            p.select_option('#case',case)
            assert p.inner_text('#signedPeak')==value
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        p.focus('#event')
        p.keyboard.press('End')
        assert '8' in p.inner_text('#eventLabel')
        p.click('[data-n="332"]')
        assert '032' in p.inner_text('#reading')
        p.select_option('#launch','transfer')
        assert '1.46%' in p.inner_text('#score') and '116 times' in p.inner_text('#score')
        assert p.locator('#heat .peak').count()==24 and p.locator('#heat .target').count()==1
        p.click('#prev')
        p.click('#next')
        p.select_option('#launch','pulse')
        assert '1.49%' in p.inner_text('#score')
        assert not errors,errors
        p.close()
    b.close()
print('PASS standalone desktop and mobile, all launches, line differences, crossing and digit verification, occupancy maps')
