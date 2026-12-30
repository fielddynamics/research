"""Exercise the bundled Study 28 viewer offline."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390,340):
        p=b.new_page(viewport={'width':width,'height':990})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Determinant.html').read_text())
        assert not errors,errors
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/det28/view-{width}.png',full_page=True)
        assert 'Singer · 7' in p.inner_text('#title')
        assert p.locator('#bars button').count()==21
        for i in [14,4,20,0]:
            p.locator('#bars button').nth(i).click()
            assert ('saddle' in p.inner_text('#note'))==(i==14)
        p.click('#basis')
        assert 'Cosine' in p.inner_text('#title')
        assert p.evaluate("document.getElementById('metrics').textContent.includes(TeamData28.charge.cosine[0].fixedQ.toFixed(6))")
        for name in ['current','origin','fixedQ','projected']:
            p.select_option('#measure',name)
            assert 'NaN' not in p.inner_text('body')
        assert p.locator('nav button').count()==8
        for button in p.locator('nav button').all():
            button.click()
            assert button.get_attribute('aria-pressed')=='true'
            assert len(p.inner_text('#detail'))>90
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert not errors,errors
        p.close()
        print('PASS viewer',width)
    b.close()
