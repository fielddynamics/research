from pathlib import Path
from playwright.sync_api import sync_playwright
import os

with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1350,350):
        p=b.new_page(viewport={'width':width,'height':925})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Cuo-Zong.html').read_text())
        assert not errors,errors
        assert p.inner_text('#r')=='61.09%'
        assert p.inner_text('#hits').startswith('0 / 400')
        assert p.locator('#gates button').count()==21
        assert 'Zong → 231' in p.inner_text('#result')
        if os.getenv('CAPTURE'):
            p.screenshot(path=f'../scratch/classic36/view{width}.png',full_page=True)
        for key in ['C','Z']:
            p.click('#'+key)
            assert p.input_value('#tile')!='6'
            p.click('#'+key)
            assert p.input_value('#tile')=='6'
        p.locator('#gates button').filter(has_text='111').click()
        assert '8/9' in p.inner_text('#result')
        p.select_option('#port','0')
        assert p.inner_text('#r')=='0.00%'
        p.select_option('#port','1')
        for name,g,n in [('signed',1,0),('symmetric',1,0),('triple',1,229),('triple',0,222)]:
            if p.input_value('#seed')!=name:p.select_option('#seed',name)
            if not g:p.select_option('#contact','0')
            assert p.inner_text('#hits').startswith(f'{n} / 400')
            with p.expect_download() as dl:p.click('#csv')
            assert dl.value.path().read_bytes()==Path(f'data36/{name}{g}.csv').read_bytes()
        p.click('#play')
        p.wait_for_function('document.getElementById("index").value>102')
        p.click('#play')
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        p.goto('about:blank')
        p.set_content(Path('Hadamard-Field-Lab.html').read_text())
        p.wait_for_function('engine.time>0')
        p.click('#play')
        before=p.evaluate('engine.snapshot()')
        p.click('#research')
        assert p.evaluate('researchDialog.scrollWidth<=researchDialog.clientWidth+1')
        p.click('#openClassic')
        assert p.frame_locator('#axialFrame').locator('#r').inner_text()=='61.09%'
        p.click('#closeAxial')
        p.click('#expClose')
        assert before==p.evaluate('engine.snapshot()') and not errors,errors
        p.close()
        print('PASS classical lab and session isolation',width,flush=True)
    b.close()
