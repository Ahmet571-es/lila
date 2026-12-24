import cv2,numpy as np,json,os
from scipy import ndimage as ndi
from katman import kaydet,ss,BASE,K,yerel,XX,YY
import sys
J=json.load(open('cik/yer.json'))
G=lambda a,s: cv2.GaussianBlur(a.astype(np.float32),(0,0),s)
from katman import CUR
def el(cx,cy,rx,ry): return (((XX[None]-cx)/rx)**2+((YY-cy)/ry)**2)
def yama(ad,goz,agiz,rx=112,ry=66):
    im=cv2.imread('ham/%s.png'%ad).astype(np.float32); m=np.zeros(im.shape[:2],np.float32)
    if goz:
        for cx in (715,937): m=np.maximum(m,1-ss(.78,1.0,el(cx,534,rx,ry)))
    if agiz: m=np.maximum(m,1-ss(.72,1.0,el(828,690,*agiz)))
    m*=ss(6,16,CUR[None]-YY); J[ad]=kaydet(ad,m.astype(np.float32),im); print(ad,J[ad])
yama('f_kapali',1,None); yama('f_a',0,(92,62)); yama('f_gul',1,(120,72))
# ---- ortu renkleri: pembe -> digerleri
p=cv2.imread('cik/o_pembe.png',-1).astype(np.float32); x,y,w,h=J['o_pembe']
A=cv2.imread('ham/o_pembe.png').astype(np.float32); B=cv2.imread('ham/o_yildizli.png').astype(np.float32)
ayri=ss(22,55,np.abs(A-B).max(2)); ayri=np.maximum(ayri,cv2.erode((ayri>.5).astype(np.uint8),K(2))); ayri=cv2.morphologyEx(ayri.astype(np.float32),cv2.MORPH_CLOSE,K(3)); ayri=cv2.resize(ayri,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)[y:y+h,x:x+w]
hsv=cv2.cvtColor((p[...,:3]/255).astype(np.float32),cv2.COLOR_BGR2HSV); _yy,_xx=np.mgrid[y:y+h,x:x+w]; _in=((_xx-524)**2+(_yy-419)**2)<196; ayri=ayri*np.where(_in,ss(.05,.12,hsv[...,1]),ss(.012,.04,hsv[...,1]))  # inci ve bone beyaz kalsin
Yk=p[...,:3]@np.array([.114,.587,.299]); t=np.clip((Yk-70)/(228-70),0,1)
def ton(dk,mi,ac):
    c=[np.array(v[::-1],np.float32) for v in (dk,mi,ac)]; u=t[...,None]
    return np.where(u<.62,c[0]+(c[1]-c[0])*(u/.62),c[1]+(c[2]-c[1])*((u-.62)/.38))
RENK=dict(beyaz=((150,150,170),(232,230,238),(255,255,255)),mavi=((22,52,120),(78,142,214),(206,232,255)),kirmizi=((92,6,16),(198,28,42),(255,176,170)),sari=((140,88,6),(244,190,56),(255,246,200)),yesil=((8,66,44),(46,150,104),(206,246,222)),mor=((58,22,104),(138,84,190),(232,210,255)),turuncu=((130,52,4),(236,126,44),(255,224,184)),krem=((130,104,78),(224,202,172),(255,250,238)))
for ad,r in RENK.items():
    o=p.copy(); o[...,:3]=p[...,:3]*(1-ayri[...,None])+ton(*r)*ayri[...,None]; n='o_'+ad; cv2.imwrite('cik/%s.png'%n,o.clip(0,255).astype(np.uint8)); J[n]=J['o_pembe']
# ---- sac renkleri
TB=cv2.resize(BASE,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
def sacm(ad):
    x,y,w,h=J[ad]; p=cv2.imread('cik/%s.png'%ad,-1).astype(np.float32); q=p[...,:3]; C=q.max(2)-q.min(2); R=q[...,2]; hs=cv2.cvtColor((q/255).astype(np.float32),cv2.COLOR_BGR2HSV)
    H_=hs[...,0]; Sx=hs[...,1]; kahve=(((H_<40)|(H_>318)|(Sx<.22))&~((Sx>.74)&(R>135)&((H_<9)|(H_>350)))).astype(np.float32)
    yy,xx=np.mgrid[y:y+h,x:x+w]; f=np.abs(q-TB[y:y+h,x:x+w]).max(2)
    zon=(((xx-416)/106.)**2+((yy-266)/70.)**2)<1; agz=(((xx-414)/70.)**2+((yy-338)/32.)**2)<1; yz=cv2.dilate(((zon|agz)&(f<30)).astype(np.uint8),K(1))
    m=ss(-176,-146,-R)*kahve; m=np.where(yz>0,0,m)
    if ad=='s_topuz': m=np.where(zon,0,m)
    km=(m>.5).astype(np.uint8); km=cv2.morphologyEx(km,cv2.MORPH_OPEN,K(1)); kc=cv2.morphologyEx(km,cv2.MORPH_CLOSE,K(5)); ek=(kc>0)&(kahve>0)&(yz==0)&((R<222)&~((R>205)&(q[...,0]>150)&(Sx>.12)) if ad in('s_ikiorgu','s_ikitopuz','s_tekorgu') else R<250); m=np.where(ek,1,m*(cv2.dilate(km,K(2))>0))
    return p,G(m,.7)
SR=dict(siyah=((8,8,14),(44,42,56),(150,152,176)),sari=((104,62,18),(222,168,84),(255,240,196)),kizil=((74,18,6),(178,74,28),(250,184,128)))
for ad in ['s_topuz','s_ikiorgu','s_dalgali','s_ikitopuz','s_kivircik','s_tekorgu','s_kut','s_atkuyrugu','s_daginik']:
    p,m=sacm(ad); Yk=p[...,:3]@np.array([.114,.587,.299]); t=np.clip((Yk-18)/(172-18),0,1)**.85
    for r,c in SR.items():
        o=p.copy(); o[...,:3]=p[...,:3]*(1-m[...,None])+ton(*c)*m[...,None]; n=ad+'_'+r; cv2.imwrite('cik/%s.png'%n,o.clip(0,255).astype(np.uint8)); J[n]=J[ad]
json.dump(J,open('cik/yer.json','w'))
