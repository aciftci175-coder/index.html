from lib import *
# ad, sırt, yan, karın, kuyruk, kuyruk ucu, uzuv, kulak püskülü
SP=[('kizil','#84401c','#a85c30','#f3e8d8','#8a4520','#cf8f5c','#7a3d1e',1),('gri','#6f6a63','#8d8579','#f1ede4','#77726b','#e8e6e0','#8a7a66',0),('siyah','#17130f','#241c16','#3a2c20','#120f0c','#3a3028','#120e0b',.5),('beyaz','#e9e2d6','#f5f1e9','#ffffff','#efe9de','#ffffff','#e6d6c4',.3),('cizgili','#a05f2c','#c08048','#f5ead4','#8d5a30','#d8b684','#a8723e',0),('dev','#4a1020','#8c2a12','#f0c48a','#1c1016','#d9a06a','#e08a3c',.6)]
def squirrel(k,ps):
    nm,back,side,belly,tail,ttip,limbc,tuft=SP[k];reset(6,key=4.6,sky=1.05,rim=4.5)
    hurt=ps=='x';lean={'r':.0,'f':.12,'c':.18,'s':-.12,'x':.1}[ps];pose(rot('Z',math.radians(-38))@rot('Y',lean))
    h={'r':1.12,'f':.95,'c':.74,'s':1.08,'x':.95}[ps] # gövde uzaması
    z=lambda a:.35+(a-.35)*h
    hx_=.62;hz=z(3.55)+.45;hd=np.array([hx_,0,hz])
    up_={'r':.12,'f':-.18,'c':.0,'s':.42,'x':.15}[ps];HR=rot('Y',-up_)
    HS=1.27
    H=lambda x,y,zz:tuple(hd+HR@np.array([x,y,zz])*HS);hr=lambda *a:tuple(v*HS for v in a)
    B=[((-.05,0,z(1.45)),(.88,.82,.98*h)),((.12,0,z(2.1)),(.80,.76,.88*h)),((.28,0,z(2.85)),(.68,.64,.76*h)),((.42,0,z(3.4)),(.56,.52,.55)),(tuple(hd),hr(.60,.48,.48),HR),(H(.42,0,-.09),hr(.38,.27,.26),HR),(H(.66,0,-.13),hr(.19,.16,.15),HR)]
    for s in(-1,1):B+=[(H(.22,s*.23,-.14),hr(.30,.24,.24),HR)]
    # ön ve arka ayaklar
    for s in(-1,1):
        sh=np.array([.42,s*.42,z(2.95)])
        ar={'r':[sh,sh+[.62,s*.30,.02],sh+[1.22,s*.34,.52]],'f':[sh,sh+[.45,s*.45,-.1],sh+[1.0,s*.62,.22]],'c':[sh,sh+[.42,s*.18,-.5],sh+[.75,s*.02,-.95]],'s':[sh,sh+[.5,s*.14,-.12],sh+[.88,-s*.12,.42]],'x':[sh,sh+[.3,s*.6,.25],sh+[.55,s*.95,.75]]}[ps]
        B+=limb(ar,[.27,.19,.13]);e=ar[2];d=(e-ar[1])/np.linalg.norm(e-ar[1]);B+=[(tuple(e+d*.09),(.15,.13,.11))]
        for f in(-1,0,1):B+=limb([e+d*.1,e+d*.33+np.array([0,f*.10,.03])],[.055,.035],4)
        hp=np.array([-.02,s*.50,z(1.30)])
        lg={'r':[hp,[.42,s*.70,.98],[-.18,s*.66,.46],[.10,s*.68,.10]],'f':[hp,[.72,s*.80,1.10],[.35,s*.86,.52],[.80,s*.92,.32]],'c':[hp,[.62,s*.72,.86],[-.10,s*.70,.32],[.20,s*.70,.14]],'s':[hp,[.55,s*.72,1.02],[-.05,s*.68,.45],[.22,s*.70,.12]],'x':[hp,[.6,s*.95,1.05],[.3,s*1.1,.5],[.75,s*1.25,.45]]}[ps]
        lg=[np.asarray(q,float) for q in lg];B+=[(tuple(hp),(.60*1.05,.34,.62*(.6+.4*h)))]+limb(lg[:3],[.42,.27,.15])+limb([lg[2],lg[3]],[.15,.14],4);ft=lg[3];fd=np.array([1,s*.1,-.02 if ps!='r' else -.25]);fd/=np.linalg.norm(fd);B+=limb([ft,ft+fd*.62],[.15,.13],5)
        for f in(-1.5,-.5,.5,1.5):B+=limb([ft+fd*.58+[0,f*.06,0],ft+fd*.86+[0,f*.09,-.03]],[.06,.035],4)
    body=blob(B,.055,5)
    ear=[]
    def C(p,n):
        q=(p-hd)@HR/HS;ax=np.interp(p[:,2],[0,z(1.45),z(2.1),z(2.85),z(3.4)],[-.05,-.05,.12,.28,.42]);f=(p[:,0]-ax);t=np.clip((p[:,2]-.3)/3.2,0,1);wy=abs(p[:,1])
        c=mix(hx(back),hx(side),ss(-.5,.25,f)+fbm(p*2.2,3,2)*.25)
        if k==4: # sırt çizgileri
            st=ss(.045,.0,abs(wy-.20))+ss(.05,.0,abs(wy-.52));wh=ss(.06,.0,abs(wy-.36));on=(f<.15)*(p[:,2]>z(1.0))*(p[:,2]<z(3.3));c=mix(c,hx('#20130b'),st*on);c=mix(c,hx('#f7ecd4'),wh*on)
        if k==5:c=mix(c,hx('#d9742a'),ss(z(2.3),z(3.0),p[:,2])*.8)
        inb=(q[:,0]<-.35)|(q[:,2]<-.35);bl=ss(.12,.42,n[:,0]-abs(n[:,1])*.45)*ss(.46,.30,wy)*(p[:,2]>z(.8))*(p[:,2]<z(3.55))
        c=mix(c,hx(belly),bl)
        lm=((wy>.38)&(p[:,0]>.72)&(p[:,2]<z(3.7)))|((p[:,2]<.62)&(wy>.4));c=mix(c,hx(limbc),lm*.75)
        # yüz: beyaz çene, göz halkası, yanak
        hd_=(abs(q)<[1.0,.6,.62]).all(1)&(p[:,2]>z(3.35));ch=ss(-.05,-.2,q[:,2])*ss(.0,.3,q[:,0]);c=mix(c,hx(belly),ch*hd_*.9);r=np.sqrt(((q[:,0]-.26)/.30)**2+((q[:,2]-.10)/.25)**2);c=mix(c,hx(belly)*.95,ss(1.25,.8,r)*hd_*(abs(q[:,1])>.2)*.85);c=mix(c,hx(limbc),ss(.4,.8,q[:,0])*hd_*(q[:,2]>-.12)*.5);return c
    def D(p,n):
        q=(p-hd)@HR/HS;hd_=((abs(q)<[1.,.62,.62]).all(1))[:,None];return np.where(hd_,np.array([-1,0,.12]),np.array([-.25,0,-1.]))
    def L(p,n):
        q=(p-hd)@HR/HS;hd_=(abs(q)<[1.,.62,.62]).all(1);face=ss(.1,.6,q[:,0]);lm=((abs(p[:,1])>.38)&(p[:,0]>.72))|((p[:,2]<.62)&(abs(p[:,1])>.4));return np.where(hd_,.17-.12*face,np.where(lm,.09,.27))
    pelt(body,115000,C,L,D,lift=.42,rad=.0105)
    # kulaklar + püskül
    for s in(-1,1):
        g=leafG(.60,.27,0,.12,20,11);q=HR@np.stack([np.array([-.28,s*.30,.91])/1.0,np.array([.45,s*.8,-.12]),np.array([.85,-s*.45,.4])],1);q,_=np.linalg.qr(q);q=q*np.sign((q*np.stack([[-.28,s*.30,.91],[.45,s*.8,-.12],[.85,-s*.45,.4]],1)).sum(0));base=np.array(H(-.16,s*.30,.32));G=g@q.T+base;surf(G,mix(hx(side),hx('#d99a80'),(1-abs(np.linspace(-1,1,11)[None]))*.7*np.ones((20,1))),M(.6,transl=.3,sss=.1));NN=normals(G);
        for sg in(1,-1):p,n,i=sample(G,NN*sg,1500);hair(p,n*.35,.13,mix(hx(back),hx(side),R.random(1500)),rad=.01,comb=q[:,0]*.9,jit=.15)
        if tuft:kq=700;tp=base+q[:,0]*R.uniform(.35,.62,(kq,1))+q[:,1]*R.normal(0,.07,(kq,1));hair(tp,np.tile(q[:,0],(kq,1)),R.uniform(.25,.52,kq)*(.5+.5*tuft),hx(back)*.55,rad=.012,droop=.05,jit=.10)
        # göz
        ec=np.array(H(.27,s*.375,.11))
        if hurt:tube([np.array(H(.27+i*.15,s*.45,.11-.05*(1-i*i))) for i in np.linspace(-1,1,12)],.028,[.01,.006,.004],M(.4))
        else:sphere(ec,(.20,.15,.20),[.006,.003,.002],M(.02,coat=1),40,q=rot('Z',s*.0));sphere(np.array(H(.33,s*.485,.17)),.034,[1,1,1],M(.2,emis=1.4),10)
        kw=16;wp=np.stack([H(.62,s*.12,-.12+R.normal(0,.04)) for _ in range(kw)]);wd=HR@np.stack([R.uniform(-.1,.5,kw),s*np.ones(kw),R.normal(0,.28,kw)]);hair(wp,wd.T,R.uniform(.5,.85,kw),hx('#2a1c14'),rad=.0085,droop=.25,jit=.03)
    sphere(H(.845,0,-.10),(.08,.10,.075),hx('#4a2320'),M(.25,coat=.6),20,q=HR)
    if ps in 'sx':sphere(H(.68,0,-.29),(.12,.09,.08),hx('#5a1418'),M(.3),16,q=HR)
    if ps=='s':
        for s in(-1,1):sphere(H(.80,s*.03,-.235),(.02,.028,.055),hx('#fff4dc'),M(.3),10)
    # kuyruk: omurga eğrisi çevresinde uzun kıllar
    T0=np.array([-.62,0,z(1.05)]);tl={'r':[T0,T0+[-1.0,0,-.55],T0+[-1.5,0,-.2],T0+[-1.55,0,1.4],T0+[-2.3,0,2.1]],'f':[T0,T0+[-1.1,0,.2],T0+[-1.2,0,2.2],T0+[-.9,0,3.4],T0+[-1.9,0,4.0]],'c':[T0,T0+[-1.3,0,-.3],T0+[-1.5,0,1.5],T0+[-.5,0,2.6],T0+[-1.5,0,3.3]],'s':[T0,T0+[-1.2,0,-.1],T0+[-1.4,0,1.9],T0+[-.7,0,2.9],T0+[-1.9,0,3.4]],'x':[T0,T0+[-1.3,0,.6],T0+[-1.9,0,.4],T0+[-1.8,0,1.8],T0+[-2.6,0,1.9]]}[ps]
    sp=bez(tl,140);tg=np.gradient(sp,axis=0);tg/=np.linalg.norm(tg,axis=1,keepdims=True);tube(sp,np.linspace(.22,.06,140),hx(tail)*.5,M(.8))
    kt=52000;u=R.random(kt)**.9;i=(u*139).astype(int);A=R.random(kt)*6.283;n1=np.cross(tg[i],[0,1.,0]);nn=n1*np.cos(A)[:,None]+np.array([0,1.,0])*np.sin(A)[:,None]*.72
    fl=np.interp(u,[0,.12,.45,.8,1],[.22,.55,.82,.80,.62])*(1 if k!=4 else .62);t=np.linspace(0,1,6)[None,:,None];c0=mix(hx(tail)*.6,hx(tail),R.random(kt))[:,None];band=(np.sin(t*9)*.18 if k in(1,4) else 0);cc=np.clip(c0*(.7+.5*t+band)*(1-t**2)+hx(ttip)*t**2,0,1)
    hair(sp[i]+nn*.05,nn*.62,fl*R.uniform(.75,1.2,kt),cc,rad=.0125,droop=.08,jit=.13,seg=6,comb=tg[i]*.62,m=M(.5,transl=.4))
    pose();render(f's{k}{ps}',-6,29,94,88,4)
if __name__=='__main__':
    a=sys.argv[1]
    for k in map(int,a.split(',')):
        for p in sys.argv[2]:squirrel(k,p)
