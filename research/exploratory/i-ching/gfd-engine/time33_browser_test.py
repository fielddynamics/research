from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1350,350):
        p=b.new_page(viewport={'width':width,'height':910})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-TIME-Lab.html').read_text())
        assert not errors,errors
        assert p.inner_text('#hits')=='356 / 400'
        assert p.inner_text('#title')=='4 directed triangles'
        assert p.locator('#core path').count()==12
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/time33/view{width}.png',full_page=True)
        for mask,hits in [(15,356),(14,372),(1,272)]:
            p.select_option('#mask',str(mask))
            assert p.inner_text('#hits')==f'{hits} / 400'
            with p.expect_download() as dl:
                p.click('#csv')
            assert dl.value.path().read_bytes()==Path(f'data33/A012-mask{mask}.csv').read_bytes()
        p.select_option('#model','oct')
        assert p.inner_text('#hits')=='0 / 400'
        p.select_option('#g','0')
        assert p.inner_text('#result')=='Equal rates'
        p.select_option('#tile','7')
        p.select_option('#amp','1.125')
        p.click('#play')
        p.wait_for_function('document.querySelector("#slider").value>155')
        p.click('#play')
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        p.goto('about:blank')
        p.set_content(Path('Hadamard-Field-Lab.html').read_text())
        p.wait_for_function('engine.time>0')
        p.click('#play')
        before=p.evaluate('engine.snapshot()')
        p.click('#research')
        assert p.evaluate('researchDialog.scrollWidth<=researchDialog.clientWidth+1')
        p.click('#openTime')
        assert p.frame_locator('#axialFrame').locator('#hits').inner_text()=='356 / 400'
        p.click('#closeAxial')
        p.click('#expClose')
        assert before==p.evaluate('engine.snapshot()') and not errors,errors
        p.close()
        print('PASS TIME lab and session isolation',width,flush=True)
    b.close()
