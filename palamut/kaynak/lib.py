import bpy,numpy as np,math,json,os,sys
from mathutils import Vector,Matrix
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'art');R=np.random.default_rng(7)
# ---- gürültü
def _h(i,j,k,s):
    n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff
    return ((n^(n>>16))&0xffff)/65535.
def noise(p,s=0):
    p=np.asarray(p,float);f=np.floor(p).astype(np.int64);t=p-f;t=t*t*t*(t*(t*6-15)+10);o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):
                o=o+_h(f[...,0]+a,f[...,1]+b,f[...,2]+c,s)*(t[...,0] if a else 1-t[...,0])*(t[...,1] if b else 1-t[...,1])*(t[...,2] if c else 1-t[...,2])
    return o*2-1
def fbm(p,o=5,s=0,g=.5):
    p=np.asarray(p,float);v=0;a=1;m=0
    for i in range(o):v=v+a*noise(p*2**i+i*17.3,s+i);m+=a;a*=g
    return v/m
def ridge(p,o=5,s=0):
    p=np.asarray(p,float);v=0;a=1;m=0
    for i in range(o):v=v+a*(1-abs(noise(p*2**i+i*9.1,s+i))*2);m+=a;a*=.5
    return v/m
def V(*a):return np.stack(np.broadcast_arrays(*a),-1).astype(float)
def mix(a,b,t):t=np.clip(np.asarray(t),0,1)[...,None];return np.asarray(a,float)*(1-t)+np.asarray(b,float)*t
def hx(h):
    c=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]);return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def ss(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def rot(ax,a):return np.array(Matrix.Rotation(a,3,ax))
# ---- sahne
def reset(tilt=8,key=4.2,sky=1.,rim=3.,kc=(1,.93,.82),sc=(.62,.8,1.),gc=(.30,.32,.2)):
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles
    c.device='CPU';c.samples=int(os.environ.get('SPP','72'));c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=8;c.transparent_max_bounces=16;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.sample_clamp_indirect=6
    s.render.film_transparent=True;s.view_settings.view_transform='Khronos PBR Neutral'
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;n=w.node_tree;n.nodes.clear();L=n.links
    o=n.nodes.new('ShaderNodeOutputWorld');b=n.nodes.new('ShaderNodeBackground');t=n.nodes.new('ShaderNodeTexCoord');x=n.nodes.new('ShaderNodeSeparateXYZ');r=n.nodes.new('ShaderNodeValToRGB');mr=n.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1
    L.new(t.outputs['Generated'],x.inputs[0]);L.new(x.outputs[2],mr.inputs[0]);L.new(mr.outputs[0],r.inputs[0]);L.new(r.outputs[0],b.inputs[0]);L.new(b.outputs[0],o.inputs[0]);b.inputs[1].default_value=sky
    e=r.color_ramp.elements;e[0].position=.42;e[0].color=(*gc,1);e[1].position=.95;e[1].color=(*sc,1);q=e.new(.55);q.color=(.95,.95,.9,1)
    def sun(d,st,col,an):
        l=bpy.data.lights.new('s','SUN');l.energy=st;l.color=col;l.angle=an;ob=bpy.data.objects.new('s',l);s.collection.objects.link(ob);ob.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler()
    sun((.55,.6,-.8),key,kc,.12);sun((-.7,-.75,-.25),rim,(1,.95,.85),.2)
    cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);s.collection.objects.link(cam);s.camera=cam;cd.type='ORTHO';cam.rotation_euler=(math.radians(90-tilt),0,0);return s
META=os.path.join(OUT,'meta_%s.json'%os.path.basename(sys.argv[0]).split('.')[0]+sys.argv[-1][-1]);meta={}
def render(name,cx,cy,w,h,k=4):
    """oyun birimi (10=1BU); (cx,cy) çerçeve merkezi, y yukarı"""
    s=bpy.context.scene;cam=s.camera;q=cam.rotation_euler.to_matrix()
    cam.location=q@Vector((cx/10,cy/10,60));cam.data.ortho_scale=max(w,h)/10;cam.data.clip_end=300
    s.render.resolution_x=int(w*k);s.render.resolution_y=int(h*k);s.render.filepath=os.path.join(OUT,name+'.png');bpy.ops.render.render(write_still=True)
    meta[name]=[cx-w/2,-(cy+h/2),w,h];json.dump(meta,open(META,'w'));print('OK',name,flush=True)
def M(rough=.5,metal=0,sss=0,ssr=(1,.4,.2),sscale=.2,trans=0,coat=0,emis=0,bump=0,bs=8,bstretch=(1,1,1),ior=1.45,sheen=0,transl=0,alpha=1,col=None):
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree;p=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED');I=p.inputs;L=n.links
    a=n.nodes.new('ShaderNodeAttribute');a.attribute_name='c';src=a.outputs['Color']
    if col is not None:I['Base Color'].default_value=(*col,1)
    else:L.new(src,I['Base Color'])
    I['Roughness'].default_value=rough;I['Metallic'].default_value=metal;I['IOR'].default_value=ior
    I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=ssr;I['Subsurface Scale'].default_value=sscale
    I['Transmission Weight'].default_value=trans;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.06;I['Sheen Weight'].default_value=sheen;I['Alpha'].default_value=alpha
    if emis:
        I['Emission Strength'].default_value=emis
        if col is not None:I['Emission Color'].default_value=(*col,1)
        else:L.new(src,I['Emission Color'])
    if bump:
        t=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=bstretch;z=n.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=bs;z.inputs['Detail'].default_value=8;b=n.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.1
        L.new(t.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],z.inputs[0]);L.new(z.outputs[0],b.inputs['Height']);L.new(b.outputs[0],I['Normal'])
    if transl:
        t=n.nodes.new('ShaderNodeBsdfTranslucent');L.new(src,t.inputs[0]);x=n.nodes.new('ShaderNodeMixShader');x.inputs[0].default_value=transl;o=next(q for q in n.nodes if q.type=='OUTPUT_MATERIAL');L.new(p.outputs[0],x.inputs[1]);L.new(t.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0])
    return m
XF=[np.eye(3),np.zeros(3)]
def pose(q=None,o=(0,0,0)):XF[0]=np.eye(3) if q is None else np.asarray(q);XF[1]=np.asarray(o,float)
def mesh(P,F,C,m,smooth=True):
    P=P@XF[0].T+XF[1]
    me=bpy.data.meshes.new('o');me.from_pydata(P.tolist(),[],F.tolist() if hasattr(F,'tolist') else F);
    if C is not None:
        C=np.broadcast_to(np.asarray(C,float),P.shape);a=me.attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.concatenate([C,np.ones((len(P),1))],1).astype(np.float32).ravel())
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    me.materials.append(m);o=bpy.data.objects.new('o',me);bpy.context.scene.collection.objects.link(o);me.update();return o
def gridF(nu,nv,wrap):
    i,j=np.meshgrid(np.arange(nu if wrap else nu-1),np.arange(nv-1),indexing='ij');a=i*nv+j;b=((i+1)%nu)*nv+j;return np.stack([a,b,b+1,a+1],-1).reshape(-1,4)
def surf(P,C,m,wrap=False):
    nu,nv=P.shape[:2];F=gridF(nu,nv,wrap)
    if wrap and (normals(P,True)*(P-P.mean(0,keepdims=True))).sum()<0:F=F[:,::-1]
    return mesh(P.reshape(-1,3),F,np.broadcast_to(C,P.shape).reshape(-1,3),m)
def normals(P,wrap=False):
    du=(np.roll(P,-1,0)-np.roll(P,1,0)) if wrap else np.gradient(P,axis=0);dv=np.gradient(P,axis=1);n=np.cross(du,dv);n=n/(np.linalg.norm(n,axis=-1,keepdims=True)+1e-9);return -n if wrap and (n*(P-P.mean(0,keepdims=True))).sum()<0 else n
def sphere(c,r,C,m,n=64,disp=None,q=None,part=1.):
    u=np.linspace(0,2*np.pi,n*2,endpoint=False)[:,None];v=np.linspace(1e-3,np.pi*part-1e-3,n)[None];D=V(np.cos(u)*np.sin(v),np.sin(u)*np.sin(v),np.cos(v)*np.ones_like(u))
    P=D*np.asarray(r)
    if disp is not None:P=P+D*disp(D)[...,None]
    if q is not None:P=P@np.asarray(q).T
    if callable(C):C=C(D,P)
    P=P+np.asarray(c);surf(P,C,m,True);return P,normals(P,True)
def hair(P,N,L,C,rad=.012,droop=.3,jit=.35,m=None,seg=5,comb=(0,0,0)):
    P=P@XF[0].T+XF[1];N=N@XF[0].T;comb=np.asarray(comb,float)@XF[0].T
    k=len(P);L=np.broadcast_to(L,(k,));d=N+R.normal(0,jit,(k,3))+np.asarray(comb);d/=np.linalg.norm(d,axis=1,keepdims=True);t=np.linspace(0,1,seg)[None,:,None]
    Q=P[:,None]+d[:,None]*t*L[:,None,None]+np.array([0,0,-1])*droop*(t**2)*L[:,None,None]
    cu=bpy.data.hair_curves.new('h');cu.add_curves([seg]*k);a=cu.attributes
    p=a.get('position') or a.new('position','FLOAT_VECTOR','POINT');p.data.foreach_set('vector',Q.astype(np.float32).ravel())
    r=a.get('radius') or a.new('radius','FLOAT','POINT');r.data.foreach_set('value',(np.tile(rad*(1-np.linspace(0,.85,seg)),k)).astype(np.float32))
    C=np.asarray(C,float);pt=C.ndim==3;C=C.reshape(-1,3) if pt else np.broadcast_to(C,(k,3));x=a.new('c','FLOAT_COLOR','POINT' if pt else 'CURVE');x.data.foreach_set('color',np.concatenate([C,np.ones((len(C),1))],1).astype(np.float32).ravel())
    cu.materials.append(m or M(.55,transl=.35));o=bpy.data.objects.new('h',cu);bpy.context.scene.collection.objects.link(o)
def sample(P,N,k,mask=None):
    A=P.reshape(-1,3);B=N.reshape(-1,3);w=np.ones(len(A)) if mask is None else np.clip(mask.reshape(-1),0,None);nv=P.shape[1]
    e=np.linalg.norm(np.gradient(P,axis=0),axis=-1)*np.linalg.norm(np.gradient(P,axis=1),axis=-1);w=w*np.minimum(e,np.percentile(e,95)).reshape(-1);i=R.choice(len(A),k,p=w/w.sum());j=np.minimum(i+1,len(A)-1);f=R.random((k,1));far=np.linalg.norm(A[j]-A[i],axis=1)>.5;j[far]=i[far]
    return A[i]*(1-f)+A[j]*f,B[i],i
def many(G,T,C,m):
    """G (nu,nv,3) ızgarasını T=[(3x3,konum)] ile çoğalt"""
    nu,nv=G.shape[:2];g=G.reshape(-1,3);F=gridF(nu,nv,False);PP=[];FF=[];CC=[]
    for i,(q,p) in enumerate(T):PP.append(g@np.asarray(q).T+p);FF.append(F+i*len(g));c=C(i) if callable(C) else C;CC.append(np.broadcast_to(c,G.shape).reshape(-1,3))
    return mesh(np.concatenate(PP),np.concatenate(FF),np.concatenate(CC),m)
def frame(n,up=(0,0,1),spin=0):
    n=np.asarray(n,float);n=n/np.linalg.norm(n);x=np.cross(up,n);l=np.linalg.norm(x);x=np.array([1.,0,0]) if l<1e-4 else x/l;y=np.cross(n,x);c,s=math.cos(spin),math.sin(spin);return np.stack([x*c+y*s,y*c-x*s,n],1)
def tube(pts,r,C,m,n=20):
    pts=np.asarray(pts,float);k=len(pts);r=np.broadcast_to(r,(k,));T=np.gradient(pts,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;ref=np.array([0,1.,0]) if abs(T[:,1]).max()<.9 else np.array([1.,0,0])
    A=np.cross(T,ref);A/=np.linalg.norm(A,axis=1,keepdims=True)+1e-9;B=np.cross(T,A);u=np.linspace(0,2*np.pi,n,endpoint=False)[:,None,None];P=pts[None]+(np.cos(u)*A+np.sin(u)*B)*r[None,:,None];surf(P,C,m,True);return P
def bez(p,n=24):
    p=[np.asarray(q,float) for q in p];t=np.linspace(0,1,n)[:,None]
    while len(p)>1:p=[a*(1-t)+b*t for a,b in zip(p,p[1:])]
    return p[0]
def leafG(L,W,lobes=0,curl=.25,nu=30,nv=13):
    t=np.linspace(0,1,nu)[:,None];s=np.linspace(-1,1,nv)[None];w=np.sin(np.pi*t**.8)**.8*(1+lobes*np.sin(t*np.pi*7)*.35)*W
    return V(t*L,s*w,-curl*L*t**2+abs(s)*w*.35)
def leafC(a,b,nu=30,nv=13):
    t=np.linspace(0,1,nu)[:,None];s=np.linspace(-1,1,nv)[None];return mix(hx(a),hx(b),.25+.4*abs(s)+.35*np.sin((t*9-abs(s)*3)*np.pi)**2*.5+(abs(s)<.12)*-.6)
def eye(c,r,look,iris='#6b3a14',q=1.,pup=.36,ir=.68,scl='#fbf8f0'):
    look=np.asarray(look,float);look/=np.linalg.norm(look)
    def C(D,P):
        a=np.arccos(np.clip(D@look,-1,1));n=fbm(D*9,3,5);o=mix(hx(scl),hx(iris)*(.0+1),ss(ir+.04,ir-.02,a));o=mix(o,hx(iris)*2.1,ss(pup+.02,pup+.15,a)*ss(ir-.03,ir-.16,a)*(.7+n));return mix(o,[.004]*3,ss(pup+.03,pup-.02,a))
    sphere(c,(r,r*.75,r*1.12*q),C,M(.08,coat=1),72)
def lid(c,r,roll,col,cover=.42,m=None):
    q=rot('Y',roll)@rot('X',math.radians(-28));sphere(c,(r*1.08,r*.86,r*1.2),hx(col),m or M(.5),40,q=q,part=cover)

# ---- organik gövde: elipsoitleri kaynaştır, yumuşat, kürk ek
def limb(pts,rs,n=9):
    pts=np.asarray(pts,float);t=np.linspace(0,1,len(pts));u=np.linspace(0,1,n*(len(pts)-1)+1);return [((*[np.interp(q,t,pts[:,i]) for i in range(3)],),(np.interp(q,t,rs),)*3) for q in u]
def blob(parts,vox=.07,sm=6):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1);o=bpy.context.object;V0=np.array([v.co[:] for v in o.data.vertices]);F0=np.array([p.vertices[:] for p in o.data.polygons]);bpy.data.objects.remove(o)
    vs=[];fs=[]
    for i,p in enumerate(parts):
        q=np.asarray(p[2]) if len(p)>2 else np.eye(3);vs.append((V0*np.asarray(p[1]))@q.T+np.asarray(p[0]));fs.append(F0+i*len(V0))
    me=bpy.data.meshes.new('b');me.from_pydata(np.concatenate(vs).tolist(),[],np.concatenate(fs).tolist());o=bpy.data.objects.new('b',me);bpy.context.scene.collection.objects.link(o)
    a=o.modifiers.new('r','REMESH');a.mode='VOXEL';a.voxel_size=vox;b=o.modifiers.new('s','SMOOTH');b.factor=.5;b.iterations=sm;c=o.modifiers.new('t','TRIANGULATE')
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();P=np.empty(len(e.vertices)*3);e.vertices.foreach_get('co',P);F=np.empty(len(e.polygons)*3,int);e.polygons.foreach_get('vertices',F);P=P.reshape(-1,3);F=F.reshape(-1,3);bpy.data.objects.remove(o)
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]);N=np.zeros_like(P)
    for i in range(3):np.add.at(N,F[:,i],n)
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;return P,N,F
def scatter(B,k,w=None):
    P,N,F=B;ar=np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1)
    if w is not None:c=P[F].mean(1);ar=ar*np.clip(w(c,N[F].mean(1)),0,None)
    i=R.choice(len(F),k,p=ar/ar.sum());b=R.dirichlet((1,1,1),k)[...,None];n=(N[F[i]]*b).sum(1);return (P[F[i]]*b).sum(1),n/(np.linalg.norm(n,axis=1,keepdims=True)+1e-9)
def pelt(B,k,C,L=.2,D=(0,0,-1),lift=.45,rad=.011,w=None,jit=.16,droop=.1,m=None,base=.55,tip=None):
    """gövde derisi + kürk; C/L/D konumdan hesaplanır, kıl dibi koyu ucu açık"""
    P,N,F=B;mesh(P,F,C(P,N)*.45,M(.8));p,n=scatter(B,k,w);c=np.clip(C(p,n)*R.uniform(.72,1.28,(k,1)),0,1);l=(L(p,n) if callable(L) else L)*R.uniform(.7,1.25,k);d=D(p,n) if callable(D) else np.broadcast_to(np.asarray(D,float),p.shape);d=d-n*(d*n).sum(1,keepdims=True);d=d/(np.linalg.norm(d,axis=1,keepdims=True)+1e-6)
    t=np.linspace(0,1,5)[None,:,None];cc=c[:,None]*(base+(1-base)*np.minimum(1,t*1.8))
    if tip is not None:cc=cc*(1-t**3*.6)+np.asarray(tip)*t**3*.6
    hair(p-n*.02,n*lift,l,np.clip(cc,0,1),rad=rad,droop=droop,jit=jit*lift,comb=d*(1-lift*.6),m=m or M(.5,sheen=.15,transl=.25))
