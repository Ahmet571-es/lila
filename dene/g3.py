from ek import *
w,h=(int(x) for x in (sys.argv[1] if len(sys.argv)>1 else '390x844').split('x')); sunucu(8301); A=sys.argv[2] if len(sys.argv)>2 else 'x'
alb=[dict(n=n,d=d,t=0) for n,d in [(1,dict(elb='e_cicekli',sac='s_topuz',bas='t_papatya',el='h_lale',hay='p_kedi')),(2,dict(elb='e_pembe',ort='o_pembe',bas='t_gul',el='h_sepet',hay='p_tavsan')),(3,dict(elb='e_okul',ort='o_beyaz',el='h_okulcanta',hay='p_ordek')),(4,dict(elb='e_yesil',ort='o_yesil',bas='t_hasir',el='h_buyutec',hay='p_ceylan')),(12,dict(elb='e_kar',ort='o_mavi',bas='t_bere',el='h_ayi',hay='p_penguen')),(17,dict(elb='e_bindalli',sac='s_dalgali',bas='t_altin',omz='k_kelebek',el='h_fener',hay='p_kus')),(24,dict(elb='e_asci',ort='o_pembe',goz='g_kalp',el='h_kek',hay='p_kuzu')),(26,dict(elb='e_sari',ort='o_sari',bas='t_inci',goz='g_sari',el='h_semsiye',hay='p_kaplumbaga'))]]
import time as T; g=int((T.time()+3*3600)//86400)
k=dict(v=1,bol=13,adim=3,basladi=True,d={},son=alb[1]['d'],inci=215,album=alb,us={x:dict(k=3,t=0,y=0,d=4) for x in 'anne et at lale ok okul kutu elma kiraz deniz'.split()}|{x:dict(k=1,t=0,y=3,d=1) for x in 'kaplumbağa ağaç yağmur'.split()},harf={c:1 for c in 'anetilokurımüsöydzçbgcşphvğfj'},hiz=[[5,42]],gun={str(g-i):dict(sn=s,d=30,y=4) for i,s in enumerate([700,1100,0,900,1250,600,300])},ayar=dict(ses=True))
with sync_playwright() as p:
    b,pg=ac(p,w,h,1,'http://127.0.0.1:8301/index.html',k); S=lambda n: (pg.wait_for_timeout(700),pg.screenshot(path='/tmp/e%s_%s.png'%(A,n)))
    S('00giris'); pg.click('.dev'); pg.evaluate("Ses.acik=false"); S('01ev')
    pg.evaluate("Uyg.harita()"); S('02harita'); pg.evaluate("Uyg.dolap()"); S('03dolap'); pg.evaluate("Uyg.album()"); pg.wait_for_timeout(1500); S('04album'); pg.evaluate("document.querySelectorAll('.foto')[1].click()"); S('05foto')
    pg.evaluate("Uyg.ev();Buyuk.kapi()"); S('06kapi'); pg.evaluate("Uyg.ev();Buyuk.ac()"); S('07buyuk'); pg.evaluate("document.querySelector('.byk .kaydir').scrollTop=700"); S('08buyuk2')
    pg.evaluate("Uyg.tanisma()"); S('09tanisma'); pg.evaluate("Uyg.seviye()"); S('10seviye')
    pg.evaluate("(()=>{const x=new Bolum(VERI.bol[12],false);x.d=S.son;window.X=x;x.gala();})()"); pg.wait_for_timeout(1200); S('11gala'); pg.evaluate("X.hediye()"); S('12hediye'); pg.evaluate("document.querySelector('.hkutu').click()"); pg.wait_for_timeout(1300); S('13hediye2'); pg.evaluate("X.belge()"); S('14belge')
    pg.evaluate("(()=>{S.adim=0;const x=new Bolum(VERI.bol[12],false);x.oyna();})()"); pg.wait_for_timeout(600); S('15davet')
    print([x for x in pg.hatalar if '.bin' not in x][:5]); b.close()
