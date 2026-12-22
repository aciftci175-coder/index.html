from lib import *
from plat import log,flower,moss,up
s_=bpy
def cloud(name,seed,w,h,n,flat=1,spp=48,k=2,key=9,sky=1.1,plat=False,**kw):
    reset(4,key=key,sky=sky,rim=1.5,kc=(1,.95,.88),sc=(.55,.72,1),gc=(.55,.6,.72),**kw);sc=bpy.context.scene;sc.cycles.samples=spp;sc.cycles.volume_bounces=10;sc.cycles.max_bounces=12
    W,H=w/10,h/10;r=np.random.default_rng(seed);S=[]
    for i in range(n):
        f=(i+.5)/n*2-1;x=f*W*.34+r.normal(0,W*.02);top=(1-abs(f)**1.8);rr=(H*.17+H*.16*top*r.uniform(.7,1.2));S.append((x,r.uniform(-.5,.5)*H*.3,-H*.18+rr*.75+top*H*.10*r.random(),rr))
        if top>.45:S.append((x+r.normal(0,.05)*W,r.uniform(-.5,.3)*H*.3,H*.02+top*H*.17,rr*.72))
    m=bpy.data.materials.new('c');m.use_nodes=True;n_=m.node_tree;N=n_.nodes;N.clear();L=n_.links;o=N.new('ShaderNodeOutputMaterial');v=N.new('ShaderNodeVolumePrincipled');t=N.new('ShaderNodeTexCoord');L.new(v.outputs[0],o.inputs['Volume']);v.inputs['Color'].default_value=(.985,.988,.995,1);v.inputs['Anisotropy'].default_value=.25
    def ma(op,a,b=None,c=None):
        q=N.new('ShaderNodeMath');q.operation=op
        for i,z in enumerate((a,b,c)):
            if z is None:continue
            if isinstance(z,(int,float)):q.inputs[i].default_value=z
            else:L.new(z,q.inputs[i])
        return q.outputs[0]
    f=None
    for x,y,z,rr in S:
        d=N.new('ShaderNodeVectorMath');d.operation='DISTANCE';L.new(t.outputs['Object'],d.inputs[0]);d.inputs[1].default_value=(x,y,z);e=ma('SUBTRACT',float(rr),d.outputs['Value']);f=e if f is None else ma('SMOOTH_MAX',f,e,float(H*.06))
    for sc_,am in((3.2/H,H*.17),(9/H,H*.09)):
        z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=sc_;z.inputs['Detail'].default_value=6;z.inputs['Roughness'].default_value=.62;L.new(t.outputs['Object'],z.inputs[0]);f=ma('ADD',f,ma('MULTIPLY',ma('SUBTRACT',z.outputs[0],.52),am*2))
    x=N.new('ShaderNodeSeparateXYZ');L.new(t.outputs['Object'],x.inputs[0]);base=ma('MULTIPLY',ma('ADD',x.outputs[2],H*.27),2.);f=ma('MINIMUM',f,base)
    q=ma('MULTIPLY',ma('SMOOTH_MIN',ma('MAXIMUM',f,0.),H*.05,H*.02),(9 if plat else 60)/H*(3.4 if plat else 1.6));L.new(q,v.inputs['Density'])
    bpy.ops.mesh.primitive_cube_add(size=1);b=bpy.context.object;b.scale=(W,H*1.1,H);bpy.ops.object.transform_apply(scale=True);b.data.materials.append(m);render(name,0,0,w,h,k)
def bark(b):
    reset(0,key=3.4,rim=2.2,sky=.9);c1,c2=[('#7a5133','#2b180d'),('#9a6b4b','#3c2417'),('#5a6373','#1a1f2b'),('#6d8fb0','#1f3853'),('#5b3a86','#150a2a')][b]
    H=52.;u=np.linspace(-.5,np.pi+.5,420)[:,None];z=np.linspace(-H/2,H/2,1500)[None];a=V(np.cos(u)*7.5,np.sin(u)*7.5,z*np.ones_like(u))
    wr=fbm(a*[.12,.12,.1],3,4);p=a*[.62,.62,.13]+wr[...,None]*1.6;n=ridge(p,6,3);cr=fbm(a*[.5,.5,.9],4,9);d=n*1.5+cr*.45
    for zz,uu in((6,1.35),(-14,1.8)):
        q=np.sqrt(((z-zz)/2.6)**2+((u-uu)*6.5/1.8)**2);d=d+np.exp(-(q-1)**2*6)*.9-np.exp(-q**2*3)*1.2
    r=6.6+d;P=V(-np.cos(u)*r,-np.sin(u)*r,z*np.ones_like(u));surf(P,mix(hx(c2),hx(c1),ss(.05,.85,n+cr*.5)),M(.85 if b!=2 else .35,bump=.6,bs=2.5,bstretch=(1,1,.4),coat=.4 if b==2 else 0))
    N=normals(P);N=N*np.sign((N*P*[1,1,0]).sum(-1,keepdims=True));f=fbm(a*[.25,.25,.13]+5,4,6)
    cs=[('#3f7a14','#9ccf3a'),('#7f9a3a','#d5dd90'),('#2c5140','#7fa88a'),('#dceefa','#ffffff'),('#b0359a','#ff9de6')][b]
    w=ss(.12,.3,f+.0*n);k=90000 if b!=3 else 60000;pp,nn,i=sample(P,N,k,w+.002);hair(pp,nn,R.uniform(.12,.42,k),mix(hx(cs[0]),hx(cs[1]),R.random(k)),rad=.022,droop=.7,jit=.5,m=M(.6,transl=.3,emis=.25 if b==4 else 0))
    for i in range(46 if b!=3 else 14):
        uu=R.uniform(.2,2.9);zz=R.uniform(-H/2,H/2);dirv=np.array([-math.cos(uu),-math.sin(uu),0]);pos=dirv*7.6+[0,0,zz]
        if b==4 or b==0 or b==1 or b==2:
            q=frame(dirv+[0,0,-.4]);g=leafG(R.uniform(1.2,2.2),.62,0,.45);G=np.stack([g[...,1],-g[...,0]*.75,g[...,2]+.3],-1);surf(G@q.T+pos,leafC(*[('#6fb52b','#275c10'),('#ffc2d8','#e0709b'),('#3d7a62','#143a30'),('#fff','#fff'),('#ff7fe0','#7a1fa0')][b]) if b!=3 else hx('#eef7ff'),M(.35,coat=.4,transl=.35,emis=.2 if b==4 else 0))
    render(f'bark{b}',0,0,150,470,3)
def title():
    reset(3,key=5,rim=5);cu=bpy.data.curves.new('t','FONT');cu.body='Palamut';cu.font=bpy.data.fonts.load(os.path.join(os.path.dirname(OUT),'title.ttf'));cu.size=8.0;cu.extrude=.9;cu.bevel_depth=.12;cu.bevel_resolution=5;cu.align_x='CENTER';cu.space_character=1.13;ob=bpy.data.objects.new('t',cu);sc=bpy.context.scene;sc.collection.objects.link(ob);ob.rotation_euler=(math.pi/2,0,0);ob.location=(0,0,-2.6)
    m=M(.42,coat=.45,bump=.5,bs=1.6,bstretch=(.35,2.2,2.2));N=m.node_tree.nodes;L=m.node_tree.links;p=next(x for x in N if x.type=='BSDF_PRINCIPLED');t=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.13,1.5,1.5);z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=1.5;z.inputs['Detail'].default_value=9;z.inputs['Distortion'].default_value=.6;r=N.new('ShaderNodeValToRGB');L.new(t.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],z.inputs[0]);L.new(z.outputs[0],r.inputs[0]);L.new(r.outputs[0],p.inputs['Base Color']);e=r.color_ramp.elements;e[0].position=.32;e[0].color=(*hx('#6e3210'),1);e[1].position=.66;e[1].color=(*hx('#e8a55a'),1);cu.materials.append(m)
    dg=bpy.context.evaluated_depsgraph_get();me=ob.evaluated_get(dg).to_mesh();mw=ob.matrix_world.copy();bpy.context.view_layer.update();mw=ob.matrix_world;Q=[];Nn=[];rng=R
    for poly in me.polygons:
        n=(mw.to_3x3()@poly.normal)
        if n.z>.45:
            vs=[mw@me.vertices[i].co for i in poly.vertices];k=max(1,int(poly.area*900*ss(.45,.9,n.z)*1.0))
            for _ in range(k):w=rng.dirichlet(np.ones(len(vs)));Q.append(sum((np.array(v)*q for v,q in zip(vs,w)),np.zeros(3)));Nn.append(n)
    Q=np.array(Q);Nn=np.array(Nn);kp=fbm(Q*.9,3,4)>-.12;Q=Q[kp];Nn=Nn[kp];k=len(Q);print('yosun',k);hair(Q,Nn,R.uniform(.15,.42,k),mix(hx('#3f7a14'),hx('#a8d940'),R.random(k)),rad=.02,droop=.6,jit=.5,m=M(.6,transl=.4))
    for i in range(12):
        q=Q[R.integers(k)];flower(q+[0,-.25,.12],(R.normal(0,.3),-1,.6),1.7,'#ffffff','#ffc2d8')
    render('title',0,5,400,112,3)
def ground():
    reset(9,key=4.5);w=66;x=np.linspace(-w,w,900)[:,None];y=np.linspace(-4,9,160)[None];z=fbm(V(x*.25,y*.3,0),4)*.5+np.maximum(0,abs(x)-13)**1.1*.05*np.ones_like(y);P=V(x*np.ones_like(y),y*np.ones_like(x),z);surf(P,hx('#2c3d12'),M(.9))
    u=np.linspace(0,1,120)[None];z0=z[:,:1];d=ridge(V(x*.35,u*2.2,0*x),5,3);F=V(x*np.ones_like(u),-4-.8*d-.6*u,z0-u*12);c=mix(hx('#2a1a10'),hx('#7a5234'),d+fbm(V(x*1.5,u*18,0*x),4)*.6-u*.35);surf(F,c,M(.9,bump=.8,bs=3))
    for i in range(170):
        xx=R.uniform(-w,w);uu=R.uniform(.1,1);sphere((xx,-4.7-.5*uu,np.interp(xx,x[:,0],z0[:,0])-uu*12),R.uniform(.15,.6)*np.array([1.3,.8,.9]),hx('#8a7c6c')*R.uniform(.5,1.1),M(.8,bump=.7),16)
    k=150000;gx=R.uniform(-w,w,k);gy=-4.1+R.random(k)**1.6*11;gz=np.interp(gx,x[:,0],z.mean(1));den=fbm(V(gx*.3,gy*.4,0*gx),3);G=V(gx,gy,gz-.1);hair(G,np.tile([0,-.1,1.],(k,1)),R.uniform(.6,1.5,k)*(1.1+den),mix(hx('#3c7a12'),hx('#b7de4c'),R.random(k)*.8+den*.5),rad=.035,droop=.4,jit=.28,seg=6,m=M(.45,transl=.45))
    k=26000;gx=R.uniform(-w,w,k);hair(V(gx,np.full(k,-4.2),np.interp(gx,x[:,0],z0[:,0])+.1),np.tile([0,-1,.2],(k,1)),R.uniform(.6,1.8,k),mix(hx('#3c7a12'),hx('#a5d23f'),R.random(k)),rad=.035,droop=1.1,jit=.4,seg=7,m=M(.5,transl=.4))
    for i in range(90):
        xx=R.uniform(-w,w);yy=R.uniform(-3.8,3);h=R.uniform(1,1.9);b=np.array([xx,yy,np.interp(xx,x[:,0],z.mean(1))]);tube([b,b+[.05,0,h]],.04,hx('#5b9a22'),M(.5),6);flower(b+[.05,0,h],(R.normal(0,.3),-.8,.7),R.uniform(1.1,1.7),*[('#ffffff','#ffffff'),('#ffe27a','#ffb000'),('#d9c2ff','#8a5ae0')][i%3],7)
    render('ground',0,-28,1240,170,1.6)
def forest():
    bpy.ops.wm.read_factory_settings(use_empty=True);reset(0,key=0,rim=0,sky=.0);sc=bpy.context.scene;sc.cycles.samples=int(os.environ.get('SPP','48'));sc.render.film_transparent=False;sc.cycles.max_bounces=4
    fogc=np.array([.62,.80,.46]);w=sc.world.node_tree;bg=next(n for n in w.nodes if n.type=='BACKGROUND')
    for l in list(bg.inputs[0].links):w.links.remove(l)
    bg.inputs[0].default_value=(.85,.95,.62,1);bg.inputs[1].default_value=1.0
    l=bpy.data.lights.new('s','SUN');l.energy=5.5;l.color=(1,.9,.66);l.angle=.03;ob=bpy.data.objects.new('s',l);sc.collection.objects.link(ob);ob.rotation_euler=Vector((.45,-.35,-.8)).to_track_quat('-Z','Y').to_euler()
    def FM(**k):
        m=M(**k);n=m.node_tree.nodes;L=m.node_tree.links;o=next(q for q in n if q.type=='OUTPUT_MATERIAL');src=o.inputs[0].links[0].from_socket;cd=n.new('ShaderNodeCameraData');mt=n.new('ShaderNodeMath');mt.operation='MULTIPLY';mt.inputs[1].default_value=-1/62;L.new(cd.outputs['View Distance'],mt.inputs[0]);e=n.new('ShaderNodeMath');e.operation='EXPONENT';L.new(mt.outputs[0],e.inputs[0]);em=n.new('ShaderNodeEmission');em.inputs[0].default_value=(*fogc,1);em.inputs[1].default_value=.95;x=n.new('ShaderNodeMixShader');L.new(e.outputs[0],x.inputs[0]);L.new(em.outputs[0],x.inputs[1]);L.new(src,x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
    tm=FM(rough=.9,bump=.8,bs=3,bstretch=(1,1,.25));lm=[FM(rough=.45,transl=.55) for _ in range(1)][0];r=np.random.default_rng(5);col=sc.collection
    # yaprak kümesi
    CL=[]
    for v in range(4):
        n=2600;d=r.normal(0,1,(n,3));d/=np.linalg.norm(d,axis=1,keepdims=True);p=d*(r.random((n,1))**.45)*[3.4,3.4,1.7];g=leafG(.62,.17,0,.3,5,3);T=[(frame(r.normal(0,1,3)+[0,0,1.1],spin=r.random()*6),q) for q in p];cc=[mix(hx('#2f6d10'),hx('#a5cf3c'),r.random())for _ in T];CL.append(many(g,T,lambda i:cc[i],lm).data)
    for o in list(col.objects):
        if o.data in CL:col.objects.unlink(o)
    def cl(p,s):
        o=bpy.data.objects.new('l',CL[r.integers(4)]);o.location=p;o.scale=(s,s,s);o.rotation_euler=(r.normal(0,.2),r.normal(0,.2),r.random()*6);col.objects.link(o)
    trees=[]
    for i in range(95):
        y=9+r.random()**.8*120;x=r.uniform(-1,1)*(9+y*.62);R0=r.uniform(.45,1.25)*(1+y*.006)
        if y<30 and abs(x)<4.2:x=np.sign(x)*(4.2+r.random()*3)
        trees.append((x,y,R0))
    for x,y,R0 in trees:
        u=np.linspace(0,2*np.pi,90,endpoint=False)[:,None];z=np.linspace(-60,60,260)[None];a=V(np.cos(u)*1.6+x,np.sin(u)*1.6+y,z*.16);n=ridge(a,4,2);lean=r.normal(0,.03);rr=R0*(1-z*.004)+(n-.4)*.3*R0;P=V(np.cos(u)*rr+x+lean*z+np.sin(z*.07+x)*.3,np.sin(u)*rr+y,z*np.ones_like(u));mo=ss(.1,.4,fbm(a*.5+3,3,8)+np.cos(u-2.2)*.25);surf(P,mix(mix(hx('#24160d'),hx('#7d5b3e'),n),hx('#4f7f1c'),mo*.75),tm,True)
        for _ in range(9):
            zz=r.uniform(-50,55);an=r.random()*6.28;le=r.uniform(2,6)*(.7+R0*.4);b0=np.array([x+lean*zz,y,zz]);b1=b0+[math.cos(an)*le,math.sin(an)*le,le*r.uniform(.1,.5)];tube(bez([b0,(b0+b1)/2+[0,0,-.5],b1],8),np.linspace(.2,.05,8)*R0,hx('#3a2717'),tm,8);cl(b1,r.uniform(.5,1.05)*(1+y*.004));cl((b0*.4+b1*.6),r.uniform(.4,.75))
    cam=sc.camera;cam.data.type='PERSP';cam.data.lens=30;cam.data.sensor_width=36;cam.location=(0,-9,0);cam.rotation_euler=(math.radians(93),0,0);cam.data.dof.use_dof=True;cam.data.dof.focus_distance=70;cam.data.dof.aperture_fstop=.12
    sc.render.resolution_x=1200;sc.render.resolution_y=1500;sc.render.filepath=OUT+'/forest_raw.png';bpy.ops.render.render(write_still=True);print('OK forest')
def branch(v):
    reset(0,key=5,rim=4);r=np.random.default_rng(30+v);m=M(.42,coat=.25,transl=.5);tm=M(.85,bump=.6);pts=bez([(-13,0,2-v*2),(-6,0,3),(1,0,1),(8,0,-1.5+v*3)],60);tube(pts,np.linspace(.42,.06,60),hx('#5a3d26'),tm);T=[];g=leafG(2.5,.72,.0,.35,24,11)
    cc=leafC('#86c63a','#2a6410',24,11);cs=[]
    for i in range(120):
        k=int(8+r.random()*51);p=pts[k]+r.normal(0,[.9,1.2,1.1]);d=np.array([r.normal(.5,.8),r.normal(-.3,.5),r.normal(-.25,.6)]);d/=np.linalg.norm(d);y=np.cross([0,-.6,.8],d);y/=np.linalg.norm(y);T.append((np.stack([d,y,np.cross(d,y)],1)*r.uniform(.6,1.1),p));cs.append(cc*r.uniform(.65,1.25))
    many(g,T,lambda i:cs[i],m);render(f'branch{v}',0,0,290,130,2)
def planet(i):
    reset(4,key=6,sky=.05,rim=.0,kc=(1,.93,.85))
    if i==0:
        sphere((0,0,0),(5,5,5),lambda D,P:mix(mix(hx('#d98a5a'),hx('#f3d3a2'),.5+.5*np.sin(D[...,2]*17+fbm(D*[2,2,7],5)*5)),hx('#7a3020'),ss(.1,.5,fbm(D*[1.5,1.5,9]+3,5))*.7),M(.8),180,q=rot('Y',.35))
        u=np.linspace(0,2*np.pi,300,endpoint=False)[:,None];t=np.linspace(0,1,160)[None];r=6.4+t*4.4;a=fbm(V(t*40,0*t,0*t),4,3);P=V(np.cos(u)*r,np.sin(u)*r,0*u*t)@(rot('Y',.42)@rot('X',.22)).T;m=M(.7,alpha=.75);surf(P,mix(hx('#5a4030'),hx('#f5dfba'),.5+a*1.6)*np.ones((300,1,1)),m,True);render('planet0',0,0,220,150,3)
    else:
        def h(D):return fbm(D*2.2,7,5)
        sphere((0,0,0),(5,5,5),lambda D,P:mix(mix(hx('#0d3d6b'),hx('#3f8a6a'),ss(-.02,.06,h(D))),[.95,.97,1],ss(.05,.3,fbm(D*[2.5,2.5,4]+9,6,2))*.85),M(.45),180,disp=lambda D:np.maximum(0,h(D))*.05);render('planet1',0,0,110,110,3)
if __name__=='__main__':
    A=sys.argv[-1]
    {'1':lambda:[cloud('cl0',1,300,160,7),cloud('cl1',5,300,130,8),cloud('cl2',9,240,170,5)],'2':lambda:[cloud('cp0',2,108,52,6,k=4,plat=True,spp=64),cloud('cp1',12,108,52,6,k=4,plat=True,spp=64)],'3':lambda:[bark(i) for i in range(5)],'4':title,'5':forest,'6':lambda:[branch(0),branch(1),planet(0),planet(1)],'t':lambda:bark(0)}[A]()
