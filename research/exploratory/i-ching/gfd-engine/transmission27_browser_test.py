"""Exercise the bundled Study 27 viewer offline."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390,340):
        p=b.new_page(viewport={'width':width,'height':990})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Transmission.html').read_text())
        assert not errors,errors
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/trans27/view-{width}.png',full_page=True)
        assert '82.48%' in p.inner_text('#metrics')
        p.focus('#tick')
        p.keyboard.press('End')
        assert p.inner_text('#time')=='4.0000'
        p.click('#reset')
        assert p.inner_text('#time')=='1.0000'
        p.click('#overlay')
        p.focus('#map')
        old=p.inner_text('#pick')
        p.keyboard.press('ArrowRight')
        assert old!=p.inner_text('#pick')
        assert p.locator('nav button').count()==7
        for button in p.locator('nav button').all():
            button.click()
            assert button.get_attribute('aria-pressed')=='true'
            assert len(p.inner_text('#detail'))>90
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert not errors,errors
        p.close()
        print('PASS viewer',width)
    b.close()
