from lib import *
IKON=len(sys.argv)>3
# ad, ceket, pantolon, zırh, kask, vurgu (ışık+şerit)
SK=[('kurye','#3a4048','#1d2126','#6d757e','#20242a','#ff3b24'),('kum','#8d7a5c','#3b342a','#b8a98c','#4a4236','#ffb052'),('gece','#15171b','#0c0d10','#2b2f36','#0d0f12','#8fd8ff'),('kutup','#c9ced2','#5a6068','#eef1f3','#d9dde0','#3fd0ff'),('pas','#6e3422','#2a201c','#a3694a','#3a2620','#e8ffd0'),('krom','#9aa3ad','#24282e','#e6ebf0','#c2c9d0','#c58bff')]
def capsule(a,b,r0,r1,C,m,n=22,sq=1.):
    a=np.asarray(a,float);b=np.asarray(b,float);L=np.linalg.norm(b-a);t=np.linspace(0,1,26);z=np.concatenate([[-r0*.55,-r0*.38],t*L,[L+r1*.38,L+r1*.55]]);r=np.concatenate([[r0*.3,r0*.78],r0+(r1-r0)*t+.0*t,[r1*.78,r1*.3]]);d=(b-a)/L;tube(a+d*z[:,None],r,C,m,n)
def shell(c,r,q,C,m,cut=.55):sphere(c,r,C,m,40,q=q,part=cut)
def hero(k,ps,v2=0):
    nm,jk,pn,ar,he,ac=SK[k];jk,pn,ar,he,ac=map(hx,(jk,pn,ar,he,ac));reset(5,key=4.4,sky=.95,rim=8,kc=(1,.95,.88),sc=(.62,.74,.9),gc=(.24,.26,.3));R0=np.random.default_rng(3)
    pose(rot('Z',math.radians(-40)))
    cl=M(.78,bump=.35,bs=9,sheen=.25);cl2=M(.7,bump=.5,bs=5,sheen=.2);pl=M(.38,metal=.35,coat=.25,bump=.06);rb=M(.55,bump=.2);mt=M(.25,metal=.95);gl=M(.3,emis=5)
    X=lambda *p:[np.array(q,float) for q in p]
    P={ # kalça, göğüs, baş yönü; kollar (omuz->dirsek->el), bacaklar (kalça->diz->bilek), gövde eğimi
     'r':dict(h=(0,0,2.55),c=(.22,0,3.75),look=.35,arms=[((.55,-.95,4.55),(.95,-.72,5.55)),((-.25,1.0,3.35),(.35,1.05,2.65))],legs=[((.95,-.35,2.55),(.62,-.38,1.45)),((-.18,.32,1.45),(-.75,.34,.55))],toe=[-.55,-1.05]),
     'f':dict(h=(0,0,2.45),c=(.18,0,3.65),look=-.35,arms=[((.35,-1.25,4.05),(.85,-1.75,4.75)),((-.05,1.25,4.0),(-.1,1.85,4.75))],legs=[((.85,-.45,2.05),(.45,-.52,1.0)),((.5,.45,1.75),(-.25,.5,.95))],toe=[-.15,-.55]),
     'c':dict(h=(-.35,0,1.45),c=(.35,0,2.45),look=-.05,arms=[((.75,-.95,1.75),(1.15,-.62,.85)),((-.35,1.05,2.05),(-.75,1.25,1.45))],legs=[((.72,-.5,1.55),(.25,-.52,.42)),((.35,.52,.85),(-.62,.55,.45))],toe=[0,-.25]),
     's':dict(h=(0,0,2.5),c=(.05,0,3.72),look=.75,arms=[((.55,-.78,4.35),(1.0,-.5,5.35)),((.6,.72,3.75),(1.02,.05,4.55))],legs=[((.62,-.38,1.75),(.12,-.4,.85)),((.05,.36,1.45),(-.65,.38,.75))],toe=[-.45,-.75]),
     'x':dict(h=(0,0,2.45),c=(-.35,0,3.55),look=.9,arms=[((-.0,-1.15,4.2),(.75,-1.55,4.45)),((-.6,1.15,4.05),(-.15,1.75,4.6))],legs=[((.95,-.5,2.6),(1.25,-.55,1.55)),((.75,.5,2.15),(1.3,.62,1.3))],toe=[.1,-.1])}[ps]
    h=np.array(P['h'],float);c=np.array(P['c'],float);up=(c-h)/np.linalg.norm(c-h);fw=np.array([1.,0,0])-up*up[0];fw/=np.linalg.norm(fw);sd=np.cross(up,fw);Q=np.stack([fw,sd,up],1);W=lambda x,y,z,o=c:tuple(o+Q@np.array([x,y,z]))
    # gövde: kaynaşmış ceket
    B=[(tuple(h+up*.12),(.42,.50,.38),Q),(tuple(h*.6+c*.4),(.40,.47,.45),Q),(tuple(h*.3+c*.7),(.44,.54,.48),Q),(W(.02,0,.12),(.46,.62,.42),Q),(W(-.02,0,.42),(.30,.36,.28),Q)]
    sh=[np.array(W(0,s*.60,.22)) for s in(-1,1)]
    J=list(B)
    for i,(e,w) in enumerate(P['arms']):e,w=X(e,w);J+=limb([sh[i],e,w],[.27,.225,.165],8)
    b=blob(J,.045,4);p,n,f=b;wr=ridge(p*[1.5,1.5,3.2],3,2)-.5;p=p+n*(wr*.022)[:,None];mesh(p,f,jk*(.78+.5*(wr+.5))[:,None]*(1-.35*ss(.02,.0,abs(((p-c)@Q)[:,1]))*(((p-c)@Q)[:,0]>0))[:,None],cl)
    # pantolon
    LG=[(tuple(h),(.40,.48,.34),Q)];hp=[np.array(W(0,s*.27,-.05,h)) for s in(-1,1)]
    for i,(kn,an) in enumerate(P['legs']):kn,an=X(kn,an);LG+=limb([hp[i],(hp[i]+kn)/2,kn,(kn*.55+an*.45),an],[.345,.315,.25,.245,.17],7)
    p,n,f=blob(LG,.045,4);wr=ridge(p*[1.6,1.6,2.6]+4,3,5)-.5;p=p+n*(wr*.03)[:,None];mesh(p,f,pn*(.75+.7*(wr+.5))[:,None],cl2)
    # kemer, göğüs kayışları, sırt ünitesi
    a=np.linspace(0,2*np.pi,61);tube(np.stack([W(np.cos(q)*.47,np.sin(q)*.55,.30,h) for q in a]),.075,rb and hx('#121417'),rb,8);sphere(W(.49,0,.30,h),(.05,.13,.1),ar,mt,12,q=Q)
    for s in(-1,1):tube(bez([W(-.40,s*.30,.38),W(.10,s*.42,.75),W(.60,s*.30,.15),W(.46,s*.36,-.55)],20),.055,hx('#121417'),rb,8)
    bx=np.array([[x,y,z] for x in(-.22,.22) for y in(-.36,.36) for z in(-.55,.42)],float)
    def box(o,sz,C,m,q=Q,bev=.05):
        x,y,z=sz;v=[]
        for zz,k_ in((-z,1),(-z+bev,1),(z-bev,1),(z,1)):
            i=bev if abs(zz)==z else 0
            for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1)):v.append([sx*(x-i),sy*(y-i),zz])
        v=np.array(v)@np.asarray(q).T+np.asarray(o);F=[(3,2,1,0),(12,13,14,15)]+[(4*l+j,4*l+(j+1)%4,4*l+4+(j+1)%4,4*l+4+j) for l in range(3) for j in range(4)];mesh(v,F,C,m,False)
    box(W(-.60,0,.02),(.20,.36,.48),ar*.55,pl);box(W(-.78,0,.10),(.06,.24,.30),ar,pl)
    for s in(-1,1):capsule(W(-.66,s*.44,-.42),W(-.66,s*.44,.40),.13,.13,ar*.8,mt,16)
    for j in range(3):box(W(-.85,0,.0+j*.13),(.015,.15,.028),ac,gl,bev=.005)
    # göğüs plakası, karın segmentleri, yaka
    shell(W(.13,0,.10),(.40,.50,.40),frame(fw*.97+up*.2),ar*.85,pl,.62);tube([W(.545,-.13,.16),W(.555,.13,.16)],.03,ac,gl,8)
    for j in range(3):q=h*(.62-.17*j)+c*(.38+.17*j);tube(bez([W(.26,-.40,0,q),W(.56,-.17,-.03,q),W(.56,.17,-.03,q),W(.26,.40,0,q)],16),.075,ar*.5,pl,8)
    a=np.linspace(0,2*np.pi,41);tube(np.stack([W(np.cos(q)*.27,np.sin(q)*.30,.56) for q in a]),.085,ar*.6,pl,10)
    # omuz ve kol zırhı, eldiven, ışıklı fırlatıcı
    for i,(e,w) in enumerate(P['arms']):
        e,w=X(e,w);d=(w-e)/np.linalg.norm(w-e);u=(e-sh[i])/np.linalg.norm(e-sh[i]);s=(-1,1)[i]
        shell(sh[i]+u*.10,(.33,.33,.40),frame(sd*s*.8+up*.55),ar,pl,.5);capsule(e+d*.18,w-d*.12,.235,.19,ar*.6,pl,18);capsule(w-d*.02,w+d*.10,.15,.15,hx('#101215'),rb,14)
        nb=np.cross(d,[0,1.,0]);nb/=np.linalg.norm(nb)+1e-6;sphere(w+d*.24,(.13,.10,.17),hx('#14171a'),rb,18,q=frame(d))
        for j in range(4):
            o=w+d*.30+nb*.0+np.cross(d,nb)*(j-1.5)*.062;cu=.6 if ps in'rfx' else .15;tube([o,o+d*.13,o+d*.20+nb*.05*(1-cu)-nb*.03],[.04,.036,.026],hx('#14171a'),rb,8)
        o=w-d*.30+np.cross(d,nb)*(.20*s);tube([o-d*.12,o+d*.16],.035,ac,gl,8)
        if i==0:capsule(w-d*.45-nb*.20,w+d*.12-nb*.20,.075,.06,ar,mt,14);tube([w+d*.13-nb*.20,w+d*.17-nb*.20],.05,ac,gl,10)
    # uyluk kılıfı ve kayışları
    for i,(kn,an) in enumerate(P['legs']):
        kn=np.array(kn,float);d=(kn-hp[i])/np.linalg.norm(kn-hp[i]);o=np.array([0,(-1,1)[i],0]);u1=np.cross(d,o);u1/=np.linalg.norm(u1);o=np.cross(u1,d);a=np.linspace(0,2*np.pi,41)
        for t in(.36,.62):tube(np.stack([hp[i]+(kn-hp[i])*t+(np.cos(q)*u1+np.sin(q)*o)*(.335-.06*t) for q in a]),.032,hx('#121417'),rb,6)
        m_=hp[i]+(kn-hp[i])*.49+o*.32;box(m_,(.17,.07,.24),ar*.6,pl,q=np.stack([u1,o,d],1))
    # dizlik ve bot
    for i,(kn,an) in enumerate(P['legs']):
        kn,an=X(kn,an);d=(an-kn)/np.linalg.norm(an-kn);t=(kn-hp[i])/np.linalg.norm(kn-hp[i]);f_=t-d;f_=f_/(np.linalg.norm(f_)+1e-6);shell(kn+f_*.06,(.25,.25,.28),frame(f_),ar,pl,.5)
        capsule(kn+d*.45,an,.225,.19,hx('#15181b'),rb,18);ta=P['toe'][i];td=np.array([math.cos(ta),0,math.sin(ta)]);tn=np.array([-td[2],0,td[0]]);bq=np.stack([td,[0,1.,0],tn],1)
        p,n,f=blob([(tuple(an+tn*-.02),(.2,.18,.2),bq),(tuple(an+td*.18-tn*.14),(.30,.17,.13),bq),(tuple(an+td*.44-tn*.17),(.22,.17,.10),bq)],.03,3);mesh(p,f,hx('#1a1d21'),M(.5,bump=.2));box(an+td*.20-tn*.29,(.45,.17,.05),hx('#33383e'),rb,q=bq,bev=.02);tube([an+td*.02-tn*.23+[0,s_*.175,0] for s_ in(-1,)]+[an+td*.4-tn*.23+[0,-.175,0]],.022,ac,gl,6)
    # kask: pürüzsüz kabuk, yandan geçen tek dikey ışık yarığı, ense plakası
    lk=P['look'];hq=Q@rot('Y',-lk*.75);hc=np.array(W(.06,0,.98));capsule(W(0,0,.45),hc,.17,.17,hx('#0f1113'),rb,16)
    def HC(D,P_):return he*(1-.75*((abs(D[...,2]+.18-.35*D[...,0])<.018)|(abs(D[...,0]+.30)<.018))[...,None])
    H=lambda x,y,z:hc+hq@np.array([x,y,z])
    sphere(hc,(.47,.39,.50),HC,M(.2,metal=.25,coat=1),70,q=hq);sphere(H(.16,0,-.20),(.36,.30,.28),he*.7,pl,36,q=hq)
    a=np.linspace(.98,-.42,26);tube([H(.475*np.cos(q)*1.0+.012,-.10,.505*np.sin(q)) for q in a],.035,ac,M(.3,emis=7),8)
    v=np.linspace(-.9,.9,24);w_=np.linspace(-.5,.42,14)
    for s in(-1,1):sphere(H(-.03,s*.375,-.05),(.15,.06,.17),ar,pl,20,q=hq);tube([H(-.05,s*.43,-.05),H(-.36,s*.34,.36)],.018,ar,mt,6)
    # belden savrulan iki kumaş şerit
    wind={'r':(-.35,-1.0),'f':(-.55,1.0),'c':(-.9,.35),'s':(-.8,-.45),'x':(-1.0,.5)}[ps]
    for j,(y0,L,wd) in enumerate(((-.30,2.5,.24),(.18,2.0,.20))):
        o=np.array(W(-.42,y0,.28,h));d=np.array([wind[0],.10*(j*2-1),wind[1]]);d/=np.linalg.norm(d);t=np.linspace(0,1,70)[:,None];s=np.linspace(-1,1,13)[None];sag=np.array([-.55,0,-.1]);path=o+d*t*L+sag*(t*(1-t))*1.2+np.array([0,1.,0])*np.sin(t*7+j*2-v2*2.1)*.20*t+np.array([.6,0,.3])*np.sin(t*6+j-v2*2.1)*.17*t
        y=np.cross(d,[0,1.,0]);y/=np.linalg.norm(y);tw=t*1.1+j*.6+v2*.25*t;ax=np.array([0,1.,0])*np.cos(tw)+y*np.sin(tw);w=wd*(1-.25*t);end=1-.10*(abs(np.sin(s*7+j))**2)*(t>.9);G=path[:,None]*1+ax[:,None]*(s*w)[...,None]*1.;G=G*1.;G=G+(d*(end-1)[...,None]*L*t[...,None]*.6);c_=ac*(.42+.22*np.sin(s*9+t*3))[...,None]*(1-.55*t)[...,None];surf(G,c_,M(.75,transl=.25,bump=.3,bs=8))
    pose();render('icon',2,26,27,27,38) if IKON else render(f's{k}{ps}'+(str(v2+1) if v2 else ''),-2,29,94,88,4)
if __name__=='__main__':
    for k in map(int,sys.argv[1].split(',')):
        for p in sys.argv[2].split(','):hero(k,p[0],int(p[1:] or 1)-1)
