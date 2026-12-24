import soundfile as sf,sys
from kontrol import *
for t,m in [('Lila, lale al.','Lila... Lale al.'),('hindi','Hindi.'),('Önce camiye, sonra tespihe dokun.','Önce camiye, sonra tespihe dokun.'),('Vazo yere düşüp kırıldı.','Vazo yere düşüp kırıldı.'),('seccade','Seccade.')]:
    en=oran(t,dinle(yukle(t),sr)); ilk=en; iyi=None
    for ses,hz,st in [('F2',.8,16),('F2',.88,24),('F2',.72,16),('F2',.92,12)]:
        x=soyle(m,ses,st,hz); d=dinle(x,sr); q=oran(t,d); print(t,hz,q,d,flush=True)
        if q>en: en=q; iyi=x
        if q>=.98: break
    if iyi is not None: sf.write('wav/'+ad(t)+'.wav',iyi,sr,subtype='PCM_16')
    print('->',t,round(ilk,2),round(en,2))
for t in ['cami','Kedi caminin yanında uyuyor.','Dedem beni camiye götürdü.','Bismillahirrahmanirrahim.']: print(t,'|',dinle(yukle(t),sr),flush=True)
