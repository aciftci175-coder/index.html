from lib import *
def fur(P,N,k,L,C,rad=.016,comb=(0,0,0),j=.22,m=None,mask=None,d=.15):
    p,n,i=sample(P,N,k,mask);c=C(p,i) if callable(C) else C;hair(p,n,R.uniform(.7,1.2,k)*L,np.clip(c*R.uniform(.7,1.25,(k,1)),0,1),rad=rad,droop=d,jit=j,comb=comb,m=m or M(.5,sheen=.2))
def feather(L,W,q,p,c1,c2,m):
    g=leafG(L,W,0,.08,26,9);t=np.linspace(0,1,26)[:,None];s=np.linspace(-1,1,9)[None];b=.75+.25*np.sin(s*26+t*70);surf(g@np.asarray(q).T+p,mix(hx(c1),hx(c2),t*.7+abs(s)*.25)*b[...,None]+(abs(s)<.1)[...,None]*.12,m)
def wingF(side,ph,L,c1,c2,n=9,root=(0,0,0),m=None,W=.3,z0=0):
    """tüylü kanat: ph kaldırma açısı"""
    m=m or M(.42,sheen=.3,transl=.1);A=np.array(root,float)
    for lay,(k,sc,col) in enumerate([(n,1,(c1,c2)),(n-2,.62,(c2,c1)),(n-3,.36,(c1,c2))]):
        for i in range(k):
            f=i/(k-1);base=f*L*.62;fan=math.radians(-78+f*74);le=L*(.52+.42*f)*sc
            d=np.array([math.cos(fan),0,math.sin(fan)]);x=d;y=np.array([-d[2],0,d[0]]);nz=np.array([0,-1.,0]);q=np.stack([x,y,nz],1);p=np.array([base,-.05-.09*lay-.012*i,0]);U=rot('Y',-ph*(1))
            G=U@q;pp=U@p
            if side<0:G=np.diag([-1,1,1])@G;pp=pp*[-1,1,1]
            feather(le,W*(1.1 if lay else 1),G,pp+A,*col,m)
def wasp(f):
    reset(5)
    sphere((0,.1,-.35),(1.28,1.15,1.35),hx('#f0a80e'),M(.3,coat=.5),60)
    def C(D,P):z=P[...,2];return mix(hx('#ffb20f'),hx('#1a0d05'),ss(-.1,.1,np.sin((z+.25)*6.2+.4)-.15)*(z<.35))
    P,N=sphere((0,0,-.4),(1.3,1.18,1.38),C,M(.35,coat=.4),70)
    fur(P,N,9000,.2,lambda p,i:C(None,p+[0,0,.4]),mask=(P[...,2]>-.9)*1.)
    P,N=sphere((0,-.25,.72),(1.12,.95,.86),hx('#ffbe2a'),M(.5),60);fur(P,N,9000,.24,hx('#ffc637'))
    tube([(0,0,-1.6),(0,0,-1.95),(0,0,-2.45)],[.22,.12,.005],hx('#170b05'),M(.15,coat=1))
    for s in(-1,1):
        eye((s*.5,-1.02,.72),.4,(-s*.12,-1,-.1),'#5a2405',pup=.45);lid((s*.5,-1.04,.74),.4,-s*.42,'#e08c08',.40)
        tube(bez([(s*.3,-.5,1.4),(s*.45,-.7,2.1),(s*.95,-.8,2.2)]),np.linspace(.07,.05,24),hx('#1a0d05'),M(.3));sphere((s*.95,-.8,2.2),.12,hx('#1a0d05'),M(.3),16)
        for L,W,a in((1.9,.55,.55),(1.35,.42,.05)):
            g=leafG(L,W,0,.05,40,17);t=np.linspace(0,1,40)[:,None];w=np.linspace(-1,1,17)[None];v=(abs(np.sin(t*14+w*3))<.12)|(abs(w)>.93)|(abs(np.sin(w*5))<.1);q=np.array([[s,0,0],[0,0,1],[0,1,0]],float).T@rot('Z',(a+f*.75))
            surf(g@q.T+[s*.6,.35,.55],mix([.75,.92,1],hx('#3b2a12'),v*.75),M(.08,trans=.55,alpha=.55,coat=1))
    tube([(i*.22,-1.2,.16+.09*(1-i*i)) for i in np.linspace(-1,1,12)],.04,[.02,.01,.0],M(.4));render(f'wasp{f}',0,0,62,54)
def bird(f,n=4):
    ph=[.85,.3,-.35,.1][f];reset(5);wingF(1,0,1,'#000000','#000000',4,(0,9,0)) if 0 else None
    def C(D,P):return mix(mix(hx('#0a7f9e'),hx('#27c4d6'),ss(-.2,.9,fbm(P*3,3)+P[...,2]*.5)),hx('#f08a2c'),ss(.05,-.35,P[...,2])*ss(.4,-.5,P[...,1]))
    P,N=sphere((0,0,0),(1.6,1.15,1.3),C,M(.6),60);fur(P,N,20000,.26,lambda p,i:C(None,p),rad=.02,comb=(-.9,0,-.2),d=.2)
    m=M(.45,sheen=.3)
    for i in range(5):a=math.radians(180-14+i*9);d=np.array([math.cos(a),0,math.sin(a)]);feather(1.5,.24,np.stack([d,[-d[2],0,d[0]],[0,-1,0]],1),np.array([-1.1,.1-.03*i,.1]),'#06405e','#18a5c4',m)
    P2=np.stack([np.array([1.3+1.75*t,-.35+.15*t,.16-.28*t**1.6]) for t in np.linspace(0,1,20)]);tube(P2,.34*(1-np.linspace(0,1,20)**1.5)+.01,hx('#2a2624'),M(.22,coat=.7));tube(P2[:15]+[0,0,-.22],.27*(1-np.linspace(0,1,15)**1.3)+.01,hx('#b4502a'),M(.25,coat=.5))
    eye((.86,-.92,.42),.37,(.45,-1,0),'#5a2405',pup=.42);lid((.86,-.94,.44),.37,-.5,'#0b6480',.40)
    # yandan kanat
    U=rot('X',-ph*1.25)
    for lay,(k,sc,cs) in enumerate([(7,1,('#0b6f93','#063550')),(6,.62,('#1fb2cc','#0b6f93')),(5,.36,('#5fe0e6','#1a9cba'))]):
        for i in range(k):
            g=i/(k-1);a=math.radians(205-g*85) if ph>0 else math.radians(205-g*70);d=np.array([math.cos(a),0,abs(math.sin(a))+.25]);d/=np.linalg.norm(d);y=np.array([-d[2],0,d[0]]);q=U@np.stack([d,y,[0,-1,0]],1);feather(2.0*sc*(.8+.25*math.sin(g*3)),.27,q,U@np.array([-.55+g*.9,0,0])+np.array([-.05,-1.12-.05*lay-.01*i,.25]),*cs,m)
    render(f'bird{f}',4,2,76,60)
def bat(f):
    ph=[.75,.2,-.4,.0][f];reset(5)
    P,N=sphere((0,0,0),(1.2,1.05,1.2),hx('#4a2f78'),M(.7),60);fur(P,N,22000,.24,lambda p,i:mix(hx('#5a3a94'),hx('#b79ade'),ss(-.1,-.9,p[:,2])*(p[:,1]<0)),rad=.017,comb=(0,0,-.3))
    mm=M(.45,sss=.2,sscale=.1,transl=.35,bump=.35,bs=4)
    for s in(-1,1):
        n=70;t=np.linspace(0,1,n)[:,None];w=np.linspace(0,1,30)[None];x=.7+t*2.5;lead=.35+np.sin(t*np.pi*.75)*.75;sc=abs(np.sin(t*np.pi*3.0));low=-.95+t*.75+ (sc-.6)*-.42*0-(1-sc)*.35;z=lead*(1-w)+low*w;z=np.where(t>.97,lead*(1-w)+(lead-.2)*w,z);P=V(x*np.ones_like(w),-.05+.18*np.sin(w*3)*np.sin(t*np.pi*3)**2,z);P[...,0]-=.7;P=P@rot('Y',-ph).T;P[...,0]+=.7;P=P*[s,1,1]
        rib=ss(.12,.0,sc)*ss(0,.1,w);surf(P,mix(hx('#7c4aa8'),hx('#2c1747'),rib*.8+.3*(w<.05)),mm);tube(P[:,0],np.linspace(.11,.05,n),hx('#3a2160'),M(.6))
        for k in(1/3,2/3):i=int(k*(n-1));tube(P[i,:],np.linspace(.07,.025,30),hx('#3a2160'),M(.6))
        g=leafG(1.15,.36,0,-.2,24,13);q=np.stack([[s*.38,0,.92],[.92,0,-s*.38],[0,-1,0]],1);surf(g@q.T+[s*.55,-.1,.75],mix(hx('#d98ab0'),hx('#4a2f78'),abs(np.linspace(-1,1,13)[None])**3*np.ones((24,1))),M(.6,sss=.3,sscale=.1))
        eye((s*.45,-.9,.2),.38,(-s*.1,-1,-.05),'#d8a010',pup=.36);lid((s*.45,-.92,.22),.38,-s*.42,'#3a2160',.40);tube([(s*.2,-1.08,-.35),(s*.2,-1.15,-.5),(s*.2,-1.12,-.75)],[.08,.06,.004],hx('#fffaf0'),M(.15,coat=1))
    sphere((0,-1.1,-.12),(.13,.1,.09),hx('#2a1020'),M(.15,coat=1),16);tube([(i*.36,-1.02,-.33-.08*(1-i*i)) for i in np.linspace(-1,1,12)],.04,[.02,.0,.01],M(.4));render(f'bat{f}',0,0,82,60)
def alien(f):
    reset(5,sc=(.6,.6,1));m=M(.12,sss=.6,ssr=(.3,1,.7),sscale=.35,coat=1,bump=.25,bs=3)
    P,N=sphere((0,0,.4),(1.75,1.6,1.65),lambda D,P:mix(hx('#35c99a'),hx('#0c5a55'),.35+fbm(D*3,4,3)*1.6)+ss(.3,.42,noise(D*4.5,9))[...,None]*np.array([.35,.5,.1]),m,90,disp=lambda D:fbm(D*2,3)*.18)
    eye((0,-1.12,.5),1.0,(.1,-1,-.03),'#e0245e',pup=.28,ir=.62,scl='#f6f2e2');lid((0,-1.16,.52),1.0,.0,'#1f9c7c',.30,m)
    for i in range(7):
        a=i/7*2*np.pi+.2;p=np.array([math.cos(a)*1.05,math.sin(a)*.9,-.75]);w=math.sin(f*2*np.pi/3+i*1.7)*.55;b=bez([p,p+[math.cos(a)*.25,0,-.8],p+[w*1.4,0,-1.3],p+[w*.6+math.cos(a)*.4,-.1,-2.0]],40);tube(b,.34*(1-np.linspace(0,1,40)**1.3*.85),mix(hx('#24a884'),hx('#d6ff9a'),np.linspace(0,1,40)[None]**3),m)
    for s in(-1,1):tube(bez([(s*.6,0,1.8),(s*.8,-.1,2.4),(s*1.25,-.1,2.55)]),.09,hx('#2bb38c'),m);sphere((s*1.25,-.1,2.55),.2,hx('#c8ff5a'),M(.2,emis=1.6),20)
    render(f'eye{f}',0,-1,54,62)
def beetle():
    reset(9);m=M(.13,metal=.75,coat=1,bump=.12,bs=5)
    sphere((0,.1,-.2),(1.6,1.35,1.55),lambda D,P:mix(hx('#7a2fd0'),hx('#0f8f9a'),.5+D[...,2]*.5+fbm(D*3,3)*.8)*(1-.85*np.exp(-(D[...,0]/.05)**2)*(D[...,2]>.1))[...,None],m,80,part=.62)
    for i in range(46):
        z=1-(i+.5)/46*1.02;a=i*2.39996;d=np.array([math.sqrt(1-z*z)*math.cos(a),math.sqrt(1-z*z)*math.sin(a),z]);p=d*[1.6,1.35,1.55]+[0,.1,-.2]
        if d[1]<-.55 and z<.45:continue
        l=.75;tube([p-d*.05,p+d*l*.5,p+d*l],[.17,.09,.004],mix(hx('#2c1050'),hx('#ff9ad8'),np.array([0,.5,1.])[None]),M(.25,coat=.6),12)
    sphere((0,-1.0,-.25),(.95,.6,.72),hx('#1c1230'),M(.25,coat=.8,bump=.2),40)
    for s in(-1,1):
        eye((s*.42,-1.45,-.1),.33,(-s*.1,-1,0),'#c79a10');lid((s*.42,-1.47,-.08),.33,-s*.42,'#3a1f66',.40)
        for y in(-.7,0,.5):tube(bez([(s*1.0,y,-.6),(s*1.9,y-.1,-.4),(s*1.75,y-.1,-1.25)]),np.linspace(.15,.08,24),hx('#1c1230'),M(.3,coat=.5))
        tube(bez([(s*.2,-1.5,-.55),(s*.55,-1.8,-.8),(s*.1,-1.9,-.9)]),np.linspace(.12,.02,24),hx('#3a2050'),M(.2,coat=1))
    render('beetle',0,-1,56,50)
def boss(f):
    ph=[.7,.25,-.3,.05][f];reset(5,key=5,sky=1.15,rim=7);L=5.3
    for s in(-1,1):wingF(s,ph,L,'#0b0d18','#38406e',11,(s*1.8,.7,.7),W=.62)
    for i in range(7):a=math.radians(-90+(i-3)*11);d=np.array([math.cos(a),0,math.sin(a)]);feather(3.0,.5,np.stack([d,[-d[2],0,d[0]],[0,-1,0]],1),np.array([(i-3)*.25,.6-.02*i,-2.4]),'#0a0c16','#2f3760',M(.4,sheen=.3))
    P,N=sphere((0,0,0),(2.75,2.5,3.6),hx('#0c0e1a'),M(.6),70);fur(P,N,42000,.62,lambda p,i:mix(hx('#10131f'),hx('#39406a'),ss(-.4,-2.4,p[:,2])*ss(0,-1.5,p[:,1])*.9+R.random(len(p))*.15),rad=.045,comb=(0,-.1,-.9),d=.2,m=M(.32,sheen=.4))
    for s in(-1,1):eye((s*1.1,-2.1,1.1),.74,(-s*.1,-1,-.12),'#e88a08',pup=.24,ir=.66,scl='#fff1c8');lid((s*1.1,-2.15,1.14),.74,-s*.48,'#0d1022',.42,M(.4,bump=.5,bs=9))
    for s in(-1,1):
        p,q=np.array([s*.4,-2.75,1.45]),np.array([s*1.95,-2.2,2.1]);k=700;t=R.random((k,1));P_=p*(1-t)+q*t+R.normal(0,.1,(k,3));hair(P_,np.tile([s*.7,-.6,.35],(k,1)),R.uniform(.25,.5,k),hx('#0c0e1e'),rad=.035,m=M(.35))
    t=np.linspace(0,1,40);tube(np.stack([0*t,-2.4-2.0*np.sin(t*1.7),.4-2.6*t**1.7],1),.85*(1-t**1.7)**.8+.01,mix(hx('#4a4d58'),hx('#15161c'),t[None]**1.2),M(.2,coat=.8,bump=.15,bs=2),40);tube(np.stack([0*t,-2.5-.9*np.sin(t*1.6),-.35-1.0*t**1.5],1),.7*(1-t**1.6)+.01,hx('#26272e'),M(.25,coat=.6),30)
    for i in range(7):a=math.radians(90+(i-3)*17);d=np.array([math.cos(a),-.1,math.sin(a)]);d/=np.linalg.norm(d);feather(2.5-abs(i-3)*.25,.36,np.stack([d,np.cross([0,-1,0],d),[0,-1,0]],1),np.array([(i-3)*.3,-.5-.03*i,2.8]),'#1a0d3a','#7a4fe0',M(.4,sheen=.4,transl=.2))
    render(f'boss{f}',0,0,214,140,3.4)
def items():
    G=dict(gc=(.62,.68,.72));reset(8,**G);  # bal
    u=np.linspace(0,2*np.pi,90,endpoint=False)[:,None];t=np.linspace(0,1,70)[None];r=np.sin(t**.62*np.pi)**1.05*.82*(1-t*.12)*np.where(t<.02,.3,1);P=V(np.cos(u)*r,np.sin(u)*r,-1.0+t*2.25);surf(P,hx('#ff9d05'),M(.03,trans=.6,sss=.35,ssr=(1,.45,.05),sscale=.4,coat=1,emis=.12),True);render('honey',0,1,24,30,5)
    reset(10);sphere((0,0,1.45),(1.75,1.6,1.25),lambda D,P:mix(hx('#d0120e'),hx('#8a0606'),.3+fbm(D*3,4)),M(.18,coat=.8,sss=.15,sscale=.2),80,part=.56)
    for i in range(34):
        z=1-(i+.5)/34*.95;a=i*2.39996;d=np.array([math.sqrt(1-z*z)*math.cos(a),math.sqrt(1-z*z)*math.sin(a),z]);sphere(d*[1.74,1.59,1.24]+[0,0,1.45],R.uniform(.1,.24)*np.array([1,1,.5]),hx('#fff6e4'),M(.7,bump=.8),14,q=frame(d/np.array([1.75,1.6,1.25])))
    tube([(0,0,-.1),(.04,0,.6),(0,0,1.5)],[.55,.42,.38],hx('#efe3c8'),M(.7,bump=.5,bs=4,bstretch=(3,3,.5)),40);u=np.linspace(0,2*np.pi,120,endpoint=False)[:,None];t=np.linspace(0,1,12)[None];surf(V(np.cos(u)*(.42+t*.42),np.sin(u)*(.42+t*.42),1.2-t*.3+.05*np.sin(u*22)*t),hx('#fff3da'),M(.6,transl=.4),True);render('mush',0,12,42,36)
    reset(16);  # trambolin: gergin yaprak-davul
    sphere((0,0,.72),(3.05,2.1,.62),hx('#6b3f22'),M(.6,bump=.6,bs=3,bstretch=(3,3,.6)),80)
    v=np.linspace(0,2*np.pi,161);tube(V(np.cos(v)*2.95,np.sin(v)*2.0,1.35+0*v),.2,mix(hx('#e9c98a'),hx('#8a5a24'),(np.sin(v*60)>0)*1.)[None],M(.8,bump=.4),16)
    u=np.linspace(0,2*np.pi,120,endpoint=False)[:,None];t=np.linspace(0,1,30)[None];surf(V(np.cos(u)*t*2.9,np.sin(u)*t*1.95,1.42+.1*(1-t)),mix(hx('#b06cff'),hx('#5a1fa8'),ss(.45,.5,t)*ss(.62,.57,t)+.2*t),M(.3,coat=.6,sss=.2,sscale=.2),True);render('tramp',0,8,68,36)
    reset(8);  # roket
    t=np.linspace(0,1,90)[None];u=np.linspace(0,2*np.pi,120,endpoint=False)[:,None];z=-1.9+t*4.3;r=1.0*np.where(t<.55,.82+.18*np.sin(t/.55*np.pi/2),np.cos((t-.55)/.45*np.pi/2)**.8)+.005;C=mix(hx('#eef1f4'),hx('#d11a16'),((t>.74)|(t<.1))*1.)*(1-.8*((abs(t-.74)<.008)|(abs(t-.1)<.008)|(abs(t-.42)<.004)))[...,None];surf(V(np.cos(u)*r,np.sin(u)*r,z),C,M(.16,metal=.35,coat=1),True)
    for a in range(4):
        q=rot('Z',a*np.pi/2+.5);g=np.array([[.8,0,-.7],[1.75,0,-1.7],[1.75,0,-2.45],[.75,0,-1.8]]);v=np.concatenate([g+[0,.07,0],g-[0,.07,0]])@q.T;mesh(v,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],hx('#c81713'),M(.2,coat=1),False)
    tube([(0,0,-1.85),(0,0,-2.1),(0,0,-2.35)],[.5,.45,.62],hx('#555a60'),M(.25,metal=1),40);sphere((0,-.86,.55),(.46,.2,.46),hx('#8f979e'),M(.2,metal=1),30);sphere((0,-.93,.55),(.35,.2,.35),hx('#1c6fa0'),M(.02,coat=1),30);render('rocket',0,0,42,54)
    reset(4);  # karahindiba
    tube(bez([(0,0,0),(-.3,0,-1.8),(.1,0,-3.9)]),.1,hx('#8fae4a'),M(.5));sphere((0,0,0),.34,hx('#8a6a3a'),M(.8,bump=1),20);n=230;i=np.arange(n);z=1-2*(i+.5)/n;a=i*2.39996;D=V(np.sqrt(1-z*z)*np.cos(a),np.sqrt(1-z*z)*np.sin(a),z);hair(D*.3,D,1.75,hx('#e8e2d0'),rad=.014,droop=0,jit=.03);e=np.repeat(D,26,0);tt=np.cross(e,R.normal(0,1,e.shape));tt/=np.linalg.norm(tt,axis=1,keepdims=True);hair(e*2.0,tt*.85+e*.5,.52,[.95,.96,1],rad=.0085,droop=0,jit=.08,m=M(.4,transl=.5));render('dand',0,-7,56,66)
    reset(10,**G);v=np.linspace(0,np.pi,50);pts=np.concatenate([[(1.05,0,-1.5),(1.05,0,-1.0)],np.stack([np.cos(v)*1.05,0*v,np.sin(v)*1.05-.1],1),[(-1.05,0,-1.0),(-1.05,0,-1.5)]]);tube(pts,.5,mix(hx('#d81518'),hx('#e8ecf0'),((np.arange(54)<2)|(np.arange(54)>51))*1.)[None],M(.18,metal=.4,coat=1),32)
    for s in(-1,1):tube([(s*1.05,0,-1.1),(s*1.05,0,-1.75)],[.51,.51],hx('#dfe4e8'),M(.15,metal=1),32);sphere((s*1.05,0,-1.75),(.5,.5,.05),hx('#dfe4e8'),M(.15,metal=1),20)
    render('mag',0,-3,40,42)
    for nm,rr,w in(('shield',1.75,40),('bubble',3.1,66)):
        reset(8,rim=6,gc=(.7,.85,1));n_=bpy.data.materials.new('b');n_.use_nodes=True;nt=n_.node_tree;nt.nodes.clear();o=nt.nodes.new('ShaderNodeOutputMaterial');mx=nt.nodes.new('ShaderNodeMixShader');tr=nt.nodes.new('ShaderNodeBsdfTransparent');gl=nt.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.02;gl.inputs[0].default_value=(.75,.95,1,1);lw=nt.nodes.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.28;nt.links.new(lw.outputs['Fresnel'],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(gl.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],o.inputs[0]);sphere((0,0,0),rr,None or [1,1,1],n_,90)
        if nm=='shield':
            t=np.linspace(0,1,40)[:,None];s=np.linspace(-1,1,31)[None];wd=.8*np.sqrt(np.clip(1-t**2.4,0,1));surf(V(s*wd,-.25*(1-s**2)*(1-t**2)-.05,.85-t*1.75),mix(hx('#2aa7ee'),hx('#e8f4fa'),(abs(s)>.82)*1.),M(.15,metal=.7,coat=1,emis=.2))
        render(nm,0,0,w,w)
    reset(5);feather(3.6,.62,np.array([[0,0,-1],[1,0,0],[0,-1,0]],float).T,np.array([0,0,1.8]),'#1a2040','#5a6aa8',M(.35,sheen=.4));
    render('feather',0,0,18,42)
    reset(5);sphere((0,0,0),(.95,.58,.58),lambda D,P:mix(hx('#a8622a'),hx('#4a2208'),.5+fbm(P*[1,6,6],4)*1.4),M(.25,coat=.8),50);render('seed',0,0,24,16,6)
    reset(8,sky=.7);sphere((0,0,0),1.75,lambda D,P:mix(hx('#6a4a3c'),hx('#1c1210'),.5+fbm(D*3,5)*1.5),M(.8,bump=1,bs=4),110,disp=lambda D:fbm(D*1.8,5,4)*.8-ss(.25,.5,noise(D*2.6,8))*.3);render('met',0,0,46,46)
    # kanat (hareketli platform)
    reset(8);g=leafG(2.7,.62,0,.06,60,25);t=np.linspace(0,1,60)[:,None];w=np.linspace(-1,1,25)[None];v=(abs(np.sin(t*20+w*2))<.14)|(abs(w)>.93)|(abs(np.sin(w*6))<.13);q=np.array([[1,0,0],[0,0,1],[0,-1,0]],float).T;C=mix(mix(hx('#8fe6ff'),hx('#e6b0ff'),t*np.ones_like(w)),hx('#25404a'),v*.8);surf(g@q.T,C,M(.06,trans=.4,alpha=.62,coat=1));surf(g@(rot('Y',.5)@q).T*.75,C,M(.06,trans=.4,alpha=.62,coat=1));render('wing',13,-2,32,30)
A=sys.argv[-1]
{'a':lambda:[wasp(0),wasp(1),bird(0),bird(1),bird(2)],'b':lambda:[[bat(i) for i in range(3)],[alien(i) for i in range(3)],beetle()],'c':lambda:[boss(i) for i in range(3)],'d':items,'t':lambda:[wasp(0),bird(0),bat(1),alien(0),beetle(),boss(1)]}[A]()
