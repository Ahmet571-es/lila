import soundfile as sf
from kontrol import *
from uret import kirp,norm
def son(x): # son sessizlikten sonrasını al
    n=int(.01*sr); e=np.array([np.sqrt((x[i:i+n]**2).mean()) for i in range(0,len(x)-n,n)]); q=e<e.max()*.04; en=(0,0);i=0
    lim=len(e)-20
    while i<lim:
        if q[i]:
            j=i
            while j<len(e) and q[j]: j+=1
            if j-i>en[1]-en[0] and i>10 and j<len(e)-15: en=(i,j)
            i=j
        else: i+=1
    return norm(kirp(x[int((en[0]+en[1])/2)*n:],sr)),(en[1]-en[0])*10
iyi=[]
for m in ['İşte burası, cami.','Bak, cami.','Okul, ev, cami.','Bu bina ne? Cami.']:
    for hz in (.85,.78):
        x=soyle(m,'F2',14,hz); y,b=son(x); d=dinle(y,sr); print(m,hz,b,'ms',round(len(y)/sr,2),'|',dinle(x,sr),'|',d,flush=True); iyi.append((oran('cami',d),y))
q,y=max(iyi,key=lambda a:a[0]); print(q)
if q>=.99: sf.write('wav/'+ad('cami')+'.wav',y,sr,subtype='PCM_16'); print('cami yazildi')
for t,m in [('seccade','Secade.'),('Seccade halının üstünde.','Secade halının üstünde.'),('Terliğe dokunma, seccadeye dokun.','Terliğe dokunma, secadeye dokun.')]:
    for hz in (.85,.9,.8):
        x=soyle(m,'F2',14,hz); d=dinle(x,sr); print(t,hz,d,flush=True)
        if oran(t,d)>=.96: sf.write('wav/'+ad(t)+'.wav',x,sr,subtype='PCM_16'); print('yazildi'); break
for t in ['Babam camiden erken döndü.','Camiye girerken dua okuruz.','Caminin minaresi çok yüksek.','Camiye giderken tertemiz, bembeyaz bir örtü takayım.']: print(t,'|',dinle(yukle(t),sr))
for m in ['Camiye dokun, sonra tespihe dokun.','Önce camiye dokun, sonra tespihe dokun.','İlk önce camiye, sonra tespihe dokun.']: print(m,'|',dinle(soyle(m,'F2',14,.88),sr))
