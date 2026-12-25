# Hece sesleri: içerikteki bütün hecelerin tek tek seslendirilmesi -> hece/<hece>.wav
import json,os,re,soundfile as sf,time
from uret import soyle,tts
V=json.load(open('/home/claude/lila/icerik/veri_ham.json')); TR=str.maketrans('Iİ','ıi'); low=lambda s:s.translate(TR).lower(); U='aeıioöuüâîû'
def hecele(w):
    w=low(w); v=[i for i,c in enumerate(w) if c in U]
    if len(v)<2: return [w]
    k=[0]+[b if b==a+1 else b-1 for a,b in zip(v,v[1:])]
    return [w[i:j] for i,j in zip(k,k[1:]+[len(w)])]
def liste():
    H={}
    for b in V['bol']:
        for h in b.get('hece',[]): H.setdefault(h,str(b['n']))
        ks=b.get('kel',[])+b.get('eylem',[])+[x for w,y in b.get('benzer',[]) for x in [w]+y]+[x for d in b.get('duy',[]) for x in d]+[V['esya'][x] for x in b.get('esya',[])]
        for w in ks:
            for q in w.split():
                for h in hecele(q): H.setdefault(h,str(b['n']))
    for w in list(V['resim'])+list(V['esya'].values())+[w for w,_ in V['harf'].values()]:
        for q in w.split():
            for h in hecele(q): H.setdefault(h,'x')
    for q in json.load(open('/home/claude/lila/tts/kbkelime.json')):
        for h in hecele(q): H.setdefault(h,'x')
    return H
def metin(h): return (h[1:] if h[0]=='ğ' and len(h)>1 else h)+'.'
if __name__=='__main__':
    os.makedirs('hece',exist_ok=True); H=liste(); t0=time.time(); json.dump(H,open('heceler.json','w'),ensure_ascii=False)
    for i,h in enumerate(H):
        f='hece/%s.wav'%h
        if not os.path.exists(f) and not os.path.exists('mp3/hece_%s.wav.mp3'%h): sf.write(f,soyle(metin(h),speed=.8),tts.sample_rate,subtype='PCM_16')
        if i%50==0: print(i,len(H),round(time.time()-t0),flush=True)
    print('BITTI',round(time.time()-t0))
