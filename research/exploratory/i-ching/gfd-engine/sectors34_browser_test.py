from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1350,350):
        p=b.new_page(viewport={'width':width,'height':925})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Sectors.html').read_text())
        assert not errors,errors
        assert p.inner_text('#hits')=='400 / 400'
        assert p.inner_text('#title')=='Winding −1'
        assert p.locator('#tile option').count()==21
        assert '0.0000300' in p.inner_text('#rows')
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/sector34/view{width}.png',full_page=True)
        for mode,hits in [('plus',400),('minus',400),('zero',0),('single',356),('dual',357)]:
            p.select_option('#mode',mode)
            assert p.inner_text('#hits')==f'{hits} / 400'
            with p.expect_download() as dl:
                p.click('#csv')
            assert dl.value.path().read_bytes()==Path(f'data34/{mode}.csv').read_bytes()
        p.select_option('#mode','zero')
        p.select_option('#count','5')
        assert p.locator('#neighbors strong').all_text_contents()==['0','0','229','229','229']
        p.select_option('#g','0')
        p.select_option('#count','5')
        p.select_option('#sample','1')
        p.select_option('#size','17')
        p.select_option('#family','phase')
        assert 'Equal phase' in p.inner_text('#rows')
        assert p.inner_text('#rate')=='1.0000'
        p.click('#play')
        p.wait_for_function('document.querySelector("#slider").value>50')
        p.click('#play')
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        p.goto('about:blank')
        p.set_content(Path('Hadamard-Field-Lab.html').read_text())
        p.wait_for_function('engine.time>0')
        p.click('#play')
        before=p.evaluate('engine.snapshot()')
        p.click('#research')
        assert p.evaluate('researchDialog.scrollWidth<=researchDialog.clientWidth+1')
        p.click('#openSectors')
        assert p.frame_locator('#axialFrame').locator('#hits').inner_text()=='400 / 400'
        p.click('#closeAxial')
        p.click('#expClose')
        assert before==p.evaluate('engine.snapshot()') and not errors,errors
        p.close()
        print('PASS sector lab and session isolation',width,flush=True)
    b.close()
