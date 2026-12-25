# site/ klasöründen yayına hazır dist/ klasörünü üretir
import os,shutil,json,re,glob
D='/home/claude/lila/'; O=D+'dist/'; s=open(D+'surum.txt').read().strip(); a=open(D+'ambar.txt').read().strip(); U='https://ahmet571-es.github.io/lila/'
shutil.rmtree(O,ignore_errors=True); shutil.copytree(D+'site',O); shutil.copytree(D+'kabuk/simge',O+'simge'); shutil.copy(D+'kabuk/manifest.json',O); shutil.copy(D+'kabuk/kapak.jpg',O); shutil.copy(D+'kabuk/lisanslar.txt',O); open(O+'.nojekyll','w').close()
h=open(O+'index.html').read()
bas=f'''<meta name="description" content="Lila'nın kasabasında her şey okuyarak yapılır: notu oku, müşteriyi giydir, pastayı yap, kolyeyi diz. Birinci sınıflar için ücretsiz ve reklamsız okuma oyunu.">
<meta name="theme-color" content="#e9c9ee">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR"><meta property="og:url" content="{U}">
<meta property="og:title" content="Lila: Oku ve Süsle"><meta property="og:description" content="Notu oku, müşteriyi giydir, pastayı yap, kolyeyi diz! Okumadan ilerlenemeyen süsleme oyunu.">
<meta property="og:image" content="{U}kapak.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Lila"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<link rel="manifest" href="manifest.json"><link rel="icon" href="simge/192.png"><link rel="apple-touch-icon" href="simge/180.png"><link rel="canonical" href="{U}">'''
h=h.replace('<!--BAS-->',bas); h=re.sub(r'(href="stil\.css|src="[a-z]+\.js)"',lambda m:m.group(1)+'?s='+s+'"',h); open(O+'index.html','w').write(h)
kab=['./','index.html','stil.css?s='+s,'manifest.json','simge/192.png']+[f'{x}.js?s={s}' for x in ('veri','arac','ses','bebek','gorev','oyun','kasaba','buyuk')]
w=open(D+'kabuk/sw.js').read().replace('__SURUM__',s).replace('__AMBAR__',a).replace('__KABUK__',json.dumps(kab)); open(O+'sw.js','w').write(w)
L=[os.path.relpath(f,O) for k in ('i','f') for f in sorted(glob.glob(O+k+'/*'))]+[os.path.relpath(f,O)+'?s='+a for f in sorted(glob.glob(O+'p/*'))]
json.dump(L,open(O+'dosyalar.json','w')); print('surum',s,'ambar',a,'dosya',len(L),'MB',round(sum(os.path.getsize(os.path.join(r,f)) for r,_,fs in os.walk(O) for f in fs)/1e6,1))
