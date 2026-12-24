from sozluk import *; from emobul import kod
import os
C='/home/claude/lila/cik/'; al=''; hep={}
for i in range(1,11):
    al+=HARF[i-1]
    for s in K[i].split('|'):
        w,e=s.rsplit(' ',1)
        if e=='~': continue
        bad=[c for c in w.replace('I','ı').replace('İ','i').lower() if c not in al+' ']
        if bad: print(i,w,'HARF',bad)
        if e[0]=='@' and not os.path.exists(C+e[1:]+'.png'): print('eksik resim',w,e)
        if e[0] not in '@-' and not kod(e): print('emoji yok',w,e)
        if w in hep and hep[w]!=e: print('cift',w,e,hep[w])
        if w in hep: print('tekrar',i,w)
        hep[w]=e
    for h in HECE[i].split():
        if any(c not in al for c in h): print('hece',i,h)
for s in EK.split('|'):
    w,e=s.rsplit(' ',1)
    if e[0]=='@' and not os.path.exists(C+e[1:]+'.png'): print('eksik resim',w,e)
    if e[0] not in '@-' and not kod(e): print('emoji yok',w,e)
print(len(hep), sum(1 for v in hep.values() if v!='-'))
