import sys,time,json,threading,http.server,functools,os
from playwright.sync_api import sync_playwright
D=os.environ.get("KOK","/home/claude/lila/site")
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
def sunucu(port=8123):
    s=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=D)); threading.Thread(target=s.serve_forever,daemon=True).start(); return s
def ac(p,w=390,h=844,dpr=2,url='http://127.0.0.1:8123/index.html',kayit=None,mobil=True):
    b=p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required','--mute-audio']); c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=dpr,has_touch=mobil,locale='tr-TR'); pg=c.new_page(); pg.hatalar=[]
    pg.on('pageerror',lambda e: pg.hatalar.append('JS '+str(e)[:300])); pg.on('console',lambda m: pg.hatalar.append('C '+m.text[:200]) if m.type=='error' else None); pg.on('response',lambda r: pg.hatalar.append('%d %s'%(r.status,r.url)) if r.status>=400 else None)
    if kayit is not None: pg.add_init_script("if(!localStorage.getItem('lila-oku-1'))localStorage.setItem('lila-oku-1',%s)"%json.dumps(json.dumps(kayit)))
    pg.goto(url); pg.wait_for_timeout(700); return b,pg
