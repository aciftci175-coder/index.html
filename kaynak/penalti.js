/* ================= penaltı atışı: kale arkası kamera, sürükle-nişan al, basılı tut-güç, kaleci dalışı ================= */
/* Kullanım: PEN.play({title,minute,score:[a,b],homeCrest,awayCrest,kit:[c1,c2],skill:0..1,pressure:0..1,kd:0..1}) -> Promise({scored,outcome}) */
if(typeof CanvasRenderingContext2D!=='undefined'&&!CanvasRenderingContext2D.prototype.roundRect){CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h){this.rect(x,y,w,h)}}
const PEN=(()=>{
  const GW=7.32,GH=2.44,ZG=11,CAMY=1.25,CAMZ=-2.6,F=560;
  let cssOn=false;
  const clamp=(v,a,b)=>Math.max(a,Math.min(b,v)),lerp=(a,b,t)=>a+(b-a)*t,ease=t=>1-Math.pow(1-clamp(t,0,1),2.4),rr=(a,b)=>a+Math.random()*(b-a);
  function css(){
    if(cssOn)return;cssOn=true;
    const st=document.createElement('style');st.textContent=`
.pen{position:fixed;inset:0;z-index:90;background:#04080a;overflow:hidden;touch-action:none;user-select:none;-webkit-user-select:none;font-family:var(--cond,"Barlow Condensed",system-ui,sans-serif)}
.pen canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.pen .sb{position:absolute;left:10px;right:10px;top:calc(10px + env(safe-area-inset-top,0px));display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:8px;background:rgba(5,12,10,.78);border:1px solid rgba(255,255,255,.14);border-radius:12px;padding:6px 10px;backdrop-filter:blur(4px);pointer-events:none}
.pen .sb .tm{display:flex;align-items:center;gap:8px;min-width:0;font-weight:700;font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:#e6efe8}
.pen .sb .tm.r{justify-content:flex-end}.pen .sb .tm img,.pen .sb .tm svg{height:30px;width:auto}
.pen .sb .sc{font:900 30px/1 var(--display,"Big Shoulders Display",Impact,sans-serif);color:#f0b445;font-variant-numeric:tabular-nums;text-align:center;min-width:76px}
.pen .sb .mn{display:block;font:700 11px var(--cond,sans-serif);letter-spacing:.14em;color:#8ea79a;text-transform:uppercase}
.pen .ttl{position:absolute;left:0;right:0;top:calc(72px + env(safe-area-inset-top,0px));text-align:center;font:800 13px var(--cond,sans-serif);letter-spacing:.2em;text-transform:uppercase;color:#f0b445;text-shadow:0 2px 8px #000;pointer-events:none}
.pen .msg{position:absolute;left:0;right:0;top:19%;text-align:center;font:900 clamp(40px,15vw,60px)/1 var(--display,"Big Shoulders Display",Impact,sans-serif);white-space:nowrap;text-transform:uppercase;color:#fff;text-shadow:0 4px 24px rgba(0,0,0,.7);pointer-events:none;opacity:0;transform:scale(.6)}
.pen .msg.show{animation:penpop .55s cubic-bezier(.2,1.5,.3,1) forwards}.pen .msg.goal{color:#ffd35c}.pen .msg.bad{color:#ff7b6b}
.pen .sub{position:absolute;left:0;right:0;top:calc(19% + 66px);text-align:center;font:600 16px var(--cond,sans-serif);letter-spacing:.1em;text-transform:uppercase;color:#e6efe8;opacity:0;pointer-events:none}.pen .sub.show{opacity:1;transition:opacity .4s .3s}
@keyframes penpop{to{opacity:1;transform:scale(1)}}
.pen .hint{position:absolute;left:0;right:0;bottom:calc(124px + env(safe-area-inset-bottom,0px));text-align:center;font:700 13px var(--cond,sans-serif);letter-spacing:.12em;text-transform:uppercase;color:#e6efe8;text-shadow:0 2px 8px #000;pointer-events:none;transition:opacity .25s}
.pen .ctl{position:absolute;left:0;right:0;bottom:calc(22px + env(safe-area-inset-bottom,0px));display:flex;flex-direction:column;align-items:center;gap:10px}
.pen .pw{width:min(300px,76vw);height:14px;border-radius:99px;background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.2);position:relative;overflow:hidden;opacity:0;transition:opacity .2s}
.pen .pw.on{opacity:1}.pen .pw i{position:absolute;inset:0 auto 0 0;width:0;background:linear-gradient(90deg,#2fbf6b,#f0b445 70%,#ff5a4a);border-radius:99px}
.pen .pw b{position:absolute;top:-2px;bottom:-2px;left:68%;width:20%;border:2px solid rgba(255,255,255,.75);border-radius:6px;pointer-events:none}
.pen .shoot{width:min(300px,76vw);padding:16px 0;border-radius:14px;border:0;background:#f0b445;color:#1b1305;font:900 24px var(--display,"Big Shoulders Display",Impact,sans-serif);letter-spacing:.1em;text-transform:uppercase;box-shadow:0 8px 24px rgba(240,180,69,.35);touch-action:none}
.pen .shoot:disabled{opacity:.35;box-shadow:none}.pen .shoot.hold{transform:scale(.97);background:#ffd35c}
.pen .skip{position:absolute;right:10px;bottom:calc(8px + env(safe-area-inset-bottom,0px));background:none;border:0;color:#8ea79a;font:600 12px var(--cond,sans-serif);letter-spacing:.1em;text-transform:uppercase;padding:8px}
.pen .intro{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 40%,#10241b,#030706 75%);display:grid;place-content:center;justify-items:center;gap:14px;text-align:center;color:#e6efe8;animation:penin .5s both}
.pen .intro .vs{display:flex;align-items:center;gap:22px}.pen .intro .vs span{font:900 30px var(--display,"Big Shoulders Display",Impact,sans-serif);color:#f0b445}
.pen .intro .vs img,.pen .intro .vs svg{height:78px;width:auto}.pen .intro .vs .fl{font-size:64px;line-height:78px}
.pen .intro h3{margin:0;font:900 38px/1 var(--display,"Big Shoulders Display",Impact,sans-serif);text-transform:uppercase;letter-spacing:.02em}
.pen .intro p{margin:0;font:700 15px var(--cond,sans-serif);letter-spacing:.16em;text-transform:uppercase;color:#8ea79a}
.pen .intro .pn{font:900 52px/1 var(--display,"Big Shoulders Display",Impact,sans-serif);color:#ff7b6b;text-transform:uppercase;animation:penbeat .6s ease-in-out infinite alternate}
@keyframes penbeat{from{transform:scale(.94)}to{transform:scale(1.06)}}@keyframes penin{from{opacity:0}}
.pen .fade{opacity:0!important;transition:opacity .45s;pointer-events:none}
.pen .cont{position:absolute;left:50%;bottom:calc(30px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);padding:14px 38px;border-radius:12px;border:0;background:#f0b445;color:#1b1305;font:900 20px var(--display,"Big Shoulders Display",Impact,sans-serif);letter-spacing:.1em;text-transform:uppercase;opacity:0;pointer-events:none;transition:opacity .4s}
.pen .cont.on{opacity:1;pointer-events:auto}`;
    document.head.appendChild(st);
  }
  function play(o){
    css();o=Object.assign({title:'Final',minute:88,score:[1,1],homeCrest:'',awayCrest:'',home:'Ev sahibi',away:'Rakip',kit:['#d33','#fff'],skill:.6,pressure:.8,kd:.5,intro:true},o||{});
    return new Promise(done=>{
      const root=document.createElement('div');root.className='pen';root.setAttribute('role','dialog');root.setAttribute('aria-label','Penaltı atışı');
      root.innerHTML=`<canvas></canvas>
        <div class="sb"><div class="tm">${o.homeCrest}</div><div class="sc"><span class="mn">${o.minute}'</span><b class="s1">${o.score[0]}</b> - <b class="s2">${o.score[1]}</b></div><div class="tm r">${o.awayCrest}</div></div>
        <div class="ttl">${o.title}</div>
        <div class="msg"></div><div class="sub"></div>
        <div class="hint">Nişan almak için kaleye dokun ve sürükle</div>
        <div class="ctl"><div class="pw"><i></i><b></b></div><button class="shoot" disabled>Şut</button></div>
        <button class="skip">Otomatik at</button><button class="cont">Devam</button>
        ${o.intro?`<div class="intro"><p>${o.title}</p><div class="vs">${o.homeCrest}<span>-</span>${o.awayCrest}</div><h3>${o.minute}. dakika</h3><div class="pn">Penaltı!</div><p>Hakem noktayı gösterdi</p></div>`:''}`;
      document.body.appendChild(root);
      const cv=root.querySelector('canvas'),cx=cv.getContext('2d');
      const hint=root.querySelector('.hint'),pwEl=root.querySelector('.pw'),pwFill=pwEl.querySelector('i'),sh=root.querySelector('.shoot'),msg=root.querySelector('.msg'),sub=root.querySelector('.sub'),cont=root.querySelector('.cont');
      let W=360,H=640,S=1,dpr=Math.min(2,window.devicePixelRatio||1),CY=250;
      function size(){const w=root.clientWidth,h=root.clientHeight;cv.width=w*dpr;cv.height=h*dpr;S=w/360;W=360;H=h/S;CY=H*.36}
      size();const onres=()=>size();window.addEventListener('resize',onres);
      // ---- sahne verisi ----
      const crowd=[];for(let i=0;i<620;i++)crowd.push({x:Math.random()*360,y:Math.random(),c:['#c33','#fff','#3a6fd8','#e8c040','#7a2','#d63'][i%6],p:Math.random()*6});
      const flashes=[];
      let st='intro',t0=performance.now(),tNow=0,aim={x:0,y:1.1},aimSet=false,power=0,charging=false,pdir=1;
      let kick=null,res=null,keeper={x:0,y:0,rot:0,arm:0,hop:0},ball={x:0,y:.11,z:0,spin:0,vis:true},trail=[],shake=0,zoom=1,net={t:-9,x:0,y:1},confetti=[],resultAt=0,boot=null,crowdFlash=0,over=false;
      // ---- projeksiyon ----
      const P=(x,y,z)=>{const d=z-CAMZ,k=F/d;return{X:180+x*k,Y:CY-(y-CAMY)*k,k}};
      const toWorldAim=(px,py)=>{const k=F/(ZG-CAMZ);return{x:clamp((px-180)/k,-4.6,4.6),y:clamp((CY-py)/k+CAMY,.05,3.1)}};
      // ---- çizim ----
      function crowdDraw(top,bot,time){
        const g=cx.createLinearGradient(0,0,0,bot);g.addColorStop(0,'#05080f');g.addColorStop(1,'#0d1626');cx.fillStyle=g;cx.fillRect(0,0,360,bot);
        for(const c of crowd){const y=c.y*(bot-top-34)+top*.2;if(y>bot-30)continue;cx.globalAlpha=.55+.4*Math.sin(time*2+c.p);cx.fillStyle=c.c;cx.fillRect(c.x,y,2.4,2.4)}cx.globalAlpha=1;
        // spot ışıkları
        for(const x of [50,310]){const r=cx.createRadialGradient(x,0,0,x,0,150);r.addColorStop(0,'rgba(255,255,230,.5)');r.addColorStop(1,'rgba(255,255,230,0)');cx.fillStyle=r;cx.fillRect(x-150,0,300,200)}
        // fotoğraf flaşları
        if(Math.random()<.18+crowdFlash*.6)flashes.push({x:Math.random()*360,y:Math.random()*(bot-60)+10,l:1});
        for(let i=flashes.length-1;i>=0;i--){const f=flashes[i];cx.globalAlpha=f.l;cx.fillStyle='#fff';cx.beginPath();cx.arc(f.x,f.y,2.6*f.l+1,0,7);cx.fill();f.l-=.12;if(f.l<=0)flashes.splice(i,1)}cx.globalAlpha=1;
        // reklam panoları
        const ab=bot-26;const txt=['NUSİ','SPOR POSTASI','KARİYER YOLU','NUSİ'];
        for(let i=0;i<4;i++){const x=i*90;cx.fillStyle=['#b3202a','#16407a','#157a4a','#b3202a'][i];cx.fillRect(x,ab,90,26);cx.fillStyle='#fff';cx.font='900 13px Impact,sans-serif';cx.textAlign='center';cx.fillText(txt[i],x+45,ab+18)}
      }
      function pitchDraw(yTop){
        for(let i=0;i<16;i++){const z1=-3+i*1.6,z2=z1+1.6;const y1=P(0,0,z1).Y,y2=P(0,0,z2).Y;if(y1<yTop&&y2<yTop)continue;cx.fillStyle=i%2?'#1c6a2e':'#227a36';const top=Math.max(yTop,Math.min(y1,y2)),bot=Math.max(y1,y2);cx.fillRect(0,top,360,bot-top+1)}
        const bg=P(0,0,ZG+1).Y;cx.fillStyle='#1c6a2e';
        cx.strokeStyle='rgba(255,255,255,.85)';cx.lineWidth=2;
        const L=(x1,z1,x2,z2)=>{const a=P(x1,0,z1),b=P(x2,0,z2);cx.beginPath();cx.moveTo(a.X,a.Y);cx.lineTo(b.X,b.Y);cx.stroke()};
        L(-40,ZG,40,ZG);L(-9.16,ZG,-9.16,ZG-5.5);L(9.16,ZG,9.16,ZG-5.5);L(-9.16,ZG-5.5,9.16,ZG-5.5);
        const sp=P(0,0,0);cx.fillStyle='rgba(255,255,255,.9)';cx.beginPath();cx.ellipse(sp.X,sp.Y+1,Math.max(2,sp.k*.05),Math.max(1,sp.k*.02),0,0,7);cx.fill();
      }
      function netDraw(time){
        // arka ağ
        const bz=ZG+2.1,bx=GW/2-.35,bh=GH-.25;
        const rip=(x,y,z)=>{const ag=time-net.t;if(ag<0||ag>1.6)return[x,y,z];const d=Math.hypot(x-net.x,y-net.y),a=Math.exp(-d*.7)*Math.exp(-ag*2.2)*Math.sin(ag*18-d*2)*.55;return[x,y,z+a*1.2]};
        cx.strokeStyle='rgba(255,255,255,.38)';cx.lineWidth=1;
        for(let i=0;i<=14;i++){const x=-bx+(2*bx)*i/14;cx.beginPath();for(let j=0;j<=8;j++){const y=bh*j/8;const[a,b,c]=rip(x,y,bz),p=P(a,b,c);j?cx.lineTo(p.X,p.Y):cx.moveTo(p.X,p.Y)}cx.stroke()}
        for(let j=0;j<=8;j++){const y=bh*j/8;cx.beginPath();for(let i=0;i<=14;i++){const x=-bx+(2*bx)*i/14;const[a,b,c]=rip(x,y,bz),p=P(a,b,c);i?cx.lineTo(p.X,p.Y):cx.moveTo(p.X,p.Y)}cx.stroke()}
        // yan ve üst ağ
        cx.strokeStyle='rgba(255,255,255,.22)';
        for(let s=-1;s<=1;s+=2){for(let j=0;j<=8;j++){const y=GH*j/8,y2=bh*j/8;const a=P(s*GW/2,y,ZG),b=P(s*bx,y2,bz);cx.beginPath();cx.moveTo(a.X,a.Y);cx.lineTo(b.X,b.Y);cx.stroke()}}
        for(let i=0;i<=10;i++){const x=-GW/2+GW*i/10,x2=-bx+2*bx*i/10;const a=P(x,GH,ZG),b=P(x2,bh,bz);cx.beginPath();cx.moveTo(a.X,a.Y);cx.lineTo(b.X,b.Y);cx.stroke()}
      }
      function frameDraw(){
        const a=P(-GW/2,0,ZG),b=P(-GW/2,GH,ZG),c=P(GW/2,GH,ZG),d=P(GW/2,0,ZG);
        cx.strokeStyle='#f4f4f0';cx.lineCap='round';cx.lineWidth=Math.max(3,a.k*.12);
        cx.beginPath();cx.moveTo(a.X,a.Y);cx.lineTo(b.X,b.Y);cx.lineTo(c.X,c.Y);cx.lineTo(d.X,d.Y);cx.stroke();
        cx.strokeStyle='rgba(0,0,0,.18)';cx.lineWidth=1.4;cx.beginPath();cx.moveTo(a.X+2,a.Y);cx.lineTo(b.X+2,b.Y);cx.lineTo(c.X+2,c.Y);cx.lineTo(d.X+2,d.Y);cx.stroke();
      }
      function keeperDraw(){
        const z=ZG-.2,p=P(keeper.x,keeper.y,z);
        const k=p.k,hh=1.85*k;
        cx.save();cx.translate(p.X,p.Y);cx.rotate(keeper.rot);
        const hop=keeper.hop*k*.12;cx.translate(0,-hop);
        // bacaklar
        cx.strokeStyle='#1d1d22';cx.lineCap='round';cx.lineWidth=k*.2;
        cx.beginPath();cx.moveTo(-k*.13,-hh*.5);cx.lineTo(-k*.2-keeper.arm*k*.15,0);cx.moveTo(k*.13,-hh*.5);cx.lineTo(k*.2+keeper.arm*k*.15,0);cx.stroke();
        // gövde
        cx.fillStyle='#e8f23a';cx.strokeStyle='#9aa51a';cx.lineWidth=1;cx.beginPath();cx.roundRect(-k*.3,-hh*.9,k*.6,hh*.46,k*.12);cx.fill();cx.stroke();
        cx.fillStyle='#16181c';cx.fillRect(-k*.3,-hh*.5,k*.6,hh*.1);
        // kollar
        const ang=.5+keeper.arm*.9;cx.strokeStyle='#e8f23a';cx.lineWidth=k*.18;
        cx.beginPath();cx.moveTo(-k*.28,-hh*.82);cx.lineTo(-k*.28-Math.sin(ang)*k*.62,-hh*.82-Math.cos(ang)*k*.62);cx.moveTo(k*.28,-hh*.82);cx.lineTo(k*.28+Math.sin(ang)*k*.62,-hh*.82-Math.cos(ang)*k*.62);cx.stroke();
        cx.fillStyle='#ffffff';for(const s of[-1,1]){cx.beginPath();cx.arc(s*(k*.28+Math.sin(ang)*k*.66),-hh*.82-Math.cos(ang)*k*.66,k*.14,0,7);cx.fill()}
        // kafa
        cx.fillStyle='#e0b48e';cx.beginPath();cx.arc(0,-hh*.96,k*.2,0,7);cx.fill();cx.fillStyle='#2a2018';cx.beginPath();cx.arc(0,-hh*.99,k*.21,Math.PI,0);cx.fill();
        cx.restore();
      }
      function ballDraw(){
        if(!ball.vis)return;
        const p=P(ball.x,ball.y,ball.z),r=Math.max(2.4,p.k*.115);
        // gölge
        const g=P(ball.x,0,ball.z);cx.fillStyle='rgba(0,0,0,.35)';cx.beginPath();cx.ellipse(g.X,g.Y,r*1.05,r*.34,0,0,7);cx.fill();
        for(let i=0;i<trail.length;i++){cx.globalAlpha=.07*(i+1);cx.fillStyle='#fff';cx.beginPath();cx.arc(trail[i].X,trail[i].Y,trail[i].r,0,7);cx.fill()}cx.globalAlpha=1;
        cx.save();cx.translate(p.X,p.Y);const gr=cx.createRadialGradient(-r*.3,-r*.3,r*.1,0,0,r);gr.addColorStop(0,'#fff');gr.addColorStop(1,'#cfd3d6');cx.fillStyle=gr;cx.beginPath();cx.arc(0,0,r,0,7);cx.fill();
        cx.rotate(ball.spin);cx.fillStyle='#222';for(let i=0;i<5;i++){const a=i*1.2566;cx.beginPath();cx.arc(Math.cos(a)*r*.62,Math.sin(a)*r*.62,r*.2,0,7);cx.fill()}cx.beginPath();cx.arc(0,0,r*.24,0,7);cx.fill();cx.restore();
        trail.push({X:p.X,Y:p.Y,r});if(trail.length>5)trail.shift();
      }
      function bootDraw(){
        if(!boot)return;const b=boot;cx.save();cx.translate(b.x,b.y);cx.rotate(b.r);
        // bacak (çorap + şort)
        cx.fillStyle=o.kit[0];cx.beginPath();cx.roundRect(-14,-190,30,100,12);cx.fill();
        cx.fillStyle='#f1f1ee';cx.beginPath();cx.roundRect(-11,-92,24,70,9);cx.fill();cx.fillStyle=o.kit[0];cx.fillRect(-11,-70,24,7);cx.fillRect(-11,-56,24,7);
        // krampon
        cx.fillStyle='#0f0f12';cx.beginPath();cx.roundRect(-16,-26,56,26,[6,14,12,6]);cx.fill();cx.fillStyle='#e8f23a';cx.beginPath();cx.roundRect(-4,-22,28,6,3);cx.fill();
        cx.restore();
      }
      function confettiDraw(){for(let i=confetti.length-1;i>=0;i--){const c=confetti[i];c.x+=c.vx;c.y+=c.vy;c.vy+=.16;c.r+=c.vr;cx.save();cx.translate(c.x,c.y);cx.rotate(c.r);cx.fillStyle=c.c;cx.fillRect(-3,-2,6,4);cx.restore();if(c.y>H+20)confetti.splice(i,1)}}
      function reticleDraw(time){
        if(!aimSet||st==='flight'||st==='kick'||st==='result')return;
        const wob=o.pressure*.22*(charging?1.6:1);
        const a={x:aim.x+Math.sin(time*7.1)*wob,y:aim.y+Math.cos(time*5.3)*wob*.8};const p=P(a.x,a.y,ZG),r=Math.max(12,p.k*.38);
        cx.strokeStyle='#f0b445';cx.lineWidth=2.2;cx.globalAlpha=.95;cx.beginPath();cx.arc(p.X,p.Y,r*(1+.05*Math.sin(time*6)),0,7);cx.stroke();
        cx.beginPath();cx.moveTo(p.X-r*1.4,p.Y);cx.lineTo(p.X-r*.5,p.Y);cx.moveTo(p.X+r*.5,p.Y);cx.lineTo(p.X+r*1.4,p.Y);cx.moveTo(p.X,p.Y-r*1.4);cx.lineTo(p.X,p.Y-r*.5);cx.moveTo(p.X,p.Y+r*.5);cx.lineTo(p.X,p.Y+r*1.4);cx.stroke();cx.globalAlpha=1;
        cx.fillStyle='#f0b445';cx.beginPath();cx.arc(p.X,p.Y,2.6,0,7);cx.fill();
      }
      // ---- mantık ----
      const say=(text,cls,subt)=>{msg.textContent=text;msg.className='msg show '+(cls||'');if(subt){sub.textContent=subt;sub.className='sub show'}};
      function planShot(){
        // doğruluk: güç tatlı noktada (0.68–0.88) ise küçük hata; aksi halde hata büyür; baskı ve oyuncu becerisi etki eder
        const sweet=Math.abs(power-.78),skillF=clamp(1.5-o.skill*.9,.55,1.4);
        const sigma=(.1+sweet*3.2+o.pressure*.12)*skillF;
        let tx=aim.x+(Math.random()+Math.random()+Math.random()-1.5)*2*sigma*1.3;
        let ty=aim.y+(Math.random()+Math.random()+Math.random()-1.5)*2*sigma;
        if(power>.94)ty+= (power-.94)*14*Math.random();          // fazla güç: üst yana uçar
        if(power<.35)ty=Math.min(ty,.9);                          // çok zayıf: yerde yavaş gider
        ty=Math.max(.06,ty);
        const T=clamp(1.1-power*.62,.46,.95);
        // kaleci kararı
        const r=Math.random(),guess=.44+o.kd*.12;
        let side=r<.12?0:(Math.random()<.5?-1:1);
        // kalecinin doğru tarafı tahmin etme şansı
        if(Math.random()<guess-.38&&Math.abs(tx)>.8)side=Math.sign(tx);
        const kx=side===0?0:side*rr(1.9,3.1),ky=side===0?1.0:rr(.45,1.65);
        const delay=rr(.1,.2),Td=.52;
        // top gol çizgisine varınca kalecinin konumu
        const prog=ease(clamp((T-delay)/Td,0,1)),kAx=kx*prog,kAy=lerp(.95,ky,prog);
        let outcome='goal';
        const inX=Math.abs(tx)<GW/2-.12,inY=ty<GH-.12;
        if(Math.abs(Math.abs(tx)-GW/2)<=.12&&ty<GH+.1)outcome='post';
        else if(Math.abs(tx)>GW/2+.12||ty>GH+.12)outcome=ty>GH+.12&&Math.abs(tx)<GW/2?'over':'wide';
        else if(Math.abs(ty-GH)<=.12&&Math.abs(tx)<GW/2)outcome='bar';
        if(outcome==='goal'){
          const Rx=.9+.25*(1-power)+(o.kd-.5)*.2,Ry=.95;
          if(((tx-kAx)/Rx)**2+((ty-kAy)/Ry)**2<1)outcome='save';
        }
        return{tx,ty,T,kx,ky,delay,Td,outcome,power};
      }
      function startKick(){
        st='kick';kick=planShot();kick.t=0;hint.style.opacity=0;pwEl.classList.remove('on');sh.disabled=true;
        boot={x:-30,y:H*.97,r:-.5};
      }
      function finish(){
        const out=kick.outcome,scored=out==='goal';
        const bad=!scored;
        const names={goal:'GOOOL!',save:'Kurtardı!',post:'Direk!',bar:'Üst direk!',wide:'Dışarı!',over:'Auta!'};
        say(names[out],scored?'goal':'bad',scored?'Kupa yolunda büyük adım':'Fırsat kaçtı');
        if(scored){crowdFlash=1;root.querySelector('.s1').textContent=o.score[0]+1;
          for(let i=0;i<120;i++)confetti.push({x:rr(60,300),y:rr(-40,60),vx:rr(-2,2),vy:rr(1,4),r:0,vr:rr(-.3,.3),c:['#ffd35c','#fff','#ff5a4a','#3fbf6b','#4a8cff'][i%5]})}
        cont.classList.add('on');root.querySelector('.ctl').style.display='none';root.querySelector('.skip').style.display='none';
        res={scored,outcome:out};
      }
      // ---- giriş / kontrol ----
      function toAim(e){const r=cv.getBoundingClientRect();const px=(e.clientX-r.left)/S,py=(e.clientY-r.top)/S;aim=toWorldAim(px,py);aimSet=true;sh.disabled=false;hint.textContent='Basılı tut: güç dolsun, yeşil kutuda bırak'}
      cv.addEventListener('pointerdown',e=>{if(st!=='aim')return;cv.setPointerCapture(e.pointerId);toAim(e);cv._d=true});
      cv.addEventListener('pointermove',e=>{if(st==='aim'&&cv._d)toAim(e)});
      cv.addEventListener('pointerup',()=>{cv._d=false});
      const hold=e=>{if(st!=='aim'||!aimSet)return;e.preventDefault();charging=true;power=0;pdir=1;pwEl.classList.add('on');sh.classList.add('hold');hint.style.opacity=.0};
      const rel=e=>{if(!charging)return;charging=false;sh.classList.remove('hold');startKick()};
      sh.addEventListener('pointerdown',e=>{sh.setPointerCapture(e.pointerId);hold(e)});sh.addEventListener('pointerup',rel);sh.addEventListener('pointercancel',rel);
      root.querySelector('.skip').onclick=()=>{if(st!=='aim')return;aim={x:rr(-2.8,2.8),y:rr(.4,1.8)};aimSet=true;power=rr(.62,.9);startKick()};
      cont.onclick=()=>{if(over)return;over=true;window.removeEventListener('resize',onres);cancelAnimationFrame(raf);root.classList.add('fade');setTimeout(()=>{root.remove();done(res||{scored:false,outcome:'none'})},420)};
      // ---- ana döngü ----
      let raf,last=performance.now();
      const introMs=o.intro?2100:0;
      function loop(now){
        const dt=Math.min(.05,(now-last)/1000);last=now;tNow+=dt;
        if(st==='intro'&&now-t0>=introMs){st='aim';const it=root.querySelector('.intro');if(it){it.classList.add('fade');setTimeout(()=>it.remove(),500)}}
        if(charging){power+=pdir*dt*.95;if(power>=1){power=1;pdir=-1}if(power<=0){power=0;pdir=1}pwFill.style.width=(power*100)+'%'}
        // kaleci bekleme hareketi
        if(st==='aim'||st==='intro'){keeper.x=Math.sin(tNow*1.7)*.25;keeper.y=.95;keeper.arm=.2+.1*Math.sin(tNow*3);keeper.hop=Math.abs(Math.sin(tNow*3))*.6;keeper.rot=0}
        if(kick){
          kick.t+=dt;const k=kick;
          if(boot){const u=clamp(k.t/.34,0,1);const bp=P(0,.11,0);boot.x=lerp(-30,bp.X-22,ease(u));boot.y=lerp(H*.97,bp.Y+34,ease(u));boot.r=lerp(-.55,.35,u)}
          if(k.t>=.34&&!k.fired){k.fired=true;k.ft=0;shake=1;st='flight'}
          if(k.fired){
            k.ft+=dt;const u=k.ft/k.T;if(k.ft>.5)boot=null;
            if(u<1&&!k.hit){
              ball.x=lerp(0,k.tx,u);ball.z=lerp(0,ZG-.3,u);ball.y=.11+(k.ty-.11)*u+4*(.18+.25*(1-k.power))*u*(1-u);ball.spin+=dt*22;
              zoom=1+.05*ease(u);
            }else if(!k.hit){
              k.hit=true;k.t1=0;
              if(k.outcome==='goal'){net={t:tNow,x:k.tx,y:k.ty};k.vz=7;ball.x=k.tx;ball.y=k.ty;ball.z=ZG}
              else if(k.outcome==='save'){k.vx=rr(-4,4);k.vy=rr(1,5);k.vz=-rr(3,6);ball.z=ZG-.5}
              else if(k.outcome==='post'||k.outcome==='bar'){k.vx=(k.outcome==='post'?-Math.sign(k.tx)*rr(1,3):rr(-2,2));k.vy=rr(2,4);k.vz=-rr(5,9);shake=1.2}
              else{k.vx=Math.sign(k.tx)*rr(2,4);k.vy=k.outcome==='over'?rr(4,7):rr(0,2);k.vz=rr(5,9)}
              setTimeout(finish,k.outcome==='goal'?250:380);resultAt=tNow;
            }
            if(k.hit){
              k.t1+=dt;
              if(k.outcome==='goal'){ball.z=Math.min(ZG+2.0,ball.z+k.vz*dt);k.vz*=.9;ball.y=Math.max(.11,ball.y-dt*(.5+k.t1*1.5));ball.spin+=dt*9;if(ball.z>=ZG+2.0)ball.y=Math.max(.11,ball.y-dt*4)}
              else{ball.x+=(k.vx||0)*dt;ball.y=Math.max(.11,ball.y+(k.vy||0)*dt);k.vy=(k.vy||0)-9.8*dt;ball.z+=k.vz*dt;ball.spin+=dt*14;if(ball.y<=.11&&k.vy<0){k.vy*=-.45;ball.y=.11}}
            }
            // kaleci dalışı
            const tk=clamp((k.ft-k.delay)/k.Td,0,1),q=ease(tk);if(k.kx0===undefined)k.kx0=keeper.x;keeper.x=k.kx0+(k.kx-k.kx0)*q;
            keeper.y=lerp(.95,k.ky,q);keeper.rot=(k.kx===0?0:Math.sign(k.kx)*1.25*q);keeper.arm=.2+.8*q;keeper.hop=0;
          }
        }
        shake=Math.max(0,shake-dt*3.2);if(st==='result'){}
        // çizim
        const time=tNow;cx.setTransform(dpr*S,0,0,dpr*S,0,0);cx.clearRect(0,0,360,H);
        cx.save();
        const sx=(Math.random()-.5)*shake*7,sy=(Math.random()-.5)*shake*7;
        cx.translate(180,H*.45);cx.scale(zoom,zoom);cx.translate(-180+sx,-H*.45+sy);
        const horizon=P(0,0,ZG+4).Y;
        crowdDraw(10,horizon,time);
        // zemin
        cx.fillStyle='#1b6a2d';cx.fillRect(0,horizon,360,H-horizon+40);
        pitchDraw(horizon);
        crowdFlash=Math.max(0,crowdFlash-dt*.5);
        netDraw(time);
        if(ball.z>ZG)ballDraw();
        keeperDraw();
        if(ball.z<=ZG)ballDraw();
        frameDraw();
        reticleDraw(time);
        cx.restore();
        bootDraw();confettiDraw();
        // alt karartma
        const vg=cx.createLinearGradient(0,H*.7,0,H);vg.addColorStop(0,'rgba(0,0,0,0)');vg.addColorStop(1,'rgba(0,0,0,.55)');cx.fillStyle=vg;cx.fillRect(0,H*.7,360,H*.3);
        raf=requestAnimationFrame(loop);
      }
      raf=requestAnimationFrame(loop);
      // dışarıdan test/izleme için
      root._pen={get state(){return st},get kick(){return kick},get res(){return res},setAim(x,y){aim={x,y};aimSet=true;sh.disabled=false},shoot(p){power=p;startKick()}};
    });
  }
  return{play};
})();
