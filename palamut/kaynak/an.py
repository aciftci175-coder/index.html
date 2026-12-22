from lib import *
def tri(P,F,C,m):return mesh(P,F,C,m)
def quill(L,W,q,p,c1,c2,m,tipd=None,n=22):
    """gerçek tüy: sap, asimetrik bayrak, hafif kıvrım"""
    t=np.linspace(0,1,n)[:,None];s=np.linspace(-1,1,9)[None];w=W*np.clip(1-(2*t-1.0)**6,0,1)**.5*np.minimum(1,t*5+.25)*np.where(t>.72,np.sqrt(np.clip(1-((t-.72)/.29)**2,0,1)),1);G=V(t*L,s*w*(1+.25*s),.06*L*np.sin(t*2.6)-abs(s)**2*w*.22)
    b=.82+.18*np.sin(s*22+t*60);c=mix(hx(c1),hx(c2),abs(s)*.55+t*.25)
    if tipd:c=mix(c,hx(tipd),ss(.62,.9,t)*np.ones_like(s))
    c=c*b[...,None]+(abs(s)<.12)[...,None]*.05;surf(G@np.asarray(q).T+p,c,m)
def wing(side,root,ph,span,cols,W=.2,fold=.0,chord=1.0,m=None,np_=10,ns=9,tw=0,tips=None):
    """kuş kanadı: gövde +X'e bakar; ph kaldırma; kol, bilek, el tüyleri ve üç sıra örtü"""
    m=m or M(.45,sheen=.25,transl=.12);r=np.asarray(root,float);sd=np.array([0,side*math.cos(ph),math.sin(ph)]);so=np.array([0,side*math.cos(ph*.55-.05),math.sin(ph*.55-.05)]);X=np.array([1.,0,0])
    el=r+sd*span*.20-X*span*.06;wr=el+sd*span*.20+X*span*.13;tp=wr+so*span*.20+X*span*.0
    def put(p,d,L,w,c,lift,tip=None):
        d=d/np.linalg.norm(d);up_=np.cross(X,sd)*side;up_=up_/np.linalg.norm(up_)*1.;y=np.cross(up_,d);y/=np.linalg.norm(y);z=np.cross(d,y);quill(L,w,np.stack([d,y,z],1),p+up_*lift,*c,m,tip)
    for i in range(np_):
        f=i/(np_-1);p=wr+(tp-wr)*f;d=-X*(1-f)**.8*1.0+so*(.18+1.15*f)+X*.12*f;put(p,d,span*(.42+.16*f-.05*f**3)*(1-fold*.4),W*1.0,cols[0],.012*i,tips)
    for i in range(ns):
        f=i/(ns-1);p=el*(1-f)+wr*f if f>.0 else el;p=(r*.25+el*.75)*(1-f)+wr*f;put(p,-X+so*.2*f,span*(.30+.09*f)*chord,W*1.15,cols[0],-.01*i-.02)
    for lay,(Ls,n) in enumerate([(.20,13),(.13,14),(.08,15)]):
        for i in range(n):
            f=i/(n-1);p=r+(el-r)*min(1,f*3) if f<.33 else el+(wr-el)*min(1,(f-.33)*3) if f<.66 else wr+(tp-wr)*(f-.66)*3;put(p+X*.03,-X+so*(.15+max(0,f-.6)*1.8),span*Ls*(1+.15*f),W*(.85-.12*lay),cols[1+min(lay,1)],.05+.045*lay)
    tube([r,el,wr,tp],[.16*span/4,.11*span/4,.08*span/4,.03],hx(cols[2][0]),M(.7),10)
def glossy(c,r,col='#050302'):sphere(c,(r,r,r),hx(col),M(.02,coat=1),30);
def raven(f):
    ph=[.62,.18,-.38][f];reset(4,key=6,sky=1.5,rim=9,sc=(.75,.84,1));T=rot('X',math.radians(-16))@rot('Z',math.radians(-90))@rot('Y',math.radians(-48));pose(T)
    c=[('#0a0a0d','#23252f'),('#0e0f14','#2e3140'),('#13141a','#3a3e52')]
    for s in(-1,1):wing(s,(.5,s*.75,.55),ph,8.6,c,W=.42)
    fw=T.T@np.array([.80,-.58,-.12]);fw/=np.linalg.norm(fw);uu=T.T@np.array([.1,-.1,1.]);sy=np.cross(uu,fw);sy/=np.linalg.norm(sy);hq=np.stack([fw,sy,np.cross(fw,sy)],1);hd=np.array([2.75,0,.55]);H=lambda x,y,z:hd+hq@np.array([x,y,z])
    B=blob([((0,0,0),(2.1,1.05,1.0)),((1.0,0,.12),(1.35,1.02,.98)),((1.95,0,.5),(1.05,.74,.78)),(tuple(hd),(.86,.66,.68),hq),(tuple(H(.4,0,-.05)),(.55,.45,.45),hq),((-1.6,0,-.05),(1.0,.62,.5))],.09,6)
    pelt(B,60000,lambda p,n:mix(hx('#0b0b0f'),hx('#2c3040'),ss(.1,.9,n[:,2]*-.3+n[:,1]*n[:,1]*.4+fbm(p*1.6,3)*.5+.25)),L=lambda p,n:np.where(p[:,0]>2.2,.22,.42),D=(-1,0,0),lift=.26,rad=.03,m=M(.3,sheen=.3),base=.7)
    k=1500;a=R.uniform(-1.2,1.2,k);p=np.stack([R.uniform(1.6,2.3,k),np.sin(a)*.72,-.12-np.cos(a)*.3],1);hair(p,np.stack([-np.ones(k)*.8,np.sin(a)*.4,-np.cos(a)*.6],1),R.uniform(.5,.85,k),mix(hx('#0f1015'),hx('#3c4258'),R.random(k)),rad=.035,droop=0,jit=.15,m=M(.3))
    t=np.linspace(0,1,40);up_=np.stack([.45+t*1.55,0*t,.10+.06*np.sin(t*3)-.42*t**2.4],1);dn=np.stack([.45+t*1.30,0*t,-.16-.10*t**2],1)
    tube([H(*q) for q in up_],.33*(1-t**2.2)**.7+.012,mix(hx('#22242b'),hx('#0b0c10'),t[None]),M(.22,coat=.7,bump=.12,bs=3),30);tube([H(*q) for q in dn],.22*(1-t**2)**.7+.01,hx('#17181d'),M(.25,coat=.5),24)
    for s in(-1,1):
        glossy(H(.36,s*.555,.13),.17,'#120a05');sphere(H(.42,s*.70,.18),.03,[1,1,1],M(.2,emis=2),8);k=260;hair(np.stack([H(.5+R.random()*.35,s*.24+R.normal(0,.05),.16) for _ in range(k)]),np.tile(hq@np.array([1,s*.12,.05]),(k,1)),.45,hx('#0b0b0f'),rad=.018,droop=0,jit=.1)
        for g,(a_) in enumerate((-.35,0,.35)):lp=np.array([-.5,s*.5,-.9]);ft=lp+[-.55,s*.05,-.75];tube([lp,lp+[-.1,0,-.45],ft],[.17,.09,.08],hx('#15161b'),M(.5,bump=.6),12);tube(bez([ft,ft+[.35,a_,-.05],ft+[.6,a_*1.6,-.32]],14),np.linspace(.08,.015,14),hx('#15161b'),M(.4,bump=.5),10)
    for i in range(9):a=(i-4)*.115;d=np.array([-1,a,-.03]);d/=np.linalg.norm(d);y=np.cross([0,0,1],d);quill(2.9-abs(i-4)*.12,.36,np.stack([d,y,np.cross(d,y)],1),np.array([-1.7,(i-4)*.11,.05+.02*abs(i-4)]),*c[0],M(.4,sheen=.3))
    pose();render(f'boss{f}',0,0,236,170,3.2)
def king(f):
    ph=[.95,.25,-.55][f];reset(5,key=5,rim=5);pose(rot('Z',math.radians(-24))@rot('Y',math.radians(-10)))
    c=[('#0c4f73','#1b86ad'),('#1277a0','#37b6d4'),('#1a8fb8','#7be3ee')]
    for s in(1,-1):wing(s,(.35,s*.42,.35),ph,3.9,c,W=.19,chord=1.05,m=M(.35,sheen=.4,transl=.15))
    hd=np.array([1.35,0,.32]);B=blob([((0,0,0),(1.15,.62,.62)),((.55,0,.05),(.75,.62,.62)),(tuple(hd),(.66,.52,.52)),((1.72,0,.24),(.34,.28,.27)),((-1.0,0,.05),(.5,.32,.26))],.055,6)
    def C(p,n):
        o=mix(hx('#d8691a'),hx('#ee9440'),fbm(p*2,3)+.5);b=mix(hx('#0b6590'),hx('#22a8cc'),fbm(p*7,3,3)*1.2+.45);k=mix(o,b,ss(.02,.22,p[:,2]-.12*(p[:,0]>.9)-.05));strp=ss(.2,.05,abs(p[:,1]))*(p[:,2]>.2)*(p[:,0]<.8);k=mix(k,hx('#6ff0fa'),strp*.85);h=p[:,0]>.85
        spots=(noise(p*[9,9,9],5)>.45)*h*(p[:,2]>.45);k=mix(k,hx('#8fe9f5'),spots*.8);k=mix(k,hx('#ffffff'),ss(.30,.18,np.sqrt(((p[:,0]-.80)/1.1)**2+((p[:,2]-.12)/.75)**2+((abs(p[:,1])-.5)/.9)**2)));k=mix(k,hx('#fffaf0'),h*ss(-.0,-.14,p[:,2]));k=mix(k,hx('#10202a'),ss(.16,.08,abs(p[:,2]-.31+.05*(p[:,0]-1.6)))*(p[:,0]>1.62));return k
    pelt(B,60000,C,L=.17,D=(-1,0,-.05),lift=.24,rad=.014,m=M(.42,sheen=.3),base=.75)
    t=np.linspace(0,1,40);tube(np.stack([1.75+t*1.75,0*t,.30-.05*t],1),.17*(1-t**1.6)+.006,hx('#17191d'),M(.22,coat=.7),20);tube(np.stack([1.75+t*1.6,0*t,.19+.02*t],1),.11*(1-t**1.6)+.005,hx('#3a2622'),M(.25,coat=.5),16)
    for s in(-1,1):glossy((1.60,s*.435,.44),.135);sphere((1.65,s*.555,.49),.026,[1,1,1],M(.2,emis=.6),8);tube(bez([(-.35,s*.2,-.5),(-.75,s*.2,-.72),(-1.05,s*.22,-.66)],10),.06,hx('#d8431f'),M(.4),8)
    for i in range(6):a=(i-2.5)*.10;d=np.array([-1,a,.02]);d/=np.linalg.norm(d);y=np.cross([0,0,1],d);quill(.95,.13,np.stack([d,y,np.cross(d,y)],1),np.array([-1.15,(i-2.5)*.06,.1]),*c[0],M(.4))
    pose();render(f'bird{f}',4,3,84,76,4)
def bat(f):
    ph=[.7,.12,-.5][f];reset(4,key=5,rim=5);pose(rot('X',math.radians(-10)))
    # gövde: önden, baş yukarıda (uçan tilki)
    hd=np.array([0,-.55,1.15]);B=blob([((0,0,0),(.62,.52,.92)),((0,-.1,.55),(.58,.5,.55)),(tuple(hd),(.46,.48,.43)),((0,-1.0,1.03),(.24,.36,.21)),((0,-1.28,1.0),(.15,.14,.13))]+[((s*.2,.0,-.85),(.17,.17,.35)) for s in(-1,1)],.05,6)
    def C(p,n):
        k=mix(hx('#3e271d'),hx('#6e4630'),fbm(p*3,3)+.4);k=mix(k,hx('#c4702c'),ss(.15,.6,p[:,2])*ss(1.25,.95,p[:,2]));return mix(k,hx('#3a241b'),ss(-.75,-1.1,p[:,1]))
    pelt(B,60000,C,L=lambda p,n:.20-.13*ss(-.7,-1.1,p[:,1]),D=(0,.25,-1),lift=.4,rad=.011)
    sphere((0,-1.42,1.04),(.09,.05,.07),hx('#1a100d'),M(.3,coat=.6),16)
    mm=M(.42,sss=.25,ssr=(1,.35,.2),sscale=.08,transl=.42,bump=.5,bs=5);sk=M(.55,bump=.4)
    for s in(-1,1):
        glossy((s*.24,-.92,1.24),.115,'#1a0a04');sphere((s*.21,-1.03,1.29),.022,[1,1,1],M(.2,emis=.6),8)
        g=leafG(.62,.2,0,-.1,20,11);d=np.array([s*.42,.12,.9]);d/=np.linalg.norm(d);y=np.cross([0,-1,0],d);y/=np.linalg.norm(y);surf(g@np.stack([d,y,np.cross(d,y)],1).T+[s*.27,-.42,1.45],mix(hx('#4a2c24'),hx('#1f1210'),abs(np.linspace(-1,1,11)[None])*np.ones((20,1))),M(.55,sss=.2,transl=.25))
        U=rot('Y',-s*ph) ;K=lambda x,y,z:U@np.array([s*x,y,z])+[s*.35,.05,.35]
        E=K(1.0,.05,.42);Wr=K(1.95,0,.95);sag=.55+.3*(ph<0)
        tips=[K(4.3,.10,.75),K(3.75,.12,-.75),K(2.55,.14,-1.25)];mids=[K(3.2,-.05,1.10),K(2.95,-.02,.15),K(2.25,0,-.15)]
        root=np.array([s*.30,.05,.45]);ank=np.array([s*.22,.05,-1.0]);bon=[bez([Wr,m_,t_],30) for m_,t_ in zip(mids,tips)]
        arm=np.concatenate([np.linspace(root,E,15),np.linspace(E,Wr,15)]);bod=np.linspace(root,ank,30)
        def panel(a,b,sc,w=26):
            v=np.linspace(0,1,w)[None,:,None];u=np.linspace(0,1,30)[:,None,None];P=a[:,None]*(1-v)+b[:,None]*v;c0=(a[-1]+b[-1])/2;hub=(a[0]+b[0])/2;P=P+(hub-P)*(np.sin(v*np.pi)*u**2.5*sc)+np.array([0,.22,0])*np.sin(v*np.pi)*np.sin(u*np.pi*.8)
            q=np.sin(u[...,0]*42+v[...,0]*5)*.5+.5;ve=ss(.80,1,np.sin(v[...,0]*38+fbm(P*2,3)*6))*.4;surf(P,mix(hx('#8a5240'),hx('#33201a'),.35+.25*q+ve),mm)
        panel(bon[0],bon[1],.26);panel(bon[1],bon[2],.26)
        # dirsek-gövde arası perde
        top=np.stack([np.interp(np.linspace(0,1,30),np.linspace(0,1,30),arm[:,i]) for i in range(3)],1);panel(bon[2],np.linspace(Wr,ank,30)*.0+np.stack([np.interp(np.linspace(0,1,30),[0,.5,1],[Wr[i],(E*.6+root*.4)[i],ank[i]]) for i in range(3)],1),.20);v=np.linspace(0,1,12)[None,:,None];lo=np.stack([np.interp(np.linspace(0,1,30),[0,.5,1],[ank[i]*.0+(root*.75+ank*.25)[i],(E*.6+root*.4)[i],Wr[i]]) for i in range(3)],1);surf(arm[:,None]*(1-v)+lo[:,None]*v,hx('#3a2019'),mm)
        surf(np.linspace(root,ank,30)[:,None]*(1-v)+np.stack([np.interp(np.linspace(0,1,30),[0,1],[(E*.6+root*.4)[i],ank[i]]) for i in range(3)],1)[:,None]*v,hx('#3a2019'),mm)
        tube(arm,np.linspace(.13,.075,30),hx('#3a241c'),sk,12)
        for b in bon:tube(b,np.linspace(.055,.018,30),hx('#4a2e24'),sk,10)
        tube(bez([Wr,Wr+U@np.array([s*.05,-.2,.35]),Wr+U@np.array([s*.2,-.25,.42])],10),np.linspace(.05,.012,10),hx('#1c120f'),M(.3),8)
    pose();render(f'bat{f}',0,2,106,76,4)
def hornet(f):
    reset(5,key=4.8,rim=5);pose(rot('Z',math.radians(-42))@rot('Y',math.radians(-24)))
    m=M(.25,coat=.5,bump=.08);
    B=blob([((.35,0,.1),(.78,.62,.62)),((.75,0,.12),(.4,.45,.45)),((-.2,0,.05),(.42,.38,.4))],.05,5);pelt(B,22000,lambda p,n:mix(hx('#2a1208'),hx('#7a3410'),fbm(p*2.5,3)+.35),L=.13,D=(-1,0,.2),lift=.55,rad=.009)
    # karın: halkalı segmentler
    u=np.linspace(0,2*np.pi,120,endpoint=False)[:,None];t=np.linspace(0,1,200)[None];r=.80*np.sin(np.clip(t,0,1)**.62*np.pi)**.85+.03;seg=(t*6)%1;r=r*(1-.05*ss(.8,1,seg));ax=V(-.55-2.75*t,0*t,-.12-.75*t**1.7);P=ax+V(0*u*t,np.cos(u)*r,np.sin(u)*r*.92)
    a=np.cos(u*3)*.10+np.where(np.sin(u)>0,.06,0);bl=ss(.02,.05,seg)*(ss(.44+0*a,.40,seg-a));col=mix(hx('#f0a012'),hx('#1c0c05'),bl*(t<.97));col=mix(col,hx('#5a2408'),(t<.12)*.8);surf(P,col,m,True);p,n,i=sample(P,normals(P,True),5000);hair(p,n,.09,hx('#d9a04a'),rad=.006,comb=(-1,0,0),jit=.2);tube([(-3.2,0,-.86),(-3.75,0,-1.05)],[.05,.004],hx('#160a05'),M(.2),8)
    # baş
    P,N=sphere((1.32,0,.05),(.42,.62,.60),lambda D,P:mix(hx('#d98a1c'),hx('#8a3d0c'),ss(.1,.8,D[...,2])),m,50);p,n,i=sample(P,N,3500);hair(p,n,.10,hx('#b06a20'),rad=.006)
    for s in(-1,1):
        sphere((1.40,s*.46,.16),(.22,.20,.40),lambda D,P:mix(hx('#2a0f08'),hx('#5c2412'),(np.sin(P[...,2]*120)*np.sin(P[...,0]*120)>0)*.5),M(.08,coat=1),50,q=rot('X',s*-.25));tube(bez([(1.65,s*.14,.32),(2.0,s*.2,.95),(2.55,s*.55,1.0),(2.9,s*.7,.55)],30),np.linspace(.055,.05,30),mix(hx('#d98a1c'),hx('#4a2008'),np.linspace(0,1,30)[None]),M(.4,bump=.5),10);tube(bez([(1.6,s*.2,-.3),(1.95,s*.25,-.5),(1.95,s*.02,-.62)],12),np.linspace(.11,.03,12),hx('#5a2006'),m,10)
        for j,(x,dx) in enumerate(((.75,.75),(.35,-.05),(-.05,-.95))):
            a0=np.array([x,s*.4,-.35]);k1=a0+[dx*.45,s*.85,-.25];k2=k1+[dx*.35,s*.30,-.95];k3=k2+[dx*.35-.1,s*.12,-.55];tube([a0,k1],[.12,.085],hx('#4a1f0a'),m,10);tube([k1,k2],[.085,.055],hx('#c97a18'),m,10);tube([k2,k3],[.05,.02],hx('#d9952a'),m,8)
        for L,Wd,sw,x0 in((3.5,.52,-.35,.35),(2.4,.42,-.75,.0)):
            ph=[.85,.2][f];d=np.array([math.sin(sw),s*math.cos(sw)*math.cos(ph),math.cos(sw)*math.sin(ph)]);y=np.array([1.,0,0])-d*d[0];y/=np.linalg.norm(y);tt=np.linspace(0,1,90)[:,None];w=np.linspace(-1,1,41)[None];wd=Wd*np.sin(np.pi*tt**1.25*.93+.12)**.7;G=(d*tt[...,None]*L)[:, :]+y*((w*wd)[...,None])+np.array([x0,s*.42,.48])+np.cross(d,y)*(.05*np.sin(tt*9+w*4))[...,None]
            ve=(abs(w+.86)<.07)|(abs(np.sin(w*4.2+tt*2.2))<.07)|((abs(np.sin(tt*11+w*2.4))<.09)&(tt>.25))|(abs(w)>.965);surf(G,mix(hx('#e8b870'),hx('#4a2408'),ve*.9),M(.07,trans=.25,alpha=.42,coat=1))
    pose();render(f'wasp{f}',0,0,80,72,4)
def hedgehog():
    reset(9,key=4.8,rim=4.5);pose(rot('Z',math.radians(-46)))
    B=blob([((0,0,1.05),(1.55,1.12,1.0)),((-.5,0,1.0),(1.1,1.05,.95)),((1.15,0,.82),(.72,.66,.62)),((1.65,0,.72),(.45,.36,.34)),((2.0,0,.68),(.24,.17,.17))]+[((x,s*.6,.22),(.28,.2,.26)) for x in(.85,-.8) for s in(-1,1)]+[((x+.18,s*.62,.07),(.26,.17,.09)) for x in(.85,-.8) for s in(-1,1)],.06,6)
    edge=lambda p:p[:,0]-.95-.35*(p[:,2]-1.0)+.12*np.sin(p[:,1]*5);spw=lambda p,n:(edge(p)<0)*(p[:,2]>.52)
    def C(p,n):k=mix(hx('#8a6a4c'),hx('#c9ab84'),fbm(p*3,3)+.4);k=mix(k,hx('#4a3426'),ss(1.45,1.9,p[:,0])*.8);return mix(k,hx('#3a2a20'),ss(.3,.1,p[:,2]))
    pelt(B,45000,C,L=lambda p,n:np.where(p[:,2]<.2,.05,.24-.17*ss(1.2,1.8,p[:,0])),D=(-1,0,-.3),lift=.45,rad=.010,w=lambda p,n:1.-.85*spw(p,n))
    k=7000;p,n=scatter(B,k,spw);t=np.linspace(0,1,8);c=np.stack([mix(hx('#efe2c4'),hx('#2b1a10'),np.interp(t,[0,.35,.5,.72,.82,1],[.1,.15,.9,1,.25,.0]))]*k)*R.uniform(.8,1.15,(k,1,1));d=n+np.array([-.55,0,.25]);hair(p,d/np.linalg.norm(d,axis=1,keepdims=True),R.uniform(.62,.88,k),np.clip(c,0,1),rad=.026,droop=0,jit=.22,seg=8,m=M(.38,coat=.2))
    sphere((2.22,0,.74),(.13,.14,.12),hx('#0d0908'),M(.15,coat=1,bump=.3),24)
    for s in(-1,1):
        glossy((1.58,s*.335,.93),.115);sphere((1.64,s*.43,.98),.024,[1,1,1],M(.2,emis=.6),8);g=leafG(.34,.17,0,.1,16,9);d=np.array([-.15,s*.45,.88]);d/=np.linalg.norm(d);y=np.cross([1,0,0],d);y/=np.linalg.norm(y);surf(g@np.stack([d,y,np.cross(d,y)],1).T+[1.08,s*.55,1.18],hx('#7a5540'),M(.6,sss=.3,sscale=.1));kw=12;hair(np.tile([1.9,s*.13,.68],(kw,1))+R.normal(0,.03,(kw,3)),np.stack([np.full(kw,.2),np.full(kw,s*1.),R.normal(0,.3,kw)],1),.5,hx('#1c120c'),rad=.007,droop=.2,jit=.05)
    pose();render('beetle',0,11,64,50,4.5)
def moth(f):
    ph=[.2,.62,1.02][f];reset(6,key=4.2,sky=1.2,rim=4,sc=(.7,.75,1));pose(rot('X',math.radians(-16)))
    def wingp(s,kind):
        n,m_=170,120;t=np.linspace(0,1,n)[:,None];v=np.linspace(0,1,m_)[None]
        if kind=='f': # ön kanat: ön kenar ve arka kenar eğrileri
            a=bez([(0,.35),(1.2,1.65),(3.3,2.15),(3.55,1.35)],n);b=bez([(0,-.15),(1.2,-.35),(2.2,-.1),(3.55,1.35)],n)
        else:
            a=bez([(0,.0),(1.6,.25),(2.6,-.4),(1.9,-1.7),(1.15,-2.5),(1.55,-4.3)],n);b=bez([(0,-.5),(.15,-1.2),(.75,-1.9),(.65,-2.5),(.55,-3.4),(1.15,-4.35)],n)
        P2=a[:,None]*(1-v[...,None])+b[:,None]*v[...,None];x,z=P2[...,0],P2[...,1];g=mix(hx('#a9dcae'),hx('#dcf3c8'),.4+fbm(V(x*1.5,z*1.5,0*x),4)*1.2);ve=abs(np.sin(v*np.pi*6.5))<.05+0*t;g=mix(g,hx('#7fb58c'),ve*.6)
        if kind=='f':g=mix(g,hx('#7a2340'),ss(.075,.045,v)*np.ones_like(t));g=mix(g,hx('#f4efc8'),ss(.93,.965,v)*.7);ex,ez=1.85,1.02
        else:g=mix(g,hx('#e8dca0'),ss(.05,.02,v)*.6);g=mix(g,hx('#f0dc9a'),ss(-2.4,-4.2,z)*.7);ex,ez=1.25,-.75
        d=np.sqrt(((x-ex)/.27)**2+((z-ez)/.20)**2);g=mix(g,hx('#3a1a28'),ss(1.12,1.,d));g=mix(g,hx('#f0c860'),ss(.92,.8,d));g=mix(g,hx('#f7f0e0'),ss(.5,.35,d));g=mix(g,hx('#2a1420'),ss(.25,.18,d))
        P=V(x,.10*np.sin(v*np.pi)*np.ones_like(x)+.12*np.sin(z*3+x*2)*ss(-1.5,-3,z)+(.05 if kind=='h' else 0),z);Q=rot('Z',-ph);P=P@Q.T;P[...,0]=P[...,0]*s+s*.16;surf(P,g,M(.65,transl=.45,sheen=.4,emis=.10,bump=.2,bs=16));p,nn,i=sample(P,normals(P),9000);hair(p,nn*np.sign(-nn[:,1:2]),.06,g.reshape(-1,3)[i],rad=.006,jit=.6)
    for s in(-1,1):wingp(s,'h');wingp(s,'f')
    B=blob([((0,-.12,.35),(.34,.32,.5)),((0,-.1,-.45),(.27,.27,.75)),((0,-.2,.85),(.2,.2,.2))],.045,4);pelt(B,40000,lambda p,n:mix(hx('#fbf6e6'),hx('#e6d6b0'),fbm(p*3,3)+.3),L=.22,D=(0,0,-1),lift=.6,rad=.009)
    for s in(-1,1):
        glossy((s*.16,-.36,.88),.075,'#1a1010');c_=bez([(s*.08,-.25,1.02),(s*.35,-.35,1.4),(s*.95,-.3,1.55)],40);tube(c_,.02,hx('#b08a3c'),M(.5),6)
        for sg in(-1,1):kk=np.repeat(np.arange(4,40),4);hair(c_[kk],np.tile([s*.35,0,sg*1.],(len(kk),1)),.26*np.sin(np.pi*(kk/44.))+.03,hx('#c99a45'),rad=.009,droop=0,jit=.08)
    pose();render(f'eye{f}',0,-10,82,76,4)
if __name__=='__main__':
    for n in sys.argv[1].split(','):
        k,f=n[0],int(n[1]) if len(n)>1 else 0;(hedgehog() if k=='g' else {'r':raven,'k':king,'b':bat,'w':hornet,'m':moth}[k](f))
