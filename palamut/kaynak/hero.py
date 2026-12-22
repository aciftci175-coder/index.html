from lib import *
SK=[('#b9702c','#6d3512','#8a5a34','#4b2c16',''),('#d99a55','#8c5426','#5f8f35','#2f5216','flower'),('#5e2412','#2a0d06','#93a838','#4d5c14','spikes'),('#9fd0ee','#4a86b8','#2f6ea8','#143a66','scarf'),('#4a3a9c','#1f1658','#2a2268','#110c33','star'),('#ffbf2e','#b06a08','#c98a18','#7a4604','crown')]
def hero(k,ex):
    a,b,c1,c2,acc=SK[k];reset(7);Y=rot('Z',math.radians(16));metal=k==5
    # nut
    u=np.linspace(0,2*np.pi,240,endpoint=False)[:,None];t=np.linspace(0,1,130)[None]
    z=.12+3.0*t;r=1.78*np.sin(np.clip(t,0,1)**.62*np.pi*.62)**.72;r=r*np.where(t<.04,.4+.6*t/.04,1)
    P=V(np.cos(u)*r,np.sin(u)*r,z*np.ones_like(u));st=fbm(V(np.cos(u)*9,np.sin(u)*9,t*1.1),5,3);st2=fbm(V(np.cos(u)*26,np.sin(u)*26,t*2),3,8)
    C=mix(hx(a)*1.12,hx(b),.36+st*1.5+st2*.6+.35*(t<.09)-.15*t)
    for s in(-1,1):C=mix(C,[.75,.09,.04],np.exp(-(((P[...,0]-s*1.12-.12)/.3)**2+((P[...,2]-1.12)/.2)**2))*(P[...,1]<0)*.62)
    P=P+normals(P,True)*(st*.03)[...,None];surf(P@Y.T,C,M(.3 if not metal else .22,metal=.85 if metal else 0,coat=.5,sss=0 if metal else .08,sscale=.3,bump=.12,bs=6,bstretch=(5,5,.6)),True)
    # şapka
    n=200;G=[];w=np.linspace(0,1,14)[:,None];s=np.linspace(-1,1,9)[None];wd=np.sqrt(np.clip(1-w**2.2,0,1))*.30+.01;g=V(s*wd,w*.62-.12,(1-s**2)*.07*(1-w*.5)+.02+w*.05)
    cap=lambda th,ph:np.array([math.cos(ph)*math.sin(th)*2.02,math.sin(ph)*math.sin(th)*2.02,2.55+math.cos(th)*1.62])
    T=[];rows=13
    for i in range(rows):
        th=1.62*(i+.6)/rows-.03;m=max(5,int(2*np.pi*math.sin(th)*2.02/.40))
        for j in range(m):
            ph=(j+i*.618)/m*2*np.pi+R.normal(0,.02);p=cap(th,ph);d=cap(th+.05,ph)-p;d/=np.linalg.norm(d);nn=np.array([p[0]/2.02**2,p[1]/2.02**2,(p[2]-2.55)/1.62**2]);nn/=np.linalg.norm(nn);x=np.cross(d,nn);q=np.stack([x,d,nn],1)
            T.append((Y@q*(1+R.normal(0,.05)),Y@p))
    lc=[R.random() for _ in T];capm=M(.62 if not metal else .3,metal=.8 if metal else 0,bump=.35,bs=9,sheen=.2)
    sphere((0,0,2.55),(1.98,1.98,1.58),hx(c2)*.7,capm,60,part=.53)
    if k==2:
        sphere((0,0,2.5),(2.0,2.0,1.65),hx(c1)*.8,capm,60,part=.56)
        i=np.arange(520);zz=1-i/520*1.08;ph=i*2.39996;N=V(np.sqrt(1-np.clip(zz,-1,1)**2)*np.cos(ph),np.sqrt(1-np.clip(zz,-1,1)**2)*np.sin(ph),zz);hair(N*[2,2,1.65]+[0,0,2.5],N,R.uniform(.55,.95,520),mix(hx(c1)*1.3,hx('#d9d27a'),R.random(520)),rad=.055,droop=.05,jit=.18,m=M(.5))
    else:many(g,T,lambda i:mix(hx(c1)*(.75+.6*lc[i]),hx(c2),.75-w*.75)*np.ones((14,9,1)),capm)
    # sap
    tube(bez([(0,0,4.05),(.02,0,4.5),(-.3,0,4.85)]),np.linspace(.17,.13,24),hx(c2)*1.3,M(.8,bump=.5,bs=6))
    if acc in('','flower','scarf'):
        L=leafG(1.75,.55,.8,.3)@(rot('Z',math.radians(155))@rot('Y',math.radians(-28))@rot('X',.5)).T+[-.12,-.05,4.55];surf(L,leafC('#7fbf2e','#2f6d12'),M(.35,coat=.3,transl=.35,bump=.2,bs=5))
    if acc=='flower':
        for A in range(5):
            q=rot('Y',A*2*np.pi/5);pg=leafG(.62,.26,0,-.35);G=pg@rot('Z',0).T;G=np.stack([G[...,0],-G[...,2]-.05,G[...,1]],-1)@q.T;surf(G@Y.T+[1.15,-1.72,3.35],mix(hx('#ffe3ee'),hx('#ff9dc0'),np.linspace(.9,0,30)[:,None]*np.ones((30,13))),M(.5,sss=.3,sscale=.1))
        sphere((1.15,-1.9,3.35),(.17,.12,.17),hx('#ffb81e'),M(.6,bump=.8,bs=20),24)
    if acc=='scarf':
        v=np.linspace(0,2*np.pi,140,endpoint=False);pts=V(np.cos(v)*1.68,np.sin(v)*1.68,1.02+.05*np.sin(v*3));pts=np.concatenate([pts,pts[:1]]);Q=tube(pts,.27,hx('#c81e22'),M(.9,bump=.6,bs=14),24);h=sample(Q,normals(Q,True),9000);hair(h[0],h[1],.1,mix(hx('#d8262b'),hx('#ffffff'),(np.sin(np.arctan2(h[0][:,1],h[0][:,0])*14)>.75)*.9),rad=.01,m=M(.8))
        q=tube(bez([(-1.3,-1.1,1.0),(-2.1,-1,.95),(-2.5,-.8,.25)]),np.linspace(.2,.27,24),hx('#c81e22'),M(.9,bump=.6,bs=14))
    if acc=='star':
        A=np.arange(10)*np.pi/5+np.pi/2;rr=np.where(np.arange(10)%2,.3,.72);pts=np.stack([np.cos(A)*rr,0*A,np.sin(A)*rr],1)+[-.1,0,5.25];v=np.concatenate([pts,[[-.1,-.26,5.25],[-.1,.26,5.25]]]);F=[(i,(i+1)%10,10) for i in range(10)]+[((i+1)%10,i,11) for i in range(10)];mesh(v,F,hx('#ffd45a'),M(.15,metal=.7,emis=.5),False)
    if acc=='crown':
        ph=np.linspace(0,2*np.pi,240,endpoint=False)[:,None];h=np.linspace(0,1,12)[None];top=.42+.55*abs(((ph*5/(2*np.pi)+.75)%1)*2-1)**1.2;rr=1.12+.18*h;P=V(np.cos(ph)*rr,np.sin(ph)*rr,3.72+h*top)@Y.T;surf(P,hx('#ffd65c'),M(.12,metal=1,bump=.1),True);
        o=bpy.context.scene.collection.objects[-1];md=o.modifiers.new('s','SOLIDIFY');md.thickness=.09
        for A in range(5):
            a_=A*2*np.pi/5-np.pi/2+.0;p=Y@np.array([math.cos(a_)*1.27,math.sin(a_)*1.27,3.98]);sphere(p,.15,hx(['#e0162b','#1f7be0'][A%2]),M(.02,coat=1,emis=.15),24)
    # yüz
    F=lambda x,z:Y@np.array([x,-math.sqrt(max(.01,1.74**2-x*x))+.12,z]);lk=np.array([.24,-1,.02]) if ex!='s' else np.array([.12,-1,.42])
    lk=lk
    if ex in('n','s'):
        for x in(-.62,.62):eye(F(x,1.74),.53,lk,q=1.05)
    elif ex=='b':
        for x in(-.62,.62):
            tube([F(x+i*.42,1.7-.2*(1-i*i))+[0,-.1,0] for i in np.linspace(-1,1,16)],.055,[.02,.008,.004],M(.4))
    else:
        for x in(-.62,.62):
            for s in(-1,1):tube([F(x+i*.32,1.76+s*i*.32)+[0,-.12,0] for i in np.linspace(-1,1,10)],.07,[.02,.008,.004],M(.4))
    if ex in('n','b'):tube([F(i*.36,.98-.17*(1-i*i))+[0,-.09,0] for i in np.linspace(-1,1,20)],.05*np.sqrt(np.clip(1.05-np.linspace(-1,1,20)**4,0,1)),[.05,.012,.006],M(.4))
    else:
        c=F(0,.92);sphere(c,(.27,.12,.27 if ex=='s' else .2),[.05,.004,.004],M(.25),30);v=np.linspace(0,2*np.pi,41);tube([c+np.array([math.cos(q)*.28,-.06,math.sin(q)*(.28 if ex=='s' else .2)]) for q in v],.06,hx(b)*1.4,M(.4))
    for x in(-.72,.78):sphere((x,-.55,.16),(.52,.72,.26),hx('#54301a'),M(.35,coat=.4,bump=.2),40)
    render(f'h{k}{ex}',0,23,62,74)
if __name__=='__main__':
    for k in ([0] if os.environ.get('ONE') else range(6)):
        for e in 'nbsx':hero(k,e)
