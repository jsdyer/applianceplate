"""Check the built site at a project path, with external requests intercepted."""
import os, json, threading, tempfile, shutil
from functools import partial
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
slug=json.loads((root/'tool.json').read_text())['id']
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree(root/'dist',Path(tmp)/slug)
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=tmp))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    base=f'http://127.0.0.1:{server.server_port}/{slug}/'
    (root/'browser-checks').mkdir(exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH") or None)
        for width in (1280,320):
            page=browser.new_page(viewport=dict(width=width,height=900))
            errors=[]
            page.on('pageerror',lambda exc:errors.append(str(exc)))
            page.route('**/assets/tool-metrics.js',lambda r:r.fulfill(body='',content_type='text/javascript'))
            page.goto(base)
            page.wait_for_selector('#verdict h3')
            assert '111.50' in page.inner_text('#verdict')
            assert 'appliance=4005825' in page.locator('#models a').last.get_attribute('href')
            page.fill('#extra','300')
            assert 'A costs' in page.inner_text('#verdict')
            page.goto(page.locator('#share').evaluate('a=>a.href'))
            page.reload()
            page.wait_for_selector('#verdict h3')
            assert page.input_value('#extra')=='300'
            page.fill('#qa','no-such-fridge')
            assert page.is_hidden('#results')
            page.click('#reset')
            page.fill('#qb','LB12C2000Z')
            assert page.input_value('#b')=='4005825'
            page.fill('#years','0')
            assert page.is_hidden('#timeline')
            page.click('#reset')
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            page.goto(base+'?region=ns#compare=2359704')
            page.wait_for_selector('#origin-note')
            assert page.input_value('#a')=='2359704' and page.input_value('#extra')=='0'
            assert page.get_attribute('#bill-pair','href')=='/tariffbench/?region=ns#first=2359704&second='+page.input_value('#b')
            page.goto(base+'?region=mb#compare=2359704&compare=4005825')
            page.wait_for_selector('#missing')
            assert page.is_hidden('#results') and not page.get_attribute('#bill-pair','href')
            page.click('#reset')
            page.wait_for_selector('#verdict h3')
            assert not errors,errors
            page.screenshot(path=root/'browser-checks'/f'{width}.png',full_page=True)
            page.close()
        browser.close()
    server.shutdown()
print('Desktop and phone checks passed')
