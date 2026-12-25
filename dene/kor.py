# okumayan çocuk: ekranda ne varsa rastgele dokunur
import sys; sys.path.insert(0,'/home/claude/lila/dene')
from ek import *
sunucu(8779)
KOR='''Ses.acik=false;window.TIK=0;const V=e=>e.isConnected&&e.offsetParent!==null&&!e.disabled&&getComputedStyle(e).pointerEvents!=='none';
window.KT=setInterval(()=>{if(document.querySelector('.galas')){window.GECTI=1;return;}const l=[...document.querySelectorAll('.panel button,.panel .se,.nokta,.ucb')].filter(x=>V(x)&&!x.closest('.kapali')&&!x.closest('.dondu')&&!x.classList.contains('git'));if(!l.length)return;const e=l[Math.floor(Math.random()*l.length)];TIK++;e.click();},%d);0'''
with sync_playwright() as p:
    for ad in sys.argv[2:]:
        k=dict(v=1,basladi=True,mod='kb',us={},ayar=dict(ses=True),kb=dict(basladi=True,sv={},gor=[]),gor=dict(kb_hos=3))
        b,pg=ac(p,390,844,1,'http://127.0.0.1:8779/index.html',k); pg.click('.dev'); pg.wait_for_timeout(300); pg.evaluate("Kasaba.gir('%s')"%ad); pg.evaluate(KOR%350); t0=time.time(); sn=int(sys.argv[1])
        while time.time()-t0<sn and not pg.evaluate("window.GECTI||0"): pg.wait_for_timeout(1000)
        print(ad,'GECTI' if pg.evaluate("window.GECTI||0") else 'gecemedi',round(time.time()-t0),'sn, dokunma',pg.evaluate("TIK"),'basamak',pg.evaluate("document.querySelectorAll('.ilerle .ok').length+'/'+document.querySelectorAll('.ilerle i').length"),'inci',pg.evaluate("S.inci"),'JS',[x for x in pg.hatalar if 'JS' in x][:2],flush=True); b.close()
