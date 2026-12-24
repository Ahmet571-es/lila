import cv2,numpy as np,json,sys
J=json.load(open('/home/claude/lila/cik/yer.json'))
def koy(t,ad):
    x,y,w,h=J[ad]; o=cv2.imread('/home/claude/lila/cik/'+ad+'.png',-1).astype(np.float32); a=o[...,3:]/255; t[y:y+h,x:x+w]=t[y:y+h,x:x+w]*(1-a)+o[...,:3]*a
r=[]
for k in sys.argv[2:]:
    t=np.zeros((1248,832,3),np.float32); t[:]=(150,190,120); 
    for ad in k.split('+'): koy(t,ad)
    r.append(t.astype(np.uint8))
cv2.imwrite(sys.argv[1],np.hstack(r))
