# veri.js: icerik + katman yerleri + ses haritasi
import json,os
D='/home/claude/lila/'; V=json.load(open(D+'icerik/veri_ham.json')); V['katman']=json.load(open(D+'icerik/katman.json')); V['ses']=json.load(open(D+'icerik/sesharita.json')) if os.path.exists(D+'icerik/sesharita.json') else {}; V.pop('hafiza',None)
V['surum']=int(open(D+'ambar.txt').read())
open(D+'site/veri.js','w').write('const VERI='+json.dumps(V,ensure_ascii=False,separators=(',',':'))+';'); print(os.path.getsize(D+'site/veri.js'))
