"""Offline UI test on the actual bundle. Compare exports with the Node runner."""
import json, os, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
    b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    p=b.new_page(viewport={'width':1380,'height':865})
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_default_timeout(30000)
    p.set_content(Path('Hadamard-Field-Lab.html').read_text())
    p.wait_for_function('engine.time>0')
    p.click('#play')
    state=p.evaluate('engine.snapshot()')
    p.click('#research')
    assert p.locator('#expTracks button').count()==35
    def check():
        p.wait_for_function("!document.getElementById('expCSV').disabled || document.getElementById('expStatus').textContent.includes('failed')")
        assert 'failed' not in p.inner_text('#expStatus'),p.inner_text('#expStatus')
        assert p.locator('#expStats strong').count()==3
        assert p.evaluate("[...document.querySelectorAll('#expLegend output')].every(o=>o.textContent && o.parentNode.scrollWidth<=o.parentNode.clientWidth+1)")
        assert p.evaluate("document.getElementById('researchDialog').scrollWidth<=document.getElementById('researchDialog').clientWidth+1")
    check()
    entries=p.evaluate('Experiments.list()')
    for item in entries:
        track,n=item['id'],item['index']
        if n==0:p.click(f'[data-track="{track}"]')
        else:p.select_option('#expOptions',str(n))
        check()
        assert p.inner_text('#expStatus').startswith('Yang Hui' if track=='register' else 'Saved' if item['source']!='solver' else 'Independent')
        if track=='register':
            assert p.input_value('#expCursor')=='4'
            assert 'Word 123' in p.inner_text('#hexTile')
            for i in range(6):p.locator('#hexLines button').nth(i).click()
            assert p.input_value('#expCursor')=='2'
            assert 'Word 210' in p.inner_text('#hexTile')
            assert p.locator('#oddGrid .marked').count()==4
            for i in range(6):p.locator('#hexLines button').nth(i).click()
        if track in ('field29','determinant','transmission','hourglass','dressing','square','relay','retention','records','timing','persistent','geometry','collective','range','source','selection','action','native','octa','folded','memory','register','circulation','effective','realization','quotient') and n==0 and os.getenv('CAPTURE'):
            p.mouse.move(1,1)
            p.screenshot(path='/tmp/gfd-'+track+'.png')
        if track=='gravity' and n==1 and os.getenv('CAPTURE'):
            p.mouse.move(1,1)
            p.screenshot(path='/tmp/gfd-research.png')
        p.focus('#expCursor')
        p.keyboard.press('Home')
        assert p.input_value('#expCursor')=='0'
        if n==0 or (track,n)==('gravity',1):
            with p.expect_download() as dl:p.click('#expJSON')
            data=json.loads(dl.value.path().read_text())
            assert data['id']==track and data['index']==n
            assert len(data['x'])==p.locator('#expRows tr').count()-1
            if track in ('field29','determinant','transmission','hourglass','dressing','square','relay','retention','records','timing','persistent','geometry','collective','range','source','selection','action','native','octa','effective','memory','mass') or (track,n)==('gravity',1):
                ref=json.loads(subprocess.check_output(['node','experiments.js',track,str(n)]))
                for s,t in zip(data['series'],ref['series'],strict=True):
                    assert max(abs(i-j) for i,j in zip(s['values'],t['values'],strict=True))<1e-8
                with p.expect_download() as dl:p.click('#expCSV')
                assert len(dl.value.path().read_text().splitlines())==1+len(data['x'])
    p.click('[data-track="field29"]')
    p.select_option('#expOptions','-1')
    check()
    with p.expect_download() as dl:p.click('#expJSON')
    current=json.loads(dl.value.path().read_text())
    assert current['snapshot']==state
    r=current['closure']
    assert abs(sum(r['grades'])-r['speed']**2)<1e-10 and len(r['local'])==264
    p.click('[data-track="realization"]')
    p.select_option('#expOptions','-1')
    check()
    assert p.inner_text('#basisTotal')=='264 total'
    with p.expect_download() as dl:p.click('#expJSON')
    session=json.loads(dl.value.path().read_text())
    assert session['snapshot']==state and session['diagnostics']['dimensions']==[258,264,264]
    p.click('[data-track="gravity"]')
    p.select_option('#expOptions','3')
    p.click('[data-track="spin"]')
    check()
    p.set_viewport_size({'width':390,'height':815})
    p.click('[data-track="effective"]')
    check()
    assert p.inner_text('#basisTotal')=='132 total'
    p.click('[data-track="register"]')
    check()
    p.click('#expRun')
    check()
    p.click('#expMore summary')
    check()
    if os.getenv('CAPTURE'):p.screenshot(path='/tmp/gfd-exp-mobile.png')
    p.keyboard.press('Escape')
    p.wait_for_selector('#researchDialog',state='hidden')
    assert state==p.evaluate('engine.snapshot()')
    p.set_viewport_size({'width':1380,'height':865})
    p.click('#research')
    p.click('[data-track="circulation"]')
    check()
    p.click('#expReplay')
    p.wait_for_function("engine.time===1 && engine.config.seed==='hidden'")
    assert p.input_value('#seed')=='hidden'
    assert abs(p.evaluate('engine.ring(0,1,0)')-.1)<1e-12
    p.select_option('#cells','2')
    p.click('#files')
    p.click('#one')
    p.wait_for_function("engine.time===1 && engine.config.count===2")
    assert p.evaluate('engine.measure().cells[1]')>1e-5
    p.click('#research')
    p.click('[data-track="folded"]')
    check()
    p.select_option('#expOptions','3')
    check()
    p.click('#expReplay')
    p.wait_for_function("engine.time===1 && engine.config.seed==='helix'")
    assert p.input_value('#seed')=='helix'
    assert abs(p.evaluate('engine.measure().cells[1]')-.002600264067)<1e-10
    p.click('#research')
    p.click('[data-track="folded"]')
    check()
    p.select_option('#expOptions','5')
    check()
    assert '0.999496' in p.inner_text('#expStats')
    p.click('#expReplay')
    p.wait_for_function("engine.time===1 && engine.config.count===5")
    assert p.input_value('#labelkappa input')=='0.025'
    p.click('#research')
    p.click('[data-track="octa"]')
    check()
    p.click('#expReplay')
    p.wait_for_function("engine.time===1 && engine.config.seed==='bbp'")
    assert p.input_value('#seed')=='bbp'
    assert abs(p.evaluate('CoreLab.sample(engine,1/9) - (4*Math.cos(1)+Math.SQRT2*(Math.cos(4)-1))'))<1e-9
    p.click('#research')
    p.click('[data-track="native"]')
    check()
    p.select_option('#expOptions','3')
    check()
    assert '332 / 332' in p.inner_text('#expStats')
    p.select_option('#expOptions','0')
    check()
    p.click('#expReplay')
    p.wait_for_function("engine.time===1 && engine.config.seed==='tile'")
    assert abs(p.evaluate('NativeFlow.projection(engine).power/engine.reference.norm')-1/24)<1e-12
    p.click('#research')
    p.click('[data-track="selection"]')
    check()
    p.click('#expReplay')
    p.wait_for_function("engine.time===7.6 && engine.config.seed==='tile102'")
    assert p.evaluate('Selection.readLoop(engine).positive')==12
    p.select_option('#seed','whirl')
    assert p.evaluate('Selection.readLoop(engine).winding')==1
    assert not errors,errors
    b.close()
    print('PASS offline browser, all',len(entries),'cases, JSON/CSV, cursor, cancellation, mobile layout and session isolation')
