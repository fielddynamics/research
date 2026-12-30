"""Exercise both layouts of the offline Study 19 viewer."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Records.html').read_text())
        def check():
            assert not errors,errors
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        check()
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/records/view-{width}.png',full_page=True)
        assert p.locator('.risk').count()==2
        assert 'All 8' in p.inner_text('#result')
        assert '2403.86' in p.inner_text('#bars')
        assert '6.200' in p.inner_text('#junction')
        p.select_option('#size','83')
        assert '6.400' in p.inner_text('#junction')
        p.select_option('#noise','.01')
        assert 'below threshold' in p.inner_text('#junctionNote')
        p.click('#reset')
        assert p.locator('.risk').count()==21
        p.click('#jump')
        assert p.input_value('#time')=='11'
        p.locator('#words button').nth(3).click()
        assert '1860.27' in p.inner_text('#bars')
        p.select_option('#length','2')
        assert p.locator('#words button:enabled').count()==4
        p.select_option('#frames','3')
        assert p.input_value('#time')=='12'
        p.locator('#error').fill('20')
        p.click('#jump')
        assert p.input_value('#time')=='18'
        p.click('#play')
        p.wait_for_function('document.querySelector("#time").value>18')
        p.click('#play')
        p.locator('#time').fill('120')
        with p.expect_download() as dl:p.click('#csv')
        rows=dl.value.path().read_text().splitlines()
        assert len(rows)==122 and rows[-1].startswith('2,3,0.02,3,')
        check()
        p.close()
        print('PASS record controls, labels, CSV and layout',width)
    b.close()
