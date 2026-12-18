import asyncio, re, pathlib, sys, os
OUT=os.environ.get('SHOT_OUT','/home/claude/shots');os.makedirs(OUT,exist_ok=True)
from playwright.async_api import async_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent/'static'/'nuance'/'index.html'
FD=pathlib.Path(sys.argv[2] if len(sys.argv)>2 else '/home/claude/fonts/node_modules/@fontsource')
def css():
    out=[]
    for fam,ws in (('bangers',['400']),('noto-sans-kr',['500','700','900'])):
        for w in ws:
            c=(FD/fam/f'{w}.css').read_text()
            c=re.sub(r"url\(\./files/([^)]+)\)",lambda m:f"url(https://fonts.local/{fam}/{m.group(1)})",c)
            c=c.replace("'Bangers'","'Bangers'").replace("'Noto Sans KR'","'Noto Sans KR'")
            out.append(c)
    return '\n'.join(out)
CSS=css()
async def handle(route):
    u=route.request.url
    if u.startswith('https://site.test/'):
        return await route.fulfill(body=ROOT.read_text(),content_type='text/html')
    if 'fonts.googleapis.com' in u:
        return await route.fulfill(body=CSS,content_type='text/css')
    if u.startswith('https://fonts.local/'):
        fam,f=u.split('/')[-2:]
        return await route.fulfill(body=(FD/fam/'files'/f).read_bytes(),content_type='font/woff2')
    return await route.abort()
async def main(jobs):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for name,w,h,hashv,actions,target in jobs:
            pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=2)
            await pg.route('**/*',handle)
            await pg.goto('https://site.test/nuance/'+hashv)
            await pg.wait_for_timeout(800)
            for a in actions:
                await pg.evaluate(a)
                await pg.wait_for_timeout(400)
            await pg.wait_for_timeout(1500)
            out=f'{OUT}/{name}.png'
            if target.startswith('#') or target.startswith('.'):
                await pg.locator(target).first.screenshot(path=out)
            else:
                await pg.screenshot(path=out)
            await pg.close()
        await b.close()
import json
asyncio.run(main(json.load(open(sys.argv[1]))))
