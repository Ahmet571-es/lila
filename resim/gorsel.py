# Butun resimleri site/i altina webp olarak yazar
import json,os,shutil,glob
from PIL import Image
V=json.load(open('icerik/veri_ham.json')); J=json.load(open('cik/yer.json')); P=json.load(open('cik/parca.json')); O='site/i/'
A='npm/node_modules/@lobehub/fluent-emoji-3d/assets/'
KATMAN=[k for k in J if k[0] in 'eosf']
for k in KATMAN: Image.open('cik/%s.png'%k).save(O+k+'.webp',quality=84,method=6)
for k in P:
    im=Image.open('cik/%s.png'%k); m=max(im.size); t=440 if k[0] in 'thkgc' else 380 if k[0]=='p' else 256
    if k[0]=='y': t=360
    if m>t: im=im.resize((round(im.width*t/m),round(im.height*t/m)),Image.LANCZOS)
    im.save(O+k+'.webp',quality=86,method=6); P[k]=list(im.size)
for w,r in V['resim'].items():
    if r.startswith('m_'): 
        im=Image.open(A+r[2:]+'.webp').convert('RGBA'); 
        if max(im.size)>200: im=im.resize((200,200),Image.LANCZOS)
        im.save(O+r+'.webp',quality=88,method=6)
for f in glob.glob('ham/b_*.png'):
    n=os.path.basename(f)[:-4]; im=Image.open(f).convert('RGB'); im.resize((900,round(im.height*900/im.width)),Image.LANCZOS).save(O+n+'.webp',quality=80,method=6); im.resize((200,round(im.height*200/im.width)),Image.LANCZOS).crop((0,60,200,260)).save(O+n+'_k.webp',quality=78,method=6)
json.dump(dict(yer={k:J[k] for k in KATMAN},boy=P),open('icerik/katman.json','w'))
print(len(os.listdir(O)),sum(os.path.getsize(O+f) for f in os.listdir(O))/1e6)
