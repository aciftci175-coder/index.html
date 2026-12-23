from lib import *
from spring import ring,disc,lathe,coil,shard
G=lambda c,e=5:(hx(c),M(.3,emis=e))
def box(o,sz,C,m,q=None,bev=.04):
    q=np.eye(3) if q is None else np.asarray(q);x,y,z=sz;bev=min(bev,x*.8,y*.8,z*.8);v=[]
    for zz,i in((-z,bev),(-z+bev,0),(z-bev,0),(z,bev)):
        for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):v.append([sx*(x-i),sy*(y-i),zz])
    v=np.array(v)@q.T+np.asarray(o,float);F=[(3,2,1,0),(12,13,14,15)]+[(4*l+j,4*l+(j+1)%4,4*l+4+(j+1)%4,4*l+4+j) for l in range(3) for j in range(4)]
    C=np.asarray(C);mesh(v,F,C if C.ndim==1 else hx(C),m,False)
def slab(x0,x1,y0,y1,z0,z1,C,m,am=.06,s=0,nu=160,f=2.2):
    """aşınmış yüzeyli blok: üst+ön+alt tek yüzey, uçlar kapalı"""
    u=np.linspace(x0,x1,nu)[:,None];pr=[(y1,z1)]+[(y,z1) for y in np.linspace(y1,y0,26)]+[(y0,z) for z in np.linspace(z1,z0,26)]+[(y,z0) for y in np.linspace(y0,y1,8)];pr=np.array(pr);P=V(u*np.ones(len(pr)),pr[:,0][None],pr[:,1][None]);n=fbm(P*f+s,5);P=P+V(0*n,n*am,n*am*(P[...,2]<z1-.01));c=C(P) if callable(C) else C
    surf(P,c,m)
    for i,e in((0,-1),(-1,1)):
        q=P[i];cen=q.mean(0);r=np.stack([cen*(1-k)+q*k+np.array([e*.0,0,0]) for k in(0,.5,1)],0);surf(r,(c[i] if np.ndim(c)>1 else c)*.8 if np.ndim(c)>1 else c*.8,m)
rust=lambda a,b,s,lo=.0,hi=.25:(lambda P:mix(mix(hx(a),hx(a)*1.5,fbm(P*3+s,4)+.3),mix(hx(b),hx('#2a1208'),fbm(P*6+s,4)+.4),ss(lo,hi,fbm(P*1.6+s*3,5))))
LIT=dict(sky=1.0,rim=6,kc=(1,.93,.85),sc=(.6,.72,.9),gc=(.2,.22,.26))
def cable(a,b,sag,r,c,m):a=np.array(a,float);b=np.array(b,float);tube(bez([a,(a+b)/2+[0,0,-sag],b],16),r,hx(c),m,8)
def p0(v): # paslı çelik iskele
    reset(16,key=4,**LIT);s=3+v;m=M(.5,metal=.55,bump=.35,bs=6);C=rust('#59636d','#9a4a20',s,.05,.3);slab(-3.6,3.6,-1.05,1.0,-.16,.0,C,m,.02,s)
    for zz in(-.16,-.92):slab(-3.55,3.55,-1.0,-.45,zz-.10,zz,C,m,.02,s+zz)
    slab(-3.5,3.5,-.78,-.70,-.95,-.15,C,m,.02,s+5)
    for x in np.linspace(-3.2,3.2,7):box((x,-.9,-.54),(.05,.10,.32),hx('#4a5058'),m)
    for x in np.linspace(-3.4,3.4,24):sphere((x,-1.06,-.09),(.045,.03,.045),hx('#8b939b'),M(.3,metal=.9),8)
    for x in np.arange(-3.3,3.4,.24):box((x,-.05,.03),(.03,.92,.035),hx('#5b646d'),m,bev=.01)
    c,e=G(['#ff3b24','#ffb052','#ff3b24'][v],6);x0=[-2.6,.4,-1.0][v];tube([(x0,-1.09,-.34),(x0+2.2,-1.09,-.34)],.055,c,e,10)
    for i in range(3+v):x=R.uniform(-3,2);cable((x,-.8,-1.0),(x+R.uniform(.6,1.5),-.7,-1.0),R.uniform(.7,1.6),.05,'#14171a',M(.5))
    if v==1:box((2.2,-.6,-1.35),(.5,.35,.38),hx('#3a4149'),m);tube([(2.0,-.97,-1.3),(2.4,-.97,-1.3)],.05,*G('#8fffcf',5),8)
    if v==2:
        for k in range(8):x=-3.3+k*.32;box((x,-1.07,-.98),(.09,.02,.09),hx('#e8b024') if k%2 else hx('#17191b'),M(.5),rot('Y',.5),bev=.01)
def p1(v): # kırık beton döşeme, inşaat demiri, cam korkuluk
    reset(16,key=4.4,sky=1.05,rim=6,kc=(1,.86,.72),sc=(.75,.72,.85),gc=(.42,.3,.24));s=20+v;m=M(.85,bump=.7,bs=5);n=240;u=np.linspace(0,2*np.pi,n,endpoint=False)[:,None];t=np.linspace(0,1,120)[None]
    sg=lambda x,p:np.sign(x)*abs(x)**p;e=1+.05*fbm(V(np.cos(u)*3+s,np.sin(u)*3,0*u),4);dn=t*(1.0+.9*np.clip(fbm(V(np.cos(u)*1.6,np.sin(u),0*u+s),4)+.25,0,1));k=1-.30*t**2*(1+fbm(V(np.cos(u)*2.4,np.sin(u)*2.4,t*2+s),4));P=V(sg(np.cos(u),.35)*3.6*e*k,sg(np.sin(u),.5)*1.2*e*k,-dn-.02);P=P+V(np.cos(u),np.sin(u),0*u)*((ridge(P*1.6+s,4)-.5)*.25*ss(.12,.3,t))[...,None];col=mix(hx('#8f8b86'),hx('#54504d'),.4+fbm(P*2.5,5)*1.4)*(1-.5*ss(.02,.0,abs(t-.13)))[...,None];surf(P,col,m,True)
    r_=np.linspace(0,1,30)[None];T=P[:,:1]*r_[...,None];T[...,2]=-.02;surf(T,mix(hx('#a39e97'),hx('#6f6a66'),.4+fbm(T*2+s,5)*1.5),m,True)
    for i in range(13):
        x=R.uniform(-3.1,3.1);a=np.array([x,R.uniform(-.7,-.2),-.7]);b=a+[R.normal(0,.45),-.45,-R.uniform(.3,1.0)];tube(bez([a,(a+b)/2+[R.normal(0,.2),-.2,0],b],12),.045,hx('#7a3d1c'),M(.6,metal=.5,bump=.5),7)
    for x in(-3.0,-1.0,1.0,3.0) if v!=1 else (-3.0,-1.6):box((x,.85,.38),(.05,.05,.42),hx('#30353a'),M(.35,metal=.8))
    if v!=1:box((0,.85,.42),(2.0 if v else 3.0,.02,.30),hx('#8fb0bb'),M(.05,trans=.4,alpha=.4,coat=1),bev=.01)
    tube([(-2.4+v,-1.24,-.13),(-.6+v,-1.24,-.13)],.045,*G('#ffb052',5),8)
def p2(v): # ıslak trafo köprüsü, seramik yalıtkanlar
    reset(17,key=3.4,sky=1.1,rim=8,kc=(.86,.93,1),sc=(.55,.68,.9),gc=(.16,.2,.26));s=40+v;m=M(.16,metal=.7,coat=1,bump=.3,bs=5);C=lambda P:mix(hx('#2f3944'),hx('#8796a6'),.35+fbm(P*2+s,5)*1.3)
    slab(-3.6,3.6,-1.1,1.0,-.42,.0,C,m,.025,s);slab(-3.1,3.1,-.95,.8,-.75,-.4,C,m,.03,s+3)
    for x in np.linspace(-3.3,3.3,12):box((x,-1.12,-.21),(.12,.03,.14),hx('#5d6b79'),m)
    for i,x in enumerate(np.linspace(-2.5,2.5,4)):
        for k in range(4):sphere((x,-.45,-.88-k*.2),(.30-k*.03,.30-k*.03,.085),hx('#5a2a1c') if v!=1 else hx('#d9dee2'),M(.1,coat=1),24)
        c,e=G('#7fd0ff',5);sphere((x,-.45,-1.72),(.10,.10,.10),c,e,14)
    for x in np.arange(-3.3,3.4,.42):box((x,0,.02),(.16,.9,.03),hx('#53606d'),m,bev=.01)
    for i in range(5):x=R.uniform(-3,3);sphere((x,R.uniform(-.7,.2),.045),(R.uniform(.25,.6),.2,.012),hx('#9fc4e6'),M(.01,metal=.6,coat=1),20)
    tube([(-3.4,-1.13,-.36),(3.4,-1.13,-.36)],.03,*G('#7fd0ff',4),8)
def snowcap(s,w=3.68,d=1.2,z=.1):
    u=np.linspace(0,2*np.pi,280,endpoint=False)[:,None];t=np.linspace(0,1,70)[None];sg=lambda x,p:np.sign(x)*abs(x)**p;dr=.16+.36*np.clip(fbm(V(np.cos(u)*4,np.sin(u)*3,0*u+s),3)+.35,0,1);r=np.where(t<.85,t/.85,1+.03*np.sin((t-.85)/.15*3.14));P=V(sg(np.cos(u),.45)*w*r,sg(np.sin(u),.6)*d*r,z-.10*t**4-np.where(t>.85,(t-.85)/.15,0)*dr);P[...,2]+=fbm(P*[1,1,0]*1.1+s,4)*.10*(t<.85);surf(P,hx('#eef4f8'),M(.6,sss=.5,ssr=(.5,.75,1),sscale=.3,bump=.3,bs=22),True)
def p3(v): # buz tutmuş çelik
    reset(17,key=3.4,sky=1.05,rim=6,kc=(.85,.94,1),sc=(.5,.72,1),gc=(.2,.26,.34));s=60+v;m=M(.25,metal=.6,coat=.8,bump=.4);C=lambda P:mix(hx('#3d4c5a'),hx('#c3dbe8'),ss(-.1,.35,fbm(P*2+s,5)));slab(-3.5,3.5,-1.0,.9,-.5,-.02,C,m,.03,s);slab(-3.3,3.3,-.8,-.7,-1.15,-.45,C,m,.03,s+2);slab(-3.4,3.4,-1.0,-.5,-1.27,-1.13,C,m,.03,s+4)
    for x in np.linspace(-3,3,6):box((x,-.9,-.82),(.06,.10,.32),hx('#8fa9b8'),m)
    snowcap(s)
    for i in range(26):x=R.uniform(-3.3,3.3);z=-1.25 if i%2 else -.35;l=R.uniform(.3,1.15);tube([(x,-1.0,z),(x,-1.0,z-l*.5),(x,-1.0,z-l)],[.10,.06,.004],[.75,.92,1],M(.03,trans=.6,ior=1.31,coat=1),9)
    x0=-2+v;tube([(x0,-1.06,-.60),(x0+1.4,-1.06,-.60)],.045,*G('#ff3b24',5),8)
def p4(v): # yörünge gövde paneli
    reset(17,key=5,sky=.85,rim=8,kc=(1,.96,.9),sc=(.35,.42,.7),gc=(.16,.14,.24));s=80+v;w=M(.4,metal=.2,coat=.3,bump=.05);m=M(.3,metal=.85)
    for i in range(5):
        x=-2.88+i*1.44;box((x,-.05,-.2),(.68,1.0,.2),mix(hx('#c9ced4'),hx('#8c939b'),R.random()),w,bev=.05);box((x+R.uniform(-.2,.2),-.2,.01),(.3,.4,.03),hx('#5b626b'),m)
    a=np.linspace(0,1,70)[:,None];b=np.linspace(0,1,34)[None];P=V(-3.0+6*a,-.95+.3*b*0-.12*np.sin(b*3),-.42-b*.75*(1-.25*abs(2*a-1)**3));cr=ridge(P*[3,3,4]+s,4);P[...,1]-=(cr-.5)*.28;surf(P,hx('#d8962e'),M(.18,metal=1,bump=.8,bs=6))
    for x in(-2.7,-.9,.9,2.7):tube([(x,-.8,-.4),(x*.9,-.7,-1.2)],.06,hx('#aab2bb'),m,8)
    tube([(-2.6,-.72,-1.2),(2.6,-.72,-1.2)],.08,hx('#aab2bb'),m,10)
    for sd in((-1,1),(-1,),(1,))[v]:
        for i in range(2):box((sd*(2.4+.0),-.45,-1.35-i*.0),(.75,.03,.28),hx('#14204a'),M(.1,metal=.5,coat=1),rot('X',.3));box((sd*2.4,-.49,-1.35),(.012,.03,.28),hx('#8c939b'),m,rot('X',.3))
    for i in range(4):x=-2.9+i*1.9;c,e=G(['#ff3b24','#c58bff','#7df3ff'][(i+v)%3],6);sphere((x,-1.06,-.2),(.09,.05,.09),c,e,12)
def dry(b):
    reset(15,key=4,**LIT);s=100+b;u=np.linspace(-3.6,3.6,260)[:,None];y=np.linspace(-1,.9,60)[None]
    if b==0: # paslı oluklu sac
        z=.10*np.sin(u*7.5)-.05;P=V(u*np.ones_like(y),y+.18*fbm(V(u*2,0*u,0*u+s),4)*np.ones_like(y),z*np.ones_like(y));surf(P,rust('#6d6660','#a5491a',s,-.1,.2)(P),M(.7,metal=.4,bump=.5));surf(P[:,:2]*[1,1,1]+[[[0,0,0],[0,0,-.13]]],hx('#6e3214'),M(.8));tube([(-3.4,-.5,-.28),(3.4,-.5,-.28)],.09,hx('#4a2a1a'),M(.7,bump=.5),8)
    if b in(1,3): # çatlak cam / buz levha
        tint='#a8c4c8' if b==1 else '#a9dcf5';box((0,0,-.1),(3.55,.95,.09),hx(tint),M(.06,trans=.35,alpha=.75,coat=1),bev=.03)
        for i in range(9):
            p=np.array([R.uniform(-1.5,1.5),-.2,.0]);d=R.uniform(0,6.28)
            for k in range(5):q=p+[math.cos(d)*R.uniform(.3,.8),math.sin(d)*.35,0];q=np.clip(q,[-3.4,-.95,0],[3.4,.9,0]);tube([p,q],.018,[1,1,1],M(.3,emis=.5),5);p=q;d+=R.normal(0,.5)
        for k in range(9):x0=R.uniform(-3.4,3.2);tube([(x0,-.97,-.0),(x0+R.normal(0,.2),-.97,-.18)],.022,[1,1,1],M(.3,emis=.5),5)
        for x in(-3.3,3.3):box((x,-.2,-.24),(.16,.6,.07),hx('#2b3036'),M(.3,metal=.8))
    if b==2: # tel kafes
        m=M(.3,metal=.85)
        for x in np.arange(-3.5,3.6,.3):tube([(x,-.95,-.06),(x+.25,.9,-.06)],.028,hx('#8a96a3'),m,6);tube([(x+.25,-.95,-.06),(x,.9,-.06)],.028,hx('#8a96a3'),m,6)
        for yy in(-.97,.9):tube([(-3.6,yy,-.07),(3.6,yy,-.07)],.075,hx('#5d6b79'),m,10)
        for x in(-2,.5,2.4):tube(bez([(x,-.97,-.1),(x+.1,-1,-.4),(x+R.normal(0,.3),-1,-.6)],8),.03,hx('#8a96a3'),m,6)
    if b==4: # yırtık güneş paneli
        for i in range(9):box((-3.2+i*.8,0,-.08+R.normal(0,.02)),(.37,.92,.035),mix(hx('#101c4a'),hx('#2a3f8f'),R.random()),M(.1,metal=.4,coat=1),rot('Y',R.normal(0,.05)));box((-3.2+i*.8,-.93,-.08),(.37,.02,.05),hx('#d8962e'),M(.25,metal=.9))
        tube([(-3.5,.0,-.2),(3.5,0,-.2)],.07,hx('#aab2bb'),M(.3,metal=.9),8)
# --- düşmanlar
def rotor(c,r,f,m):
    disc_=np.linspace(0,2*np.pi,60,endpoint=False)[:,None];t=np.linspace(0,1,12)[None];surf(V(np.cos(disc_)*t*r,np.sin(disc_)*t*r,0*t)+c,hx('#c9d3da'),M(.3,alpha=.13));a=f*1.05+c[0]
    for k in(0,np.pi):q=rot('Z',a+k);surf(V(np.linspace(0,r,14)[:,None],np.linspace(-.07,.07,5)[None],.04*np.linspace(-1,1,5)[None])@q.T+c,hx('#15181b'),M(.4))
def drone(f,name='bird',body='#23282e',eye='#ff3b24'):
    reset(-4 if name=='bird' else 6,key=4.4,**LIT);pose(rot('Z',math.radians(-28))@rot('Y',math.radians(10 if name=='bird' else 0)));m=M(.35,metal=.4,coat=.4,bump=.05);mt=M(.25,metal=.9)
    p,n,fc=blob([((0,0,0),(1.0,.62,.34)),((.55,0,-.02),(.55,.46,.30)),((-.75,0,.1),(.5,.36,.24))],.05,3);mesh(p,fc,hx(body),m)
    for s in(-1,1):
        for x in(.95,-.95):
            e=np.array([x*1.25,s*1.45,.32]);tube([(x*.4,s*.3,.08),e],[.13,.07],hx(body)*1.4,m,10);tube([e+[0,0,-.14],e+[0,0,.16]],[.15,.12],hx('#7a848e'),mt,14);rotor(e+[0,0,.22],.92,f+x,mt);a=np.linspace(0,2*np.pi,50);tube(e+[0,0,.18]+np.stack([np.cos(a),np.sin(a),0*a],1)*.98,.045,hx(body)*1.6,m,6)
    sphere((.98,0,-.12),(.30,.32,.30),hx('#0a0b0d'),M(.05,coat=1),30);c,e_=G(eye,8);sphere((1.21,0,-.12),(.11,.13,.13),c,e_,18);tube([(1.02,-.42,.16),(1.02,.42,.16)],.035,c,e_,8)
    for s in(-1,1):tube([(-.2,s*.3,-.25),(-.1,s*.42,-.62),(.5,s*.42,-.66)],.04,hx('#5b646d'),mt,8)
    if name=='bird':tube([(.2,0,-.34),(1.0,0,-.42)],[.10,.06],hx('#4a525a'),mt,12)
    pose()
def sentinel(f):
    reset(4,key=4,**LIT);m=M(.25,metal=.5,coat=.6,bump=.04);sphere((0,0,0),(1.25,1.25,1.25),lambda D,P:mix(hx('#2a2f37'),hx('#8b95a0'),(fbm(D*2,3)+.4))*(1-.8*((abs(D[...,2]-.42)<.018)|(abs(D[...,2]+.42)<.018)|(abs(D[...,0]*.8+D[...,2]*.3)<.014)))[...,None],m,90)
    sphere((0,-.86,0),(.72,.46,.72),hx('#07080a'),M(.04,coat=1),50);c,e=G('#ff3b24',9);tube([(np.cos(a)*.42,-1.24,np.sin(a)*.42) for a in np.linspace(0,2*np.pi,50)],.05,c,e,8);sphere((0,-1.27,0),(.17,.08,.17),c,e,20)
    for j,(R1,q) in enumerate(((1.85,rot('X',.35)@rot('Y',.25+f*.35)),(2.25,rot('X',-.2)@rot('Y',-.5-f*.35)))):
        a=np.linspace(0,2*np.pi,120);tube(np.stack([np.cos(a)*R1,np.sin(a)*R1*.9,0*a],1)@q.T,.075,hx('#aab4be'),M(.2,metal=.95),10)
        for k in range(6):b=k*np.pi/3+f*.35;p=q@np.array([np.cos(b)*R1,np.sin(b)*R1*.9,0]);box(p,(.18,.14,.12),hx('#30363d'),m,q@rot('Z',b));sphere(p+[0,-.14,0],(.055,.05,.055),c,e,8)
    render(f'eye{f}',0,0,54,54,4.5)
def mine():
    reset(10,key=4.2,**LIT);m=M(.4,metal=.6,bump=.3);sphere((0,0,1.25),(1.15,1.05,.95),lambda D,P:mix(hx('#23272c'),hx('#6a5a4c'),fbm(D*3,5)+.35)*(1-.7*(abs(D[...,2]-.05)<.03))[...,None],m,60)
    for i in range(20):
        z=1-(i+.5)/20*1.1;a=i*2.39996;d=np.array([math.sqrt(1-z*z)*math.cos(a),math.sqrt(1-z*z)*math.sin(a),z]);p=d*[1.13,1.03,.93]+[0,0,1.25];tube([p-d*.05,p+d*.16,p+d*.55],[.15,.11,.008],mix(hx('#5c636b'),hx('#d9dee2'),np.array([0,.4,1.])[None]),M(.25,metal=.9),12)
    for i in range(6):
        a=i*np.pi/3+.3;d=np.array([math.cos(a),math.sin(a)*.8,0]);k=d*1.75+[0,0,.95];tube([d*.8+[0,0,.95],k,d*2.1+[0,0,-.02]],[.12,.10,.05],hx('#4a525a'),m,10);sphere(k,(.14,)*3,hx('#8b939b'),M(.3,metal=.9),12)
    c,e=G('#ff3b24',9);tube([(np.cos(a)*1.13,np.sin(a)*1.03-.02,1.28) for a in np.linspace(3.6,5.8,40)],.06,c,e,8);sphere((0,-.95,1.72),(.14,.1,.14),c,e,14);render('beetle',0,10,54,42,4.5)
# --- zıplatıcılar
def base(w,h,c='#3a4149'):lathe([(.02,-.2),(w,-.2),(w*1.04,h*.5),(w*.94,h),(.02,h+.02)],hx(c),M(.35,metal=.65,bump=.25))
def mush0():
    reset(15,key=4.2,**LIT);base(1.35,.3);mt=M(.15,metal=1);tube([(0,0,.2),(0,0,1.0)],.5,hx('#5a636c'),M(.35,metal=.7),28);tube([(0,0,1.0),(0,0,1.9)],.33,hx('#e3e8ec'),mt,28)
    for s in(-1,1):tube([(s*.85,0,.2),(s*.85,0,1.1)],.17,hx('#8c2a18'),M(.3,coat=.6),14);tube([(s*.85,0,1.1),(s*.85,0,1.85)],.09,hx('#e3e8ec'),mt,12)
    lathe([(.02,1.85),(1.45,1.85),(1.55,2.05),(1.45,2.28),(.02,2.3)],lambda a,t,P:mix(hx('#e8b024'),hx('#17191b'),(np.sin(a*9+P[...,2]*7)>0)*1.*(t>.2)*(t<.85)),M(.5,metal=.3,bump=.3));disc(1.3,2.32,hx('#4b535b'),M(.5,metal=.6,bump=.8,bs=14),.8);ring(1.38,.05,2.33,*G('#ff3b24',5),sy=.8);render('mush0',0,11,42,38,4.5)
def mush1():
    reset(17,key=4.2,**LIT);lathe([(1.0,-.2),(1.5,-.15),(1.55,.9),(1.4,1.9),(1.55,2.1),(1.35,2.15),(1.2,1.9)],lambda a,t,P:mix(hx('#6f757b'),hx('#a9562a'),ss(0,.3,fbm(P*2,4))),M(.45,metal=.5,bump=.35));disc(1.25,1.75,hx('#0b0c0e'),M(.6),.8)
    for k in range(7):q=rot('Z',k*2*np.pi/7);surf(V(np.linspace(.2,1.2,16)[:,None],np.linspace(-.28,.28,7)[None],np.linspace(-.12,.12,7)[None])@q.T*[1,.8,1]+[0,0,1.92],hx('#aab4be'),M(.25,metal=.9))
    for r_ in(.45,.85,1.25):ring(r_,.035,2.1,hx('#d9dee2'),M(.25,metal=.9),.8)
    sphere((0,0,2.0),(.24,.2,.16),hx('#ffb052'),M(.3,emis=3),16);render('mush1',0,11,42,38,4.5)
def mush3():
    reset(15,key=3.6,sky=1.05,rim=6,kc=(.85,.94,1),sc=(.5,.72,1),gc=(.2,.26,.34));base(1.35,.3,'#56687a')
    for a in np.arange(5)*np.pi/4+np.pi:x,y=np.cos(a)*.85,np.sin(a)*.6;lathe_=0;tube([(x,y,.2),(x,y,.35),(x,y,1.5),(x,y,1.7)],[.26,.3,.3,.18],mix(hx('#dfe9ef'),hx('#7fc4ea'),.3),M(.2,metal=.5,coat=.6),20);tube([(x,y-.31,.5),(x,y-.31,1.3)],.05,*G('#5fd8ff',5),8)
    lathe([(.02,1.7),(1.35,1.7),(1.5,1.9),(1.35,2.15),(.02,2.2)],hx('#b9cfdc'),M(.25,metal=.6,coat=.6,bump=.4));disc(1.15,2.22,lambda a,t:mix(hx('#e8fbff'),hx('#48b8ff'),t+0*a),M(.2,emis=1.5),.8);
    for i in range(14):a=-np.pi*(i+.5)/14;l=R.uniform(.2,.5);x,y=np.cos(a)*1.42,np.sin(a)*1.12;tube([(x,y,1.8),(x,y,1.75-l)],[.07,.004],[.8,.95,1],M(.03,trans=.5,coat=1),7)
    render('mush3',0,11,42,38,4.5)
def mush4():
    reset(15,key=4.6,sky=.9,rim=8,kc=(1,.96,.9),sc=(.35,.42,.7),gc=(.16,.14,.24));lathe([(.02,-.2),(.9,-.2),(1.5,.25),(1.45,.55),(.9,.75),(.02,.78)],hx('#c9ced4'),M(.35,metal=.4,coat=.4));c,e=G('#c58bff',6)
    for k,(r_,z) in enumerate(((.75,.95),(1.0,1.35),(1.25,1.75))):ring(r_,.11,z,hx('#59606a'),M(.2,metal=.95),.8);ring(r_,.045,z+.11,c,e,.8)
    tube([(0,0,.7),(0,0,2.1)],[.10,.2],c,e,12);disc(1.3,2.15,lambda a,t:mix(hx('#ffffff'),hx('#8b4dff'),ss(0,.8,t)+0*a)*(.6+.4*np.cos(t*30))[...,None],M(.2,emis=1.8,alpha=.85),.8,.1)
    for a in(-2.4,-1.57,-.74):tube([(np.cos(a)*1.4,np.sin(a)*1.1,.4),(np.cos(a)*1.5,np.sin(a)*1.2,2.1)],.055,hx('#aab2bb'),M(.25,metal=.9),8)
    render('mush4',0,11,42,38,4.5)
def tramp0():
    reset(17,key=4.2,**LIT);slab(-2.9,2.9,-1.1,1.0,-.2,.12,rust('#4a525a','#8a4420',5),M(.5,metal=.5,bump=.3),.02,5)
    for x in(-2.2,-.75,.75,2.2):
        t=np.linspace(0,1,130);a=t*5*2*np.pi;tube(np.stack([x+np.cos(a)*.42,-.35+np.sin(a)*.36,.15+t*1.05],1),.075,hx('#b9c2ca'),M(.2,metal=1),9)
    slab(-3.1,3.1,-1.15,1.05,1.2,1.45,lambda P:mix(hx('#e8b024'),hx('#17191b'),(np.sin(P[...,0]*4.2+P[...,2]*6)>0)*1.*(P[...,1]<-1.0)+(P[...,1]>=-1.0)*.8),M(.5,metal=.3,bump=.4),.015,9)
    for x in np.arange(-2.8,2.9,.35):box((x,-.05,1.47),(.05,.95,.03),hx('#6a737c'),M(.35,metal=.8),bev=.01)
    for s in(-1,1):tube([(s*3.0,-1.18,1.32),(s*2.2,-1.18,1.32)],.055,*G('#ff3b24',6),8)
    render('tramp0',0,7,70,30,4.2)
def tramp1():
    reset(21,key=4.2,**LIT);lathe([(2.4,-.25),(2.95,-.1),(3.1,.6),(2.95,1.25),(2.75,1.3),(2.6,1.0)],lambda a,t,P:mix(hx('#7d8389'),hx('#a9562a'),ss(.05,.35,fbm(P*1.6,4)))*(1-.6*(np.cos(a*10)>.97))[...,None],M(.4,metal=.55,bump=.25),.46,n=200);disc(2.7,.75,hx('#07080a'),M(.7),.46)
    for k in range(11):q=rot('Z',k*2*np.pi/11);surf(V(np.linspace(.5,2.55,22)[:,None],np.linspace(-.36,.36,7)[None],np.linspace(-.13,.13,7)[None])@q.T*[1,.46,1]+[0,0,1.0],mix(hx('#59626b'),hx('#c9d1d8'),np.linspace(0,1,22)[:,None]),M(.22,metal=.95))
    sphere((0,0,1.12),(.62,.3,.22),hx('#30363d'),M(.3,metal=.8),24);ring(2.86,.06,1.32,*G('#ffb052',5),sy=.46);render('tramp1',0,7,70,32,4.2)
# --- eşyalar
def items():
    reset(8,key=4,**LIT);lathe([(.02,-1.15),(.55,-1.15),(.62,-1.0),(.62,-.85),(.5,-.8)],hx('#59626b'),M(.25,metal=.95),1,n=60);lathe([(.5,.8),(.62,.85),(.62,1.0),(.5,1.15),(.02,1.2)],hx('#59626b'),M(.25,metal=.95),1,n=60);c,e=G('#ffc23a',3.2);tube([(0,0,-.85),(0,0,.85)],.5,c,e,30)
    for a in(-2.4,-.75):tube([(np.cos(a)*.56,np.sin(a)*.56,-.9),(np.cos(a)*.56,np.sin(a)*.56,.9)],.06,hx('#30363d'),M(.3,metal=.8),8)
    render('honey',0,0,20,30,5)
    reset(6,key=4.2,**LIT);m=M(.3,metal=.4,coat=.5,bump=.03);lathe([(.02,2.5),(.35,2.3),(.72,1.6),(.85,.6),(.85,-1.0),(.7,-1.35),(.5,-1.4)],lambda a,t,P:mix(hx('#2a2f36'),hx('#ff3b24'),((P[...,2]>1.0)&(P[...,2]<1.22))*1.)*(1-.7*(abs(P[...,2]+.2)<.03))[...,None],m,1);lathe([(.45,-1.35),(.55,-1.6),(.78,-2.2),(.7,-2.2),(.4,-1.6)],hx('#8b939b'),M(.25,metal=1),1);disc(.6,-2.0,*G('#ffb052',4),1)
    for a in(0,np.pi):q=rot('Z',a+.35);box(q@np.array([1.05,0,-.9]),(.32,.06,.62),hx('#454c55'),m,q)
    for s in(-1,1):tube([(s*.25,-.84,.9),(s*.25,-.84,-.8)],.05,hx('#8b939b'),M(.25,metal=1),8)
    render('rocket',0,0,34,54)
    drone(1,'dand','#c9ced4','#7df3ff');
    for s in(-1,1):tube([(s*.45,-.1,-.3),(s*.3,-.1,-1.7)],.045,hx('#30363d'),M(.4),8)
    tube([(-.5,-.1,-1.75),(.5,-.1,-1.75)],.10,hx('#ff3b24'),M(.5),10);render('dand',0,-4,56,42,4.2)
    reset(10,key=4.2,**LIT);v=np.linspace(0,np.pi,50);pts=np.concatenate([[(1.05,0,-1.5),(1.05,0,-1.0)],np.stack([np.cos(v)*1.05,0*v,np.sin(v)*1.05-.1],1),[(-1.05,0,-1.0),(-1.05,0,-1.5)]]);tube(pts,.45,hx('#262b31'),M(.3,metal=.5,coat=.6),32)
    for s in(-1,1):tube([(s*1.05,0,-1.15),(s*1.05,0,-1.8)],.47,hx('#dfe4e8'),M(.15,metal=1),32);ring_=0;tube([(s*1.05+np.cos(a)*.48,np.sin(a)*.48,-1.12) for a in np.linspace(0,2*np.pi,40)],.05,*G('#ff3b24',5),8)
    tube([(np.cos(a)*1.05,-.45,np.sin(a)*1.05-.1) for a in np.linspace(.4,2.74,30)],.05,*G('#7df3ff',4),8);render('mag',0,-3,40,42)
    reset(6,key=4.2,**LIT);a=np.arange(7)*np.pi/3+np.pi/6;hx_=np.stack([np.cos(a),0*a,np.sin(a)],1);P=np.stack([hx_*k+[0,-y,0] for k,y in((1.55,0),(1.5,.25),(1.25,.32),(.02,.4))],1);surf(P,mix(hx('#2a3138'),hx('#59626b'),np.array([[0,1,.3,.1]])),M(.3,metal=.5,coat=.6));c,e=G('#7df3ff',5);tube(hx_*1.36+[0,-.33,0],.055,c,e,8);tube(hx_*.72+[0,-.42,0],.05,c,e,8);sphere((0,-.45,0),(.22,.1,.22),c,e,18);render('shield',0,0,40,40)
    reset(5,key=4,**LIT);tube([(-1.0,0,0),(-.6,0,0),(.4,0,0),(1.0,0,0)],[.12,.22,.22,.03],mix(hx('#ff8a3a'),[1,1,1],np.array([0,.3,.7,1])[None]),M(.2,emis=3),16);render('seed',0,0,24,12,6)
    for i in range(2): # sarkan kablolar ve vinç kolu
        reset(0,key=2.5,sky=.5,rim=4,kc=(1,.8,.6),sc=(.4,.5,.6),gc=(.1,.1,.12));m=M(.5,metal=.5,bump=.3)
        if i==0:
            for z in(3.2,1.4):tube([(-14,0,z+.5),(9,0,z)],.2,hx('#3a332d'),m,8)
            for k in range(16):x=-14+k*1.45;tube([(x,0,3.7-k*.02),(x+1.4,0,1.85-k*.02)] if k%2 else [(x,0,1.9),(x+1.4,0,3.65)],.11,hx('#4a3a2e'),m,6)
            cable((7,0,1.4),(7,0,-3.6),0,.07,'#15181b',m);box((7,0,-4),(.7,.4,.45),hx('#8a4420'),m);tube([(8.8,-.2,2.2),(9.0,-.2,2.2)],.22,*G('#ff3b24',9),12)
        else:
            for k in range(9):y=R.uniform(-.5,.5);cable((-14,y,R.uniform(1,5)),(R.uniform(3,13),y,R.uniform(3,6)),R.uniform(4,9),R.uniform(.07,.2),['#15181b','#22282e','#3a2018'][k%3],m)
            for k in range(5):x=-9+k*4;sphere((x,-.6,1.2-abs(k-2)*-.5),(.2,)*3,*G('#ffb052',7),12)
        render(f'branch{i}',0,0,290,130,2)
def facade(b):
    A=[('#4a4038','#c46a35','#ffb465'),('#7a6a62','#b88468','#ffd9a0'),('#2f3a45','#6d7f90','#9fd8ff'),('#5a6c7a','#c9dde8','#bfeaff'),('#59606a','#c9ced4','#c58bff')][b];reset(0,key=2.6,sky=.8,rim=5,kc=(1,.93,.85),sc=(.55,.65,.85),gc=(.2,.2,.24));r=np.random.default_rng(b+5);m=M(.75,bump=.5,bs=3) if b not in(2,4) else M(.25,metal=.5,coat=.6,bump=.3);HT=40.;n=int(47/HT*8)+4
    z=np.linspace(-26,26,700)[:,None];x=np.linspace(-7.4,7.4,120)[None];zz=z%HT;P=V(x*np.ones_like(z),.1*fbm(V(x*.6,zz*.4,0*x),4),z);surf(P,mix(hx(A[0])*.45,hx(A[0]),.5+fbm(V(x*.7,zz*.35,0*x+b),5)*1.3),m)
    cells=[(i,j,r.random(),r.random()) for j in range(10) for i in range(4)]
    for k in(-1,0,1):
        for i,j,q,w in cells:
            zc=-20+j*4+k*HT+2
            if abs(zc)>27:continue
            xc=-5.4+i*3.6;box((xc,-.35,zc+1.25),(1.75,.35,.16),hx(A[0])*.9,m)
            if q<.62:
                box((xc,-.15,zc),(1.2,.12,.85),hx('#14181c'),M(.35,metal=.7));lit=w<.42;box((xc,-.29,zc),(1.05,.03,.70),hx(A[2])*(.35+w) if lit else hx('#1a232b'),M(.2,emis=1.3 if lit else 0,coat=1),bev=.01);box((xc,-.33,zc),(.04,.04,.72),hx('#14181c'),m)
            elif q<.78:
                box((xc,-.75,zc-.1),(.95,.6,.6),hx('#8b939b')*.6,M(.5,metal=.4,bump=.2))
                for g in range(5):box((xc,-1.36,zc-.45+g*.2),(.75,.03,.05),hx('#22282e'),m)
            elif q<.86:box((xc,-.4,zc),(1.3,.3,1.0),hx(A[1])*.7,m)
        for xx,rr in((-7.0,.35),(6.9,.28),(1.75,.16)):tube([(xx,-.7,-20+k*HT-.1),(xx,-.7,20+k*HT+.1)],rr,hx(A[1])*.6,M(.45,metal=.5,bump=.4),14)
        for j in range(5):z_=-18+j*8+k*HT;box((-7.0,-.7,z_),(.45,.45,.14),hx('#30363d'),m)
        c,e=G(['#ff3b24','#ffb052','#7fd0ff','#5fd8ff','#c58bff'][b],5);tube([(4.05,-.9,-9+k*HT),(4.05,-.9,-3+k*HT)],.13,c,e,10)
        if b==3:
            for i,j,q,w in cells:
                zc=-20+j*4+k*HT+2
                if abs(zc)<27:sphere((-5.4+i*3.6,-.55,zc+1.42),(1.8,.4,.22),hx('#eef4f8'),M(.6,sss=.3),18)
    render(f'bark{b}',0,0,150,470,3)
def ground():
    reset(9,key=3.2,sky=.8,rim=6,kc=(1,.86,.7),sc=(.5,.6,.8),gc=(.2,.16,.14));w=66;r=np.random.default_rng(2);wet=M(.12,coat=1,bump=.12,bs=1.5);m=M(.8,bump=.6,bs=3)
    x=np.linspace(-w,w,1100)[:,None];y=np.linspace(-4,9,110)[None];P=V(x*np.ones_like(y),y*np.ones_like(x),fbm(V(x*.3,y*.4,0),4)*.12);surf(P,mix(hx('#1a1d21'),hx('#4b4f54'),.4+fbm(V(x*.5,y*.7,0),5)),wet)
    slab(-w,w,-4.8,-3.8,-1.0,.25,lambda P:mix(hx('#6f6a64'),hx('#35322f'),.4+fbm(P*.9,5)*1.4),m,.08,3,900,.8);slab(-w,w,-4.4,-3.6,-13,-1,lambda P:mix(hx('#3d3833'),hx('#171513'),.4+fbm(P*[.6,.6,.25],5)*1.4),m,.25,8,900,.5)
    for i in range(38):
        xx=-w+3.5*i+r.uniform(-.5,.5);q=r.random()
        if q<.5:box((xx,-4.5,-4.2),(1.1,.1,1.3),hx('#0f1215'),m);lit=r.random()<.55;box((xx,-4.62,-4.2),(.95,.04,1.12),hx('#ffb465')*r.uniform(.4,1) if lit else hx('#1b242c'),M(.2,emis=1.6 if lit else 0,coat=1),bev=.01)
        elif q<.7:tube([(xx,-4.8,-1.2),(xx,-4.8,-13)],.35,hx('#6e3422'),M(.5,metal=.5,bump=.4),14)
    for i in range(20):
        xx=r.uniform(-w,w);yy=r.uniform(1.5,6);q=i%4
        if abs(xx)<16 and i%2:continue
        if q==0:box((xx,yy,1.0),(1.6,1.1,1.0),hx('#7d858c')*.6,M(.5,metal=.5,bump=.2));tube([(xx+np.cos(a)*.7,yy-1.13,1.0+np.sin(a)*.7) for a in np.linspace(0,6.28,30)],.08,hx('#22282e'),m,8)
        if q==1:tube([(xx,yy,0),(xx,yy,3.6)],[.12,.07],hx('#59626b'),M(.3,metal=.8),8);sphere((xx,yy,3.7),(.17,)*3,*G('#ff3b24',9),12)
        if q==2:tube([(xx-2.5,yy,.5),(xx+2.5,yy,.5)],.4,hx('#8a4420'),M(.5,metal=.4,bump=.4),16)
        if q==3:
            for k in range(3):tube([(xx+k*.9,yy,0),(xx+k*.9,yy,1.5)],.05,hx('#aab4be'),M(.3,metal=.9),6)
            tube([(xx-.3,yy,1.5),(xx+2.1,yy,1.5)],.05,hx('#aab4be'),M(.3,metal=.9),6)
    for xx in np.arange(-w,w,11):tube([(xx,-4.86,-.35),(xx+5,-4.86,-.35)],.09,*G('#ff3b24',5),8)
    render('ground',0,-28,1240,170,1.6)
def pr(b,v):[p0,p1,p2,p3,p4][b](v);render(f'p{b}{v}',0,-9,92,50)
def dr(b):dry(b);render('dry'+(str(b) if b else ''),0,-4,92,30)
if __name__=='__main__':
    for a in sys.argv[1].split(','):
        if a[0]=='p':pr(int(a[1]),int(a[2]))
        elif a[0]=='d':dr(int(a[1]))
        elif a[0]=='q':f=int(a[1]);drone(f);render(f'bird{f}',0,1,62,44,4.5)
        elif a[0]=='e':sentinel(int(a[1]))
        elif a[0]=='f':facade(int(a[1]))
        else:globals()[a]()
