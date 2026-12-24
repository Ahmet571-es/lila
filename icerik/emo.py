import re,os,glob
from kelimeler import R,HARF
A='/home/claude/lila/npm/node_modules/@lobehub/fluent-emoji-3d/assets/'
have=set(os.path.basename(f)[:-5] for f in glob.glob(A+'*.webp'))
def kod(e):
    c='-'.join('%x'%ord(x) for x in e)
    for k in (c,c.replace('-fe0f','')):
        if k in have: return k
    return None
al=''
for i in range(1,11):
    al+=HARF[i-1]; yeni=HARF[i-1]
    for s in R[i].split('|'):
        w,_,e=s.strip().rpartition(' ')
        bad=[c for c in w.lower().replace('ı','ı') if c not in al and c!=' ']
        k=None if e[0] in '-@' else kod(e.rstrip('~'))
        n=[c for c in w.replace('I','ı').replace('İ','i').lower() if c in yeni]
        msg=[]
        if bad: msg.append('HARF '+''.join(bad))
        if e.endswith('~'): msg.append('~')
        if not n: msg.append('yeni harf yok')
        if e[0] not in '-@' and not k: msg.append('EMOJI YOK')
        if msg: print(i,w,e,msg)
