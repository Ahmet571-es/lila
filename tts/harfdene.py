import numpy as np,soundfile as sf,sys,librosa
from uret import soyle,tts,norm
sr=tts.sample_rate
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T=['a','e','o','ü','ı','aaa','annn','assss','an','as','el','em','eş','az','ev','ej','ay','nı','kı','tı','çı','bı','rı','arra']
fig,ax=plt.subplots(4,6,figsize=(20,11)); 
for t,a in zip(T,ax.flat):
    x=soyle(t+'.',speed=.8); sf.write('/tmp/h_%s.wav'%t,x,sr); y=librosa.resample(x.astype(np.float32),orig_sr=sr,target_sr=16000)
    D=librosa.power_to_db(librosa.feature.melspectrogram(y=y,sr=16000,n_fft=512,hop_length=80,n_mels=64),ref=np.max); a.imshow(D,origin='lower',aspect='auto',extent=[0,len(y)/16000,0,64],vmin=-60); a.set_title('%s %.2fs'%(t,len(y)/16000))
plt.tight_layout(); plt.savefig('../v.jpg',dpi=70)
