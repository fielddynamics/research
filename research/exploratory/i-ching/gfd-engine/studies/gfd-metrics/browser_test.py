from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    t=b.new_page(viewport=dict(width=1100,height=900))
    errs=[]
    t.on('pageerror',lambda e:errs.append(str(e)))
    t.set_content(Path(__file__).with_name('GFD-Metrics.html').read_text())
    t.set_default_timeout(4000)
    assert '3.5128%' in t.inner_text('#summary'),(errs,t.inner_text('#summary'))
    assert '1.351%' in t.inner_text('#bound')
    if os.getenv('CAPTURE'):t.screenshot(path='/tmp/gfd-metrics.png')
    t.select_option('#pick','1')
    assert '0.087198' in t.inner_text('#summary')
    t.locator('#purity').press('End')
    assert 'overlap' in t.inner_text('#bound')
    t.set_viewport_size(dict(width=390,height=844))
    for i in [1,2,0]:
        t.locator('nav button').nth(i).click()
        assert t.evaluate('document.documentElement.scrollWidth')<=390
        if i==1:
            assert '9.1935' in t.inner_text('#summary')
            t.select_option('#pick','origin')
            assert '8.3856' in t.inner_text('#summary')
        if i==2:
            t.select_option('#pick','y')
            assert '0.01207' in t.inner_text('#summary')
    assert not errs,errs
    b.close()
    print('PASS offline desktop and compact layout, transfer calculations, packet and crossing readings')
