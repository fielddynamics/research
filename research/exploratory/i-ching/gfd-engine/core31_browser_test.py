"""Offline monitor regression, including the paper calculation and axial state reload."""
import csv,json,os
from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM','/usr/bin/chromium'))
    for width in (1370,390,340):
        p=b.new_page(viewport={'width':width,'height':980})
        errors=[]
        p.on('pageerror',lambda e:errors.append(str(e)))
        p.set_content(Path('GFD-Core-Lab.html').read_text())
        assert not errors,errors
        p.wait_for_function("parseFloat(document.querySelector('#time').textContent.slice(4))>.02")
        p.click('#one')
        fields=lambda:p.locator('#values b').all_inner_texts()
        assert fields()[0]=='0.026164' and fields()[2]=='0.18159',fields()
        if os.getenv('CAPTURE'):
            p.mouse.move(1,1)
            p.screenshot(path=f'../scratch/core31/live-{width}.png',full_page=True)
        assert p.inner_text('#mass').startswith('9.100245')
        p.click('#frame')
        assert not p.inner_text('#mass').startswith('9.100245')
        p.click('#pair')
        assert abs(float(fields()[-1])-.00009207)<1e-8,fields()
        with p.expect_download() as dl:
            p.click('#save')
        rows=list(csv.DictReader(dl.value.path().read_text().splitlines()))
        assert len(rows)==101 and float(rows[-1]['receiverCycle'])>9e-5
        with p.expect_download() as dl:
            p.click('#state')
        file=dl.value.path()
        assert len(json.loads(file.read_text())['x'])==268
        p.click('#stationary')
        p.click('#one')
        assert fields()[8]=='≈ 0' and float(fields()[0])>.1,fields()
        p.set_input_files('#load',str(file))
        p.wait_for_function("document.querySelector('#description').textContent.includes('Resumed')")
        assert abs(float(fields()[-1])-.00009207)<1e-8
        for model in ('native','lift','corner','oct'):
            p.select_option('#model',model)
            p.click('#step')
            assert not p.inner_text('#mistake')
        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errors,errors
        p.close()
        print('PASS measurements, state reload, controls, Paper IV',width,flush=True)
    b.close()
