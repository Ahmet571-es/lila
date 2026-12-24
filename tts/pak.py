# wav'ları mp3'e çevirir, bölüm paketlerine yazar, ses haritasını çıkarır
import json,os,re,numpy as np,soundfile as sf,lameenc
from uret import ad
from scipy.signal import resample_poly
D='/home/claude/lila/'; O=D+'site/p/'; os.makedirs(O,exist_ok=True); [os.remove(O+f) for f in os.listdir(O)]
TIRNAK=lambda t:re.sub(r"(?<!\w)'(.+?)'(?!\w)",r"“\1”",t); P=json.load(open('metinler.json')); H=json.load(open('heceler.json')); os.makedirs('mp3',exist_ok=True)
def mp3(f,kb=40):
    c='mp3/'+f.replace('/','_')+'.mp3'
    if os.path.exists(c) and (not os.path.exists(f) or os.path.getmtime(c)>os.path.getmtime(f)): return open(c,'rb').read()
    x,sr=sf.read(f); y=resample_poly(x,80,147) if sr==44100 else x; e=lameenc.Encoder(); e.set_bit_rate(kb); e.set_in_sample_rate(24000); e.set_channels(1); e.set_quality(2); e.silence(); b=bytes(e.encode((y.clip(-1,1)*32767).astype(np.int16).tobytes())+e.flush()); open(c,'wb').write(b); return b
L=[(TIRNAK(t),p,'wav/'+ad(t)+'.wav') for t,p in P.items()]+[('#'+h,'0','harf/%s.wav'%h) for h in 'aeıioöuünmlvzjsşfbcçdgkptrhy']+[('~'+h,'h','hece/%s.wav'%h) for h in H]
L.append(('#ğ','0','harf/ğ.wav')); M={}; B={}; yok=[]; sn=0
for t,p,f in L:
    if not os.path.exists(f) and not os.path.exists('mp3/'+f.replace('/','_')+'.mp3'): yok.append(t); continue
    b=mp3(f); q=B.setdefault(p,bytearray()); M[t]=[p,len(q),len(b)]; q+=b; sn+=len(b)/5000
for p,q in B.items(): open(O+p+'.bin','wb').write(q)
json.dump(M,open(D+'icerik/sesharita.json','w'),ensure_ascii=False); print('ses',len(M),'eksik',len(yok),yok[:8],'dk',round(sn/60,1),'MB',round(sum(map(len,B.values()))/1e6,1),{p:round(len(q)/1e3) for p,q in B.items()})
