# Harf sesleri: ünlüler ve sürekli ünsüzler WORLD ile uzatılır; patlamalı ünsüzler çok kısa bir "ı" ile verilir
import numpy as np,soundfile as sf,pyworld as pw,os,sys
from scipy.ndimage import gaussian_filter1d
from uret import soyle,tts,norm
sr=tts.sample_rate; os.makedirs('harf',exist_ok=True); FP=5.0
def world(x): x=x.astype(np.float64); f,t=pw.harvest(x,sr,f0_floor=120,f0_ceil=520,frame_period=FP); f=pw.stonemask(x,f,t,sr); return f,pw.cheaptrick(x,f,t,sr),pw.d4c(x,f,t,sr)
def zarf(y,gir=.03,cik=.12): a=int(gir*sr); b=int(cik*sr); y[:a]*=np.sin(np.linspace(0,np.pi/2,a))**2; y[-b:]*=np.cos(np.linspace(0,np.pi/2,b))**2; return y
def uzat(x,a,b,sure,ses=True,gir=.04,cik=.14,dus=.06):
    """x'in a-b saniyeleri arasındaki kararlı bölgeyi ileri-geri okuyarak uzatır"""
    f,s,ap=world(x); i,j=int(a*1000/FP),int(b*1000/FP); n=int(sure*1000/FP); k=j-i; p=np.arange(n)*.35; m=p%(2*k); m=np.where(m<k,m,2*k-m)+i; ix=np.clip(np.round(m).astype(int),0,len(f)-1)
    v=f[i:j]; v=v[v>0]; F=(np.median(v) if len(v) else 250.)*np.linspace(1.02,1-dus,n) if ses else np.zeros(n)
    S=gaussian_filter1d(s[ix],3,axis=0); A=gaussian_filter1d(ap[ix],3,axis=0); y=pw.synthesize(np.ascontiguousarray(F),np.ascontiguousarray(S),np.ascontiguousarray(A),sr,FP); return norm(zarf(y,gir,cik),.075)
SUR={'a':(60,180),'e':(50,150),'ı':(60,170),'i':(60,220),'o':(50,140),'ö':(50,200),'u':(60,150),'ü':(50,180),'n':(60,175),'m':(60,135),'l':(62,96),'v':(60,110),'z':(80,200),'j':(78,128),'s':(40,210),'ş':(40,200),'f':(30,100)}
KISA={'b':85,'c':135,'ç':130,'d':75,'g':45,'k':95,'p':75,'t':88,'r':115,'h':40,'y':130}  # ünlünün başladığı an (ms)
if __name__=='__main__':
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt,librosa
    fig,ax=plt.subplots(4,7,figsize=(24,13))
    for h,g in zip('aeıioöuünmlvzjsşfbcçdgkptrhy',ax.flat):
        x,_=sf.read('harf/ham/%s.wav'%h)
        if h in SUR: a,b=SUR[h]; y=uzat(x,a/1000,b/1000,.62 if h in 'aeıioöuü' else .55,ses=h not in 'sşf',cik=.14 if h in 'aeıioöuü' else .1); y=y*(.6 if h in 'sşfjz' else 1)
        else: e=int((KISA[h]+95)/1000*sr); y=x[:e].copy(); c=int(.06*sr); y[-c:]*=np.cos(np.linspace(0,np.pi/2,c))**2; y=norm(y,.075)
        sf.write('harf/%s.wav'%h,y,sr,subtype='PCM_16'); q=librosa.resample(np.asarray(y,np.float32),orig_sr=sr,target_sr=16000)
        g.imshow(librosa.power_to_db(librosa.feature.melspectrogram(y=q,sr=16000,n_fft=400,hop_length=64,n_mels=64),ref=np.max),origin='lower',aspect='auto',extent=[0,len(q)/16,0,64],vmin=-60); g.set_title('%s tepe %.2f'%(h,np.abs(y).max()))
    plt.tight_layout(); plt.savefig('../v.jpg',dpi=62)
    sf.write('harf/ğ.wav',soyle('Yumuşak ge.',speed=.85),sr,subtype='PCM_16')
