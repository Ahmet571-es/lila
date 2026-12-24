# Bebek katmanlarini keser: gövde (elbise), saç/örtü başı. Ortak tuval 832x1248
import cv2,numpy as np,os,sys,json
from mat2 import net,zemin
from scipy.interpolate import PchipInterpolator
from scipy import ndimage as ndi
BX=np.array([600,635,660,685,710,735,765,810,830,860,896,935,960,990,1010,1025,1060]); BY=np.array([640,660,697,722,735,745,754,765,767,765,754,740,727,706,685,660,640])
EG=PchipInterpolator(BX,BY)
W,H=1664,2496; XX=np.arange(W); CUR=np.where((XX>=640)&(XX<=1022),EG(np.clip(XX,600,1060)),672.)
YY=np.arange(H)[:,None]
BASE=cv2.imread('ham/b2.png').astype(np.float32)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
K=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def yerel(im,core):
    """core disindaki her piksele en yakin core rengini ver (yumusatilmis)"""
    b=cv2.GaussianBlur(im*core[...,None],(0,0),3); w=cv2.GaussianBlur(core.astype(np.float32),(0,0),3); m=b/np.maximum(w,1e-3)[...,None]
    _,(iy,ix)=ndi.distance_transform_edt(core<.5,return_indices=True); return cv2.GaussianBlur(m[iy,ix],(0,0),2)
def alfa(im,B,F):
    v=F-B; return ((im-B)*v).sum(2)/np.maximum((v*v).sum(2),60)
def dis(im,kil=False):
    n=net(cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2RGB)); B=zemin(im); d=np.abs(im-B).max(2)
    core=cv2.erode((n>.95).astype(np.uint8),K(5)).astype(np.float32); F=yerel(im,core)
    a=alfa(im,B,F).clip(0,1); a=np.where(d<4.5,0,a)
    dsk=cv2.dilate((n>(.02 if kil else .10)).astype(np.uint8),K(14 if kil else 5))
    a=np.maximum(a*dsk,ss(.55,.97,n)*ss(3,9,cv2.GaussianBlur(d,(0,0),1)))
    a=np.maximum(a,ss(28,55,d)*(n>.5))
    alt=YY>2330; a=np.where(alt,np.minimum(a,ss(.3,.8,n)),a)
    a=np.where(cv2.erode((n>.95).astype(np.uint8),K(3))>0,1,a).astype(np.float32)
    lab,m=ndi.label(a>.15)
    if m>1:
        q=ndi.sum(np.ones_like(a),lab,range(1,m+1)); kl=np.isin(lab,np.where(q>400)[0]+1); a=np.where((a>.15)&~kl,0,a)
    D=(im-(1-a[...,None])*B)/np.maximum(a,.05)[...,None]; R=a[...,None]*D+(1-a[...,None])*F
    R=np.where(a[...,None]>.995,im,R).clip(0,255); return a,R
def kaydet(ad,a,F,sc=.5,q=90,kirp=True):
    p=np.dstack([F*a[...,None],a*255]).astype(np.float32); p=cv2.resize(p,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
    al=p[...,3:]/255; rgb=np.where(al>.003,p[...,:3]/np.maximum(al,.003),0); o=np.dstack([rgb,p[...,3]]).clip(0,255).round().astype(np.uint8)
    ys,xs=np.where(o[...,3]>3); x0,x1,y0,y1=max(xs.min()-1,0),xs.max()+2,max(ys.min()-1,0),ys.max()+2
    o=o[y0:y1,x0:x1]; cv2.imwrite('cik/'+ad+'.png',o); return [int(x0),int(y0),int(o.shape[1]),int(o.shape[0])]
def govde(ad):
    im=cv2.imread('ham/%s.png'%ad).astype(np.float32); a,F=dis(im)
    m=ss(700,712,YY.astype(np.float32))*np.ones((1,W)); kul=(CUR[None]+0)<672.1  # yuz disinda
    # boyun ve yaka: egrinin altinda her sey; egrinin ustunde yalniz elbise (tabandan farkli) kalsin
    ust=(YY<CUR[None]-3); df=np.abs(im-BASE).max(2); ek=cv2.dilate((cv2.GaussianBlur(df,(0,0),2)>22).astype(np.uint8),np.ones((3,3),np.uint8))
    m=np.where(ust&(ek==0),0,m); a=a*cv2.GaussianBlur(m.astype(np.float32),(0,0),1); return a,F
TA=None
def bas(ad):
    global TA
    if TA is None: TA=dis(BASE)[0]
    im=cv2.imread('ham/%s.png'%ad).astype(np.float32); sac=ad.startswith('s_'); a,F=dis(im,kil=sac)
    ustm=np.clip((CUR[None]+1.5-YY)/3,0,1).astype(np.float32); alt=ustm<.99
    df=cv2.GaussianBlur(np.abs(im-BASE).max(2),(0,0),1); C=im.max(2)-im.min(2); L=im.mean(2)
    if sac: r=np.maximum(ss(36,56,C),ss(-116,-84,-L))
    elif ad=='o_sal': r=ss(18,27,C)
    else: r=np.maximum(ss(40,60,C),ss(-125,-95,-L))
    # cilt (boyun, el) taban ile ayni: fark kucuk -> disari
    BC=BASE.max(2)-BASE.min(2); ten=(BC>38)&(YY<870)&(YY>740)&(XX[None]>735)&(XX[None]<935)
    if sac: r=np.where(cv2.dilate(ten.astype(np.uint8),K(5))>0,0,r)
    r=r*ss(10,24,df); ck=((r>.6)&alt).astype(np.uint8); ck=cv2.morphologyEx(ck,cv2.MORPH_OPEN,K(1))
    lab,m=ndi.label(ck); q=ndi.sum(ck,lab,range(1,m+1)); ck=np.isin(lab,np.where(q>1500)[0]+1).astype(np.uint8)
    if not sac:
        p=cv2.copyMakeBorder(ck,40,40,40,40,cv2.BORDER_CONSTANT); p=cv2.morphologyEx(p,cv2.MORPH_CLOSE,K(16 if ad!='o_sal' else 5))[40:-40,40:-40]; ck=ndi.binary_fill_holes(p).astype(np.uint8)
    else:
        if ad=='s_tekorgu':
            kp=cv2.morphologyEx(ck,cv2.MORPH_CLOSE,K(26)); pp=((L>218)&(df>5)&(kp>0)&alt).astype(np.uint8); pp=cv2.morphologyEx(pp,cv2.MORPH_OPEN,K(4)); pp=cv2.dilate(pp,K(2)); ck=cv2.morphologyEx(ck|pp,cv2.MORPH_CLOSE,K(3))
        dl=ndi.binary_fill_holes(ck)&(ck==0); lab,m=ndi.label(dl); q=ndi.sum(dl,lab,range(1,m+1)); ck=(ck|np.isin(lab,np.where(np.array(q)<(6000 if ad=='s_tekorgu' else 1000))[0]+1)).astype(np.uint8)
    if ad=='o_yildizli': cv2.imwrite('mat/ortu.png',ck*255)
    if ad in('o_cicekli','o_pembe'): ck=(cv2.imread('mat/ortu.png',0)>0).astype(np.uint8)
    core=cv2.erode(ck,K(3)).astype(np.float32); FL=yerel(im,core)
    # zemin: taban goruntusu ama golgeli; elbise/gri tarafinin yerel rengi
    dista=(cv2.dilate(ck,K(5))==0)&alt; BL=yerel(im,dista.astype(np.float32))
    al=alfa(im,BL,FL).clip(0,1)*(cv2.dilate(ck,K(6))>0); al=np.where(core>0,1,np.maximum(al,0)); al=np.where(ck>0,np.maximum(al,.85),al).astype(np.float32)
    D=(im-(1-al[...,None])*BL)/np.maximum(al,.05)[...,None]; Fa=np.where(al[...,None]>.995,im,al[...,None]*D+(1-al[...,None])*FL).clip(0,255)
    dz=ss(.04,.0,TA) if False else (cv2.dilate((TA>.03).astype(np.uint8),K(2))==0).astype(np.float32); al=np.where(dz>0,a,al); Fa=np.where(dz[...,None]>0,F,Fa)
    A=ustm*a+(1-ustm)*al; R=ustm[...,None]*F+(1-ustm[...,None])*Fa
    son=1930 if ad=='o_sal' else 1560; A=A*np.clip((son-YY)/12,0,1)
    return A.astype(np.float32),R
if __name__=='__main__':
    os.makedirs('cik',exist_ok=True); J=json.load(open('cik/yer.json')) if os.path.exists('cik/yer.json') else {}
    for ad in sys.argv[1:]:
        A,F=(govde if ad.startswith('e_') else bas)(ad); J[ad]=kaydet(ad,A,F); print(ad,J[ad],flush=True); json.dump(J,open('cik/yer.json','w'))
