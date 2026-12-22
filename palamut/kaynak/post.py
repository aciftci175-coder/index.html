import numpy as np,sys,os
from PIL import Image,ImageFilter
sys.argv=['post.py','z']
def fb(w,h,sx,sy,o=6,s=0,g=.5):
    r=np.random.default_rng(s);v=np.zeros((h,w));a=1;t=0
    for i in range(o):
        gx=int(np.ceil(sx*2**i))+3;gy=int(np.ceil(sy*2**i))+3;im=Image.fromarray(r.random((gy,gx)).astype(np.float32));n=np.asarray(im.resize((w,h),Image.BICUBIC,box=(1,1,1+sx*2**i,1+sy*2**i)));v+=a*n;t+=a;a*=g
    return v/t*2-1
hexa=lambda h:np.array([int(h[i:i+2],16)for i in(1,3,5)])/255.
def grad(st,h,w):
    y=np.linspace(0,1,h);return np.stack([np.interp(y,[s[0]for s in st],[hexa(s[1])[c]for s in st])for c in range(3)],-1)[:,None]*np.ones((1,w,1))
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def save(a,n,q=84):Image.fromarray((np.clip(a,0,1)*255+np.random.default_rng(1).random(a.shape)*.9).clip(0,255).astype(np.uint8)).save(f'final/{n}.webp',quality=q,method=6)
os.makedirs('final',exist_ok=True);W,Hh=1200,1500
from scipy.ndimage import gaussian_filter as gf
def blur(a,r):return gf(a.astype(np.float32),(r,r,0) if a.ndim==3 else r)
CL=[Image.open(f'art/cl{i}.png').convert('RGBA')for i in range(3)] if os.path.exists('art/cl2.png') else []
def sea(base,seed,tint,shade,hz=.62,n=150,haze=None,alpha=1.):
    """ufuktan öne doğru büyüyen bulut denizi"""
    r=np.random.default_rng(seed);im=base.copy();hzc=im[int(Hh*hz)].mean(0) if haze is None else hexa(haze)
    for i in range(n):
        d=(i+.5)/n;y=Hh*(hz+.0+(1.12-hz)*d**1.35)+r.normal(0,5);s=(.16+1.75*d**1.25)*r.uniform(.75,1.2);c=CL[r.integers(3)];w,h=int(c.width*s),int(c.height*s*.8);c=c.resize((w,h),Image.LANCZOS)
        if r.random()<.5:c=c.transpose(0)
        a=np.asarray(c)/255.;x=int(r.uniform(-w*.5,W-w*.5));yy=int(y-h*.55);x0,y0=max(0,x),max(0,yy);x1,y1=min(W,x+w),min(Hh,yy+h)
        if x1<=x0 or y1<=y0:continue
        a=a[y0-yy:y1-yy,x0-x:x1-x];L=a[...,:3].mean(-1,keepdims=True);q=L[a[...,3]>.5];lo,hi=np.percentile(q,[4,92]) if len(q)>50 else (.4,.95);L=np.clip((L-lo)/(hi-lo+1e-3),0,1)**1.15;col=hexa(shade)*(1-L)+hexa(tint)*L;f=np.exp(-d*3.2)*.85;col=col*(1-f)+hzc*f;al=a[...,3:]*alpha;im[y0:y1,x0:x1]=im[y0:y1,x0:x1]*(1-al)+col*al
    return im
yy,xx=np.mgrid[0:Hh,0:W]/np.array([Hh,W]).reshape(2,1,1)
def stars(n,seed,ymax=1.):
    r=np.random.default_rng(seed);a=np.zeros((Hh,W,3));x=r.integers(3,W-3,n);y=(r.random(n)*ymax*(Hh-6)+3).astype(int);b=r.random(n)**5*1.6+.12;t=r.random((n,1));c=np.array([.75,.85,1])*(1-t)+np.array([1,.86,.7])*t;np.add.at(a,(y,x),c*b[:,None]);g=blur(np.where(a>.7,a,0),2.2)*9+blur(np.where(a>1.1,a,0),8)*50;return a+blur(a,.7)*1.4+g
if __name__!='__main__':os.environ['P']='x'
A=set(os.environ.get('P','sky,forest').split(','))
if 'sky' in A:
    s=grad([(0,'#0f4f9e'),(.35,'#3f8bd0'),(.58,'#e9b98e'),(.66,'#e8a878'),(1,'#7f8fb8')],Hh,W);sun=np.exp(-((xx-.24)**2*1.0+(yy-.5)**2*1.6)*26)[...,None];s=s+sun*np.array([.22,.15,.05]);ci=ss(.12,.6,fb(W,Hh,3,14,6,3))*ss(.62,.2,yy)*.5;s=s*(1-ci[...,None])+ci[...,None]
    im=sea(s,2,'#fff0dc','#5f79ad');im+=blur(np.clip(im-.85,0,1),40)*.25;im+=np.exp(-((xx-.24)**2+(yy-.52)**2*1.5)*60)[...,None]*np.array([.16,.1,.02]);save(im,'sky1')
    s=grad([(0,'#10151f'),(.4,'#2c3a4b'),(.62,'#6f8592'),(1,'#3a4a58')],Hh,W);w=fb(W,Hh,4,8,3,8);n=fb(W,Hh,3.2,7,7,5)+w*.35;n=n*.8;c=ss(-.5,.55,n);s=s*(.45+.95*c[...,None]);e=np.clip(n-blur(n,14),-1,1)[...,None];s=s+e*.35*ss(.75,.3,yy)[...,None];gl=np.exp(-((xx-.7)**2*5+(yy-.3)**2*9)*3)[...,None]*c[...,None]*np.array([.10,.14,.2]);s+=gl
    im=sea(s,4,'#9aabba','#1a2430',n=130);im*=1-.25*abs(xx-.5)[...,None];save(im,'sky2')
    s=grad([(0,'#02040d'),(.45,'#0a1c3a'),(.62,'#1d4a63'),(1,'#0c1c30')],Hh,W);s=s+stars(1700,3,.62)*ss(.64,.4,yy)[...,None]
    au=np.zeros((Hh,W,3));X=np.arange(W)
    for k,(y0,amp,c1,c2,ht,st)in enumerate([(.47,.075,'#3dffa0','#8a4dff',.34,1.),(.36,.06,'#35f0c8','#c14dff',.27,.6),(.55,.03,'#7dffb0','#2fb8ff',.18,.6)]):
        cv=y0+amp*(fb(W,1,1.6,1,3,20+k)[0]*2.2)+.012*np.sin(X*.021+k);ray=.5+.5*fb(W,1,60,1,4,40+k,.75)[0]*1.7;env=.35+.65*ss(-.35,.35,fb(W,1,4,1,3,60+k)[0]);d=cv[None]-yy;hh=ht*(.55+.75*ray[None]);I=np.where(d>0,np.exp(-d/hh*3.2),np.exp(d*26))*(.35+.8*ray[None])*env[None]*st;t=ss(.15,1.1,d/hh)[...,None];au+=I[...,None]*(hexa(c1)*(1-t)+hexa(c2)*t)
    au=blur(au,1.6);s=s+au*.95+blur(au,38)*.5;im=sea(s,6,'#5f9aa8','#07122a',hz=.63,n=130,haze='#1d4a5e');im+=(blur(au.mean(1,keepdims=True)*np.ones((1,W,1)),30)*0);save(im,'sky3')
    q1=fb(W,Hh,3,4,7,11);q2=fb(W,Hh,3,4,7,12);ix=np.clip((xx*W+q1*170).astype(int),0,W-1);iy=np.clip((yy*Hh+q2*170).astype(int),0,Hh-1);n1=fb(W,Hh,2.6,3.4,8,13)[iy,ix];n2=fb(W,Hh,3.4,4.4,8,14)[iy,ix];n3=1-abs(fb(W,Hh,4,5,8,15)[iy,ix])*3.2
    s=grad([(0,'#03030b'),(1,'#0a0618')],Hh,W);d1=ss(-.08,.5,n1)[...,None];d2=ss(.0,.5,n2)[...,None];band=np.exp(-((yy-.55-(xx-.5)*.55)/.27)**2)[...,None];s=s+band*(d1*np.array([.75,.18,.55])+d2*np.array([.12,.35,.85])+d1*d2*np.array([1.,.55,.35])*1.1+np.clip(n3,0,1)[...,None]**3*d1*np.array([1,.6,.55])*.5);s*=(1-.7*ss(.1,.45,-n2)*band[...,0])[...,None];s=s+stars(3200,9)+blur(np.clip(s-.55,0,1),25)*.25;s=s/(1+.55*s);save(s*1.15,'sky4')
if 'forest' in A:
    f=np.asarray(Image.open('art/forest_raw.png').convert('RGB'))/255.;f=np.asarray(Image.fromarray((f*255).astype(np.uint8)).resize((W,Hh)))/255.
    # ışık huzmeleri: üst soldan radyal bulanıklık
    L=np.clip(f.mean(-1)-.62,0,1)*2.2;acc=np.zeros_like(L);px,py=W*.22,-Hh*.12;YY,XX=np.mgrid[0:Hh,0:W]
    small=np.asarray(Image.fromarray(L.astype(np.float32)).resize((W//2,Hh//2)));YY,XX=np.mgrid[0:Hh//2,0:W//2];dec=1;tot=0
    for i in range(70):
        t=1-i*.0105;ix=np.clip((px/2+(XX-px/2)*t),0,W//2-1).astype(int);iy=np.clip((py/2+(YY-py/2)*t),0,Hh//2-1).astype(int);acc2=small[iy,ix]*dec;tot+=dec;dec*=.975;small_acc=acc2 if i==0 else small_acc+acc2
    ray=np.asarray(Image.fromarray((small_acc/tot).astype(np.float32)).resize((W,Hh),Image.BICUBIC));ang=np.arctan2(xx*W-px,yy*Hh-py);sh=.5+.9*np.interp(ang,np.linspace(-1.6,1.6,300),np.random.default_rng(3).random(300));sh=blur(sh,3)
    f=f+ray[...,None]*sh[...,None]*np.array([1.,.92,.6])*.85*ss(1.1,.2,yy)[...,None]+blur(np.clip(f-.7,0,1),25)*.5;gl=np.exp(-((xx-.3)**2*3+(yy+.02)**2*2.2)*2.4)[...,None];f=np.clip(f,0,1)**1.55*np.array([1.02,1.0,.9])+gl*np.array([.42,.36,.14]);f*=(.62+.45*ss(1.05,.15,yy))[...,None];save(f,'sky0')
