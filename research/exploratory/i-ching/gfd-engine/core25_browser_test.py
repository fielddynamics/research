"""Test all offline controls and the measured values in the plots."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390,340):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Hourglass.html').read_text())
        assert p.inner_text('#key')=='Opposite signs'
        assert '0.50090' in p.inner_text('#numbers')
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/core25/view-{width}.png',full_page=True)
        for i in range(5):
            p.locator('#tabs button').nth(i).click()
            for j in range(p.locator('#mode option').count()):
                p.select_option('#mode',str(j))
                assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
                assert p.evaluate("!!document.querySelector('polyline') && !document.querySelector('svg').innerHTML.includes('NaN')")
                assert 'undefined' not in p.inner_text('main')
                assert p.locator('#numbers b').count() in (2,3,4)
                if i==3: assert p.inner_text('#key')=='Opposite signs'
        p.click('#play')
        p.wait_for_function("document.getElementById('time').value<95")
        p.click('#reset')
        assert p.inner_text('#stamp')=='t 12'
        p.select_option('#freq','30')
        assert p.locator('#direct').get_attribute('marker-start')=='url(#a)'
        assert not errors,errors
        p.close()
        print('Passed playback and controls at',width)
    b.close()
