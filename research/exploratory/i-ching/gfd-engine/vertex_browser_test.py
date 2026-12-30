"""Offline vertex notebook interaction, including CSS checks at mobile width."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    p=b.new_page()
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(5000)
    for width in [1320,390]:
        p.set_viewport_size({'width':width,'height':890})
        p.goto('about:blank')
        p.set_content(Path('GFD-Vertex-Read.html').read_text())
        assert not errors,errors
        assert p.inner_text('#seen')=='2 / 64'
        if os.getenv('CAPTURE'):p.screenshot(path=f'/tmp/vertex-{width}.png',full_page=True)
        p.click('#back')
        assert '122' in p.inner_text('#record')
        p.click('#next')
        assert '301' in p.inner_text('#record')
        for step,cycles,lights in [(15,1,32),(270,12,32),(332,12,26)]:
            p.locator(f'[data-n="{step}"]').first.click()
            assert p.inner_text('#cycles')==str(cycles)
            assert p.inner_text('#lights')==f'{lights} / 32'
        for step,rank in [(156,1),(192,4),(208,4),(209,5),(332,5)]:
            p.locator(f'[data-n="{step}"]').first.click()
            assert p.inner_text('#rank')==f'{rank} / 5',p.inner_text('#rank')
        assert '032' in p.inner_text('#record')
        assert p.inner_text('#active')=='24 / 24'
        assert p.inner_text('#seen')=='64 / 64'
        p.click('#xor')
        assert p.inner_text('#rank')=='2 / 2'
        p.click('#add')
        for index,ratio in [(1,'5'),(2,'1'),(0,'-1')]:
            p.select_option('#mix',index=index)
            assert p.inner_text('#ratio')==ratio
            assert p.inner_text('#power')==str(int(ratio)**2)
            assert p.inner_text('#tap').split('·')[1].split()==list('400')+['-2','-1','-1','0','0']
        for mode,values in [('equal',[0]*8),('designed',[0,16,0,0,-8,-4,-4,0]),('natural',[0,21,1,5,-6,-16,-5,0])]:
            p.click('#'+mode)
            assert list(map(int,p.locator('#bars b').all_text_contents()))==values
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
        assert not errors,errors
    b.close()
print('PASS offline desktop and mobile, octal and XOR, column ranks, six-chain combinations, counts')
