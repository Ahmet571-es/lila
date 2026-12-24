import json,os,hashlib,sys,numpy as np,soundfile as sf,time
from supertonic import TTS
tts=TTS(intra_op_num_threads=2); ST={v:tts.get_voice_style(v) for v in ('F2','F1','F4')}
def ad(t): return hashlib.md5(t.encode()).hexdigest()[:12]
def kirp(x,sr,esik=.008,on=.03,son=.09):
    n=int(.01*sr); e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); k=np.where(e>max(esik,e.max()*.02))[0]
    if len(k)==0: return x
    a=max(0,k[0]*n-int(on*sr)); b=min(len(x),(k[-1]+1)*n+int(son*sr)); y=x[a:b].copy(); f=int(.006*sr); y[:f]*=np.linspace(0,1,f); g=int(.03*sr); y[-g:]*=np.linspace(1,0,g); return y
def norm(x,h=.085):
    n=1200; e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')); r=np.sqrt((x[e>e.max()*.25]**2).mean()); y=x*(h/r); m=np.abs(y).max(); return y*(.95/m) if m>.95 else y
def soyle(t,voice='F2',steps=10,speed=.92):
    w,d=tts.synthesize(t,ST[voice],total_steps=steps,speed=speed,lang='tr'); w=np.asarray(w).reshape(-1); return norm(kirp(w,tts.sample_rate))
if __name__=='__main__':
    P=json.load(open('metinler.json')); T=list(P); t0=time.time()
    # once arayuz ve kelimeler, sonra uzunlar
    T.sort(key=lambda t:(P[t]!='0',len(t)>14,int(P[t]) if P[t].isdigit() else 50))
    for i,t in enumerate(T):
        f='wav/'+ad(t)+'.wav'
        if os.path.exists(f) or os.path.exists('mp3/wav_'+ad(t)+'.wav.mp3'): continue
        kisa=len(t)<=14; m=t if t[-1] in '.!?\'' else t+'.'
        x=soyle(m,speed=.85 if kisa else .92); sf.write(f,x,tts.sample_rate,subtype='PCM_16')
        if i%50==0: print(i,len(T),round(time.time()-t0),flush=True)
    print('BITTI',round(time.time()-t0))
