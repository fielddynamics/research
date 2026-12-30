"""Standalone collective closure and six-line controls on desktop and mobile."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390):
        errors=[]
        p=b.new_page(viewport={'width':width,'height':1000})
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Collective.html').read_text())
        assert not errors,errors
        assert p.locator('#atlas button').count()==64
        assert p.locator('#atlas .hit').count()==6
        assert '0.59407' in p.inner_text('#maskStats')
        assert '0.10025' in p.inner_text('#readout')
        assert '6.89e-4' in p.inner_text('#phaseStats')
        if os.getenv('CAPTURE'):p.screenshot(path=f'/tmp/gfd-collective-{width}.png')
        p.click('#power')
        assert '9.9606' in p.inner_text('#readout')
        p.select_option('#axis','1,0,0')
        p.locator('#Q').press('End')
        assert p.inner_text('#q')=='12'
        assert '0.12805' in p.inner_text('#readout')
        with p.expect_download() as dl:p.click('#csv')
        csv=dl.value.path().read_text().splitlines()
        assert len(csv)==26 and csv[1].startswith('power,12,1_0_0,')
        p.locator('#atlas button').first.click()
        assert '0.59407' not in p.inner_text('#maskStats')
        for j in (1,2,3,5):p.locator('#lines button').nth(j).click()
        assert '0.59407' in p.inner_text('#maskStats')
        p.click('#balanced')
        assert '6.89e-4' not in p.inner_text('#phaseStats')
        p.click('#optimal')
        assert '6.89e-4' in p.inner_text('#phaseStats')
        p.select_option('#width','4')
        for item in p.locator('summary').all(): item.click()
        assert p.locator('#stable tr').count()==9 and p.locator('#units tr').count()==6
        assert p.evaluate('document.body.scrollWidth<=innerWidth')
        assert not errors,errors
        p.close()
    print('PASS desktop/mobile, power and phase responses, CSV, TIME masks, phase presets, band and gain tables')
