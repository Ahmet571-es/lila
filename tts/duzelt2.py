import json,soundfile as sf
from uret import ad,soyle,tts
from asrlib import dinle
from kontrol import oran
sr=tts.sample_rate; K=json.load(open('kontrol.json'))
for t,L in {"Mee diye meleyen arkadaşım yanıma gelsin.":["Meee, diye meleyen arkadaşım yanıma gelsin.","Mee! diye meleyen arkadaşım yanıma gelsin.","Meee diye meleyen arkadaşım yanıma gelsin."],"Artık çileği bırakıp havuç yer.":["Artık çileği bırakıp havuç yer.","Artık çileği bırakıp, havuç yer."],"Pembe fiyonklu ayıcığımı ver.":["Pembe fiyonklu, ayıcığımı ver.","Pembe fiyonklu ayıcığımı ver."]}.items():
    en=K[t][0]
    for m in L:
        for hz,st in ((.92,14),(.85,14),(.88,18)):
            x=soyle(m,'F2',st,hz); d=dinle(x,sr); q=oran(t,d); print(round(q,2),d,flush=True)
            if q>en+.005: en=q; sf.write('wav/'+ad(t)+'.wav',x,sr,subtype='PCM_16'); K[t]=[round(q,2),d,9]
            if en>=.99: break
        if en>=.99: break
json.dump(K,open('kontrol.json','w'),ensure_ascii=False,indent=0)
