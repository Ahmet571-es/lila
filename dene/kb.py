# kasaba oyunlarını oynatır: kb.py <oyun> <WxH> <hata> <seviye> [cek]
from ek import *
import sys
ad=sys.argv[1]; w,h=(int(x) for x in sys.argv[2].split('x')); hata=float(sys.argv[3]); sv=float(sys.argv[4]); cek=len(sys.argv)>5; PT=8300+hash((ad,w,h))%600
sunucu(PT)
BOT='''window.LOG=[];Ses.acik=false;Ses._o=Ses.soyle;Ses.soyle=function(t,o){if(t&&!VERI.ses[t])LOG.push('SESYOK '+t);return Ses._o.call(Ses,t,o);};window._bk=window.bekle;
window.DRM=()=>{const n=document.querySelector('.not');const p=document.querySelector('.panel');return (n&&!n.classList.contains('kapa')?'N':'-')+(p&&p.querySelector('.tpsi')?'T'+((p.querySelector('.sekme .secik')||{}).textContent||''):'')+(p&&p.querySelector('.odul')?'O':'')+(p&&p.querySelector('.sec:not(.kapali)')?'S'+(p.querySelector('.res')?'r':''):'')+(document.querySelector('.uyari')?'U':'')+(document.querySelector('.yersec,.sht .nokta')?'Y':'')+(p&&p.querySelector('.ctas')?'C':'')+(document.querySelector('.ucb')?'B':'')+(document.querySelector('.oyna2')?'P':'')+(document.querySelector('.odlila')?'L':'')};window.GOR=new Set();window.KBB=(hata,hiz)=>{const V=e=>e&&e.isConnected&&e.offsetParent!==null;const tik=()=>{try{if(window.DUR||(!window.SERBEST&&document.querySelector('.galas')))return setTimeout(tik,60);if(window.CEK){const y=DRM();if(!GOR.has(y)&&GOR.size<16){GOR.add(y);window.DUR=1;return setTimeout(tik,60);}}const D=window.DRK;
 for(const q of document.querySelectorAll('.panel .buyuk')){const g=q.querySelector('.dol');if(g&&q.disabled){q.disabled=false;}}
 document.querySelectorAll('.sec.kapali').forEach(x=>{if(!x._z){x._z=1;}});
 const p=document.querySelector('.panel');if(p){const im=p.textContent.slice(0,40)+(document.querySelector('.not .notic')||{}).textContent;if(im!==window._im){window._im=im;setTimeout(()=>{if(!p.isConnected)return;const q=p.scrollHeight-p.clientHeight;if(q>6&&getComputedStyle(p).overflowY!=='visible')LOG.push('PANELTASMA '+q);const r=p.getBoundingClientRect();if(r.bottom>innerHeight+3)LOG.push('PANELDISARI '+Math.round(r.bottom-innerHeight));for(const e of p.querySelectorAll('.se,.tpsi,.sekme button,.buyuk'))if(e.scrollWidth>e.clientWidth+4&&!e.querySelector('.mk-b,.mk-e'))LOG.push('GENIS '+e.className+' '+e.textContent.slice(0,40)+' '+e.scrollWidth+'>'+e.clientWidth);const n=document.querySelector('.not:not(.kapa) .notic');if(n&&n.scrollHeight>n.clientHeight+4)LOG.push('NOTKAYAR '+(n.scrollHeight-n.clientHeight)+' punto '+n.style.fontSize+' '+n.textContent.slice(0,30));},380);}}
 let c=D&&D.coz&&D.coz();if(Math.random()<hata&&p){const l=[...p.querySelectorAll('.sec:not(.kapali) .se,.tpsi .se')].filter(V);if(l.length){c=l[Math.floor(Math.random()*l.length)];const z=[...document.querySelectorAll('.nokta')].filter(V);if(z.length&&Math.random()<.5)c=z[Math.floor(Math.random()*z.length)];}}
 if(c&&c.isConnected){window.SAY=(window.SAY||0)+1;c.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));c.click();}
}catch(e){LOG.push('BOTHATA '+e.message);}setTimeout(tik,hiz);};tik();};0'''
with sync_playwright() as p:
    k=dict(v=1,basladi=True,mod='kb',us={},ayar=dict(ses=True),kb=dict(basladi=True,sv={ad:sv},gor=[]),gor=dict(kb_hos=3))
    if ad=='sandik': k['kb']['sandik']=1
    b,pg=ac(p,w,h,1,'http://127.0.0.1:%d/index.html'%PT,k); pg.click('.dev'); pg.wait_for_timeout(500); pg.evaluate(BOT)
    if ad=='harita':
        pg.wait_for_timeout(900); pg.screenshot(path='/tmp/k_harita_%d.png'%w); print(pg.evaluate("[...document.querySelectorAll('.ust>*')].map(e=>Math.round(e.getBoundingClientRect().right))"),pg.hatalar[:5]); b.close(); sys.exit()
    pg.evaluate("window.DRK=null"); pg.evaluate("a=>{a==='sandik'?Kasaba.sandik():Kasaba.gir(a)}",ad); pg.evaluate("window.CEK=%s;window.SERBEST=%s"%("true" if cek else "false","true" if os.environ.get("SERBEST") else "false")); pg.evaluate("KBB(%s,%d)"%(hata,60 if not cek else 90)); t0=time.time(); n=0; gor=set(); bit=False
    while time.time()-t0<260:
        pg.wait_for_timeout(60 if cek else 500)
        if cek and pg.evaluate("window.DUR==1"):
            pg.wait_for_timeout(700); pg.screenshot(path='/tmp/k_%s_%d_%02d.png'%(ad,w,n)); n+=1; pg.evaluate("window.DUR=0")
        if pg.evaluate("!!document.querySelector('.galas')||(!!document.querySelector('.ksb')&&%s)"%('true' if ad=='sandik' else 'false')): bit=True
        if bit and not os.environ.get('SERBEST'): pg.wait_for_timeout(700); break
        if os.environ.get('SERBEST') and time.time()-t0>150: break
    if cek: pg.screenshot(path='/tmp/k_%s_%d_son.png'%(ad,w))
    if not bit: pg.screenshot(path='/tmp/k_takildi_%s.png'%ad)
    L=pg.evaluate("LOG"); ht=[x for x in pg.hatalar if '.bin' not in x and '404 (File' not in x]
    print(ad,sys.argv[2],'BITTI' if bit else 'BITMEDI',round(time.time()-t0),'sn tik',pg.evaluate("window.SAY"),'kel',pg.evaluate("S.kb.kel"),'inci',pg.evaluate('S.inci'),'sandik',pg.evaluate('S.kb.sandik'),'sv',pg.evaluate("S.kb.sv"),'JS',ht[:4]); 
    from collections import Counter
    sy=Counter(x for x in L if x.startswith('SESYOK')); print('  sesyok',len(sy)); 
    for x in sorted(set(x for x in L if not x.startswith('SESYOK')))[:14]: print('  ',x[:150])
    b.close()
