# bir bölümü baştan sona oynatır, görev türü başına bir ekran görüntüsü alır
from ek import *
import sys,re
n=int(sys.argv[1]); w,h=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '390x844').split('x')); hata=float(sys.argv[3]) if len(sys.argv)>3 else 0; cek=len(sys.argv)>4
sunucu(8100+n)
with sync_playwright() as p:
    k=dict(v=1,mod='bol',bol=n,adim=0,basladi=True,d={},us={},ayar=dict(ses=True)); 
    b,pg=ac(p,w,h,1,'http://127.0.0.1:%d/index.html'%(8100+n),k); pg.click('.dev'); pg.wait_for_timeout(400); pg.evaluate("Ses.acik=false"); pg.add_script_tag(path='bot.js'); pg.click('.oyna'); pg.evaluate("BOT({hata:%s,hiz:25,sonrakiyok:true,fotoBekle:%s})"%(hata,'true' if cek else 'false'))
    t0=time.time(); gor={}; 
    while time.time()-t0<420:
        pg.wait_for_timeout(120 if cek else 400)
        if cek:
            y=pg.evaluate("(document.querySelector('.panel .yon span')||{}).textContent||(document.querySelector('.panel .istk')?'istek':'')||(document.querySelector('.panel .sayfa')?'sayfa':'')")
            if y and y not in gor and len(gor)<40:
                pg.evaluate("window.DUR=1"); pg.wait_for_timeout(700); gor[y]='/tmp/g%d_%02d.png'%(n,len(gor)); pg.screenshot(path=gor[y]); pg.evaluate("window.DUR=0")
        if pg.evaluate("window.BOLUMBITTI||0"): pg.wait_for_timeout(1500); break
    if cek: pg.screenshot(path='/tmp/g%d_son.png'%n)
    L=pg.evaluate("LOG"); ht=[x for x in pg.hatalar if '.bin' not in x and '404 (File' not in x]
    print(n,'bitti' if pg.evaluate("window.BOLUMBITTI||0") else 'BITMEDI',round(time.time()-t0),'soru',len([x for x in L if '|' in x and 'TASMA' not in x and 'GENIS' not in x]),'inci',pg.evaluate("S.inci"),'JS',ht[:4]); 
    for x in sorted(set(x for x in L if x.startswith(('TASMA','GENIS','BOTH','SESYOK')))): print('  ',x[:170])
    if not pg.evaluate("window.BOLUMBITTI||0"): print(L[-3:]); pg.screenshot(path='/tmp/takildi%d.png'%n)
    if cek: print(list(gor))
    b.close()
