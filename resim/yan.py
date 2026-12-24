import sys
from PIL import Image
o,h=sys.argv[1],int(sys.argv[2]); b=[]
for f in sys.argv[3:]:
    x=Image.open(f).convert('RGBA'); w=Image.new('RGBA',x.size,(255,0,200,255)) if x.getextrema()[3][0]<250 else None
    if w: w.alpha_composite(x); x=w
    x=x.convert('RGB'); b.append(x.resize((int(x.width*h/x.height),h)))
c=Image.new('RGB',(sum(x.width for x in b),h)); X=0
for x in b: c.paste(x,(X,0)); X+=x.width
c.save(o,quality=88); print(c.size)
