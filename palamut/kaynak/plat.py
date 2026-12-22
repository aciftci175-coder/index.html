from lib import *
def log(seed,c1,c2,L=7.3,rad=.8,yaw=-7,wet=.75):
    u=np.linspace(0,2*np.pi,260,endpoint=False)[:,None];x=np.linspace(-L/2,L/2,300)[None];o=seed*11.
    ang=V(np.cos(u)*2.6,np.sin(u)*2.6,x*.55+o);n=ridge(ang*1.5,5,seed);n2=fbm(V(np.cos(u)*1.2,np.sin(u)*1.2,x*.5+o),3,seed+5);d=(n-.35)*.24+n2*.16;r=rad+d-.0*(x);r=r*(1-.0*x)
    P=V(x*np.ones_like(u),np.cos(u)*r,np.sin(u)*r);Q=rot('Z',math.radians(yaw));P=P@Q.T+[0,0,-.88];C=mix(hx(c2)*.35,hx(c1)*1.15,ss(.1,.72,n)+n2*.35);surf(P,C,M(wet,bump=.5,bs=5,bstretch=(.6,3,3)),True)
    # kesit
    for sx in(-1,1):
        ed=P[:,-1 if sx>0 else 0];c=ed.mean(0);q=np.linspace(0,1,50)[None,:,None];E=ed[:,None]*q+c*(1-q)+Q@np.array([sx*.05,0,0])*(1-q**6);rr=q[...,0]*np.ones((260,1));w=rr*22+fbm(V(np.cos(u)*rr*2,np.sin(u)*rr*2,o),4)*4
        surf(E if sx>0 else E,mix(hx('#d9a566'),hx('#8a5527'),.5+.5*np.sin(w))*(.75+.35*(1-rr[...,None])),M(.8,bump=.3),True)
    return P,normals(P,True)
def up(P,N):
    if N[...,2].reshape(-1)[P[...,2].argmax()]<0:N=-N
    return N
def moss(P,N,k,c1,c2,seed,lo=.15,L=(.16,.36),amp=1.3):
    N=up(P,N);f=fbm(P*[.9,.9,1.4]+seed*7,4,seed);w=ss(lo,lo+.4,N[...,2]+f*amp);p,n,i=sample(P,N,k,w);g=fbm(p*1.6+seed,3,3)
    hair(p-n*.03,n,R.uniform(*L,k)*(1+g*.8),mix(hx(c1),hx(c2),.5+g*1.4+R.normal(0,.22,k)),rad=.018,droop=.55,jit=.45,m=M(.6,transl=.4))
def grass(k,seed,c1,c2,z=-.1,L=(.4,.9),w=3.3):
    p=V(R.uniform(-w,w,k),R.uniform(-.5,.3,k),np.full(k,z-.12));p=p[fbm(p*[.8,.1,.1]+seed*3,3,seed)>-.05];k=len(p);hair(p,np.tile([0,-.15,1.],(k,1)),R.uniform(*L,k),mix(hx(c1),hx(c2),R.random(k)),rad=.028,droop=.35,jit=.3,seg=7,m=M(.45,transl=.45))
def flower(c,n,s,c1,c2,k=5):
    q=frame(n,spin=R.random()*6)
    for a in range(k):
        g=leafG(.36,.2,0,-.4,16,9);surf((g@rot('Z',a*2*np.pi/k).T)*s@q.T+c,mix(hx(c1),hx(c2),np.linspace(1,0,16)[:,None]**1.6*np.ones((16,9))),M(.5,sss=.2,sscale=.05,transl=.3))
    sphere(np.asarray(c)+q[:,2]*.05*s,.07*s,hx('#f2b21c'),M(.6),12)
def shroom(x,y,z,s):
    tube([(x,y,z-.1),(x+.03*s,y,z+.35*s)],.07*s,hx('#e9dcc0'),M(.6));u=1;sphere((x+.03*s,y,z+.33*s),(.26*s,.26*s,.2*s),hx('#c8702a'),M(.25,coat=.6),24,part=.55)
def rock(seed,c1,c2,sx=3.65,sz=.78,sharp=0,m=None,cut=.0):
    def D(d):return (fbm(d*1.6+seed*5,5,seed)*.55+ (ridge(d*2.3+seed,4,seed)-.5)*(.25+sharp))
    u=np.linspace(0,2*np.pi,300,endpoint=False)[:,None];v=np.linspace(1e-3,np.pi-1e-3,150)[None];d=V(np.cos(u)*np.sin(v),np.sin(u)*np.sin(v),np.cos(v)*np.ones_like(u));e=np.sign(d)*abs(d)**.75
    w=D(d);P=e*[sx,1.15,sz]*(1+w*.35)[...,None];P[...,2]=np.minimum(P[...,2],.50+w*.06);P=P+[0,0,-.62];C=mix(hx(c2),hx(c1),.5+fbm(P*1.7+seed,5,2)*1.5);surf(P,C,m or M(.5,bump=.6,bs=4),True);return P,normals(P,True)
def solid(b,v):
    s=b*3+v+1;reset(17,**[dict(),dict(kc=(1,.9,.8),sky=1.15),dict(key=2.6,kc=(.85,.92,1),sc=(.5,.6,.8),sky=.9,rim=3.4),dict(key=3,kc=(.8,.92,1),sc=(.45,.7,1),sky=1.05,rim=4),dict(key=3,kc=(1,.85,1),sc=(.55,.4,1),sky=.8,rim=4)][b])
    if b==0:
        P,N=log(s,'#c08a58','#5a3820');moss(P,N,30000,'#5f9f1c','#c6ee55',s,lo=.62);grass(200,s,'#4f9018','#b4e04e')
        for i in range(2+v):shroom(R.uniform(-2.6,2.6),-.45,-.12,R.uniform(.8,1.3))
    if b==1:
        P,N=log(s,'#c8916c','#6a4430');moss(P,N,16000,'#7f9a3a','#c9d878',s,lo=.45);
        for i in range(26):
            x=R.uniform(-3.2,3.2);y=R.uniform(-.75,.1);flower((x,y,-.02-abs(y)*.35+R.uniform(0,.12)),(R.normal(0,.35),-1+R.normal(0,.3),.9),R.uniform(1,1.5),'#ffffff' if i%3 else '#ffd9e6','#ff7fae')
        for i in range(9):x=R.uniform(-3,3);surf(leafG(.6,.17,0,.3)@(rot('Z',R.uniform(0,6))@rot('Y',-.4)).T+[x,-.3,0],leafC('#8fca45','#3f7d1c'),M(.4,transl=.4))
    if b==2:
        P,N=rock(s,'#a3b2c8','#4a566b',m=M(.16,coat=.9,bump=.6,bs=4));moss(P,N,13000,'#4f8a5c','#b4dca0',s,lo=.62);grass(110,s,'#3f6a50','#9cc0a0',L=(.35,.7))
    if b==3:
        P,N=rock(s,'#bfe6ff','#3f93d0',m=M(.08,trans=.55,sss=.3,ssr=(.3,.7,1),sscale=.6,ior=1.31,bump=.3,bs=3),sharp=.25)
        u=np.linspace(-3.6,3.6,260)[:,None];w=np.linspace(-1,1,70)[None];e=np.sqrt(np.clip(1-(u/3.62)**6,0,1));y=w*1.12*e;drip=(.28+.3*fbm(V(u*1.3,0*u,0*u+s),3))*np.ones_like(w);z=.05+fbm(V(u*1.1,y*1.1,0*u+s),4)*.12-ss(.55,1,abs(w))**2*(drip+.25);S=V(u*np.ones_like(w),y,z);surf(S[:,::-1],hx('#f4faff'),M(.6,sss=.6,ssr=(.5,.75,1),sscale=.3,bump=.25,bs=22))
        for i in range(17):x=R.uniform(-3.1,3.1);l=R.uniform(.35,.95);tube([(x,-.72,-.75),(x,-.72,-.95-l)],[.1,.004],[.85,.95,1],M(.03,trans=.9,ior=1.31),10)
    if b==4:
        P,N=rock(s,'#8468b0','#2c1c4a',sharp=.3,m=M(.4,bump=.8,bs=5))
        for i in range(20):
            x=R.uniform(-3.1,3.1);y=R.uniform(-.8,.2);l=R.uniform(.3,.95)*(1.2 if y>-.35 else .8);r=l*.2+.04;a=np.arange(6)*np.pi/3;c=np.stack([np.cos(a)*r,np.sin(a)*r],1);q=rot('Y',R.normal(0,.4)+x*.07)@rot('X',.25-.7*y*-1);z0=-.22;v_=np.concatenate([np.c_[c,np.full(6,-.3)],np.c_[c*.92,np.full(6,l*.7)],[[0,0,l]]])@q.T+[x,y,z0];F=[(j,(j+1)%6,6+(j+1)%6,6+j) for j in range(6)]+[(6+j,6+(j+1)%6,12) for j in range(6)];cc=hx(['#ff4fc0','#b04bff','#ff8fe0'][i%3]);mesh(v_,F,cc,M(.05,trans=.45,emis=.55,coat=1),False)
    render(f'p{b}{v}',0,-6,92,42)
def dry():
    reset(17);P,N=log(40,'#c0a888','#6a5238',rad=.55,wet=.95);
    for x,a in((-1.8,.7),(1.4,-.5)):tube(bez([(x,0,-.5),(x+a*.4,-.1,.05),(x+a,-.1,.35)]),np.linspace(.16,.05,24),hx('#8f7656'),M(.9,bump=.5))
    render('dry',0,-7,92,36)
if __name__=='__main__':
    if os.environ.get('ONE'):
        for b in range(5):solid(b,0)
        dry()
    else:
        for b in range(5):
            for v in(0,1,2):solid(b,v)
        dry()
