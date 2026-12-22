from lib import *
def ring(R1,r,z,C,m,sy=.42,n=90,k=16,wob=None):
    a=np.linspace(0,2*np.pi,n,endpoint=False)[:,None];b=np.linspace(0,2*np.pi,k)[None];q=R1+np.cos(b)*r;w=0 if wob is None else wob(a);surf(V(np.cos(a)*q,np.sin(a)*q*sy,z+np.sin(b)*r+w),C,m,True)
def disc(R1,z,C,m,sy=.42,dome=0,n=120,k=50):
    a=np.linspace(0,2*np.pi,n,endpoint=False)[:,None];t=np.linspace(0,1,k)[None];P=V(np.cos(a)*t*R1,np.sin(a)*t*R1*sy,z+dome*(1-t**2));surf(P,C(a,t) if callable(C) else C,m,True)
def lathe(rz,C,m,sy=.8,n=120,k=60,wob=0,lob=8):
    rz=np.asarray(rz,float);u=np.linspace(0,1,len(rz));t=np.linspace(0,1,k);r=np.interp(t,u,rz[:,0])[None];z=np.interp(t,u,rz[:,1])[None];ker=np.array([1,2,3,2,1])/9
    r=np.convolve(np.pad(r[0],2,'edge'),ker,'valid')[None];z=np.convolve(np.pad(z[0],2,'edge'),ker,'valid')[None]
    a=np.linspace(0,2*np.pi,n,endpoint=False)[:,None];r=r*(1+wob*np.cos(a*lob));P=V(np.cos(a)*r,np.sin(a)*r*sy,z+0*a);surf(P,C(a,t[None],P) if callable(C) else C,m,True);return P
CR=M
def petals(n,L,W,z,tilt,c1,c2,off=0,m=None):
    G=leafG(L,W,0,-.18,26,13);t=np.linspace(0,1,26)[:,None];s=np.linspace(-1,1,13)[None];C=mix(hx(c1),hx(c2),t+.12*np.sin(s*14));C=C*(.85+.15*np.cos(s*20))[...,None]
    many(G,[(rot('Z',i*2*np.pi/n+off)@rot('Y',-tilt),np.array([0,0,z])) for i in range(n)],C,m or M(.45,transl=.35,sheen=.2))
# --- bulut bahçesi: dev papatya ve ipek balon minder
def mush1():
    reset(24,sky=1.15);tube(bez([(0,0,-.3),(.12,0,.6),(0,0,1.45)]),np.linspace(.22,.17,24),hx('#5f9f35'),M(.5));
    for s in(-1,1):surf(leafG(1.25,.36,0,.25)@(rot('Z',0 if s>0 else np.pi)@rot('Y',-.45)).T+[0,-.1,.0],leafC('#7cc244','#35701a'),M(.4,transl=.35))
    petals(13,1.85,.42,1.45,.42,'#fff0f6','#ff6fae');petals(11,1.45,.36,1.52,.72,'#ffffff','#ffa3cc',.2)
    P,N=sphere((0,0,1.62),(.68,.68,.42),lambda D,P:mix(hx('#ffb21c'),hx('#ffe46a'),D[...,2]),M(.6),50);p,n,i=sample(P,N,6000,(N[...,2]>.1)*1.);hair(p,n,.13,mix(hx('#ff9a10'),hx('#ffec80'),R.random(6000)),rad=.022,droop=0,jit=.25)
    render('mush1',0,12,44,40,4.5)
def tramp1():
    reset(20,sky=1.15);cs=[hx(c) for c in('#ff6f91','#fff3e2','#ffc145','#fff3e2','#5fc6e8','#fff3e2')]
    def C(a,t,P):
        k=(np.floor((a/(2*np.pi)*12)%12).astype(int)%6);c=np.array(cs)[k];e=ss(.08,0,abs(((a/(2*np.pi)*12)%1)-.5)*-2+1);return np.broadcast_to(c,P.shape)*(1-.25*e*np.ones_like(t))[...,None]
    lathe([(.02,.0),(2.0,.0),(2.95,.35),(3.1,.95),(2.8,1.5),(1.9,1.72),(.8,1.62),(.02,1.56)],C,M(.32,sheen=.5,transl=.25,coat=.2),.44,n=240,wob=.022,lob=12)
    ring(2.98,.09,.55,hx('#d9a441'),M(.25,metal=1),.44);disc(.45,1.63,hx('#d9a441'),M(.25,metal=1),.44,.1)
    for i in range(12):a=i*np.pi/6+.13;x,y=np.cos(a)*3.0,np.sin(a)*3.0*.44;tube([(x,y,.5),(x*1.02,y-.02,.1)],.035,hx('#e8c070'),M(.6),8);sphere((x*1.02,y-.02,.02),.12,hx('#ff6f91'),M(.6),14)
    render('tramp1',0,8,70,32,4.2)
# --- fırtına: bakır yay ve fırtına davulu
def coil(R1,z0,z1,n,r,C,m,sy=.7):
    t=np.linspace(0,1,n*40);a=t*n*2*np.pi;tube(np.stack([np.cos(a)*R1,np.sin(a)*R1*sy,z0+(z1-z0)*t],1),r,C,m,12)
def mush2():
    reset(14,key=4.5,kc=(.9,.95,1),sc=(.6,.7,.9),sky=1.2,rim=5);cu=M(.22,metal=.95,bump=.12)
    lathe([(.02,-.25),(1.25,-.25),(1.3,.0),(1.05,.16),(.02,.18)],hx('#59626f'),M(.35,metal=.8,bump=.4));coil(.82,.15,1.75,4,.125,hx('#e08a4a'),cu)
    lathe([(.02,1.72),(1.3,1.72),(1.45,1.9),(1.3,2.1),(.02,2.14)],hx('#7b8796'),M(.28,metal=.85,bump=.2));disc(1.05,2.16,lambda a,t:mix(hx('#e8fbff'),hx('#3aa8ff'),t+0*a),M(.3,emis=1.6),.8)
    tube([(0,0,.1),(0,0,1.8)],.2,hx('#8fdcff'),M(.2,emis=2.2),16)
    for k in range(5):
        a=k*1.3+.2;z=np.linspace(.2,1.75,11);tube(np.stack([np.cos(a)*.5+R.normal(0,.13,11),-.65+R.normal(0,.05,11),z],1),.028,hx('#cfefff'),M(.3,emis=5),6)
    render('mush2',0,11,40,38,4.5)
def tramp2():
    reset(18,key=4.5,kc=(.9,.95,1),sc=(.6,.7,.9),sky=1.2,rim=5);me=M(.3,metal=.85,bump=.3)
    lathe([(.02,-.1),(2.3,-.1),(2.7,.2),(2.85,.8),(2.75,1.35),(2.6,1.4)],lambda a,t,P:mix(hx('#2f3742'),hx('#6e7b8c'),.5+fbm(P*2,4)),me,.44);ring(2.85,.2,1.42,hx('#d08a50'),M(.22,metal=.95),.44)
    def C(a,t):
        x=V(np.cos(a)*t*3,np.sin(a)*t*3,0*a);v=1-abs(noise(x*1.1,4)+.5*noise(x*2.3,9))*5;return mix(mix(hx('#0f4fae'),hx('#4db8ff'),t),hx('#f2fdff'),np.clip(v,0,1))
    disc(2.75,1.44,C,M(.25,emis=1.3,coat=.5),.44,.14,240,90)
    for i in range(14):a=-np.pi*i/13;sphere((np.cos(a)*2.9,np.sin(a)*2.9*.44,.75),.13,hx('#e0a060'),M(.25,metal=.95),14)
    for s in(-1,1):tube([(s*3.0,-.1,1.3),(s*3.25,-.1,1.75)],[.07,.04],hx('#c9d3de'),M(.2,metal=1),8);sphere((s*3.27,-.1,1.85),.16,hx('#bfeaff'),M(.2,emis=3.5),16)
    render('tramp2',0,8,74,32,4.2)
# --- kutup: buz mantarı yerine kar pınarı kristali ve kutup ışıklı buz halkası
def shard(x,y,h,r,tx,ty,c,m):
    a=np.arange(6)*np.pi/3+R.random();q=np.stack([np.cos(a)*r,np.sin(a)*r],1);v=np.concatenate([np.c_[q*.75,np.full(6,-.3)],np.c_[q,np.full(6,h*.62)],[[0,0,h]]])@(rot('Y',tx)@rot('X',ty)).T+[x,y,0];mesh(v,[(j,(j+1)%6,6+(j+1)%6,6+j) for j in range(6)]+[(6+j,6+(j+1)%6,12) for j in range(6)],hx(c),m,False)
def mush3():
    reset(16,key=3.6,kc=(.88,.95,1),sc=(.5,.75,1),sky=1.1,rim=5);g=M(.06,trans=.45,sss=.3,ssr=(.3,.7,1),sscale=.4,ior=1.31,coat=1)
    for i in range(11):a=i*2*np.pi/11;shard(np.cos(a)*.95,np.sin(a)*.7,R.uniform(.9,1.5),.24,np.cos(a)*.75,-np.sin(a)*.6,['#8fdcff','#4fb4f0','#c9f1ff'][i%3],g)
    P=lathe([(.35,-.2),(.45,.6),(.5,1.2),(1.5,1.5),(1.62,1.75),(1.2,2.15),(.6,2.32),(.02,2.36)],lambda a,t,P:mix(hx('#4aa8ea'),hx('#f4fcff'),ss(.35,.75,t+.06*fbm(P*3,3))),M(.3,sss=.5,ssr=(.4,.75,1),sscale=.3,coat=.5,bump=.2),.8)
    for i in range(16):a=-np.pi*(i+.5)/16;x,y=np.cos(a)*1.52,np.sin(a)*1.2;l=R.uniform(.25,.6);tube([(x,y,1.6),(x,y,1.55-l*.5),(x,y,1.5-l)],[.08,.05,.004],[.8,.95,1],M(.03,trans=.5,ior=1.31,coat=1),8)
    render('mush3',0,11,44,38,4.5)
def tramp3():
    reset(20,key=3.6,kc=(.88,.95,1),sc=(.5,.75,1),sky=1.1,rim=5);g=M(.07,trans=.45,sss=.3,ssr=(.3,.7,1),sscale=.4,ior=1.31,coat=1)
    for i in range(22):a=i*2*np.pi/22;shard(np.cos(a)*2.75,np.sin(a)*1.2,R.uniform(1.25,1.75),.42,np.cos(a)*.38,-np.sin(a)*.3,['#8fdcff','#4fb4f0','#d6f5ff'][i%3],g)
    def C(a,t):
        x=np.cos(a)*t;w=.5+.5*np.sin(x*7+np.sin(a)*t*4+fbm(V(x*3,np.sin(a)*t*3,0*x),3)*4);return mix(mix(hx('#0fb58c'),hx('#6affd0'),w),hx('#9a6bff'),ss(.55,1,t)*.8)
    disc(2.6,1.2,C,M(.2,emis=1.1,coat=1),.44,.16,240,90)
    n=5000;a=R.uniform(0,6.28,n);sn=V(np.cos(a)*R.uniform(2.6,3.0,n),np.sin(a)*1.25,0*a+1.2)
    ring(2.72,.17,1.2,hx('#f6fbff'),M(.6,sss=.5,ssr=(.5,.75,1),sscale=.2,bump=.5,bs=9),.44)
    render('tramp3',0,8,74,34,4.2)
# --- uzay: ışıldayan yıldız anası ve yerçekimi halkası
def mush4():
    reset(12,key=3.2,kc=(1,.9,1),sc=(.6,.5,1),sky=1.0,rim=6)
    for i in range(9):
        a=i*2*np.pi/9+.2;c=np.array([np.cos(a),np.sin(a)*.8]);p=bez([(c[0]*.35,c[1]*.35,1.5),(c[0]*.3,c[1]*.3,.7),(c[0]*1.1,c[1]*1.1,.35),(c[0]*1.15,c[1]*1.15,-.2)],30);tube(p,np.linspace(.13,.06,30),mix(hx('#ff62d8'),hx('#54e6ff'),np.linspace(0,1,30)[None]),M(.3,emis=.7,coat=.6),12);sphere(p[-1],.13,hx('#8ff4ff'),M(.2,emis=2.5),14)
    tube([(0,0,-.1),(0,0,1.5)],[.2,.32],hx('#b45cff'),M(.3,emis=.9),16)
    def C(a,t,P):
        k=mix(hx('#5a1fd0'),hx('#ff4fc4'),ss(.35,.95,1-t)+.0*a);rib=ss(.90,1,np.cos(a*12))*(t<.93);k=mix(k,hx('#ffb0f2'),rib*.6);sp=(np.cos(a*12+np.pi)>.82)*(abs(((t*7)%1)-.5)<.24)*(t>.42)*(t<.93);return mix(k,hx('#a8fbff'),sp*1.)
    lathe([(.3,1.35),(1.1,1.25),(1.62,1.2),(1.7,1.42),(1.55,1.85),(1.1,2.3),(.55,2.52),(.02,2.58)],C,M(.12,coat=1,emis=.45,sss=.2),.85,n=360,k=120,wob=.02,lob=12)
    for i in range(24):a=i*np.pi/12;sphere((np.cos(a)*1.68,np.sin(a)*1.68*.85,1.24),.09,hx('#8ff4ff'),M(.2,emis=3),12)
    render('mush4',0,12,44,40,4.5)
def tramp4():
    reset(18,key=3.8,kc=(1,.95,1),sc=(.6,.55,1),sky=1.2,rim=6);me=M(.24,metal=.8,bump=.05,coat=.3)
    a0=np.linspace(0,2*np.pi,241)[:-1]
    lathe([(1.2,-.15),(2.5,-.1),(3.0,.25),(3.15,.65),(2.95,1.0),(2.55,1.08),(2.4,1.0)],lambda a,t,P:mix(hx('#d6dae8'),hx('#39405a'),(np.cos(a*8)>.93)*.9+(abs(t-.5)<.03)*.9),me,.44,n=240,k=90)
    ring(2.98,.07,.55,hx('#ff5ad0'),M(.2,emis=4),.46);ring(2.48,.08,1.12,hx('#7df3ff'),M(.2,emis=4),.44)
    def C(a,t):
        q=np.sin(t*26)*.5+.5;h=(abs(np.sin(a*6))<.10)*.8;return mix(mix(hx('#2a0f7a'),hx('#3fd8ff'),q*.75+h),hx('#ffffff'),ss(.35,0,t))
    disc(2.42,1.05,C,M(.15,emis=1.7,coat=1),.44,.12,240,120)
    for i in range(3):ring(2.1-.35*i,.035,1.4+.22*i,hx(['#7df3ff','#b48bff','#ff7fe0'][i]),M(.2,emis=3.5),.44,k=8)
    for i in range(8):
        a=-np.pi*(i+.5)/8;x,y=np.cos(a)*3.02,np.sin(a)*3.02*.46;sphere((x,y,.8),.1,hx('#ffd76a'),M(.2,emis=2.5),12)
    for s in(-1,0,1):tube([(s*1.7,-.45,-.05),(s*1.75,-.45,-.4)],[.34,.2],hx('#454c66'),me,18);sphere((s*1.76,-.45,-.45),(.2,.2,.12),hx('#7df3ff'),M(.2,emis=4),14)
    render('tramp4',0,8,74,36,4.2)
if __name__=='__main__':
    for n in sys.argv[1].split(','):globals()[n]()
