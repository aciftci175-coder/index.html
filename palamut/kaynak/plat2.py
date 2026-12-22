from plat import *
def island(s):
    reset(17,kc=(1,.9,.8),sky=1.15);n=260;u=np.linspace(0,2*np.pi,n,endpoint=False)[:,None];t=np.linspace(0,1,150)[None];ca=np.cos(u);sa=np.sin(u);edge=1+.10*fbm(V(ca*1.6+s*4,sa*1.6,0*u),4)
    # üstten sivrilen toprak-kaya gövde
    tt=t;r=np.where(tt<.10,.94+.06*np.sin(tt/.10*1.57),(1-((tt-.10)/.90)**1.25)**.8);dz=-2.45*np.clip((tt-.02)/.98,0,1)**1.15*(1+.35*fbm(V(ca*1.3+s,sa*1.3,0*u),3))
    b=V(ca*3.6*edge*r,sa*1.35*edge*r,dz);rd=ridge(b*[1.1,1.1,1.6]+s*3,5,s);b=b+V(ca,sa,0*u)*((rd-.4)*.42*ss(.03,.2,tt))[...,None];c=mix(hx('#4b3423'),hx('#b08a62'),rd+fbm(b*3,3)*.4);c=mix(c,hx('#8d8a86')*1.05,ss(.45,.8,tt+fbm(b*1.2,3,4)*.6));surf(b+[0,0,-.1],c,M(.85,bump=.8,bs=4),True)
    R1=np.linspace(0,1,40)[None];topz=lambda x,y:-.08+.05*np.cos(x*1.4+s);P=V(ca*3.6*edge*R1,sa*1.35*edge*R1,0*u*R1);P[...,2]=topz(P[...,0],P[...,1]);surf(P,hx('#3b5a18'),M(.9),True)
    k=30000;a=R.random(k)*6.283;q=R.random(k)**.5;e=np.interp(a,u[:,0],edge[:,0]);p=V(np.cos(a)*3.62*e*q,np.sin(a)*1.38*e*q,0*a);p[:,2]=topz(p[:,0],0)-.05;hang=q>.93;nn=np.where(hang[:,None],V(np.cos(a),np.sin(a),0*a+.1),np.array([0,-.1,1.]));hair(p,nn,R.uniform(.16,.36,k)*np.where(hang,1.7,1),mix(hx('#5f9f22'),hx('#cbe968'),R.random(k)),rad=.02,droop=.75,jit=.4,m=M(.5,transl=.45))
    for i in range(24):
        x=R.uniform(-3.2,3.2);y=-1.36*math.sqrt(max(0,1-(x/3.7)**2))*R.uniform(.35,1.02);flower((x,y,topz(x,y)+R.uniform(.12,.3)),(R.normal(0,.35),-1,.9),R.uniform(.9,1.35),*[('#ffffff','#ffd3e2'),('#ffd9e6','#ff7fae'),('#fff4c0','#ffc83a'),('#e6dcff','#9a78e8')][R.integers(4)])
    for i in range(9):
        x=R.uniform(-2.4,2.4);y=-.8*math.sqrt(1-(x/3.6)**2);z0=-1.0*(1-abs(x)/4.2);L=R.uniform(.5,1.3);tube(bez([(x,y,z0),(x+R.normal(0,.2),y-.2,z0-L*.6),(x+R.normal(0,.35),y-.1,z0-L)],14),np.linspace(.045,.008,14),hx('#7a5a3c'),M(.9),6)
def hexp(x,y,z0,z1,r,c,m,rt=0):
    a=np.arange(6)*np.pi/3+rt;q=np.c_[np.cos(a),np.sin(a)];v=np.concatenate([np.c_[q*r+[x,y],np.full(6,z0)],np.c_[q*r+[x,y],np.full(6,z1-.06)],np.c_[q*(r-.07)+[x,y],np.full(6,z1)]]);F=[(i,(i+1)%6,6+(i+1)%6,6+i) for i in range(6)]+[(6+i,6+(i+1)%6,12+(i+1)%6,12+i) for i in range(6)]+[tuple(range(12,18)),tuple(range(5,-1,-1))];mesh(v,F,c,m,False)
def basalt(s):
    reset(17,key=3.2,kc=(.88,.94,1),sc=(.6,.7,.9),sky=1.15,rim=5);m=M(.14,coat=.9,bump=.55,bs=3.5);rr=.46;d=rr*math.sqrt(3)
    for j in range(-2,3):
        for i in range(-5,6):
            x=(i+.5*(j%2))*d;y=j*rr*1.5
            if (x/3.75)**2+(y/1.75)**2>1:continue
            f=1-(x/4.1)**2;h=-1.0-1.35*f*R.uniform(.55,1.1)+max(0,y)*.3;top=R.uniform(-.10,.05);g=R.uniform(.7,1.25);hexp(x,y,h,top,rr*.985,mix(hx('#3c4654'),hx('#8b9aae'),.5*g-.1),m,np.pi/6)
            if R.random()<.35:sphere((x,y,top+.005),(.30,.28,.018),hx('#9fc4e6'),M(.01,metal=.6,coat=1),24)
            if y<-.6 and R.random()<.6:
                z=np.linspace(top-.12,h+.15,12);jx=x+np.cumsum(R.normal(0,.05,12))*.8;tube(np.stack([jx,np.full(12,y-rr*.86-.01),z],1),.022,hx('#7fd0ff'),M(.2,emis=5),6)
    k=3500;p=V(R.uniform(-3.4,3.4,k),R.uniform(-1.4,.9,k),0*np.arange(k)-.02);p=p[(p[:,0]/3.6)**2+(p[:,1]/1.6)**2<1];p=p[fbm(p*[1.1,1.1,1]+s*5,3,s)>.12];hair(p,np.tile([0,-.1,1.],(len(p),1)),.2,mix(hx('#4f7a50'),hx('#a8cf90'),R.random(len(p))),rad=.018,droop=.6,jit=.5,m=M(.4,transl=.4))
def ice(s):
    reset(17,key=3.4,kc=(.85,.94,1),sc=(.5,.75,1),sky=1.1,rim=5);import bmesh
    for j,(cx,w,dp) in enumerate([(0,3.55,2.0),(-1.9,1.5,2.5),(1.7,1.7,2.3),(.3,1.3,2.9)]):
        k=46;a=R.random(k)*6.283;q=R.random(k);pts=np.stack([cx+np.cos(a)*w*(1-.62*q),np.sin(a)*min(1.3,w*.8)*(1-.55*q),-.16-q**1.1*dp*R.uniform(.6,1,k)*.78],1);top=np.stack([cx+np.cos(np.arange(12)*.5236)*w,np.sin(np.arange(12)*.5236)*min(1.3,w*.8),np.full(12,-.12)],1);bm=bmesh.new()
        for p in np.concatenate([pts,top]):bm.verts.new(p)
        bmesh.ops.convex_hull(bm,input=bm.verts);bm.verts.ensure_lookup_table();bm.verts.index_update();vv=np.array([v.co[:] for v in bm.verts]);ff=[tuple(v.index for v in f.verts) for f in bm.faces];bm.free();mesh(vv,ff,mix(hx('#d6f3ff'),hx('#3f9fe0'),ss(-.1,-2.0,vv[:,2])*.9),M(.07,trans=.55,sss=.35,ssr=(.25,.65,1),sscale=.5,ior=1.31,bump=.22,bs=2.5),False)
    n=280;u=np.linspace(0,2*np.pi,n,endpoint=False)[:,None];t=np.linspace(0,1,70)[None];e=1+.06*fbm(V(np.cos(u)*2+s,np.sin(u)*2,0*u),3);r=np.where(t<.85,t/.85,1+.03*np.sin((t-.85)/.15*3.14));dr=.22+.34*np.clip(fbm(V(np.cos(u)*4,np.sin(u)*3,0*u+s),3)+.35,0,1);P=V(np.cos(u)*3.68*e*r,np.sin(u)*1.42*e*r,.10-.10*t**4-np.where(t>.85,(t-.85)/.15,0)*dr);P[...,2]+=fbm(P*[1,1,0]*1.1+s,4)*.10*(t<.85);surf(P,hx('#f6fbff'),M(.55,sss=.6,ssr=(.5,.75,1),sscale=.3,bump=.25,bs=22),True)
    for i in range(20):x=R.uniform(-3.2,3.2);y=-1.36*math.sqrt(1-(x/3.75)**2);l=R.uniform(.35,1.25);tube([(x,y,-.2),(x,y,-.3-l*.5),(x,y,-.35-l)],[.12,.07,.004],[.75,.92,1],M(.03,trans=.75,ior=1.31,coat=1),10)
def meteor(s):
    reset(17,key=3.6,kc=(1,.9,1),sc=(.6,.5,1),sky=1.0,rim=6);n=360;u=np.linspace(0,2*np.pi,n,endpoint=False)[:,None];v=np.linspace(1e-3,np.pi-1e-3,190)[None];d=V(np.cos(u)*np.sin(v),np.sin(u)*np.sin(v),np.cos(v)*np.ones_like(u));P=d*[3.6,1.5,1];z=d[...,2];P[...,2]=np.where(z>0,z**.5*.20,z*1.75*(1-.45*abs(d[...,0])));f=fbm(d*1.8+s*3,6,s);cr=np.zeros_like(f)
    for i in range(26):
        c=R.normal(0,1,3);c[1]=-abs(c[1]);c[2]=min(c[2],.25);c/=np.linalg.norm(c);rad=R.uniform(.12,.34);q=np.arccos(np.clip(d@c,-1,1))/rad;cr+=np.where(q<1,-(1-q**2)*.30*rad*3,0)+np.exp(-((q-1.05)/.16)**2)*.07
    P=P+d*(f*.42+cr*.9)[...,None]*(1-.8*ss(.0,.3,z))[...,None];P[...,2]-=.12;ve=1-abs(noise(d*3.1+s,3))*9+fbm(d*9,3)*1.2;C=mix(hx('#3a3044'),hx('#a493b4'),.45+f*1.1+cr*1.1);surf(P,C,M(.75,bump=1,bs=6),True)
    I=np.argwhere((ve>.45)&(z<.1)&(d[...,1]<0));NN=normals(P,True)
    sel=I[R.choice(len(I),min(2600,len(I)),False)];hair(P[sel[:,0],sel[:,1]]-NN[sel[:,0],sel[:,1]]*.01,NN[sel[:,0],sel[:,1]],.03,hx('#d060ff'),rad=.03,droop=0,jit=.1,seg=3,m=M(.4,emis=4))
    for i in range(17):
        x=R.uniform(-3.0,3.0);y=R.uniform(-1.0,.5)*math.sqrt(1-(x/3.6)**2);l=R.uniform(.3,.85);r=l*.2+.05;a=np.arange(6)*np.pi/3;c=np.stack([np.cos(a)*r,np.sin(a)*r],1);q=rot('Y',R.normal(0,.35)+x*.08)@rot('X',.3);v_=np.concatenate([np.c_[c,np.full(6,-.25)],np.c_[c*.92,np.full(6,l*.7)],[[0,0,l]]])@q.T+[x,y,-.02];F=[(j,(j+1)%6,6+(j+1)%6,6+j) for j in range(6)]+[(6+j,6+(j+1)%6,12) for j in range(6)];mesh(v_,F,hx(['#ff58c8','#a85cff','#5fd8ff'][i%3]),M(.05,trans=.4,emis=.7,coat=1),False)
def thin(b):
    """kırılan basamak: ince ve çatlak"""
    s=60+b;reset(17,kc=(.95,.95,1) if b>1 else (1,.93,.82),sky=1.15,rim=5);n=300;x=np.linspace(-3.6,3.6,n)[:,None];w=np.linspace(0,2*np.pi,120,endpoint=False)[None];e=(1-(x/3.62)**8)**.5*(1+.10*fbm(V(x*1.5,0*x,0*x+s),3));P=V(x*np.ones_like(w),np.cos(w)*1.0*e,np.sin(w)*.24*e*(1+.4*fbm(V(x*1.3,0*x+3,0*x+s),3)));P=P+normals(P.transpose(1,0,2),True).transpose(1,0,2)*(fbm(P*2+s,5)*.16)[...,None]
    wv=noise(V(P[...,0]*1.1+fbm(P*2,3)*.6,P[...,2]*.7,0*P[...,0]+s),4);ck=ss(.09,.0,abs(wv))
    c1,c2,ckc,mm={1:('#c4a176','#7d5c3c','#2c1a0e',M(.95,bump=.9,bs=4)),2:('#7d8a9c','#3c4552','#0a0d12',M(.2,coat=.6,bump=.5)),3:('#d4f2ff','#78c4ee','#1f6aa8',M(.05,trans=.6,ior=1.31,coat=1,bump=.15)),4:('#6d5c80','#2f2540','#ff7a3a',M(.35,bump=.7,emis=0))}[b]
    c=mix(mix(hx(c2),hx(c1),.5+fbm(P*2+s,5)*1.3),hx(ckc),ck);surf(P.transpose(1,0,2)+[0,0,-.22],c.transpose(1,0,2),mm,True)
    if b==1:k=2600;p=V(R.uniform(-3.3,3.3,k),R.uniform(-.7,.5,k),np.full(k,-.02));hair(p,np.tile([0,-.2,1.],(k,1)),R.uniform(.2,.5,k),mix(hx('#b99a50'),hx('#ecd9a0'),R.random(k)),rad=.02,droop=.8,jit=.6)
    if b==4:
        i=np.argwhere((ck>.6)&(P[...,1]<0));q=i[R.choice(len(i),min(1800,len(i)),False)];p=P[q[:,0],q[:,1]]+[0,-.02,-.22];hair(p,np.tile([0,-1.,.3],(len(p),1)),.03,hx('#ff8a3a'),rad=.028,droop=0,jit=.1,seg=3,m=M(.4,emis=4))
if __name__=='__main__':
    for a in sys.argv[1].split(','):
        b=int(a[0]);v=a[1]
        if v=='d':thin(b);render(f'dry{b}',0,-4,92,30)
        else:[0,island,basalt,ice,meteor][b](b*3+int(v)+1);render(f'p{b}{v}',0,-11,96,58)
