"""Offline study controls, desktop and mobile."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    p=b.new_page(viewport={'width':1360,'height':940})
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(10000)
    p.set_content(Path('GFD-Action.html').read_text())
    def check(fragment):
        assert fragment in p.inner_text('#stats'),p.inner_text('#stats')
        assert p.evaluate('document.body.scrollWidth <= innerWidth')
        assert not errors,errors
    def slide(id,value):
        p.locator('#'+id).evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',value)
    for width in (1360,390):
        p.set_viewport_size({'width':width,'height':940})
        p.locator('nav button').nth(0).click()
        slide('g',0)
        check('3.1415927')
        assert p.locator('#grid [role=button]').count()==64
        if os.getenv('CAPTURE'):p.screenshot(path=f'/tmp/gfd-action-{width}.png',full_page=True)
        slide('g',1)
        check('3.1438395')
        p.locator('nav button').nth(1).click()
        check('-55.10367')
        p.locator('nav button').nth(2).click()
        slide('p',10)
        check('1.8849556')
        p.locator('nav button').nth(3).click()
        p.select_option('#weights',index=0)
        slide('x',100)
        check('1456')
        assert p.locator('#grid .edge').count()==3
        slide('x',55)
        check('4153')
        p.select_option('#weights',index=1)
        check('Tie × 6')
        assert p.locator('#grid .edge').count()==18
    b.close()
print('PASS offline exchange, energy, efficiency, route ties and responsive layout')
