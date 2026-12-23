import sys, json
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
import io
sys.path.insert(0,'/home/claude/g11/tools_ep112')
ARGS=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--hide-scrollbars","--force-color-profile=srgb","--disable-lcd-text","--font-render-hinting=none"]
times=[float(x) for x in sys.argv[2].split(',')]; out=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(args=ARGS); pg=b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=1)
    errs=[]; pg.on('pageerror',lambda e: errs.append(str(e))); pg.on('console',lambda m: m.type=='error' and errs.append(m.text))
    pg.goto('file:///home/claude/g11/ep112.html?render=1')
    try: pg.wait_for_function('window.__ready===true',timeout=90000)
    except Exception: print(errs[:5]); raise
    ims=[]
    for t in times:
        pg.evaluate('t=>window.seek(t)',t)
        ims.append((t,Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=85))).resize((360,640))))
    if errs: print(errs[:5])
    b.close()
for n in range(0,len(ims),8):
    g=ims[n:n+8]; sh=Image.new('RGB',(1440,1280))
    for i,(t,im) in enumerate(g):
        sh.paste(im,((i%4)*360,(i//4)*640)); ImageDraw.Draw(sh).text(((i%4)*360+6,(i//4)*640+6),f'{t}',fill=(255,255,255))
    sh.save(f'{out}_{n//8}.jpg',quality=85)
