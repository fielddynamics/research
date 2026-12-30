"""Exercise the live six-case explorer plus current-state inspection in the main bundle."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390,340):
        page=browser.new_page(viewport={'width':width,'height':960})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.set_content(Path('GFD-Field-Closure.html').read_text())
        assert not errors,errors
        if os.getenv('CAPTURE'):
            page.screenshot(path=f'../scratch/close29/view-{width}.png',full_page=True)
        assert '1.0000' in page.inner_text('#metrics')
        page.focus('#tick')
        page.keyboard.press('End')
        assert '9.4248' in page.inner_text('#t')
        page.click('#play')
        page.wait_for_function("parseInt(document.querySelector('#tick').value)<96")
        page.click('#play')
        for i,b in enumerate(page.locator('#runs button').all()):
            b.click()
            assert b.get_attribute('aria-pressed')=='true'
            assert ('stationary' in page.text_content('#kind'))==(i in (1,2,5))
            assert 'NaN' not in page.inner_text('#metrics')
        assert page.locator('#tests button').count()==6
        for b in page.locator('#tests button').all():
            b.click()
            assert b.get_attribute('aria-pressed')=='true' and len(page.inner_text('#detail'))>80
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert not errors,errors
        page.close()
        print('PASS live closure view',width,flush=True)
    page=browser.new_page(viewport={'width':1380,'height':865})
    page.set_content(Path('Hadamard-Field-Lab.html').read_text())
    page.wait_for_function('engine.time>0')
    page.click('#play')
    page.click('#research')
    for i in [*range(8),-1]:
        page.select_option('#expOptions',str(i))
        page.wait_for_function("!document.getElementById('expCSV').disabled")
        assert page.inner_text('#expStatus').startswith('Independent')
        if i==1:
            with page.expect_download() as dl:
                page.click('#expJSON')
            import json
            r=json.loads(dl.value.path().read_text())
            assert r['series'][0]['values'][r['x'].index(.5)]<1e-12
    browser.close()
    print('PASS final Field Lab track and exact amplitude sample')
