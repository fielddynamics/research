"""Smoke test the standalone experiment, including physical checks and mobile layout."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as driver:
    browser = driver.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    page = browser.new_page(viewport={'width':1320,'height':990})
    errors = []
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.set_content(Path('GFD-Unification.html').read_text())
    assert not errors, errors
    assert page.locator('#register button').count()==64
    assert page.locator('.neg,.pos').count()==24
    assert '123' in page.inner_text('#read')
    assert page.inner_text('#actual')=='0.70711'
    if os.getenv('CAPTURE'):
        page.screenshot(path='/tmp/unification/desktop.png',full_page=True)
    page.click('#lines button:first-child')
    assert '323' in page.inner_text('#read')
    page.click('#register button')
    assert '000' in page.inner_text('#read')
    page.locator('#angle').fill('-47')
    assert page.evaluate('Math.max(...series.flatMap(r=>r.measured.map(v=>Math.abs(v-r.expected))))') < 1e-11
    page.click('#reset')
    page.select_option('#setup','uniform')
    assert page.evaluate('Math.max(...series.map(r=>r.parent))') < 1e-11
    page.select_option('#setup','resolved')
    assert abs(page.evaluate('Math.max(...series.slice(0,65).map(r=>r.parent))')-.0477144)<1e-4
    page.set_viewport_size({'width':390,'height':825})
    page.select_option('#loop',label='B3')
    page.locator('#time').fill('32')
    assert abs(float(page.inner_text('#actual'))-page.evaluate('series[32].measured[7]')) < 1e-5
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    if os.getenv('CAPTURE'):
        page.screenshot(path='/tmp/unification/mobile.png',full_page=True)
    assert not errors, errors
    browser.close()
    print('PASS standalone bridge, all 64 addresses present, angle, port, loop, time, mobile width')
