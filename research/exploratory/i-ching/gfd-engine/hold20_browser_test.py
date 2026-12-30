"""Exercise both layouts of the offline Study 20 viewer."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Retention.html').read_text())
        def check():
            assert not errors,errors
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        check()
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/hold/view-{width}.png',full_page=True)
        assert 'Ambiguous' in p.inner_text('#answer')
        assert '3.00' in p.inner_text('#window')
        p.select_option('#mode','pair')
        assert 'All messages' in p.inner_text('#answer')
        p.select_option('#layer','face')
        p.locator('#error').fill('50')
        assert 'Ambiguous' in p.inner_text('#answer')
        p.select_option('#size','3')
        p.locator('#span').fill('0')
        assert '100.0%' in p.inner_text('#long')
        p.locator('#round').fill('0')
        assert '0.7446' in p.inner_text('#budget')
        p.click('#reset')
        p.click('#play')
        p.wait_for_function('document.querySelector("#time").value>0')
        p.click('#play')
        p.locator('#time').fill('160')
        assert '8.00' in p.inner_text('#now')
        assert '4 of 4' in p.inner_text('#mirror')
        p.select_option('#phase','3')
        assert '2 of 4' in p.inner_text('#mirror')
        p.click('summary')
        assert '0.0654' in p.inner_text('#survive')
        p.select_option('#delay','8')
        assert '-519.28' in p.inner_text('#probes')
        with p.expect_download() as dl:p.click('#csv')
        rows=dl.value.path().read_text().splitlines()
        assert len(rows)==162 and rows[-1].startswith('pair,41,face,0.1,8,')
        check()
        print('PASS retention controls, CSV, layout',width)
        p.close()
    b.close()
