from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1350,390,340):
        tab=b.new_page(viewport=dict(width=width,height=930))
        errors=[]
        tab.on('pageerror',lambda e:errors.append(str(e)))
        tab.set_content(Path('GFD-Octal-Walk.html').read_text())
        assert not errors,errors
        assert '99 / 332' in tab.inner_text('#step')
        assert 'Water → Wind'==tab.inner_text('#move')
        assert tab.inner_text('#actual').startswith('Actual -')
        if os.getenv('CAPTURE'):
            tab.screenshot(path=f'../scratch/pi32/view{width}.png',full_page=True)
        tab.select_option('#read','frozen')
        assert tab.inner_text('#actual').split()[-1]==tab.inner_text('#memory').split()[-1]
        tab.locator('#jumps button').last.click()
        assert 'Wind → Water'==tab.inner_text('#move')
        assert tab.locator('.hit,.pos,.neg').count()==64
        assert tab.locator('.pos,.neg').count()==24
        for name in ('reverse','shortest','pi'):
            tab.select_option('#route',name)
            with tab.expect_download() as dl:
                tab.click('#csv')
            assert dl.value.path().read_bytes()==Path('scan32/'+name+'.csv').read_bytes()
            assert tab.evaluate('document.documentElement.scrollWidth<=innerWidth')
        tab.click('#play')
        tab.wait_for_function("document.getElementById('slider').value>99")
        tab.click('#play')
        assert not errors,errors
        print('PASS',width,flush=True)
        tab.close()
    b.close()
