import time,soundfile as sf,numpy as np
from supertonic import TTS
tts=TTS()
T=["Merhaba! Ben Lila. Bugün Ela'nın doğum günü var. Beni süsler misin?","Aferin sana! Çok güzel okudun.","Kelebek, çiçeğin üstüne kondu.","elma","şemsiye","yağmur"]
for v in ['F1','F2','F3','F4','F5']:
    st=tts.get_voice_style(v)
    for i,t in enumerate(T):
        a=time.time(); w,d=tts.synthesize(t,st,total_steps=12,speed=0.95,lang='tr'); sf.write(f'o_{v}_{i}.wav',w[0] if w.ndim>1 else w,tts.sample_rate)
        if i==0: print(v,round(time.time()-a,2),d, tts.sample_rate)
