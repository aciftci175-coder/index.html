import json,glob,numpy as np,os
from PIL import Image,ImageFilter,ImageDraw
meta={}
for f in sorted(glob.glob('art/meta_*.json*'),key=lambda f:(any(k in f for k in('meta_tech',)),f)): # yeni modeller eskileri ezer
    if 't1' not in f and '_kurye' not in f and '_ikon' not in f:meta.update(json.load(open(f)))
for k in range(6):
    for q in ('r','r2','f','f2','c','s','x'):meta[f's{k}{q}']=[-49,-73,94,88]
im={n:Image.open(f'art/{n}.png').convert('RGBA') for n in meta if os.path.exists(f'art/{n}.png')}
for n in list(im):
    if n.startswith(('bark','title','ground','wing','icon','mush','tramp')) and n not in('mush0','mush1','mush2','mush3','mush4','tramp0','tramp1','tramp2','tramp3','tramp4') or (n[0]=='h' and n[1:2].isdigit()):im.pop(n)
_f=im['branch1'];_f=_f.resize((_f.width//2,_f.height//2),3);_p=Image.new('RGBA',(_f.width+24,_f.height+24));_p.paste(_f,(12,12));_k=np.asarray(_p.filter(ImageFilter.GaussianBlur(3))).copy();_k[...,:3]=(5,6,8);im['fg']=Image.fromarray(_k);meta['fg']=[meta['branch1'][0]-12,meta['branch1'][1]-12,meta['branch1'][2]+24,meta['branch1'][3]+24]
# kuru dalı kırık çizgisinden ikiye böl
for dn in('dry','dry1','dry2','dry3','dry4'):
    d=im.pop(dn);k=d.width/92;r=np.random.default_rng(4+len(im));pts=[(d.width/2+r.normal(0,2.6*k),y) for y in np.linspace(-2,d.height+2,14)]
    for nm,edge in((dn+'L',0),(dn+'R',d.width)):
        m=Image.new('L',d.size,0);ImageDraw.Draw(m).polygon([(edge,-2)]+pts+[(edge,d.height+2)],fill=255);q=d.copy();q.putalpha(Image.fromarray(np.minimum(np.asarray(m),np.asarray(d)[...,3])));im[nm]=q;meta[nm]=meta[dn]
for q in('mush','tramp'):im[q]=im.pop(q+'0');meta[q]=meta[q+'0']
def gain(q,k,sat=1.):
    a=np.asarray(q).astype(float)/255;c=1-(1-a[...,:3])**k;m=c.mean(-1,keepdims=True);a[...,:3]=m+(c-m)*sat;return Image.fromarray((a.clip(0,1)*255).astype(np.uint8))
for n in list(im):
    k={'p0':1.35,'p2':1.5,'p4':1.0,'s0':1.9,'s1':1.3,'s2':2.0,'s4':1.5,'ba':1.6,'bo':1.7,'bi':1.6,'ey':1.2,'be':1.4,'wa':1.4,'dr':1.1,'fe':1.5,'la':1.4}.get(n[:2])
    if k:im[n]=gain(im[n],k,1.05)
for v in range(3): # son gemi: koyu, yıpranmış zırh
    q=gain(im[f'omega{v}'],1.12,1.1);im[f'omega{v}']=q.resize((q.width*26//36,q.height*26//36),3)
_s=np.asarray(im.pop('station')).astype(float)/255;_l=_s[...,:3].mean(-1,keepdims=True);_w=np.clip((_s[...,0:1]-_s[...,2:3])*2.2,0,1);_s[...,:3]=_s[...,:3]*(1-_w)*(.42+.38*_l)*np.array([.93,.97,1.08])+_s[...,:3]*_w
Image.fromarray((_s.clip(0,1)*255).astype(np.uint8)).save('final/station.webp',quality=86,method=6)
# bulut basamaklar havaya göre: fırtına bulutu, kar bulutu, bulutsu
for v in(0,1):
    a=np.asarray(im[f'cp{v}']).astype(float)/255;l=a[...,:3].mean(-1,keepdims=True)
    for b_,lo,hi,p_ in((2,(.07,.09,.12),(.46,.53,.60),1.6),(3,(.10,.22,.30),(.62,.80,.86),1.6),(4,(.07,.07,.14),(.50,.50,.72),1.7)):
        t=np.clip(l,0,1)**p_;c=np.array(lo)*(1-t)+np.array(hi)*t;im[f'cp{v}_{b_}']=Image.fromarray((np.dstack([c,a[...,3]]).clip(0,1)*255).astype(np.uint8));meta[f'cp{v}_{b_}']=meta[f'cp{v}']
for v in(0,1): # alt kentte duman, çatılarda gün batımı buharı
    a=np.asarray(im[f'cp{v}']).astype(float)/255;t=np.clip(a[...,:3].mean(-1,keepdims=True),0,1)**1.7;c=np.array((.17,.16,.17))*(1-t)+np.array((.66,.59,.54))*t;im[f'cp{v}']=Image.fromarray((np.dstack([c,a[...,3]])*255).astype(np.uint8))
for v in range(3):
    a=np.asarray(im[f'cl{v}']).astype(float)/255;t=np.clip(a[...,:3].mean(-1,keepdims=True),0,1)**1.8;c=np.array((.14,.15,.19))*(1-t)+np.array((.80,.58,.43))*t;im[f'cl{v}']=Image.fromarray((np.dstack([c,a[...,3]*.85])*255).astype(np.uint8))
for v,q,d_ in((0,.45,.62),(1,.35,.6)):
    a=np.asarray(im[f'planet{v}']).astype(float)/255;m_=a[...,:3].mean(-1,keepdims=True);a[...,:3]=((m_+(a[...,:3]-m_)*q)*np.array([.95,.97,1.08])*d_).clip(0,1);im[f'planet{v}']=Image.fromarray((a*255).astype(np.uint8))
def put(n,a,w,h):im[n]=Image.fromarray((a.clip(0,1)*255).astype(np.uint8));meta[n]=[-w/2,-h/2,w,h]
Y,X=np.mgrid[0:256,0:256]/127.5-1;R=np.hypot(X,Y);A=np.arctan2(Y,X)
from post import fb
n=fb(256,256,6,6,5,3);sp=.5+.5*np.sin(A*3+np.log(R+.02)*6.5+n*2.2);disk=np.clip((R-.2)/.12,0,1)*np.clip((1-R)/.62,0,1);hot=np.clip(1-(R-.2)/.45,0,1)[...,None];c=np.array([.35,.12,.85])*(1-hot)+np.array([1,.78,.95])*hot;al=np.clip(disk*(.25+1.1*sp**1.6),0,1);ring=np.exp(-((R-.235)/.025)**2);core=np.clip((.235-R)/.02,0,1);rgb=c*(.55+.7*sp[...,None])+ring[...,None];rgb=rgb*(1-core[...,None]);put('hole',np.dstack([rgb,np.maximum(np.maximum(al,ring),core)]),124,124)
g=np.clip(1-R,0,1)
for nm,co in(('gW',(1,1,1)),('gO',(1,.55,.12)),('gY',(1,.85,.35)),('gP',(.75,.4,1)),('gC',(.55,.9,1)),('gR',(1,.25,.1))):
    a=(g**2.6)[::4,::4];put(nm,np.dstack([np.ones((64,64,3))*np.array(co),a]),20,20)
n=fb(256,256,4,4,5,9);a=np.clip((1-R)*1.5+n*.8-.25,0,1)**1.2*.8;put('smoke',np.dstack([np.ones((256,256,3))*(.9+.1*n[...,None]),a])[::2,::2],20,20)
put('shadow',np.dstack([np.zeros((64,64,3)),(g[::4,::4]**1.1)*.75]),20,20)
# küçük yaprak ve taç yaprağı parçacıkları
from PIL import ImageOps
for nm,c1,c2 in(('petal',(.55,.5,.47),(.25,.23,.22)),('chip',(1,.62,.3),(.45,.2,.08))):
    w=np.clip(1-abs(X)**1.0,0,1)**.6*.42;a=np.clip((w-abs(Y))*14,0,1);t=np.clip(abs(Y)*1.8+.2*(np.sin(X*18+abs(Y)*20)>.6),0,1)[...,None];put(nm,np.dstack([np.array(c1)*(1-t)+np.array(c2)*t,a])[::3,::3],10,10)
out={};items=[]
for n,i in im.items():
    m=meta[n];k=i.width/m[2];a=np.asarray(i)[...,3]>6;ys,xs=np.where(a);x0,x1,y0,y1=max(0,xs.min()-1),min(i.width,xs.max()+2),max(0,ys.min()-1),min(i.height,ys.max()+2);c=i.crop((x0,y0,x1,y1))
    if n.startswith('cl') or n.startswith('branch'):pass
    items.append((n,c,[m[0]+x0/k,m[1]+y0/k,(x1-x0)/k,(y1-y0)/k]))
items.sort(key=lambda t:-t[1].height);W=2048;x=y=2;rh=0;S=Image.new('RGBA',(W,8000))
for n,c,m in items:
    if x+c.width+4>W:x=2;y+=rh+4;rh=0
    S.paste(c,(x,y));out[n]=[x,y,c.width,c.height]+[round(v,2)for v in m];x+=c.width+4;rh=max(rh,c.height)
S=S.crop((0,0,W,y+rh+2));print('atlas',S.size)
S.save('final/atlas.webp',quality=88,alpha_quality=92,method=6)
json.dump(out,open('final/atlas.json','w'),separators=(',',':'))
for b in range(5):
    if os.path.exists(f'art/bark{b}.png'):
        a=np.asarray(Image.open(f'art/bark{b}.png').convert('RGBA')).astype(float)/255;a[...,:3]*=a[...,3:];T=1200;o=a.shape[0]-T;t=np.linspace(0,1,o)[:,None,None];t=t*t*(3-2*t);q=a[:T].copy();q[:o]=a[T:T+o]*(1-t)+a[:o]*t;al=q[...,3:];q[...,:3]=q[...,:3]/np.maximum(al,1e-4);Image.fromarray((q.clip(0,1)*255).astype(np.uint8)).resize((300,800),Image.LANCZOS).save(f'final/bark{b}.webp',quality=82,method=6)
Image.open('art/ground.png').save('final/ground.webp',quality=86,method=6)
