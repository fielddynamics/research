from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1350,350):
        p=b.new_page(viewport={'width':width,'height':925})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Triad.html').read_text())
        assert not errors,errors
        assert p.inner_text('#hits')=='227 / 400 circuit samples'
        assert p.inner_text('#time')=='t = 5.90'
        assert p.inner_text('#length')=='21 directed edges'
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/tri35/view{width}.png',full_page=True)
        assert '0.170846' in p.inner_text('#partner')
        assert '0.826822' in p.inner_text('#signed')
        p.locator('#poleTime').fill('0')
        assert '0.000000' in p.inner_text('#partner')
        assert '101 nonzero entries · rank 8' in p.inner_text('#rank')
        p.select_option('#mix','0')
        assert '21 nonzero entries · rank 21' in p.inner_text('#rank')
        assert 'symmetric hopping -1' in p.inner_text('#interfere')
        assert '-12.13 ppm' in p.inner_text('#prediction')
        p.select_option('#copies','21')
        assert '23473.86 ppm' in p.inner_text('#prediction')
        p.click('#match')
        assert '1.0000000' == p.inner_text('#isotropy')
        assert '1.338049e-45' in p.inner_text('#volume')
        p.locator('#coupling').fill('0.5')
        assert '1.338049e-45' not in p.inner_text('#volume')
        assert p.inner_text('#ratio')=='17 / 13'
        for g,count in [('1',227),('0',220)]:
            p.select_option('#g',g)
            assert p.inner_text('#hits')==f'{count} / 400 circuit samples'
            with p.expect_download() as dl:
                p.click('#csv')
            assert dl.value.path().read_bytes()==Path(f'data35/contact{g}.csv').read_bytes()
        assert '1.00000 / 1.00000' in p.inner_text('#readings')
        p.select_option('#active','0')
        assert p.inner_text('#hits')=='0 / 400 circuit samples'
        p.select_option('#tile','9')
        p.select_option('#active','7')
        p.select_option('#g','1')
        assert p.inner_text('#hits')=='227 / 400 circuit samples'
        p.select_option('#size','17')
        assert '1.953' in p.inner_text('#values')
        p.click('#peak')
        p.click('#play')
        p.wait_for_function('document.querySelector("#slider").value>300')
        p.click('#play')
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        p.goto('about:blank')
        p.set_content(Path('Hadamard-Field-Lab.html').read_text())
        p.wait_for_function('engine.time>0')
        p.click('#play')
        before=p.evaluate('engine.snapshot()')
        p.click('#research')
        assert p.evaluate('researchDialog.scrollWidth<=researchDialog.clientWidth+1')
        p.click('#openTriad')
        assert p.frame_locator('#axialFrame').locator('#hits').inner_text()=='227 / 400 circuit samples'
        p.click('#closeAxial')
        p.click('#expClose')
        assert before==p.evaluate('engine.snapshot()') and not errors,errors
        p.close()
        print('PASS triad lab and session isolation',width,flush=True)
    b.close()
