"""In-memory UI smoke test of the offline bundle. Requires Chromium and Playwright."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import csv,os,tempfile,subprocess
with sync_playwright() as w, tempfile.TemporaryDirectory() as folder:
    b=w.chromium.launch(executable_path=os.environ.get('CHROMIUM','/usr/bin/chromium'))
    p=b.new_page(viewport={'width':1380,'height':865},device_scale_factor=1)
    errors=[]
    p.on('pageerror',lambda e:errors.append(e))
    p.set_default_timeout(6500)
    p.set_content(Path('Hadamard-Field-Lab.html').read_text())
    p.wait_for_function("engine.time>.38")
    p.click('#play')
    assert p.inner_text('#status')=='Paused'
    p.wait_for_timeout(90)
    if os.getenv('CAPTURE'):p.screenshot(path='/tmp/GFD-Field-Lab.png')
    assert p.evaluate("engine.length===264 && config.interface==='resolved' && engine.interfaces[0].length===49")
    p.click('button[data-view="interface"]')
    p.wait_for_function("!dirty && view.view==='interface'")
    if os.getenv('CAPTURE'):p.screenshot(path='/tmp/gfd-weights.png')
    p.click('#flows')
    p.wait_for_function("quantity==='current' && !dirty")
    p.click('#files')
    with p.expect_download() as dl:p.click('#matrixCSV')
    matrix=Path(folder)/'matrix.csv'
    dl.value.save_as(matrix)
    with matrix.open() as f: links=list(csv.DictReader(f))
    assert len(links)==256 and sum(float(r['weight'])>0 for r in links)==49
    assert abs(sum(float(r['current']) for r in links)-p.evaluate('m.flux[0]'))<1e-12
    p.click('#close')
    p.wait_for_function('!dirty')
    x,y=p.evaluate('''() => {
      for(let x=100;x<850;x+=5)for(let y=120;y<480;y+=5){
        const t=InterfaceView.pick(x,y)
        if(t&&t.weight>.6)return [x,y]
      }
    }''')
    p.locator('#view').click(position={'x':x,'y':y},modifiers=['Shift'])
    assert p.input_value('#selectedCell')=='1'
    p.click('#tab1')
    p.click('button[data-view="orbit"]')
    # Scrub, restore, then step from an actual historical sample.
    p.wait_for_function('!dirty')
    latest=p.evaluate('engine.snapshot()')
    p.locator('#chart').press('Home')
    assert p.evaluate('engine.time')==0
    p.click('#latest')
    assert p.evaluate('engine.snapshot()')==latest
    p.locator('#chart').press('Home')
    p.click('#step')
    assert p.evaluate('Math.abs(engine.time-1/120)<1e-12 && points.length===2')
    p.click('#files')
    p.click('#one')
    p.wait_for_function('targetTime===null && !dirty')
    assert p.evaluate('Math.abs(m.cells[1]-.10626)<1e-5')
    if os.getenv('CAPTURE'):p.screenshot(path='/tmp/gfd-transfer.png')
    p.select_option('#kernel','uniform')
    p.click('#files')
    p.click('#one')
    p.wait_for_function('targetTime===null && !dirty')
    assert p.evaluate('Math.abs(m.cells[1]-.01622)<1e-5')
    p.select_option('#port','3')
    p.click('#step')
    assert p.evaluate("engine.cells.bonds[0][2]===3 && config.interface==='uniform' && m.cells[1]<1e-8")
    p.select_option('#kernel','resolved')
    p.click('#step')
    assert p.evaluate('m.cells[1]>1e-5')
    p.click('#benchmarks')
    assert p.locator('#benchResults .fail').count()==0
    assert p.locator('#benchResults .bench').count()==10
    if os.getenv('CAPTURE'):p.screenshot(path='/tmp/gfd-checks.png')
    p.locator('#benchResults button').nth(4).click()
    p.wait_for_function('targetTime===null && !dirty',timeout=20000)
    assert p.input_value('#traceType')=='sign'
    assert p.evaluate('Math.abs(m.signed/m.norm*100 - 8.24845314)<1e-6 && Math.abs(engine.ring(0,1,0))<1e-9')
    assert p.evaluate('points[0].time>=6.929 && points.length>100')
    p.click('#benchmarks')
    p.locator('#benchResults button').nth(5).click()
    p.wait_for_function('targetTime===null && !dirty')
    assert p.input_value('#traceType')=='loops'
    assert p.evaluate('engine.ring(0,1,0)')<0
    p.click('#files')
    with p.expect_download() as dl:p.click('#csv')
    trace=Path(folder)/'trace.csv'
    dl.value.save_as(trace)
    lines=trace.read_text().splitlines()
    assert 'B_TIME_loop' in lines[0] and len(lines)>1 and len(lines[0].split(','))==len(lines[1].split(','))
    # Cross-runtime comparison on the same single 0.01 step and initial state.
    cli = subprocess.check_output(['node','simulate.js','experiment.json'],text=True).splitlines()
    assert lines[0]==cli[0]
    for web,headless in zip(list(csv.reader(lines))[-1],next(csv.reader(cli[2:]))):
        assert abs(float(web)-float(headless))<1e-12,(web,headless)
    p.click('#close')
    p.select_option('#traceType','power')
    p.locator('[data-control=phase] input').check()
    p.click('button[data-view="walsh"]')
    p.click('#passes button[data-k="1"]')
    p.wait_for_function("view.sweeps===1 && view.hits.length===128")
    p.click('button[data-view="face"]')
    p.wait_for_function("view.view==='face' && !dirty")
    x,y=p.evaluate('view.hits[70][1]')
    p.locator('#view').click(position={'x':x,'y':y})
    assert p.input_value('#probe')=='70'
    p.click('#localize')
    p.click('#kick')
    assert p.evaluate('engine.y[70]')==1
    p.click('#tab1')
    p.select_option('#mode','return')
    p.click('#files')
    p.click('#pi')
    p.wait_for_function('targetTime===null && engine.time>3')
    assert abs(p.evaluate('engine.x[7]')+.5)<1e-11
    p.click('#files')
    with p.expect_download() as dl:p.click('#save')
    snapshot=Path(folder)/'snapshot.json'
    dl.value.save_as(snapshot)
    p.click('#close')
    p.select_option('#mode','fine')
    p.select_option('#cells','5')
    p.locator('#layers input').first.check()
    p.click('#step')
    p.wait_for_function('view.layers.separate && view.hits.length>600')
    if os.getenv('CAPTURE'):p.screenshot(path='/tmp/multi2.png')
    p.select_option('#cells','17')
    p.locator('[data-control=current] input').check()
    p.click('#step')
    p.wait_for_function('engine.length===2244 && !dirty')
    p.select_option('#traceType','flux')
    p.click('#tab2')
    p.select_option('#selectedCell','16')
    p.select_option('#probe','131')
    p.wait_for_function('!dirty && view.probe===2243')
    p.click('#tab1')
    p.click('#files')
    p.locator('#import').set_input_files(snapshot)
    p.wait_for_function("engine.stride===15 && !document.getElementById('dialog').open")
    assert abs(p.evaluate('engine.x[7]')+.5)<1e-11
    p.set_viewport_size({'width':390,'height':844})
    p.select_option('#mode','fine')
    p.select_option('#seed','opposite')
    if not p.locator('#extra').evaluate('el=>el.open'):p.click('summary')
    p.locator('#labelg input').press('ArrowRight')
    assert p.evaluate('config.g')==.05
    p.click('#step')
    assert p.evaluate('document.documentElement.scrollWidth')==390
    p.wait_for_function('!dirty')
    if os.getenv('CAPTURE'):
        p.evaluate('window.scrollTo(0,0)')
        p.screenshot(path='/tmp/gfd-compact.png')
    p.click('button[data-view="face"]')
    p.wait_for_function('!dirty && view.hits.length===128')
    x,y=p.evaluate('view.hits[70][1]')
    p.locator('#view').click(position={'x':x,'y':y})
    assert p.input_value('#probe')=='70'
    p.wait_for_function("document.querySelector('#observables').innerText.includes('011 / 101')")
    p.click('#tab1')
    p.select_option('#cells','2')
    p.click('button[data-view="interface"]')
    p.wait_for_function("view.view==='interface' && !dirty && !!InterfaceView.pick(188,225)")
    assert p.evaluate('document.documentElement.scrollWidth')==390
    if os.getenv('CAPTURE'):
        p.evaluate('window.scrollTo(0,0)')
        p.screenshot(path='/tmp/gfd-mobile-interface.png')
    p.click('#benchmarks')
    p.locator('#benchResults button').last.click()
    p.wait_for_function('targetTime===null && !dirty')
    assert p.input_value('#traceType')=='receiverB'
    assert p.evaluate('engine.config.port===1 && m.cells[1]>0 && Math.abs(engine.ring(1,1,3))>1e-7')
    p.click('#help')
    p.click('#close')
    assert not errors,errors
    b.close()
    print('Desktop, mobile, views, intervention, rewind, ten benchmarks, interface maps, weight/current export, CSV vs CLI, landmark, lattice and state round-trip passed')
