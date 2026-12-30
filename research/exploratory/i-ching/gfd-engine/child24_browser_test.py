"""Offline playback, all 21 launches and six experiments, wide and narrow."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390,340):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Children.html').read_text())
        def check():
            assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
            assert not errors,errors
            assert 'NaN' not in p.inner_text('main')
        check()
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/child/view-{width}.png',full_page=True)
        assert p.locator('#mode option').count()==21
        for i in range(21):
            p.select_option('#mode', str(i))
            check()
            if i==6:
                assert '2.06%' in p.inner_text('#caption')
                assert p.inner_text('#net')=='-0.000511'
        p.click('#play')
        p.wait_for_function("document.getElementById('time').value>166")
        p.click('#reset')
        assert p.inner_text('#readout')=='t 8.25'
        for i in range(6):
            p.locator('#tabs button').nth(i).click()
            check()
            if i==4:
                for j in range(3):
                    p.locator('#axis button').nth(j).click()
                    assert p.locator('.hit').count()==4
                    assert p.locator('.hit b').first.inner_text()=='0'+str(j+1)
            else:
                assert p.locator('#detail tbody tr').count()>=3
        p.close()
        print('Passed',width,'px')
    b.close()
