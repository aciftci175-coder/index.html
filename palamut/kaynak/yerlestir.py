import re,shutil
from PIL import Image,ImageFilter,ImageDraw,ImageEnhance
P='/home/user/index.html/palamut/'
for f in('atlas.webp','title.webp'):shutil.copy('final/'+f,P+'assets/'+f)
s=open(P+'index.html').read();s=re.sub(r'const AT=\{.*?\};?(?=\n)',lambda m:'const AT='+open('final/atlas.json').read()+';',s,count=1)
w,h=Image.open('final/title.webp').size;s=re.sub(r'(alt="Kızıl" )width="\d+" height="\d+"',f'\\1width="{w}" height="{h}"',s);open(P+'index.html','w').write(s);print(w,h)
# simge
def icon(n,mask):
    k=4 if False else 1;S=1024;bg=Image.open(P+'assets/sky0.webp').convert('RGB');W,H=bg.size;q=min(W,H);bg=bg.crop(((W-q)//2,int((H-q)*.45),(W-q)//2+q,int((H-q)*.45)+q)).resize((S,S),3).filter(ImageFilter.GaussianBlur(9));bg=ImageEnhance.Brightness(bg).enhance(1.05).convert('RGBA')
    z=.80 if mask else 1.0;a=Image.open('icon_sq.png').convert('RGBA');a=a.crop(a.getbbox());f=880*z*.88/a.height;f=min(f,900*z*.9/a.width);a=a.resize((int(a.width*f),int(a.height*f)),3)
    sh=Image.new('RGBA',(S,S),(0,0,0,0));x,y=(S-a.width)//2,(S-a.height)//2;t=Image.new('RGBA',a.size,(10,25,5,150));t.putalpha(a.split()[3].point(lambda v:v*.6));sh.paste(t,(x+8,y+24),t);bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(22)));bg.alpha_composite(a,(x,y));return bg.convert('RGB').resize((n,n),3)
icon(192,0).save(P+'icon-192.png');icon(512,0).save(P+'icon-512.png');icon(512,1).save(P+'icon-maskable-512.png');icon(180,0).save(P+'apple-touch-icon.png')
