# Icerigi tek veri dosyasina derler ve denetler. Cikti: ../site/veri.json (ses haritasi haric) ve ../tts/metinler.json
import json,re,os,sys
from sozluk import *; import bol1,bol2,hikaye; from emir import E as EMIR; from arayuz import U; from emobul import kod
C='/home/claude/lila/cik/'
R={}; Kel={}; hata=[]
def rs(e):
    if e[0]=='@':
        if not os.path.exists(C+e[1:]+'.png'): hata.append('resim yok '+e)
        return e[1:]
    k=kod(e)
    if not k: hata.append('emoji yok '+e)
    return 'm_'+k
for i in range(1,11):
    L=[]
    for s in K[i].split('|'):
        w,e=s.rsplit(' ',1)
        if e=='~': continue
        L.append(w)
        if e!='-': R[w]=rs(e)
    Kel[i]=L
for s in EK.split('|'):
    w,e=s.rsplit(' ',1)
    if e!='-' and w not in R: R[w]=rs(e)
R['Can']='c_can'; R['nine']='c_nine'; R['baba']=rs('👨')
KISI={'Lila','Ela','Nil','Can'}
ITEM={ # yuva esyalari: kod -> (ad)
 'e_pembe':'pembe tüllü elbise','e_mavi':'yıldızlı mavi elbise','e_sari':'papatyalı sarı elbise','e_mor':'mor kadife elbise','e_yesil':'yapraklı yeşil elbise','e_kirmizi':'dantelli kırmızı elbise','e_kar':'beyaz kar elbisesi','e_turuncu':'turuncu güz elbisesi','e_okul':'lacivert okul elbisesi','e_yagmur':'sarı yağmurluk','e_pijama':'aylı mavi pijama','e_asci':'pembe önlüklü aşçı kıyafeti','e_doktor':'beyaz doktor önlüğü','e_uzay2':'uzay kıyafeti','e_bindalli':'bordo bindallı','e_spor':'yeşil spor kıyafeti','e_altin':'incili altın elbise','e_cicekli':'güllü krem elbise','e_gokkusagi':'gökkuşağı renkli elbise','e_palto':'kahverengi palto','e_gece':'fenerli gece elbisesi',
 'o_pembe':'pembe örtü','o_beyaz':'beyaz örtü','o_mavi':'mavi örtü','o_kirmizi':'kırmızı örtü','o_sari':'sarı örtü','o_yesil':'yeşil örtü','o_mor':'mor örtü','o_turuncu':'turuncu örtü','o_krem':'krem örtü','o_cicekli':'çiçekli örtü','o_sal':'dantelli lila şal','o_yildizli':'yıldızlı örtü',
 's_topuz':'tek topuz','s_ikiorgu':'iki örgü','s_dalgali':'uzun dalgalı saç','s_ikitopuz':'iki topuz','s_kivircik':'kıvırcık saç','s_tekorgu':'papatyalı örgü','s_kut':'kısa saç','s_atkuyrugu':'iki kuyruk',
 't_gul':'güllü taç','t_altin':'altın taç','t_gumus':'gümüş taç','t_papatya':'papatya tacı','t_hasir':'hasır şapka','t_bere':'ponponlu bere','t_inci':'inci taç',
 'g_kalp':'kalpli gözlük','g_sari':'yuvarlak sarı gözlük',
 'h_canta':'pembe çanta','h_okulcanta':'kırmızı okul çantası','h_sepet':'piknik sepeti','h_semsiye':'mor şemsiye','h_lale':'lale demeti','h_fener':'ışıklı fener','h_kitap':'yıldızlı kitap','h_hediye':'hediye kutusu','h_ucurtma':'renkli uçurtma','h_balon':'üç balon','h_kek':'çilekli pasta','h_seker':'kalpli şeker','h_ibrik':'sulama kabı','h_ayi':'oyuncak ayı','h_buyutec':'kırmızı büyüteç','h_duduk':'gümüş düdük','h_kupa':'altın kupa',
 'k_kelebek':'kelebek kanatları','k_melek':'beyaz kanatlar','k_pelerin':'kırmızı pelerin',
 'p_kedi':'yavru kedi','p_tavsan':'beyaz tavşan','p_kuzu':'yumuşak kuzu','p_ordek':'sarı ördek yavrusu','p_kirpi':'minik kirpi','p_ceylan':'benekli ceylan','p_kaplumbaga':'yeşil kaplumbağa','p_kus':'mavi muhabbet kuşu','p_penguen':'yavru penguen'}
YER='b_ev b_lale b_okul b_orman b_atolye b_deniz b_dogum b_pasta b_yagmur b_iftar b_kis b_ciftlik b_lunapark b_pazar b_spor b_kina b_bayram b_kutuphane b_ucurtma b_cami b_hastane b_gemi b_uzay b_gala b_oda b_harita'.split()
for y in YER:
    if not os.path.exists('/home/claude/lila/ham/%s.png'%y): hata.append('yer yok '+y)
def spec(s,nr=''):
    """'a>b:üst&c:alt' | 'a*3&b' | kelime | esya kodu"""
    s=s.strip()
    if s in ITEM or s=='n_kurdele': return
    m=re.match(r'^(.+?)>(.+?):(üst|alt|yan)(?:&(.+?):(üst|alt|yan))?$',s)
    ws=[m.group(1),m.group(2)]+([m.group(4)] if m.group(4) else []) if m else [re.sub(r'\*\d+$','',x) for x in s.split('&')]
    for w in ws:
        if w not in R: hata.append('hedef resmi yok: %s [%s] %s'%(w,s,nr))
TR=str.maketrans('Iİ','ıi'); low=lambda s:s.translate(TR).lower()
def harfd(t,izin): return [c for c in low(t) if c.isalpha() and c not in izin]
out=[]; izin=''
KATAD=['Harf Bahçesi','Kelime Köyü','Cümle Tepesi','Hikâye Ormanı','Yıldız Sarayı']
for n in range(1,41):
    b=dict((bol1.B.get(n) or bol2.B.get(n) or hikaye.B.get(n))); kat=1 if n<11 else 2 if n<19 else 3 if n<27 else 4 if n<35 else 5
    o=dict(n=n,kat=kat,ad=b['ad'],yer=b['yer'],ic=b['ic'],giris=b['giris'],elb=b.get('elb','').split(),el=b.get('el','').split())
    if o['yer'] not in YER: hata.append('yer '+o['yer'])
    for x in o['elb']+o['el']:
        if x not in ITEM: hata.append('esya '+x)
    if n<11:
        izin+=HARF[n-1]; o['harf']=list(HARF[n-1]); o['hece']=HECE[n].split(); o['kel']=Kel[n]
        for c in b['cum']:
            t=c[0]; 
            if n<=10:
                h=harfd(t.replace('Ali',''),izin)
                if h: hata.append('%d harf %s: %s'%(n,h,t))
    if 'cum' in b:
        o['cum']=[]
        for t,q,h,y in b['cum']:
            for s in [h]+y: spec(s,n)
            o['cum'].append([t,q or '',h,y])
    if 'benzer' in b:
        o['benzer']=[]
        for s in b['benzer']:
            w,y=s.split(':'); 
            if w not in R: hata.append('benzer resim '+w)
            o['benzer'].append([w,y.split()])
    if 'duy' in b: o['duy']=[s.split() for s in b['duy']]
    if 'kel' in b:
        ks=[]; t=b['kel'].split(); i=0
        while i<len(t):
            for u in (3,2,1):
                w=' '.join(t[i:i+u])
                if w in R: ks.append(w); i+=u; break
            else: hata.append('kel resim '+t[i]); i+=1
        o['kel']=ks
    if 'eylem' in b:
        o['eylem']=[]
        for s in b['eylem'].split('|'):
            w,e=s.rsplit(' ',1); R[w]=rs(e); o['eylem'].append(w)
    if 'esya' in b:
        o['esya']=b['esya'].split()
        for x in o['esya']:
            if x not in ITEM: hata.append('esya '+x)
    for a in ('bos','sir'):
        if a in b: o[a]=[list(x) if isinstance(x,tuple) else x.split('|') for x in b[a]]
    if 'bos' in b:
        for t,d,y in b['bos']:
            if t.count('___')!=1: hata.append('bosluk '+t)
    if 'so' in b: o['so']=[list(x) for x in b['so']]
    if 'dy' in b:
        o['dy']=[]
        for s,d,y in b['dy']: spec(s,n); o['dy'].append([s,d,y])
    if 'bil' in b:
        o['bil']=[]
        for t,d,y in b['bil']:
            for s in [d]+y: spec(s,n)
            o['bil'].append([t,d,y])
    if 'ist' in b:
        o['ist']=[]
        for yv,t,d,y in b['ist']:
            for x in [d]+y:
                if x not in ITEM: hata.append('ist '+x)
            o['ist'].append([yv,t,d,y])
    if n in EMIR:
        o['emir']=[]
        for t,d in EMIR[n]:
            ws=[]; q=d['r'].split(); i=0
            while i<len(q):
                w=' '.join(q[i:i+2])
                if w in R: ws.append(w); i+=2
                else: ws.append(q[i]); i+=1
            for w in ws+d.get('s',[])+d.get('k',[]):
                if w not in R: hata.append('emir resim '+w)
                if w not in ws: hata.append('emir ekranda yok '+w)
            o['emir'].append([t,d.get('s',[]),d.get('k',[]),ws])
    if 'say' in b:
        o['say']=[]
        for si,(r,t,s,d,y) in enumerate(b['say']):
            r=r.split(); sy=hikaye.SYF[n][si]
            if sy.strip('-') not in YER: hata.append('sayfa yeri '+sy)
            for x in r:
                if x!='lila' and not os.path.exists(C+x+'.png'): hata.append('say resim '+x)
            o['say'].append([r,t,s,d,y,sy])
        o['cl']=[]
        for x in o['say']:
            cl=[c.strip() for c in re.findall(r"[^.!?…]+[.!?…]+",x[1])]
            o['cl'].append([c for c in cl if 4<=len(c.split())<=8 and not re.search(r"['’:]",c)])
        o['son']=[list(x) for x in b['son']]; o['olay']=b['olay']
    out.append(o)
HARFS={h:[s.rsplit(' ',1)[0],rs(s.rsplit(' ',1)[1])] for h,s in SES.items()}
for h,(w,r) in HARFS.items(): HARFS[h][1]=R.setdefault(w,r)
V=dict(harf=HARFS,bol=out,resim=R,esya=ITEM,grup=[[x.replace('_',' ') for x in g.split()] for g in GRUP],renk=RENK,sayi=SAYI,kat=KATAD)
# ---- seslendirilecek metinler ve paketleri
P={}
def ses(t,p):
    if t and t not in P: P[t]=p
for k,t in U.items(): ses(t,'0')
for h,(w,r) in HARFS.items(): ses(w,'0')
for b in out:
    p=str(b['n']); ses(b['giris'],p)
    for w in b.get('hece',[]): ses(w,p)
    for w in b.get('kel',[])+b.get('eylem',[]): ses(w,p)
    for t,q,h,y in b.get('cum',[]): ses(t,p); ses(q,p)
    for w,y in b.get('benzer',[]): [ses(x,p) for x in [w]+y]
    for d in b.get('duy',[]): [ses(x,p) for x in d]
    for t,d,y in b.get('bos',[]): ses(t.replace("'___","'"+d).replace('___',d),p)
    for t in [z for l in b.get('sir',[]) for z in l]+b.get('olay',[]): ses(t,p)
    for t,q,d,y in b.get('so',[]): ses(t,p); ses(q,p)
    for s_,d,y in b.get('dy',[]): [ses(x,p) for x in d+y]
    for t,d,y in b.get('bil',[]): ses(t,p)
    for t,*_ in b.get('emir',[]): ses(t,p)
    for yv,t,d,y in b.get('ist',[]): ses(t,p)
    for r,t,q,d,y,sy in b.get('say',[]): ses(t,p); ses(q,p)
    for q,d,y in b.get('son',[]): ses(q,p)
    for l in b.get('cl',[]): [ses(c,p) for c in l]
for w in R: ses(w,'x')
for k,w in ITEM.items(): ses(w,'x')
json.dump(P,open('/home/claude/lila/tts/metinler.json','w'),ensure_ascii=False,indent=0)
V['arayuz']=U; V['hafiza']=0
import collections; print('ses',len(P),collections.Counter(P.values()).most_common(5),'harf',sum(map(len,P)))
TIRNAK=lambda t:re.sub(r"(?<!\w)'(.+?)'(?!\w)",r"“\1”",t)
def gez(o):
    if isinstance(o,str): return TIRNAK(o)
    if isinstance(o,(list,tuple)): return [gez(x) for x in o]
    if isinstance(o,dict): return {k:gez(v) for k,v in o.items()}
    return o
V=gez(V)
json.dump(V,open('/home/claude/lila/icerik/veri_ham.json','w'),ensure_ascii=False)
print([t for t in P if re.search(r"(?<!\w)'|'(?!\w)",TIRNAK(t))][:9]); print('hata',len(hata)); [print(' ',h) for h in hata]
print('resimli kelime',len(R)); print('gorev sayisi', {k:sum(len(b.get(k,[])) for b in out) for k in ('kel','cum','benzer','duy','bos','so','sir','dy','bil','ist','say','son','hece')})
