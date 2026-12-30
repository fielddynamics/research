from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1380,350):
        p=b.new_page(viewport={'width':width,'height':900})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('Hadamard-Field-Lab.html').read_text())
        assert not errors,errors
        p.wait_for_function('engine.time>0')
        p.click('#play')
        before=p.evaluate('engine.snapshot()')
        p.click('#research')
        assert p.evaluate('researchDialog.scrollWidth<=researchDialog.clientWidth+1')
        p.click('#openAxial')
        a=p.frame_locator('#axialFrame')
        a.locator('#pair').click()
        assert abs(float(a.locator('#values b').last.inner_text())-.00009207)<1e-8
        p.click('#closeAxial')
        p.click('#expClose')
        assert before==p.evaluate('engine.snapshot()') and not errors,errors
        p.close()
        print('PASS embedded lab and session isolation',width,flush=True)
    b.close()
