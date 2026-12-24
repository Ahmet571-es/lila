import numpy as np,soundfile as sf,librosa,os
from uret import soyle,tts
sr=tts.sample_rate; os.makedirs('harf/ham',exist_ok=True)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
H='aeıioöuünmlvzjsşfbcçdgkptrhy'; fig,ax=plt.subplots(5,6,figsize=(24,17)); 
for h,a in zip(H,ax.flat):
    f='harf/ham/%s.wav'%h
    if not os.path.exists(f): x=soyle((h if h in 'aeıioöuü' else h+'ı')+'.',speed=.8 if h not in 'nmlvzjsşf' else .7); sf.write(f,x,sr)
    x,_=sf.read(f); q=librosa.resample(x.astype(np.float32),orig_sr=sr,target_sr=16000); a.imshow(librosa.power_to_db(librosa.feature.melspectrogram(y=q,sr=16000,n_fft=400,hop_length=32,n_mels=64),ref=np.max),origin='lower',aspect='auto',extent=[0,len(q)/16,0,64],vmin=-60); a.set_title(h,fontsize=16); a.set_xticks(range(0,int(len(q)/16),20)); a.tick_params(axis='x',labelsize=7); a.grid(axis='x',color='w',alpha=.35)
plt.tight_layout(); plt.savefig('../v.jpg',dpi=66)
