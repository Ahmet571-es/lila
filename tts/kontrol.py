# Sesleri konuşma tanımayla denetler; uyuşmayanları yeniden üretir. Çıktı: kontrol.json {metin:[oran, duyulan, deneme]}
import json,os,re,sys,time,difflib,numpy as np,soundfile as sf
from uret import ad,soyle,tts
from asrlib import dinle
sr=tts.sample_rate; P=json.load(open('metinler.json')); K=json.load(open('kontrol.json')) if os.path.exists('kontrol.json') else {}
TR=str.maketrans('IİÂÎÛâîû','ıiaiuaiu'); SAY={'0':'sıfır','1':'bir','2':'iki','3':'üç','4':'dört','5':'beş','6':'altı','7':'yedi','8':'sekiz','9':'dokuz','10':'on','33':'otuz üç','29':'yirmi dokuz','30':'otuz','40':'kırk'}
def sade(t): t=t.translate(TR).lower(); t=re.sub(r'\d+',lambda m:' '+SAY.get(m.group(),m.group())+' ',t); return re.sub(r'\s+',' ',re.sub(r"[^a-zçğıöşü ]",' ',t.replace("'",'').replace('’',''))).strip()
def oran(a,b): a=sade(a).replace(' ',''); b=sade(b).replace(' ',''); return difflib.SequenceMatcher(None,a,b,autojunk=False).ratio() if a and b else 0
def yukle(t): return sf.read('wav/'+ad(t)+'.wav')[0]
def toplu(L):
    """aynı pencerede okunan parçaları metne geri dağıt"""
    x=np.concatenate([np.concatenate([yukle(t),np.zeros(int(.55*sr))]) for t in L]); d=sade(dinle(x,sr)); T=[sade(t).replace(' ','') for t in L]; tum=''.join(T); du=d.replace(' ','')
    es=np.zeros(len(tum),bool); 
    for b in difflib.SequenceMatcher(None,tum,du,autojunk=False).get_matching_blocks(): es[b.a:b.a+b.size]=1
    r=[];i=0
    for t in T: r.append(float(es[i:i+len(t)].mean()) if t else 1); i+=len(t)
    return r,d
def kaydet(): json.dump(K,open('kontrol.json','w'),ensure_ascii=False,indent=0)
if __name__=='__main__':
    T=[t for t in P if t not in K and len(t)>2 and os.path.exists('wav/'+ad(t)+'.wav')]; T.sort(key=len); t0=time.time(); g=[];s=0; G=[]
    for t in T:
        d=sf.info('wav/'+ad(t)+'.wav').duration+.55
        if g and (s+d>27 or (len(t)>25 and len(g)>=1 and s+d>20)): G.append(g); g=[];s=0
        g.append(t); s+=d
    if g: G.append(g)
    print('pencere',len(G),flush=True)
    for i,g in enumerate(G):
        r,d=toplu(g)
        for t,q in zip(g,r): K[t]=[round(q,2),'',0]
        if i%10==0: kaydet(); print(i,len(G),round(time.time()-t0),'dusuk',sum(v[0]<.93 for v in K.values()),flush=True)
    kaydet(); D=[t for t in P if len(t)>2 and t in K and K[t][0]<.93 and not K[t][1]]; print('tek tek',len(D),flush=True)
    for i,t in enumerate(D):
        d=dinle(yukle(t),sr); K[t]=[round(oran(t,d),2),d,0]
        if i%10==0: kaydet(); print(i,len(D),round(time.time()-t0),flush=True)
    kaydet(); D=[t for t in P if len(t)>2 and t in K and K[t][0]<.93]; print('yeniden',len(D),flush=True)
    for i,t in enumerate(D):
        kisa=len(t)<=14; m=t if t[-1] in ".!?'" else t+'.'; en=K[t][0]
        for dn,(ses,hz,st) in enumerate([('F2',.85,14),('F2',.78,12),('F2',.95,16),('F2',.8,20)],1):
            x=soyle(m,ses,st,hz); d=dinle(x,sr); q=oran(t,d)
            if q>en+.01: en=q; sf.write('wav/'+ad(t)+'.wav',x,sr,subtype='PCM_16'); K[t]=[round(q,2),d,dn]
            if en>=.95: break
        print(t[:40],K[t],flush=True); kaydet()
    print('BITTI',round(time.time()-t0),'kalan',sum(v[0]<.93 for v in K.values()))
