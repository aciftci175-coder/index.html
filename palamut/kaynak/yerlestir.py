import re,shutil
from PIL import Image,ImageFilter,ImageDraw,ImageEnhance
P='/home/user/index.html/palamut/'
for f in['atlas.webp','ground.webp','station.webp']+[q+str(i)+'.webp' for q in('sky','bark') for i in range(5)]:shutil.copy('final/'+f,P+'assets/'+f)
s=open(P+'index.html').read();s=re.sub(r'const AT=\{.*?\};?(?=\n)',lambda m:'const AT='+open('final/atlas.json').read()+';',s,count=1)
open(P+'index.html','w').write(s)
# simge
def icon(n,mask):
    S=1024;q=Image.open('final/sky1.webp').convert('RGB').crop((150,330,950,1130)).resize((S,S),3).filter(ImageFilter.GaussianBlur(14));bg=ImageEnhance.Brightness(q).enhance(.8).convert('RGBA');a=Image.open('art/icon.png').convert('RGBA');w=a.width;a=a.crop((int(w*.36),int(w*.03),int(w*.98),int(w*.65)));z=int(S*(.86 if mask else 1.02));a=a.resize((z,z),3);r=Image.eval(a.convert('RGB'),lambda v:int(255*(1-(1-v/255)**1.7))).convert('RGBA');r.putalpha(a.split()[3]);bg.alpha_composite(r,((S-z)//2,S-z)) if z<=S else bg.alpha_composite(r.crop(((z-S)//2,z-S,(z-S)//2+S,z)));return bg.convert('RGB').resize((n,n),3)
icon(192,0).save(P+'icon-192.png');icon(512,0).save(P+'icon-512.png');icon(512,1).save(P+'icon-maskable-512.png');icon(180,0).save(P+'apple-touch-icon.png')
