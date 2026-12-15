import json,sys,os
from playwright.sync_api import sync_playwright
d=sys.argv[1];tl=json.load(open(f'{d}/timeline.json'));N=round(tl['total']*30)
ts=[float(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None
os.makedirs(f'{d}/frames',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=br.new_page(viewport={'width':1080,'height':1920})
    pg.goto(f'file://{d}/ov.html');pg.wait_for_timeout(800)
    if ts:
        for t in ts: pg.evaluate(f'seek({t})');pg.wait_for_timeout(50);pg.screenshot(path=f'{d}/test_{t}.png',omit_background=True)
    else:
        st=2 if os.path.exists(f'{d}/ovfps15') else 1
        for j,i in enumerate(range(0,N,st)): pg.evaluate(f'seek({i/30:.4f})');pg.screenshot(path=f'{d}/frames/{j:05d}.png',omit_background=True)
    br.close()
