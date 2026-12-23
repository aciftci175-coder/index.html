import os;os.environ['P']='x'
from post import *
import post,sys
def imp(n):a=np.asarray(Image.open(f'art/{n}.png').convert('RGBA'))/255.;return np.asarray(Image.fromarray((a*255).astype(np.uint8)).resize((W,Hh),3))/255.
def vig(im,k=.45):return im*(1-k*((xx-.5)**2*2.2+(yy-.45)**2*1.1))[...,None]
f=imp('city')[...,:3];_s=np.clip(f[...,:1]-f[...,2:],0,1);_b=np.stack([np.asarray(Image.fromarray((f[...,c]*255).astype(np.uint8)).filter(ImageFilter.MedianFilter(25)))/255. for c in range(3)],-1);f=blur(_b+(f-_b)*.42,1.3);l=f.mean(-1,keepdims=True);sat=np.clip(f[...,:1]-f[...,2:],0,1)
cold=mix_=lambda a,b,t:a*(1-t)+b*t
t=np.clip(l*1.25,0,1);g=hexa('#07090c')*(1-t)**2+hexa('#46505a')*2*t*(1-t)+hexa('#c9b8a4')*t**2;g=g+sat*np.array([1.2,.62,.25])*.35
gl=np.exp(-((xx-.47)**2*7+(yy-.02)**2*2.6)*1.6)[...,None];g=g*(.42+.75*ss(1.05,.0,yy))[...,None]+gl*np.array([.50,.31,.18])*(.35+.65*t)
n=ss(-.3,.6,fb(W,Hh,2.4,4,6,7))[...,None];g=g+n*np.array([.20,.17,.15])*ss(.95,.25,yy)[...,None]*.7
g=g+blur(np.clip(g-.5,0,1),18)*.7;save(vig(g),'sky0')
T=imp('towers')
def towers(im,dark,light,haze,yoff,al=.95,s=1.):
    a=np.roll(T,int(yoff*Hh),0).copy();a[:max(0,int(yoff*Hh))]=0;l=a[...,:3].mean(-1,keepdims=True);sat=np.clip(a[...,:1]-a[...,2:3],0,1);c=hexa(dark)*(1-l)+hexa(light)*l;h=ss(.42,.72,yy)[...,None]*.85;c=c*(1-h)+hexa(haze)*h+sat*np.array([1.2,.65,.25])*.8;A=a[...,3:]*al;return im*(1-A)+c*A
s=grad([(0,'#1b2433'),(.3,'#4d5664'),(.5,'#b0784f'),(.6,'#d08a50'),(1,'#4a4038')],Hh,W);sun=np.exp(-((xx-.3)**2*1.2+(yy-.52)**2*2)*30)[...,None];s=s+sun*np.array([.45,.25,.08]);ci=ss(.05,.6,fb(W,Hh,3,14,6,3))*ss(.6,.15,yy)*.4;s=s*(1-ci[...,None])+ci[...,None]*np.array([.85,.62,.48])
s=towers(s,'#14171d','#a57a5c','#b5764a',.02);im=sea(s,2,'#b98560','#24262e',hz=.64);im+=blur(np.clip(im-.75,0,1),40)*.35;im+=np.exp(-((xx-.3)**2+(yy-.53)**2*1.5)*50)[...,None]*np.array([.22,.12,.02]);save(vig(im),'sky1')
s=grad([(0,'#080b10'),(.4,'#1c2630'),(.62,'#4e6069'),(1,'#1c252d')],Hh,W);w=fb(W,Hh,4,8,3,8);n=(fb(W,Hh,3.2,7,7,5)+w*.35)*.8;c=ss(-.5,.55,n);s=s*(.35+1.05*c[...,None]);e=np.clip(n-blur(n,14),-1,1)[...,None];s=s+e*.32*ss(.75,.3,yy)[...,None];gl=np.exp(-((xx-.7)**2*5+(yy-.28)**2*9)*3)[...,None]*c[...,None]*np.array([.16,.24,.34]);s+=gl
s=towers(s,'#05080b','#53656f','#4a5b64',.05);im=sea(s,4,'#5c6b75','#0a1016',n=130);save(vig(im,.6),'sky2')
p=Image.open('final/sky3.webp').convert('RGB');a=np.asarray(p)/255.;m=a.mean(-1,keepdims=True);a=(m+(a-m)*.72)*np.array([.86,.94,1.])*.8;save(vig(a,.5),'sky3') if not os.path.exists('final/s3ok') else 0;open('final/s3ok','w')
if not os.path.exists('final/s4ok'):
    a=np.asarray(Image.open('final/sky4.webp').convert('RGB'))/255.;m=a.mean(-1,keepdims=True);a=(m+(a-m)*.6)*np.array([.88,.92,1.05])*.8;save(vig(a,.5),'sky4');open('final/s4ok','w')
