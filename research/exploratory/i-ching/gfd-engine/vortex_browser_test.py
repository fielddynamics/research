"""Offline motion, state readouts and two independent probe phases."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    p=b.new_page()
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(25000)
    def slide(name,n):
        p.locator('#'+name).evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',n)
    for w in [1370,390]:
        p.goto('about:blank')
        p.set_viewport_size({'width':w,'height':940})
        p.set_content(Path('GFD-Vortex.html').read_text())
        p.wait_for_function('Number(document.getElementById("tv").textContent)>.05')
        assert p.inner_text('#wind')=='+1' and p.inner_text('#current')=='0.13029'
        if os.getenv('CAPTURE'):p.screenshot(path=f'/tmp/gfd-vortex-{w}.png')
        p.click('#play')
        for seed,wind,count in [('reverseWhirl','-1',0),('transfer','—',0),('tile230','+2',8),('tile102','+3',12)]:
            p.click(f'[data-seed="{seed}"]')
            assert p.inner_text('#wind')==wind and p.inner_text('#forward')==f'{count} / 12'
            assert p.evaluate('document.body.scrollWidth<=innerWidth')
        assert p.inner_text('#tv')=='7.600'
        p.click('#start')
        assert p.inner_text('#wind')=='—'
        p.click('#event')
        assert p.inner_text('#wind')=='+3'
        p.click('#play')
        p.wait_for_function('Number(document.getElementById("tv").textContent)>7.61')
        p.click('#play')
        slide('p',10)
        assert '0.360000' in p.inner_text('#meter')
        slide('amp',65)
        assert 'grow' in p.inner_text('#curv')
        assert '0.195082' in p.inner_text('#pole')
        p.select_option('#law','uniform')
        assert '0.195082' not in p.inner_text('#pole')
        if w>1000:
            p.click('#probe')
            p.wait_for_selector('#gt')
            assert '-0.008296' in p.inner_text('#trial') and '0.003142' in p.inner_text('#trial')
        assert not errors, errors
    b.close()
print('PASS desktop and phone, animation, current, winding, response and gravity controls')
