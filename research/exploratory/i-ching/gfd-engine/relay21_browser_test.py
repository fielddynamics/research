"""Exercise both layouts of the offline Study 21 viewer."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390,340):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Relay.html').read_text())
        def check():
            assert not errors,errors
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        check()
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/relay/view-{width}.png',full_page=True)
        assert p.inner_text('#score')=='16 of 16 correct'
        assert '0.035167' in p.text_content('#wheel')
        assert p.inner_text('#turns')=='Winding +3'
        p.click('#reverse')
        assert p.inner_text('#turns')=='Winding -3'
        assert '-0.035167' in p.text_content('#wheel')
        assert p.inner_text('#decision')=='Even'
        p.locator('#atlas button').nth(7).click()
        assert p.inner_text('#decision')=='Odd'
        p.select_option('#phase','phase')
        assert '16 of 16' not in p.inner_text('#score')
        p.select_option('#chamber','A')
        with p.expect_download() as dl:p.click('#csv')
        rows=dl.value.path().read_text().splitlines()
        assert len(rows)==3857 and rows[0].endswith('A_edge_11')
        assert rows[-1].startswith('phase,1111,12,')
        p.click('#direct')
        assert p.input_value('#phase')=='native'
        p.locator('#time').fill('0')
        assert p.inner_text('#score')=='8 of 16 correct'
        p.click('#play')
        p.wait_for_function('document.querySelector("#time").value>1')
        p.click('#play')
        p.click('#reset')
        assert p.inner_text('#word')=='0011'
        check()
        p.close()
    b.close()
print('PASS relay presets, CSV, phase, parity, currents, playback and mobile layout')
