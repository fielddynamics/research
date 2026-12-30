"""Exercise both layouts of the offline Study 22 viewer."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390,340):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Square.html').read_text())
        def check():
            assert not errors,errors
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        check()
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/emit/view-{width}.png',full_page=True)
        assert '−1' in p.text_content('#loop')
        assert p.inner_text('#score')=='16 of 16 correct'
        p.click('#reflect')
        assert p.inner_text('#word')=='0010' and '+1' in p.text_content('#loop')
        p.click('#early')
        assert p.inner_text('#stamp')=='Time 2.00'
        assert '+1' in p.text_content('#loop')
        p.select_option('#mode','offset')
        assert '16 of 16' not in p.inner_text('#score')
        p.locator('#atlas button').nth(5).click()
        assert '0101' in p.inner_text('#probe')
        p.click('#peak')
        for mode in ('linear','large','offset','native'):
            p.select_option('#mode',mode)
            assert '16 of 16' in p.inner_text('#score')
        assert '3.60' in p.inner_text('#cuts') and '1.96071' in p.inner_text('#pulse')
        with p.expect_download() as dl:p.click('#csv')
        rows=dl.value.path().read_text().splitlines()
        assert len(rows)==3857 and rows[-1].startswith('native,12,1111,')
        p.locator('#time').fill('0')
        p.click('#play')
        p.wait_for_function('document.querySelector("#time").value>0')
        p.click('#play')
        p.click('#reset')
        check()
        p.close()
    b.close()
print('PASS controls, orientation, timing, clocks, export and narrow layouts')
