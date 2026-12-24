from ek import *
sunucu(8401); U='http://127.0.0.1:8401/index.html'
with sync_playwright() as p:
    # ses çözme + eksik
    b,pg=ac(p,390,844,1,U,dict(v=1,bol=3,adim=0,basladi=True,d={},us={},ayar=dict(ses=True))); pg.click('.dev'); pg.wait_for_timeout(1500)
    print('ses',pg.evaluate("""async()=>{const K=Object.keys(VERI.ses);let n=0,k=[],t=0;for(let i=0;i<K.length;i+=23){const b=await Ses.al(K[i]);if(!b||b.duration<.08)k.push(K[i]);else t+=b.duration;n++;}return [K.length,n,k,t.toFixed(1),Ses.ctx.state];}"""))
    print('akis',pg.evaluate("""async()=>{const a=performance.now();const r=await Ses.soyle('#a');const b=performance.now();const r2=await Ses.soyle('Bismillahirrahmanirrahim.');return [r,Math.round(b-a),r2,Math.round(performance.now()-b)];}"""))
    # yedek
    print('yedek',pg.evaluate("""async()=>{S.inci=77;S.us.anne={k:3,t:0,y:1,d:4};const kod=btoa(unescape(encodeURIComponent(JSON.stringify(S))));S.inci=1;Buyuk.ac();const t=document.querySelector('textarea');t.value=kod;[...document.querySelectorAll('button')].find(x=>x.textContent==='Kodu yükle').click();return [S.inci,S.us.anne.k,kod.length];}"""))
    print('hata',pg.hatalar); b.close()
    # seviye testi: hep doğru ve %40 yanlış
    for h in (0,.4,.9):
        b,pg=ac(p,390,844,1,U,dict(v=1,bol=1,adim=0,basladi=False,d={},us={},ayar=dict(ses=True))); pg.click('.dev'); pg.wait_for_timeout(300); pg.evaluate("Ses.acik=false"); pg.add_script_tag(path='bot.js'); pg.evaluate("Uyg.test();BOT({hata:%s,hiz:25,sonrakiyok:true})"%h); 
        for _ in range(200):
            pg.wait_for_timeout(400)
            if pg.evaluate("S.basladi"): break
        pg.wait_for_timeout(500); print('test hata',h,'-> bolum',pg.evaluate("S.bol"),pg.evaluate("Object.keys(S.harf).length"),[x for x in pg.hatalar][:3]); b.close()
    # yarıda bırakıp dönme
    b,pg=ac(p,390,844,1,U,dict(v=1,bol=6,adim=4,basladi=True,d=dict(elb='e_mavi',sac='s_ikiorgu',ort='o_mavi',renk='kahve'),us={},harf={c:1 for c in 'anetilokurımüsöydz'},ayar=dict(ses=True))); pg.click('.dev'); pg.wait_for_timeout(300); pg.evaluate("Ses.acik=false"); pg.click('.oyna'); pg.wait_for_timeout(1500); print('devam',pg.evaluate("[document.querySelectorAll('.ilerle .ok').length,document.querySelector('.panel .yon span')?.textContent]")); pg.screenshot(path='/tmp/devam.png'); print(pg.hatalar); b.close()
