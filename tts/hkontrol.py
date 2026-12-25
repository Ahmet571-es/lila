# Heceleri konuşma tanımayla denetler (16'lık karışık öbekler), iki kez tutmayanı yeniden üretir
import json,os,re,random,difflib,time,numpy as np,soundfile as sf
from asrlib import dinle
from hece import metin
from uret import soyle,tts
sr=tts.sample_rate; H=[h for h in json.load(open('heceler.json')) if os.path.getmtime(f'hece/{h}.wav')>time.time()-20*3600]; random.seed(7); t0=time.time()
TR=str.maketrans('IİÂâ','ıiaa'); sade=lambda t:re.sub(r'[^a-zçğıöşü ]',' ',t.translate(TR).lower()).split()
bek=lambda h:sade(metin(h))[0]
def tur(L):
    kotu={}; L=L[:]; random.shuffle(L)
    for i in range(0,len(L),16):
        g=L[i:i+16]; x=np.concatenate([np.concatenate([sf.read(f'hece/{h}.wav')[0],np.zeros(int(.7*sr))]) for h in g]); d=sade(dinle(x,sr)); b=[bek(h) for h in g]; ok=set()
        for m in difflib.SequenceMatcher(None,b,d,autojunk=False).get_matching_blocks(): ok|=set(range(m.a,m.a+m.size))
        for j,h in enumerate(g):
            if j not in ok: kotu[h]=' '.join(d[max(0,j-1):j+2])
    return kotu
K=tur(H); print('1. tur',len(K),round(time.time()-t0),K,flush=True)
K=tur(list(K)); print('2. tur',len(K),round(time.time()-t0),K,flush=True)
os.makedirs('hece/yedek',exist_ok=True)
for dn,(ses,st,hz) in enumerate([('F2',14,.75),('F2',18,.88),('F1',14,.8)]):
    if not K: break
    for h in K:
        f=f'hece/{h}.wav'
        if not os.path.exists(f'hece/yedek/{h}.wav'): os.rename(f,f'hece/yedek/{h}.wav')
        sf.write(f,soyle(metin(h),ses,st,hz),sr,subtype='PCM_16')
    K=tur(list(K)); print('yeniden',dn,len(K),round(time.time()-t0),K,flush=True)
json.dump(K,open('hkalan.json','w'),ensure_ascii=False)
for h in K: # hiç tutmayanlarda ilk kayda dön
    os.replace(f'hece/yedek/{h}.wav',f'hece/{h}.wav')
print('BITTI')
