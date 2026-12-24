# final: Gözcü-0 (son gemi) ve İskele Sıfır (varış istasyonu)
import sys
from tech import *
RED_=lambda:G('#ff3b24',9)
def omega(f):
    reset(-4,key=4.2,sky=.95,rim=12,kc=(1,.94,.88),sc=(.42,.52,.8),gc=(.34,.14,.10))
    wh=M(.45,metal=.3,coat=.2,bump=.3,bs=3);dk=M(.38,metal=.65,coat=.25,bump=.2,bs=3);mt=M(.25,metal=.95);rd=G('#ff2414',3.2);hot=G('#ff5a30',6);bone=hx('#77736d');ink=hx('#1d2126')
    # dik omurga: üst üste zırh plakaları, ortada yarık göz
    box((0,.5,.2),(1.55,1.7,3.3),ink,dk,bev=.5)
    for z,w,h,y in((2.9,1.25,.62,-1.05),(1.75,1.7,.62,-1.3),(-1.35,1.75,.62,-1.3),(-2.45,1.25,.55,-1.05)):
        for s in(-1,1):box((s*(w*.5+.28),y,z),(w*.5,.45,h),bone*(1 if abs(z)<2 else .82),wh,rot('Z',s*.42)@rot('Y',s*(.16 if z>0 else -.16)),.12)
    for s in(-1,1):box((s*1.12,-1.42,.2),(.55,.42,1.05),bone,wh,rot('Z',s*.5),.14);box((s*.44,-1.62,.2),(.09,.3,1.75),hx('#0b0d10'),dk,rot('Z',s*.3),.03)
    sphere((0,-1.42,.2),(.36,.40,1.72),hx('#050607'),M(.04,coat=1),50);sphere((0,-1.72,.2),(.11,.14,1.35),*rd,40);sphere((0,-1.80,.2),(.055,.10,.62),*hot,24)
    # boynuz gibi öne kıvrılan ağır taretler
    for s in(-1,1):
        tube(bez([(s*1.3,.2,2.3),(s*3.0,.2,4.1),(s*4.6,-.4,3.9)],24),np.linspace(.42,.16,24) if 0 else .30,bone*.8,wh,14)
        tube(bez([(s*1.3,.2,-1.6),(s*2.7,.1,-3.0),(s*3.0,-.8,-3.4)],20),.34,ink,dk,14);tube([(s*3.0,-.8,-2.6),(s*3.0,-.9,-4.9)],[.42,.30],hx('#59626c'),mt,18)
        for z in(-3.3,-3.8,-4.3):tube([(s*3.0,-.86,z),(s*3.0,-.86,z-.16)],.46,hx('#15181b'),dk,18)
        tube([(s*3.0,-.9,-4.86),(s*3.0,-.9,-5.0)],.24,*hot,16)
        # oyuncuya bakan iki dev türbin
        ce=np.array([s*4.75,.2,.55]);a=np.linspace(0,2*np.pi,110);r=2.35;tl=np.array([.0,.03,0])
        q=rot('Z',-s*.32);Q=q
        def rg(rr,y,th,C,m):tube(np.stack([np.cos(a)*rr,0*a+y,np.sin(a)*rr],1)@Q.T+ce,th,C,m,12)
        rg(r,0,.42,ink,dk);rg(r+.08,-.36,.20,bone*.9,wh);rg(r-.34,-.30,.05,*rd)
        for b in np.arange(6)*np.pi/3+.26:box(ce+Q@np.array([np.cos(b)*(r+.28),-.18,np.sin(b)*(r+.28)]),(.34,.42,.52),bone,wh,Q@rot('Y',-b+np.pi/2*0),.10)
        for k in range(11):
            b=k*2*np.pi/11+f*.19*s;t=np.linspace(.35,r-.42,18)[:,None];w=np.linspace(-.30,.30,6)[None];x=np.cos(b)*t-np.sin(b)*w*(.6+t*.25);z=np.sin(b)*t+np.cos(b)*w*(.6+t*.25);surf(V(x,w*.55*s+.1,z)@Q.T+ce,hx('#7d868f'),mt)
        sphere(ce+Q@np.array([0,-.25,0]),(.55,.55,.55),ink,dk,30);sphere(ce+Q@np.array([0,-.72,0]),(.16,.12,.16),*rd,16)
        tube([(s*1.4,.5,.9),(s*2.5,.4,.9)],.40,ink,dk,14);tube([(s*1.4,.5,-.3),(s*2.6,.4,-.1)],.34,ink,dk,14)
        # dış bıçak kanatlar
        box((s*7.6,.3,1.5),(.13,.75,1.9),bone*.9,wh,rot('Y',s*.42),.06);box((s*7.45,.3,-.9),(.11,.6,1.1),bone*.7,wh,rot('Y',-s*.45),.06);box((s*7.55,-.42,1.2),(.05,.06,1.0),*rd,rot('Y',s*.42),.02)
        for k in range(3):box((s*1.75,-1.05,2.35-k*.0+.0),(.10,.12,.12),*rd,None,.03) if k==0 else None
        cable((s*1.2,-.6,-2.6),(s*2.7,-.6,-2.9),.7,.07,'#0c0e10',M(.5));cable((s*.9,-.6,-2.8),(s*2.8,-.5,-3.3),1.0,.05,'#0c0e10',M(.5))
    for x,h in((-.6,1.6),(0,2.6),(.6,1.6)):tube([(x,.7,3.3),(x,.7,3.5+h)],[.07,.02],hx('#8b939b'),mt,6)
    render(f'omega{f}',0,2,190,128,3.6)
def station():
    reset(3,key=3.4,sky=.75,rim=9,kc=(1,.9,.78),sc=(.42,.52,.95),gc=(.22,.16,.30));bpy.context.scene.cycles.samples=70
    wh=M(.42,metal=.3,coat=.2,bump=.15,bs=2);dk=M(.4,metal=.6,bump=.15);mt=M(.22,metal=.95);warm=G('#ffb56a',4);red=G('#ff2414',3.5);cy=G('#4fdcff',3.2)
    W=lambda P:mix(hx('#5a6068'),hx('#dfe2e4'),.3+fbm(P*.7,5)*1.4)*(1-.6*((abs(P[...,0]%1.6-.8)<.03)))[...,None]
    # iskele güvertesi: z=0 oyuncunun bastığı yüzey
    slab(-22,22,-3.2,3.0,-.9,0,lambda P:mix(hx('#30363d'),hx('#7c858e'),.3+fbm(P*1.1,5)*1.4)*(1-.6*(abs(P[...,0]%2.2-1.1)<.04))[...,None],wh,.03,3,nu=420)
    box((0,-3.0,-1.7),(22,.35,.8),hx('#22272d'),dk);tube([(-21.8,-3.28,-.35),(21.8,-3.28,-.35)],.09,*cy,8)
    for i,x in enumerate(np.arange(-20.5,21,2.05)):box((x,-3.36,-1.7),(.10,.12,.75),hx('#59626c'),dk);sphere((x+1,-3.40,-1.25),(.10,.06,.10),*(red if i%3==0 else warm),10)
    for i in range(126):x=-21.6+i*.345;box((x,-3.42,-2.3),(.12,.03,.12),hx('#e8b024') if i%2 else hx('#17191b'),M(.5),rot('Y',.5),.01)
    for x in(-15,-5,5,15):tube([(x,0,-1),(x*.9,0,-7)],[.55,.35],hx('#4b535c'),dk,14);tube([(x+2.4,0,-1),(x*.9,0,-6)],.16,hx('#8b939b'),mt,8)
    # merkez kule ve açık geçit
    for x in(-1,1):
        box((x*3.15,3.6,4.2),(1.15,1.4,4.3),hx('#c9ced2'),wh,bev=.25);box((x*2.15,2.35,3.4),(.16,.2,3.3),hx('#22272d'),dk);tube([(x*2.02,2.1,.2),(x*2.02,2.1,6.6)],.09,*warm,8)
        for k in range(5):box((x*3.3,2.14,1.6+k*1.35),(.5,.06,.12),hx('#ffae62'),M(.3,emis=2))
    box((0,3.4,8.1),(4.4,1.7,.75),hx('#dfe2e4'),wh,bev=.22);box((0,1.66,8.1),(2.3,.08,.2),hx('#ff2414'),M(.3,emis=2.2));box((0,4.9,3.4),(2.1,.1,3.5),hx('#ff9a4a'),M(.4,emis=1.5))
    for k in range(6):box((0,4.6-k*.02,.7+k*1.1),(2.0,.12,.06),hx('#5a4630'),dk)
    # kulenin üstü
    box((0,4.2,11.0),(2.6,1.6,2.4),hx('#b9bfc5'),wh,bev=.3);box((0,2.58,11.6),(2.1,.05,.5),hx('#ffae62'),M(.2,emis=2.0));box((0,4.2,14.3),(1.5,1.2,1.1),hx('#dfe2e4'),wh,bev=.25)
    for x,h in((-.8,3.6),(.1,5.4),(.9,2.6)):tube([(x,4,15.2),(x,4,15.2+h)],[.10,.03],hx('#8b939b'),mt,8);sphere((x,4,15.2+h),(.16,)*3,*red,10)
    r=np.random.default_rng(5)
    for i in range(150): # kule ayrıntıları: panel, boru, kutu
        z=r.uniform(.6,15);w=3.9 if z<7.4 else 2.45 if 8.9<z<13.2 else 1.35 if z>13.5 else 0
        if not w:continue
        x=r.uniform(-w,w)
        if z<7.4 and abs(x)<2.5 or 10.9<z<12.3:continue
        y=2.18 if z<7.4 else 2.56 if z<13.2 else 2.96;box((x,y,z),(r.uniform(.08,.42),r.uniform(.03,.12),r.uniform(.05,.4)),hx(r.choice(['#8d959c','#596169','#c9ced2','#3a4149'])),wh,None,.02)
    for s in(-1,1):
        for k in range(4):tube([(s*(4.42+k*.17),2.8,0),(s*(4.42+k*.17),2.8,7.2-k*.9),(s*4.2,3.2,7.6-k*.9)],.07,hx(['#8c3a24','#59626c','#b0b7bd','#59626c'][k]),mt,8)
        tube([(s*2.62,3.0,9),(s*2.62,3.0,13.2)],.12,hx('#59626c'),mt,8)
    # arkadaki dönen yaşam halkası
    q=rot('X',1.12)@rot('Y',.16);a=np.linspace(0,2*np.pi,240);o=np.array([0,13,10.5]);T=lambda r,z:np.stack([np.cos(a)*r,np.sin(a)*r,0*a+z],1)@q.T+o
    tube(T(14.5,0),1.15,W,wh,30) if 0 else tube(T(14.5,0),1.15,hx('#aab1b8'),wh,30);tube(T(14.5,1.0),.34,hx('#4b535c'),dk,12);tube(T(14.5,-1.0),.34,hx('#4b535c'),dk,12)
    for i in range(96):
        b=i*2*np.pi/96
        if i%8<6:sphere(np.array([np.cos(b)*15.62,np.sin(b)*15.62,0])@q.T+o,(.24,.24,.18),*(warm if i%5 else cy),8);sphere(np.array([np.cos(b)*13.40,np.sin(b)*13.40,.2])@q.T+o,(.2,.2,.16),*warm,8)
    for k in range(6):b=k*np.pi/3+.3;tube([o,np.array([np.cos(b)*13.6,np.sin(b)*13.6,0])@q.T+o],[.55,.38],hx('#7c858e'),wh,14)
    sphere(o,(2.6,2.6,2.6),hx('#8b939b'),wh,50)
    # güneş panelleri
    for s in(-1,1):
        tube([(s*4.2,4.6,6),(s*21.5,5.5,6.4)],.22,hx('#6d757e'),mt,10)
        for k in range(4):
            x=s*(8.8+k*3.7);box((x,5.4,6.2),(1.6,.06,3.0),lambda *z:0 if 0 else hx('#14204a'),M(.12,metal=.4,coat=1),rot('X',-.25)) if 0 else box((x,5.4,6.2),(1.6,.06,3.0),hx('#14204a'),M(.12,metal=.4,coat=1),rot('X',-.25))
            for j in range(-3,4):box((x,5.32+j*.0,6.2+j*.82),(1.6,.05,.035),hx('#9fb0c0'),mt,rot('X',-.25),.01)
            for j in(-.8,0,.8):box((x+j,5.30,6.2),(.03,.05,3.0),hx('#9fb0c0'),mt,rot('X',-.25),.01)
    # güverte eşyası: bakım kolu, sandıklar
    for x,y,s in((-11,1.2,.8),(-9.2,1.5,.6),(12.5,1.3,.9),(14.4,1.0,.55),(-17.5,1.0,.7)):box((x,y,s),(s*1.1,s*.9,s),hx('#6b4a34') if s<.7 else hx('#48515a'),wh,rot('Z',.2*x%1),.08);box((x,y-s*.92,s*1.2),(s*.5,.04,.06),hx('#ffb052'),M(.3,emis=4))
    for x in(-7,7,-19.5,19.5):tube([(x,-2.2,0),(x,-2.2,2.6)],.10,hx('#59626c'),mt,8);sphere((x,-2.2,2.75),(.2,.2,.28),*warm,12)
    render('station',0,108,450,350,2.4)
if __name__=='__main__':
    for a in sys.argv[1].split(','):
        n=a.rstrip('0123456789');k=a[len(n):];globals()[n](int(k)) if k else globals()[n]()
