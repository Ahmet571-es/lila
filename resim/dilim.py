# 3x3 sayfalari tek tek parcalara ayirir (beyaz zemin)
import cv2,numpy as np,json
from scipy import ndimage as ndi
from katman import yerel,alfa,ss,K
S=dict(x_bas=['t_gul','t_altin','t_gumus','t_papatya','t_hasir','t_bere','g_kalp','g_sari','t_inci'],
 x_el=['h_canta','h_okulcanta','h_sepet','h_semsiye','h_lale','h_fener','h_kitap','h_hediye','h_ucurtma'],
 x_hayvan=['p_kedi','p_tavsan','p_kuzu','p_ordek','p_kirpi','p_ceylan','p_kaplumbaga','p_kus','p_penguen'],
 x_alet=['k_kelebek','k_melek','k_pelerin','a_firca','a_kurutma','a_sampuan','a_tarak','a_toka','a_ortu'],
 x_el2=['h_balon','h_kek','h_asa','h_seker','h_ibrik','h_ayi','h_buyutec','h_duduk','h_kupa'],
 x_n1=['n_masa','n_hali','n_dolap','n_simit','n_hurma','n_seccade','n_baklava','n_ceviz','n_kolye'],
 x_n2=['n_etek','n_yelek','n_terlik','n_salincak','n_kaydirak','n_kova','n_sandik','n_kitaplik','n_havlu'],
 x_n4=['n_balkabagi','n_cami','n_asker','n_durbun','n_orman','n_kutuphane','n_sise','n_yogurt','n_kule'],
 x_n3=['n_elbise','n_pijama','n_yastik','n_battaniye','n_pamuk','n_findik','n_kitap','n_perde','n_kurdele'])
def kes(im,ince=None):
    B=np.median(im[:40].reshape(-1,3),0); d=np.abs(im-B).max(2); g=cv2.GaussianBlur(d,(0,0),.8)
    bg=(g<7).astype(np.uint8); lab,n=ndi.label(bg); kn=np.unique(np.concatenate([lab[0],lab[-1],lab[:,0],lab[:,-1]])); dis=np.isin(lab,kn[kn>0])
    # icteki buyuk beyaz bosluklar (sap arasi) da zemin
    q=ndi.sum(bg,lab,range(1,n+1)); sd=ndi.standard_deviation(d,lab,range(1,n+1)); md=ndi.mean(d,lab,range(1,n+1))
    for i in range(n):
        if q[i]>40 and md[i]<3.0:
            mm=(lab==i+1); yy,xx=np.where(mm); buyuk=q[i]>700 or (ince is not None and ince[int(yy.mean()),int(xx.mean())])
            if buyuk and not dis[mm].any(): dis|=mm
    fg=(~dis).astype(np.uint8); lab,n=ndi.label(fg); q=ndi.sum(fg,lab,range(1,n+1)); fg=np.isin(lab,np.where(q>max(60,q.max()*.002))[0]+1).astype(np.uint8)
    core=cv2.erode(fg,K(2)).astype(np.float32); F=yerel(im,core if core.sum()>50 else fg.astype(np.float32))
    a=alfa(im,np.broadcast_to(B,im.shape).astype(np.float32),F).clip(0,1); a=np.where(core>0,1,a*cv2.dilate(fg,K(1))); D=(im-(1-a[...,None])*B)/np.maximum(a,.05)[...,None]
    R=np.where(a[...,None]>.99,im,a[...,None]*D+(1-a[...,None])*F).clip(0,255); return a.astype(np.float32),R
def yaz(ad,a,F,en):
    ys,xs=np.where(a>.03); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; a=a[y0:y1,x0:x1]; F=F[y0:y1,x0:x1]
    p=np.dstack([F*a[...,None],a*255]).astype(np.float32); s=min(1,en/max(p.shape[:2])); p=cv2.resize(p,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); al=p[...,3:]/255
    o=np.dstack([np.where(al>.003,p[...,:3]/np.maximum(al,.003),0),p[...,3]]).clip(0,255).round().astype(np.uint8); cv2.imwrite('cik/%s.png'%ad,o); return [o.shape[1],o.shape[0]]
P={}
for f,ads in S.items():
    im=cv2.imread('ham/%s.png'%f).astype(np.float32); h,w=im.shape[:2]; inc=None
    if f=='x_bas': inc=np.zeros((h,w),bool); inc[:h//3,w//3:]=True
    a,F=kes(im,inc)
    lab,n=ndi.label(cv2.dilate((a>.1).astype(np.uint8),K(16))); ob=ndi.center_of_mass(lab>0,lab,range(1,n+1))
    for i,ad in enumerate(ads):
        r,c=divmod(i,3); m=np.zeros((h,w),np.float32)
        for k,(cy,cx) in enumerate(ob):
            if int(cy*3//h)==r and int(cx*3//w)==c: m[lab==k+1]=1
        P[ad]=yaz(ad,a*m,F,460)
# gozluk camlari: yari saydam
for ad,al in (('g_kalp',.62),('g_sari',.16)):
    o=cv2.imread('cik/%s.png'%ad,-1).astype(np.float32); hs=cv2.cvtColor((o[...,:3]/255).astype(np.float32),cv2.COLOR_BGR2HSV); cam=(hs[...,1]<(.36 if ad=='g_kalp' else .22)).astype(np.float32); cam=cv2.GaussianBlur(cv2.morphologyEx(cam,cv2.MORPH_OPEN,K(3)),(0,0),1); o[...,3]*=1-cam*(1-al); cv2.imwrite('cik/%s.png'%ad,o.clip(0,255).astype(np.uint8))
# kisiler
im=cv2.imread('ham/x_kisi.png').astype(np.float32); h,w=im.shape[:2]
from mat2 import net
def kisi(ad,im):
    n=net(cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2RGB)); core=cv2.erode((n>.95).astype(np.uint8),K(5)).astype(np.float32); F=yerel(im,core); a=np.where(core>0,1,ss(.25,.85,n)).astype(np.float32)
    R=np.where(a[...,None]>.98,im,F*.7+im*.3); P[ad]=yaz(ad,a,R,460)
kisi('c_can',im[:h//2-6,w//3:2*w//3]); kisi('c_nil',im[:h//2-6,2*w//3:]); kisi('c_anne',im[h//2+6:,w//3:2*w//3]); kisi('c_dede',im[h//2+6:,2*w//3:]); kisi('c_ela',cv2.imread('ham/y_ela.png').astype(np.float32)); kisi('c_nine',cv2.imread('ham/y_nine.png').astype(np.float32))
json.dump(P,open('cik/parca.json','w'))
# Lila portresi
J=json.load(open('cik/yer.json')); t=np.zeros((1248,832,4),np.float32)
for ad in ('e_pembe','o_pembe'):
    x,y,ww,hh=J[ad]; o=cv2.imread('cik/%s.png'%ad,-1).astype(np.float32); A=o[...,3:]/255; al0=t[y:y+hh,x:x+ww,3:]/255; oa=A+al0*(1-A); rgb=np.where(oa>0,(o[...,:3]*A+t[y:y+hh,x:x+ww,:3]*al0*(1-A))/np.maximum(oa,1e-4),0); t[y:y+hh,x:x+ww]=np.dstack([rgb,oa*255])
t=t[40:640,150:690]; P['y_lila']=yaz('y_lila',t[...,3]/255,t[...,:3],460)
json.dump(P,open('cik/parca.json','w'))
t=np.zeros((8*230,11*230,3),np.float32); t[:]=(150,190,120)
for i,(ad,(w,h)) in enumerate(P.items()):
    o=cv2.imread('cik/%s.png'%ad,-1).astype(np.float32); s=215/max(o.shape[:2]); o=cv2.resize(o,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); y,x=divmod(i,11); y=y*230+8; x=x*230+8; A=o[...,3:]/255; t[y:y+o.shape[0],x:x+o.shape[1]]=t[y:y+o.shape[0],x:x+o.shape[1]]*(1-A)+o[...,:3]*A
cv2.imwrite('v.jpg',t)
