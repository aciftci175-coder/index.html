import sys
from tech import *
RED_=lambda:G('#ff3b24',9)
def boss(f):
    reset(-6,key=4.6,sky=1.05,rim=9,kc=(1,.94,.88),sc=(.55,.68,.9),gc=(.26,.2,.18));m=M(.35,metal=.55,coat=.3,bump=.12,bs=3);mt=M(.25,metal=.95);tl=[-.10,0,.10][f]
    H=lambda D,P:mix(hx('#1b1f24'),hx('#59626c'),.35+fbm(P*1.4,5)*1.3)*(1-.75*((abs(P[...,0])<.03)|(abs(abs(P[...,0])-1.5)<.025)|(abs(P[...,2]-.35)<.02)))[...,None]
    sphere((0,0,.1),(3.0,2.2,1.35),H,m,110);sphere((0,.3,1.05),(1.5,1.3,.75),H,m,60);sphere((0,-.6,-.75),(1.7,1.3,.75),lambda D,P:hx('#22262b')*np.ones_like(P),m,50)
    sphere((0,-1.75,-.05),(1.0,.62,.86),hx('#050607'),M(.04,coat=1),50);c,e=RED_();tube([(np.cos(a)*.66,-2.27,np.sin(a)*.58-.05) for a in np.linspace(0,2*np.pi,60)],.07,c,e,8);sphere((0,-2.36,-.05),(.27,.12,.27),c,e,24)
    for s in(-1,1):
        q=rot('Y',s*tl);tube([(s*2.5,0,.25),(s*3.8,.1,.45),(s*4.9,.1,.55)],[.5,.34,.26],hx('#30363d'),m,16)
        ce=np.array([s*6.5,.1,.6+tl*s*1.5]);a=np.linspace(0,2*np.pi,90);Q=q@rot('X',.22)
        for zz,rr in((.24,.13),(0,.20),(-.24,.13)):tube(np.stack([np.cos(a)*1.85,np.sin(a)*1.6,0*a+zz],1)@Q.T+ce,rr,hx('#444c55'),m,10)
        for k in range(9):b=k*2*np.pi/9+f*.23;t=np.linspace(.2,1.75,16)[:,None];w=np.linspace(-.18,.18,5)[None];r2=rot('Z',b);surf((V(t,w,w*.8)*1.)@r2.T@np.diag([1,.86,1])@Q.T+ce,hx('#9aa4ad'),mt)
        sphere(ce+[0,0,.1],(.42,.4,.36),hx('#1b1f24'),m,24);tube([(ce+Q@np.array([np.cos(x)*1.95,np.sin(x)*1.7,-.05])) for x in np.linspace(-2.5,-.65,30)],.06,c,e,8)
        tube([(s*1.7,-1.2,-1.0),(s*1.75,-2.9,-1.35)],[.24,.17],hx('#6d757e'),mt,14);tube([(s*1.75,-2.75,-1.3),(s*1.76,-3.0,-1.37)],.21,hx('#15181b'),m,14)
        for k in range(3):box((s*(2.1+k*.42),-1.35+k*.15,-.55),(.16,.5,.16),hx('#3a4149'),m);sphere((s*(2.1+k*.42),-1.87+k*.15,-.55),(.10,.05,.10),*G('#ffb052',5),10)
        tube([(s*.9,-1.98,.72),(s*1.9,-1.5,.72)],.05,*G('#ffb052',6),8)
    for x,h in((-.5,1.3),(.35,1.9),(.6,1.1)):tube([(x,.5,1.6),(x,.5,1.7+h)],[.05,.02],hx('#8b939b'),mt,6)
    sphere((.35,.5,3.65),(.09,)*3,c,e,10);render(f'boss{f}',0,2,236,130,3.2)
def bat(f): # planör dron
    reset(4,key=4.2,**LIT);pose(rot('X',.75));m=M(.35,metal=.35,coat=.4,bump=.05);an=[.42,.12,-.22][f];p,n,fc=blob([((0,0,0),(.55,1.1,.42)),((0,-.7,-.05),(.42,.6,.34))],.05,3);mesh(p,fc,hx('#23282e'),m);c,e=G('#c58bff',8)
    for s in(-1,1):
        t=np.linspace(0,1,40)[:,None];w=np.linspace(-1,1,17)[None];x=.35+t*4.0;z=np.sin(an)*t*3.0+.25*t**2;ch=(1.05*(1-t)**.8+.16);y=.25+t*.9+w*ch;P=V(s*x*np.ones_like(w),y,z+.10*(1-w**2)*(1-t));surf(P,mix(hx('#1a1e23'),hx('#6d757e'),((abs(t-.33)<.012)|(abs(t-.66)<.012)|(w<-.9))*1.),m);tube(np.stack([s*x[:,0],(y[:,0]),z[:,0]],1),.075,hx('#4b535c'),m,8);k=slice(14,34);tube(np.stack([s*x[k,0],y[k,0]-.07,z[k,0]],1),.045,c,e,6)
        tube([(s*(x[-1,0]),y[-1,8],z[-1,0]),(s*x[-1,0]*1.02,y[-1,8]+.2,z[-1,0]+.75)],[.10,.03],hx('#4b535c'),m,8)
    sphere((0,-1.22,-.02),(.27,.16,.22),hx('#050607'),M(.04,coat=1),24);sphere((0,-1.36,-.02),(.13,.06,.10),c,e,16);pose();render(f'bat{f}',0,2,100,72,4)
def wasp(f): # mikro dron
    reset(5,key=4.4,**LIT);m=M(.35,metal=.4,coat=.4);mt=M(.25,metal=.9);q=rot('X',.12);box((0,0,.05),(.52,.9,.34),hx('#30363d'),m,q,.14);box((0,.1,.42),(.34,.6,.12),hx('#59626c'),m,q,.08)
    for x in(-1,1):box((x*.62,.05,-.05),(.13,.7,.24),hx('#d8801c'),M(.45,metal=.3,bump=.3),q,.06);tube([(x*.62,-.72,-.02),(x*.62,-.72,.12)],.05,*G('#ffb052',6),8)
    box((0,-.86,.10),(.40,.10,.16),hx('#050607'),M(.05,coat=1),q,.05);tube([(-.27,-.99,.12),(.27,-.99,.12)],.055,*RED_(),10)
    for s in(-1,1):
        tube([(s*.6,0,.25),(s*1.5,0,.62)],[.13,.09],hx('#2b3036'),m,10);e=np.array([s*1.7,0,.6]);tube([e-[0,0,.25],e+[0,0,.2]],[.2,.15],hx('#7a848e'),mt,14);rotor(e+[0,0,.28],1.0,f*1.5+s,mt);a=np.linspace(0,2*np.pi,50);tube(e+[0,0,.2]+np.stack([np.cos(a),np.sin(a)*.95,0*a],1)*1.06,.05,hx('#2b3036'),m,6)
    tube([(0,-.1,-.5),(0,-.15,-1.0),(0,-.15,-1.55)],[.17,.11,.01],hx('#c9d1d8'),mt,12);render(f'wasp{f}',0,0,66,46,4.2)
def mush2():
    reset(15,key=3.6,sky=1.05,rim=8,kc=(.88,.94,1),sc=(.5,.65,.95),gc=(.18,.22,.28));base(1.4,.3,'#3a4552');mt=M(.2,metal=1);c,e=G('#7fd0ff',7);tube([(0,0,.2),(0,0,1.9)],.35,hx('#20262c'),M(.4),20)
    for z in np.linspace(.42,1.7,9):ring(.72,.075,z,hx('#c9753a'),mt,.85)
    lathe([(.02,1.8),(1.4,1.8),(1.5,1.98),(1.4,2.18),(.02,2.22)],hx('#59646f'),M(.25,metal=.8,coat=.6,bump=.2));disc(1.15,2.24,lambda a,t:mix(hx('#ffffff'),hx('#3a8fe0'),t+0*a),M(.2,emis=1.4),.85);ring(1.25,.045,2.25,c,e,sy=.85)
    for a in(-2.5,-.64):tube([(np.cos(a)*1.25,np.sin(a),.3),(np.cos(a)*1.3,np.sin(a)*1.05,1.8)],.09,hx('#8c9aa8'),mt,10)
    render('mush2',0,11,42,38,4.5)
def tramp2():
    reset(17,key=3.6,sky=1.05,rim=8,kc=(.88,.94,1),sc=(.5,.65,.95),gc=(.18,.22,.28));m=M(.2,metal=.75,coat=.8,bump=.2);slab(-3.0,3.0,-1.1,1.0,-.2,.25,lambda P:mix(hx('#2c3540'),hx('#7d8b9a'),.35+fbm(P*2,5)),m,.02,3);c,e=G('#7fd0ff',7)
    for s in(-1,1):
        for z in np.linspace(.38,.98,5):a=np.linspace(0,2*np.pi,40);tube(np.stack([s*2.0+np.cos(a)*.72,np.sin(a)*.6-.1,0*a+z],1),.075,hx('#c9753a'),M(.2,metal=1),8)
        box((s*2.0,-.1,1.2),(.95,.85,.12),hx('#4b5865'),m)
    for y in(-.75,.55):box((0,y,1.32),(3.1,.14,.12),hx('#8c9aa8'),m);tube([(-3.0,y-.02,1.46),(3.0,y-.02,1.46)],.045,c,e,8)
    for x in np.linspace(-2.6,2.6,9):box((x,-.1,1.30),(.12,.6,.05),hx('#2b333c'),m)
    sphere((0,-.5,.7),(.42,.42,.36),c,e,24);render('tramp2',0,7,70,32,4.2)
def tramp3():
    reset(17,key=3.6,sky=1.05,rim=6,kc=(.85,.94,1),sc=(.5,.72,1),gc=(.2,.26,.34));m=M(.25,metal=.6,coat=.6,bump=.3);slab(-3.0,3.0,-1.1,1.0,-.2,.2,lambda P:mix(hx('#3d4c5a'),hx('#c3dbe8'),ss(-.1,.35,fbm(P*2,5))),m,.03,5);c,e=G('#5fd8ff',5)
    for x in np.linspace(-2.4,2.4,5):tube([(x,-.4,.2),(x,-.4,1.1)],.26,hx('#dfe9ef'),m,18);tube([(x,-.67,.35),(x,-.67,.95)],.05,c,e,8)
    slab(-3.15,3.15,-1.15,1.05,1.1,1.42,lambda P:mix(hx('#6c8396'),hx('#eaf6fc'),ss(-.15,.3,fbm(P*1.8+4,5))),m,.03,8);tube([(-2.9,-1.2,1.26),(2.9,-1.2,1.26)],.05,c,e,8)
    for i in range(16):x=R.uniform(-3,3);l=R.uniform(.25,.7);tube([(x,-1.1,1.12),(x,-1.1,1.12-l)],[.08,.004],[.8,.95,1],M(.03,trans=.5,coat=1),7)
    render('tramp3',0,7,70,32,4.2)
def tramp4():
    reset(19,key=4.6,sky=.9,rim=8,kc=(1,.96,.9),sc=(.35,.42,.7),gc=(.16,.14,.24));w=M(.35,metal=.3,coat=.4);lathe([(2.3,0),(2.9,.1),(3.1,.5),(2.95,.95),(2.6,1.05),(2.4,.8)],lambda a,t,P:mix(hx('#c9ced4'),hx('#4b525b'),(np.cos(a*8)>.9)*1.),w,.46,n=200);c,e=G('#c58bff',6);ring(2.72,.07,1.08,c,e,sy=.46);ring(3.1,.05,.5,*G('#7df3ff',5),sy=.46)
    for k in range(4):ring(2.3-k*.5,.045,.85+k*.12,c,e,sy=.46)
    disc(2.3,.8,lambda a,t:mix(hx('#7df3ff'),hx('#4a1fa8'),ss(0,.9,t)+0*a),M(.2,emis=1.3),.46);render('tramp4',0,7,70,30,4.2)
def feather(): # hedefli mermi
    reset(0,key=4.2,**LIT);m=M(.3,metal=.5,coat=.5);lathe([(.02,-1.8),(.22,-1.45),(.38,-.8),(.4,1.0),(.3,1.3),(.02,1.32)],lambda a,t,P:mix(hx('#2a2f36'),hx('#ff3b24'),((P[...,2]<-1.0))*1.),m,1)
    for a in(0,np.pi,np.pi/2):q=rot('Z',a+.3);box(q@np.array([.5,0,1.0]),(.26,.04,.34),hx('#6d757e'),m,q)
    sphere((0,0,1.55),(.24,.24,.4),*G('#ffb052',7),16);render('feather',0,0,18,42,4.5)
def cityM(fog,fogk,win,wall,emis,dens):
    m=bpy.data.materials.new('w');m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links;n.clear();N=n.new
    def ma(op,a,b=None):
        q=N('ShaderNodeMath');q.operation=op
        for i,z in enumerate((a,b)):
            if z is None:continue
            if isinstance(z,(int,float)):q.inputs[i].default_value=z
            else:L.new(z,q.inputs[i])
        return q.outputs[0]
    g=N('ShaderNodeNewGeometry');x=N('ShaderNodeSeparateXYZ');L.new(g.outputs['Position'],x.inputs[0]);nn=N('ShaderNodeSeparateXYZ');L.new(g.outputs['Normal'],nn.inputs[0])
    u=ma('MULTIPLY',ma('ADD',x.outputs[0],ma('MULTIPLY',x.outputs[1],1.37)),2.7);v=ma('MULTIPLY',x.outputs[2],1.9);fu=ma('FRACT',u);fv=ma('FRACT',v);msk=ma('MULTIPLY',ma('MULTIPLY',ma('GREATER_THAN',fu,.22),ma('LESS_THAN',fu,.78)),ma('MULTIPLY',ma('GREATER_THAN',fv,.3),ma('LESS_THAN',fv,.76)))
    cb=N('ShaderNodeCombineXYZ');L.new(ma('FLOOR',u),cb.inputs[0]);L.new(ma('FLOOR',v),cb.inputs[1]);wn=N('ShaderNodeTexWhiteNoise');wn.noise_dimensions='3D';L.new(cb.outputs[0],wn.inputs[0]);side=ma('LESS_THAN',ma('ABSOLUTE',nn.outputs[2]),.5)
    lit=ma('MULTIPLY',ma('MULTIPLY',msk,side),ma('GREATER_THAN',wn.outputs['Value'],1-dens));no=N('ShaderNodeTexNoise');no.inputs['Scale'].default_value=.35;no.inputs['Detail'].default_value=8;mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.25);L.new(g.outputs['Position'],mp.inputs[0]);L.new(mp.outputs[0],no.inputs[0])
    p=N('ShaderNodeBsdfPrincipled');rp=N('ShaderNodeValToRGB');L.new(no.outputs[0],rp.inputs[0]);e=rp.color_ramp.elements;e[0].position=.3;e[1].position=.7;e[0].color=(*hx(wall)*.35,1);e[1].color=(*hx(wall),1);mxc=N('ShaderNodeMixRGB');L.new(msk,mxc.inputs[0]);L.new(rp.outputs[0],mxc.inputs[1]);mxc.inputs[2].default_value=(.012,.016,.02,1);L.new(mxc.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.45
    p.inputs['Emission Color'].default_value=(*hx(win),1);L.new(ma('MULTIPLY',lit,ma('MULTIPLY',wn.outputs['Value'],emis)),p.inputs['Emission Strength'])
    cd=N('ShaderNodeCameraData');ex=ma('EXPONENT',ma('MULTIPLY',cd.outputs['View Distance'],-1/fogk));em=N('ShaderNodeEmission');em.inputs[0].default_value=(*fog,1);mx=N('ShaderNodeMixShader');L.new(ex,mx.inputs[0]);L.new(em.outputs[0],mx.inputs[1]);L.new(p.outputs[0],mx.inputs[2]);o=N('ShaderNodeOutputMaterial');L.new(mx.outputs[0],o.inputs[0]);return m
def city(top=False):
    reset(0,key=0,rim=0,sky=.0);sc=bpy.context.scene;sc.cycles.samples=40;sc.render.film_transparent=top;sc.cycles.max_bounces=3;r=np.random.default_rng(12);fog=hx('#9c9a98')*.8 if not top else hx('#808080')
    w=sc.world.node_tree;bg=next(n for n in w.nodes if n.type=='BACKGROUND')
    for l in list(bg.inputs[0].links):w.links.remove(l)
    bg.inputs[0].default_value=(*fog,1);bg.inputs[1].default_value=.9
    l=bpy.data.lights.new('s','SUN');l.energy=5;l.color=(1,.62,.34);l.angle=.02;ob=bpy.data.objects.new('s',l);sc.collection.objects.link(ob);ob.rotation_euler=Vector((.55,-.55,-.62)).to_track_quat('-Z','Y').to_euler()
    m=cityM(fog,62 if not top else 1e5,'#ffb06a','#59606a',2.6,.10);mm=cityM(fog,62 if not top else 1e5,'#ff3b24','#2b2826',0,.0)
    def tower(x,y,wd,h0,h1):
        dp=wd*r.uniform(.7,1.2);z0=h0
        for k in range(r.integers(2,5)):
            z1=h1 if z0==h0 and r.random()<.25 else z0+(h1-z0)*r.uniform(.45,.8);s=1-.16*k;box((x,y,(z0+z1)/2),(wd*s,dp*s,(z1-z0)/2),hx('#888888'),m,bev=.08);box((x,y,z1),(wd*s*1.05,dp*s*1.05,.25),hx('#888888'),mm,bev=.05);z0=z1
            if z1>=h1-.1:break
        for i in range(3):box((x+r.uniform(-.6,.6)*wd,y-dp*.4,z0+.6),(r.uniform(.2,.6),.4,r.uniform(.4,1.2)),hx('#888888'),mm)
        if r.random()<.6:tube([(x,y,z0),(x,y,z0+r.uniform(3,8))],[.14,.03],hx('#333333'),mm,6)
        for i in range(2):xx=x+r.choice([-1,1])*wd*1.02;tube([(xx,y-dp,h0),(xx,y-dp,z0)],.16,hx('#333333'),mm,6)
    if not top:
        for i in range(100):
            y=9+r.random()**.85*150;x=r.uniform(-1,1)*(10+y*.62);wd=r.uniform(1.6,3.6)*(1+y*.012)
            if abs(x)<4+wd+y*.02 and y<75:x=np.sign(x or 1)*(4.3+wd+r.random()*4)
            tower(x,y,wd,-90,r.uniform(5,75) if y>40 else r.uniform(25,90))
        for i in range(9):y=16+i*9;z=r.uniform(-16,26);box((0,y,z),(26,.5,.55),hx('#888888'),mm);box((0,y,z+1.6),(26,.12,.08),hx('#888888'),mm);[cable((-14,y,z+12),(14,y+3,z+10+r.normal(0,3)),r.uniform(3,9),.07,'#222222',mm) for _ in range(3)]
        for i in range(16):y=20+r.random()*60;x=np.sign(r.normal())*r.uniform(5,14);sphere((x,y,r.uniform(-20,40)),(.28,)*3,*G('#ff3b24',30),10)
    else:
        for i in range(22):y=30+r.random()*70;tower(r.uniform(-1,1)*(8+y*.5),y,r.uniform(1.8,3.8),-60,r.uniform(-8,17)*(.5+y*.008)-4)
    cam=sc.camera;cam.data.dof.use_dof=not top;cam.data.dof.focus_distance=60;cam.data.dof.aperture_fstop=.16;cam.data.type='PERSP';cam.data.lens=30;cam.data.sensor_width=36;cam.location=(0,-9,0);cam.rotation_euler=(math.radians(94),0,0);sc.render.resolution_x=1200;sc.render.resolution_y=1500;sc.render.filepath=OUT+('/towers.png' if top else '/city.png');bpy.ops.render.render(write_still=True);print('OK city',top)
if __name__=='__main__':
    for a in sys.argv[1].split(','):
        n=a.rstrip('01234');k=a[len(n):]
        if n in('mush','tramp'):globals()[a]()
        elif a=='towers':city(True)
        elif k:globals()[n](int(k))
        else:globals()[n]()
