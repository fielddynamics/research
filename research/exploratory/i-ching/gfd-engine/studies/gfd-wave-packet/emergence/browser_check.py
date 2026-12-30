from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as w:
    browser=w.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    p=browser.new_page(viewport={'width':1080,'height':850})
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(5000)
    p.set_content(Path(__file__).with_name('wave-packet.html').read_text())
    assert p.inner_text('#actual')=='9.1847' and p.inner_text('#error')=='0.034%'
    if os.getenv('CAPTURE'):p.screenshot(path='/tmp/gfd-wave.png')
    p.select_option('#law','1')
    assert p.inner_text('#actual')=='8.9118'
    p.select_option('#motion','0.18')
    p.select_option('#sigma','4')
    assert p.inner_text('#center')=='11.2246'
    p.click('#play')
    p.wait_for_function("document.querySelector('#time').value>1 && document.querySelector('#time').value<100")
    p.click('#play')
    p.set_viewport_size({'width':390,'height':844})
    p.locator('summary').first.click()
    assert p.evaluate('document.documentElement.scrollWidth')==390
    assert p.locator('#rays tr').count()==7
    assert not errors,errors
    browser.close()
    print('PASS packet readouts, law, width, carrier, replay and mobile layout')
