from ek import *
sunucu(8199); O='/home/claude/lila/kabuk/'; os.makedirs(O+'simge',exist_ok=True); H=open('/tmp/simge.html').read() if os.path.exists('/tmp/simge.html') else open('simge.html').read()
with sync_playwright() as p:
    b,pg=ac(p,1200,1700,1,'http://127.0.0.1:8199/index.html'); 
    pg.evaluate("""h=>{const m=h.match(/<style>([\\s\\S]*?)<\\/style>([\\s\\S]*)<\\/body>/);document.documentElement.style.overflow='visible';document.body.style.cssText='overflow:visible;height:auto';document.body.innerHTML='<style>'+m[1]+' *{animation:none!important}</style>'+m[2];const x=new Bebek(document.querySelector('.k .b'));x.giy({elb:'e_cicekli',ort:'o_pembe',bas:'t_gul',el:'h_kitap',hay:'p_kedi'});}""",H); pg.wait_for_timeout(1500)
    pg.locator('#a').screenshot(path=O+'simge/512.png'); pg.locator('#m').screenshot(path=O+'simge/maske.png'); pg.locator('#k').screenshot(path=O+'kapak.jpg',type='jpeg',quality=88); b.close()
from PIL import Image
i=Image.open(O+'simge/512.png').convert('RGB'); [i.resize((n,n),Image.LANCZOS).save(O+f'simge/{n}.png') for n in (192,180)]; i.save(O+'simge/512.png')
t=Image.new('RGB',(1200+520,640),'white'); t.paste(Image.open(O+'kapak.jpg'),(0,0)); t.paste(i.resize((300,300)),(1210,0)); t.paste(Image.open(O+'simge/maske.png').convert('RGB').resize((300,300)),(1210,310)); t.save('/home/claude/lila/v.jpg')
