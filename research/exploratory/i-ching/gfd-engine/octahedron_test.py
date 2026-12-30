"""Exercise both layouts of the standalone notebook."""
from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    p=b.new_page(viewport={'width':1260,'height':920})
    errors=[]
    p.on('pageerror', lambda err: errors.append(str(err)))
    p.set_content(Path('GFD-Octahedron.html').read_text())
    assert p.inner_text('#digits')=='49F1C09B075372C9',p.inner_text('#digits')
    for width in [1260,390]:
        p.set_viewport_size({'width':width,'height':920})
        p.evaluate('scrollTo(0,0)')
        if os.getenv('CAPTURE'):p.screenshot(path=f'/tmp/core-{width}.png',full_page=True)
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        p.click('#left')
        assert '2 + 4i' in p.inner_text('#pole')
        p.click('#right')
        assert 'cancels' in p.inner_text('#pole')
        assert '0.707107' in p.inner_text('#timing')
        p.select_option('#ratio','3')
        p.click('#measure')
        assert '0.652414' in p.inner_text('#timing')
        p.select_option('#ratio','4')
        p.select_option('#contact','1')
        p.click('#measure')
        assert '0.712139' in p.inner_text('#timing')
        p.select_option('#contact','0')
        p.click('#measure')
        assert '0.00184171' in p.inner_text('#peak')
        p.select_option('#ports','010')
        assert 'below' in p.inner_text('#peak')
        p.select_option('#ports','102')
        assert '0.00184171' in p.inner_text('#peak')
        p.select_option('#link','uniform')
        assert 'below' in p.inner_text('#peak')
        p.select_option('#link','resolved')
        p.select_option('#ports','012')
        p.fill('#skip','0')
        p.click('#extract button')
        assert p.inner_text('#digits')=='243F6A8885A308D3'
        p.click('#early')
        assert 'Step 42 ' in p.inner_text('#counts')
        p.click('#before')
        assert '63/64' in p.inner_text('#counts')
        p.click('#last')
        assert '64/64' in p.inner_text('#counts')
        assert p.locator('#matrix .signed').count()==24
        assert not errors,errors
    b.close()
    print('PASS notebook desktop and mobile, both paths, contact, ratio, digits, 332-step walk')
