// Estilo «tinta»: personajes 2D dibujados (contorno grueso, cabeza grande, brazos y piernas de línea) dentro de escenarios 3D con textura.
// Sustituye a MASCOTA con la misma interfaz (persona/crear/kit), así auto3d.js funciona igual. Se activa con EP.estilo='tinta'.
(function(){
const NEG='#170d07', S=230, CW=1060, CH=1180, OX=CW/2, OY=CH-50, PI=Math.PI;
const rnd=i=>{ const x=Math.sin(i*127.1+311.7)*43758.5453; return x-Math.floor(x); };
const hex=c=>{ const n=parseInt(c.slice(1),16); return [n>>16,n>>8&255,n&255]; };
const mez=(a,b,k)=>{ const A=hex(a),B=hex(b); return '#'+A.map((v,i)=>Math.round(v+(B[i]-v)*k).toString(16).padStart(2,'0')).join(''); };
const osc=(c,k)=>mez(c,'#1a0c04',k), cla=(c,k)=>mez(c,'#ffe2a0',k);
const vivos=[]; let tono='#ffffff';
// hacia dónde mira: cada 2 s elige un lado; los ojos llegan en una décima y la cabeza los sigue después. Devuelve [cabeza, ojos] de -1 a 1
const vista=(t,s)=>{ const P=2.1, n=Math.floor(t/P), k=t-n*P, d=i=>[0,.9,-.9,0,.7][Math.floor(rnd(i*7.3+s*3.1)*5)], a=d(n-1), b=d(n), su=q=>{ q=Math.max(0,Math.min(1,q)); return q*q*(3-2*q); }; return [a+(b-a)*su((k-.16)/.34),a+(b-a)*su(k/.1)]; };

// Caras exageradas: enojo, burla, risa, triste y miedo. Dibujan ojos, cejas y boca; k = parpadeo.
function gesticula(C,g,o,e,F){ const {G,elip,tinta,fx,dir,giro,parp,cp,by}=F, h=e.habla||0, t=e.t+o.semilla, trazo=(w,c=NEG)=>{ g.lineWidth=w; g.strokeStyle=c; g.stroke(); };
  const ojo=(x,y,w,h2,px,py,r)=>{ elip(x,y,w,h2); g.fillStyle='#fffdf6'; g.fill(); tinta(.034); elip(x+px,y+py,r,r*1.15); g.fillStyle=NEG; g.fill(); };
  const mira=giro*.03+(F.oj||0);
  if(C==='enojo'){ for(const s of [-1,1]){ const x=s*.215+fx; if(parp){ G([x-.1,.05],[x,.02,x+.1,.05]); tinta(.05); } else ojo(x,.05,.135,.145,mira,-.01,.042);
      G([x-s*.17,.12],[x+s*.02,.2,x+s*.17,.32]); trazo(.085); }
    const a=.1+h*.09, w=.25; G([fx-w,by-a*.7],[fx-w*1.05,by+a*.6,fx-w*.6,by+a],[fx,by+a*.8,fx+w*.6,by+a],[fx+w*1.05,by+a*.6,fx+w,by-a*.7],[fx,by-a*.35,fx-w,by-a*.7]); g.closePath(); g.fillStyle='#fffaf0'; g.fill(); tinta(.042);
    G([fx-w*.95,by+a*.1],[fx,by+a*.3,fx+w*.95,by+a*.1]); tinta(.024); for(let i=-2;i<=2;i++){ G([fx+i*.085,by+a*.85],[fx+i*.085,by,fx+i*.09,by-a*.5]); tinta(.022); }
    const q=1+Math.sin(t*9)*.12, X=.4*dir+fx, Y=.36; for(const [sx,sy] of [[1,1],[1,-1],[-1,1],[-1,-1]]){ G([X+sx*.1*q,Y+sy*.03*q],[X+sx*.03*q,Y+sy*.03*q,X+sx*.03*q,Y+sy*.1*q]); trazo(.032,'#a01410'); } }
  else if(C==='burla'){ for(const s of [-1,1]){ const x=s*.215+fx, y=.05; ojo(x,y,.13,.13,.045*dir,-.03,.055); g.save(); elip(x,y,.145,.145); g.clip(); g.fillStyle=F.piel; g.fillRect(x-.2,y+(parp?-.12:.015),.4,.3); g.restore(); G([x-.14,y+.015],[x,y+.035,x+.14,y+.015]); tinta(.045);
      const alta=s===dir?.12:0; G([x-.13,.25+alta-(s*dir>0?0:-.02)],[x,.34+alta*1.2,x+.13,.24+alta]); trazo(.062); }
    const a=h*.1; G([fx-.16*dir,by-.02],[fx+.06*dir,by-.1-a,fx+.26*dir,by+.1]); if(a>.02){ G([fx-.16*dir,by-.02],[fx+.04*dir,by-.14-a*1.6,fx+.26*dir,by+.1],[fx+.06*dir,by-.03,fx-.16*dir,by-.02]); g.closePath(); g.fillStyle='#5a1410'; g.fill(); } tinta(.048); G([fx+.22*dir,by+.13],[fx+.29*dir,by+.12,fx+.31*dir,by+.06]); tinta(.034); }
  else if(C==='risa'){ for(const s of [-1,1]){ const x=s*.22+fx; G([x-.13,.02],[x,.21,x+.13,.02]); tinta(.06); G([x-.11,.33],[x,.41,x+.11,.33]); trazo(.05); const b=(t*1.6+s*.3)%1; elip(x+s*(.17+b*.1),.02-b*.12,.035,.05); g.fillStyle='#8ad0f0'; g.fill(); tinta(.022); }
    const a=.17+Math.abs(Math.sin(t*11))*.05+h*.05; G([fx-.27,by+.08],[fx,by+.12,fx+.27,by+.08],[fx+.24,by-a*1.35,fx,by-a*1.35],[fx-.24,by-a*1.35,fx-.27,by+.08]); g.closePath(); g.fillStyle='#5a1410'; g.fill(); g.save(); g.clip(); g.fillStyle='#fffaf0'; g.fillRect(fx-.3,by+.03,.6,.1); elip(fx,by-a*1.2,.17,.1); g.fillStyle='#e0605a'; g.fill(); g.restore(); G([fx-.27,by+.08],[fx,by+.12,fx+.27,by+.08],[fx+.24,by-a*1.35,fx,by-a*1.35],[fx-.24,by-a*1.35,fx-.27,by+.08]); g.closePath(); tinta(.045); }
  else if(C==='triste'){ for(const s of [-1,1]){ const x=s*.215+fx, y=.03; if(parp){ G([x-.1,y],[x,y-.05,x+.1,y]); tinta(.05); } else { elip(x,y,.105,.13); g.fillStyle=NEG; g.fill(); elip(x+.03,y+.05,.036,.042); g.fillStyle='#fff'; g.fill(); elip(x-.03,y-.05,.024,.026); g.fill(); G([x-.09,y-.1],[x,y-.15,x+.09,y-.1]); trazo(.04,'#8ad0f0'); }
      G([x-s*.13,.33],[x,.31,x+s*.15,.19]); trazo(.06); }
    const b=(t*.55)%1, x=.24*dir+fx; elip(x,-.12-b*.3,.042,.06); g.globalAlpha=1-b*.7; g.fillStyle='#8ad0f0'; g.fill(); tinta(.024); g.globalAlpha=1;
    const a=h*.09; G([fx-.15,by-.07],[fx,by+.1,fx+.15,by-.07]); if(a>.02){ G([fx-.15,by-.07],[fx,by+.1,fx+.15,by-.07],[fx,by-.07-a,fx-.15,by-.07]); g.closePath(); g.fillStyle='#5a1410'; g.fill(); } tinta(.048); }
  else if(C==='grito'){ // cara de portada: ojos saltones y boca abierta de par en par
    for(const s of [-1,1]){ const x=s*.265+fx, y=.16; ojo(x,y,.245,.27,.02*dir,-.02,.07); if(o.gafas){ elip(x,y,.27,.295); trazo(.05,'#5a3416'); } G([x-s*.2,.56],[x,.66,x+s*.22,.5]); trazo(.075); }
    const w=.3, a=.36, y=by-.12; const boca=()=>{ G([fx-w*.7,y+a*.62],[fx,y+a*.9,fx+w*.7,y+a*.62],[fx+w*1.25,y-a*.2,fx+w*.8,y-a],[fx,y-a*1.35,fx-w*.8,y-a],[fx-w*1.25,y-a*.2,fx-w*.7,y+a*.62]); g.closePath(); };
    boca(); g.fillStyle='#4a0e0c'; g.fill(); g.save(); boca(); g.clip(); elip(fx,y-a*.85,w*.75,a*.55); g.fillStyle='#ee5a5e'; g.fill(); tinta(.03); g.fillStyle='#fffaf0'; g.fillRect(fx-w,y+a*.42,w*2,a*.36); G([fx-w,y+a*.42],[fx+w,y+a*.42]); tinta(.03); g.restore(); boca(); tinta(.06);
    for(const [X,Y] of [[.6,.42],[-.6,.36],[.66,.1]]){ elip(X+fx,Y,.05,.085,X>0?-.5:.5); g.fillStyle='#8ad0f0'; g.fill(); tinta(.028); } }
  else if(C==='miedo'){ const z=Math.sin(t*38)*.008; for(const s of [-1,1]){ const x=s*.225+fx+z; ojo(x,.06,.165,.21,mira+z,0,.032); G([x-s*.12,.4],[x,.42,x+s*.14,.33]); trazo(.05); }
    const n=6, w=.24, a=.06+h*.05; g.beginPath(); for(let i=0;i<=n;i++) g[i?'lineTo':'moveTo'](fx-w+2*w*i/n+z,by+a+(i%2?.03:-.02)); for(let i=n;i>=0;i--) g.lineTo(fx-w+2*w*i/n+z,by-a+(i%2?.03:-.02)); g.closePath(); g.fillStyle='#fffaf0'; g.fill(); tinta(.038); G([fx-w,by],[fx,by+.02,fx+w,by]); tinta(.022);
    for(const [X,Y] of [[.42,.3],[-.4,.38]]){ const b=(t*.8+X)%1; elip(X+fx,Y-Math.abs(b)*.12,.035,.055); g.fillStyle='#8ad0f0'; g.fill(); tinta(.022); } }
}
const NUEVAS=['enojo','burla','risa','triste','miedo','grito'];
function dibuja(g,o,e){
  g.setTransform(1,0,0,1,0,0); g.clearRect(0,0,CW,CH); g.setTransform(S,0,0,-S,OX,OY); g.lineJoin=g.lineCap='round';
  const T=o.traje||'uniforme', dir=Math.sin(e.ry)<-.05?-1:1, giro=Math.max(-1,Math.min(1,Math.sin(e.ry)*1.5)), esp=Math.cos(e.ry)<-.25, ropa=o.ropa||'#6a4a2a', r2=o.ropa2||'#b0281e';
  const pc=o.piel||'#f6c79c', piel=mez(pc,'#fff2d8',hex(pc)[1]>185?.42:.1), SOs=o.sombrero, larga=o.falda||T==='toga', desnuda=['tunica','armadura','toalla'].includes(T);
  const res=Math.sin(e.t*2.6)*.012, G=(...p)=>{ g.beginPath(); p.forEach((q,i)=>i?(q.length===2?g.lineTo(...q):q.length===4?g.quadraticCurveTo(...q):g.bezierCurveTo(...q)):g.moveTo(...q)); };
  const tinta=(w=.062)=>{ g.lineWidth=w; g.strokeStyle=NEG; g.stroke(); };
  const grad=(c,x0,x1,y0,y1)=>{ const l=g.createLinearGradient(x0,y1,x1,y0); l.addColorStop(0,cla(c,.24)); l.addColorStop(.4,c); l.addColorStop(1,osc(c,.42)); return l; };
  // línea con peso (medido en la referencia: 2,3 % de la cabeza en el lado de la luz, 7,5 % en la sombra): una copia negra desplazada abajo a la derecha
  const peso=(k,f)=>{ g.shadowColor=NEG; g.shadowBlur=0; g.shadowOffsetX=g.shadowOffsetY=k*S; f(); g.shadowColor='transparent'; g.shadowOffsetX=g.shadowOffsetY=0; };
  const pinta=(c,x0=-.5,x1=.5,y0=.7,y1=1.9,w=.062)=>{ g.fillStyle=grad(c,x0,x1,y0,y1); g.lineWidth=w*.72; g.strokeStyle=NEG; peso(w*.5,()=>g.stroke()); g.fill(); g.stroke(); };
  const elip=(x,y,a,b,r=0)=>{ g.beginPath(); g.ellipse(x,y,a,b,r,0,2*PI); };
  const caja=(x,y,w,h,c,lw=.04)=>{ g.beginPath(); g.roundRect(x,y,w,h,.03); g.fillStyle=c; g.fill(); tinta(lw); };
  // miembro de dos huesos: de A a B con codo hacia fuera
  const miembro=(ax,ay,bx,by,L,lado,w,col)=>{ const dx=bx-ax, dy=by-ay, d=Math.min(Math.hypot(dx,dy),L*.995), h=Math.sqrt(Math.max(0,L*L/4-d*d/4)), n=Math.hypot(dx,dy)||1, mx=ax+dx/2-dy/n*h*lado, my=ay+dy/2+dx/n*h*lado;
    G([ax,ay],[mx,my],[bx,by]); g.lineWidth=w; g.strokeStyle=NEG; g.stroke(); if(col){ g.lineWidth=w-.075; g.strokeStyle=col; g.stroke(); } };
  const claro=c=>{ const h=hex(c); return h[0]*.3+h[1]*.59+h[2]*.11>150; };
  const raya=(w,c,...q)=>{ G(...q); g.lineWidth=w; g.strokeStyle=c; g.stroke(); };
  // pelo con mechones: líneas oscuras que siguen la caída y un brillo
  const mecha=(c,L)=>{ for(const [q,k] of L) raya(k?.03:.026,k?cla(c,claro(c)?.55:.34):osc(c,claro(c)?.3:.5),...q); };
  const punt=(c,...q)=>{ g.setLineDash([.045,.04]); raya(.018,c,...q); g.setLineDash([]); };
  const y0=e.bote||0; g.translate(0,y0);
  // ---- capa, melena y mochila detrás ----
  if(o.capa){ G([-.34,1.82],[-.62,1.2,-.74+Math.sin(e.t*2)*.05,.22],[0,.1,.74+Math.sin(e.t*2+.6)*.05,.22],[.62,1.2,.34,1.82]); g.closePath(); pinta(o.capa,-.7,.7,.2,1.8); }
  if(T==='traje_espacial'){ g.beginPath(); g.roundRect(-.55,.95,1.1,1,.12); pinta('#cfd6dc'); }
  // ---- piernas ----
  if(!larga){ const paso=(a)=>Math.sin(a)*.62, cL=T==='traje_espacial'?'#e8edf2':null; for(const [s,a] of [[-1,e.pL],[1,e.pR]]){ const fx=s*.24+dir*paso(a)+(Math.abs(a)<.01?s*.03:0), fy=.09+Math.max(0,Math.sin(e.t*8+s))*Math.min(.12,Math.abs(a)*.2);
      miembro(s*.19,.88,fx,fy,.86,dir*(s*dir>0?1:.6),cL?.24:.085,cL||(desnuda?null:null)); G([fx-.05*dir,fy+.03],[fx+.2*dir,fy+.05,fx+.21*dir,fy-.05],[fx-.07*dir,fy-.05]); g.closePath(); g.fillStyle=desnuda?'#6a3e1e':NEG; g.fill(); tinta(.05); } }
  else for(const s of [-1,1]){ elip(s*.2+(e.pL*s)*.2,.06,.15,.07); g.fillStyle=NEG; g.fill(); }
  // ---- inclinación: el cuerpo se vence desde la cadera, los pies quedan plantados ----
  if(e.inc){ const b=larga?.12:.86; g.transform(1,0,e.inc,1,-e.inc*b,0); }
  // ---- cuerpo ----
  const hombro=1.66+res, ancho=T==='traje_espacial'?.12:0;
  const tronco=()=>{ G([-.29-ancho,1.8+res],[-.43-ancho,1.78+res,-.45-ancho,1.55],[-.54-ancho,1.15,-.46-ancho,.92],[-.42,.8,-.24,.79],[0,.76,.24,.79],[.42,.8,.46+ancho,.92],[.54+ancho,1.15,.45+ancho,1.55],[.43+ancho,1.78+res,.29+ancho,1.8+res],[0,1.88+res,-.29-ancho,1.8+res]); g.closePath(); };
  if(larga){ G([-.3,1.8+res],[-.45,1.76,-.46,1.5],[-.6,.8,-.72,.14],[0,.02,.72,.14],[.6,.8,.46,1.5],[.45,1.76,.3,1.8+res],[0,1.88,-.3,1.8+res]); g.closePath(); pinta(ropa,-.6,.6,.1,1.9);
    g.save(); g.clip(); g.strokeStyle=osc(ropa,.38); g.lineWidth=.03; for(const x of [-.34,-.08,.2,.42]){ G([x*.7,1.1],[x,.6,x*1.15,.1]); g.stroke(); }
    if(T==='toga'){ G([-.5,1.9],[-.2,1.3,.62,.95],[.66,1.2],[-.02,1.5,-.24,1.95]); g.closePath(); g.fillStyle=r2; g.fill(); tinta(.045); } else { G([-.62,1.08],[0,.98,.62,1.08],[.62,.97],[0,.87,-.62,.97]); g.closePath(); g.fillStyle=o.capa?'#e8c040':r2; g.fill(); tinta(.035);
      const q=o.semilla%3, cl=cla(ropa,.42), os=osc(ropa,.45); G([-.8,.34],[0,.2,.8,.34],[.8,-.1],[-.8,-.1]); g.closePath(); g.fillStyle=o.capa?'#e8c040':q===1?cl:os; g.fill(); tinta(.03); punt(q===1||o.capa?osc(ropa,.3):cl,[-.7,.26],[0,.12,.7,.26]);
      if(q===0&&!o.barba) for(let i=0;i<16;i++){ elip(-.5+(i%4)*.32+(i>>2)%2*.16,.44+(i>>2)*.15,.024,.024); g.fillStyle=cl; g.fill(); }
      for(const [x,a] of [[-.3,.1],[.02,.14],[.3,.1]]) raya(.026,os,[x,.96],[x*1.1,.9-a,x*1.25,.8-a]); raya(.024,os,[-.34,1.2],[-.2,1.16,-.14,1.1]); raya(.024,os,[.36,1.24],[.24,1.18,.2,1.1]);
      if(!esp){ const cx=giro*.12; if(o.barba||SOs==='capucha'){ raya(.03,os,[cx,1.7],[cx,1.1]); for(let i=0;i<3;i++){ elip(cx,1.56-i*.15,.026,.026); g.fillStyle=cl; g.fill(); tinta(.014); } } else { G([cx-.26,1.92],[cx-.16,1.62,cx,1.58],[cx+.16,1.62,cx+.26,1.92]); g.closePath(); g.fillStyle=piel; g.fill(); raya(.085,NEG,[cx-.26,1.9],[cx-.16,1.61,cx,1.57],[cx+.16,1.61,cx+.26,1.9]); raya(.045,o.capa?'#e8c040':'#fbf3e0',[cx-.26,1.9],[cx-.16,1.61,cx,1.57],[cx+.16,1.61,cx+.26,1.9]); } } } g.restore(); }
  else { if(['tunica','armadura','toalla','casaca','bata'].includes(T)){ const b=T==='bata'?.36:T==='casaca'?.42:.5, c=T==='toalla'?'#f4f8fc':ropa; G([-.44,1.1],[-.66,b],[0,b-.09,.66,b],[.44,1.1]); g.closePath(); pinta(c,-.6,.6,b,1.1); if(T==='armadura') for(let i=-2;i<=2;i++){ G([i*.18,.9],[i*.24,b]); tinta(.035); } if(T==='tunica'){ raya(.1,NEG,[-.61,b+.09],[0,b+.01,.61,b+.09]); raya(.05,r2,[-.61,b+.09],[0,b+.01,.61,b+.09]); for(const x of [-.3,.06,.32]) raya(.022,osc(ropa,.45),[x,.84],[x*1.15,b+.2]); } if(T==='casaca'||T==='bata'){ G([0,1],[0,b]); tinta(.04); } }
    tronco(); pinta(T==='toalla'?piel:T==='armadura'?'#aab2ba':ropa,-.5,.5,.75,1.9);
    if(!esp){ g.save(); tronco(); g.clip(); const cx=giro*.12, camisa=o.cuello||'#f6ecd4';
      if(['uniforme','chaleco','civil','casaca','bata'].includes(T)){ const am=T==='casaca'?.2:T==='chaleco'?.17:.13, ba=T==='casaca'?.8:1.24; G([cx-am,1.95],[cx-am*.8,1.6],[cx,ba],[cx+am*.8,1.6],[cx+am,1.95]); g.closePath(); g.fillStyle=camisa; g.fill(); tinta(.036);
        if(T!=='civil'&&T!=='casaca'){ G([cx-.05,1.72],[cx+.05,1.72],[cx+.045,1.5],[cx,1.38],[cx-.045,1.5]); g.closePath(); g.fillStyle=r2; g.fill(); tinta(.028); } }
      if(T==='civil') for(const s of [-1,1]){ G([cx+s*.25,1.9],[cx+s*.29,.8]); g.lineWidth=.1; g.strokeStyle=NEG; g.stroke(); g.lineWidth=.05; g.strokeStyle='#7a4a26'; g.stroke(); }
      if(T==='armadura') for(let i=0;i<4;i++){ G([-.6,1.62-i*.17],[0,1.52-i*.17,.6,1.62-i*.17]); tinta(.035); }
      if(T==='toalla'){ G([cx-.2,1.5],[cx-.1,1.44,cx-.02,1.5]); tinta(.025); G([cx+.2,1.5],[cx+.1,1.44,cx+.02,1.5]); tinta(.025); }
      if(T==='traje_espacial'){ caja(cx-.2,1.18,.4,.28,'#c2cad2'); ['#e03030','#30a0ff','#ffd23a'].forEach((c,i)=>{ elip(cx-.11+i*.11,1.32,.035,.035); g.fillStyle=c; g.fill(); }); }
      if(['uniforme','casaca','bata'].includes(T)) for(let i=0;i<3;i++){ const q=T==='uniforme'?0:.24; for(const s of q?[-1,1]:[1]){ elip(cx+s*q,1.18-i*.12+(q?.2:0),.03,.03); g.fillStyle='#ffc93a'; g.fill(); } }
      const os=osc(ropa,.5), cl=cla(ropa,.38), bolsi=(x,y,w=.17,h=.15)=>{ g.beginPath(); g.roundRect(x-w/2,y-h,w,h,.025); g.fillStyle=osc(ropa,.12); g.fill(); g.lineWidth=.026; g.strokeStyle=os; g.stroke(); G([x-w/2-.01,y+.01],[x,y-.02,x+w/2+.01,y+.01],[x+w/2,y-.05],[x,y-.085],[x-w/2,y-.05]); g.closePath(); g.fillStyle=cl; g.fill(); g.lineWidth=.022; g.strokeStyle=os; g.stroke(); };
      const sola=(w,y,b,c)=>{ for(const s of [-1,1]){ G([cx+s*w,1.96],[cx+s*(w+.13),1.68],[cx+s*(w+.05),1.62],[cx+s*(w+.07),1.57],[cx+s*.015,b],[cx+s*w*.8,y]); g.closePath(); g.fillStyle=c; g.fill(); g.lineWidth=.03; g.strokeStyle=NEG; g.stroke(); } };
      if(T==='uniforme'){ for(const s of [-1,1]) bolsi(cx+s*.25,1.42); if(o.semilla%2){ raya(.1,NEG,[cx-.44,1.72],[cx+.44,.98]); raya(.055,'#7a4a26',[cx-.44,1.72],[cx+.44,.98]); } for(const s of [-1,1]){ G([s*.3,1.86],[s*.52,1.8],[s*.5,1.7],[s*.28,1.77]); g.closePath(); g.fillStyle=cl; g.fill(); tinta(.026); } }
      if(T==='chaleco'){ sola(.17,1.6,1.22,cla(ropa,.16)); G([cx+.19,1.44],[cx+.27,1.47],[cx+.33,1.42],[cx+.32,1.36],[cx+.19,1.38]); g.closePath(); g.fillStyle='#fbf3e0'; g.fill(); g.lineWidth=.02; g.strokeStyle=os; g.stroke(); raya(.028,'#ffd04a',[cx+.02,1.12],[cx+.12,1.0,cx+.25,1.1]); for(let i=0;i<2;i++){ elip(cx,1.14-i*.11,.026,.026); g.fillStyle=cl; g.fill(); tinta(.014); } }
      if(T==='casaca'){ sola(.22,1.5,.84,cla(ropa,.2)); for(const s of [-1,1]){ raya(.03,'#ffcf4a',[cx+s*.3,1.66],[cx+s*.06,.9]); G([s*.3,1.88],[s*.56,1.82],[s*.56,1.68],[s*.29,1.77]); g.closePath(); g.fillStyle='#ffc93a'; g.fill(); tinta(.03); } }
      if(T==='bata'){ sola(.14,1.6,1.16,cla(ropa,.3)); bolsi(cx+.27,1.34); raya(.035,'#d8402f',[cx+.24,1.33],[cx+.24,1.43]); raya(.035,'#2a70d0',[cx+.3,1.33],[cx+.3,1.41]); raya(.024,os,[cx,1.16],[cx,.7]); }
      if(T==='civil'){ for(const s of [-1,1]){ G([cx+s*.02,1.68],[cx+s*.11,1.58],[cx+s*.21,1.74],[cx+s*.15,1.9]); g.closePath(); g.fillStyle=camisa; g.fill(); tinta(.03); } for(let i=0;i<2;i++){ elip(cx,1.2-i*.12,.022,.022); g.fillStyle=cl; g.fill(); g.lineWidth=.014; g.strokeStyle=os; g.stroke(); } if(o.semilla%2){ bolsi(cx+.16,1.4,.15,.13); } if(o.semilla%4===1){ g.beginPath(); g.rect(cx-.2,1.0,.14,.14); g.fillStyle=cla(ropa,.45); g.fill(); punt(NEG,[cx-.215,.985],[cx-.045,.985],[cx-.045,1.155],[cx-.215,1.155],[cx-.215,.985]); } }
      if(T==='tunica'){ G([cx-.24,1.94],[cx-.1,1.66],[cx,1.5],[cx+.1,1.66],[cx+.24,1.94]); g.closePath(); g.fillStyle=piel; g.fill(); raya(.1,NEG,[cx-.25,1.92],[cx-.1,1.65],[cx,1.49],[cx+.1,1.65],[cx+.25,1.92]); raya(.058,r2,[cx-.25,1.92],[cx-.1,1.65],[cx,1.49],[cx+.1,1.65],[cx+.25,1.92]); punt(cl,[-.5,1.16],[0,1.06,.5,1.16]); }
      if(T==='armadura'){ for(const s of [-1,1]){ G([s*.24,1.9],[s*.56,1.86],[s*.6,1.58],[s*.3,1.62]); g.closePath(); g.fillStyle='#c6ccd2'; g.fill(); tinta(.035); elip(s*.44,1.75,.025,.025); g.fillStyle=NEG; g.fill(); } for(let i=0;i<4;i++) for(const s of [-1,1]){ elip(s*.34,1.47-i*.165,.018,.018); g.fillStyle=NEG; g.fill(); } }
      if(!['toalla','traje_espacial','armadura'].includes(T)) for(const [x,y,d] of [[-.38,1.1,1],[.4,1.16,-1],[.36,1.04,-1]]) raya(.022,os,[x,y],[x+d*.07,y-.01,x+d*.12,y+.05]);
      // luz de borde
      g.globalAlpha=.55; g.strokeStyle='#ffd58a'; g.lineWidth=.035; G([-.4-ancho,1.6],[-.49-ancho,1.15,-.42-ancho,.94]); g.stroke(); g.globalAlpha=1; g.restore(); }
    if(!['casaca','bata','toalla','traje_espacial'].includes(T)){ G([-.475,.99],[0,.91,.475,.99],[.465,.87],[0,.79,-.465,.87]); g.closePath(); g.fillStyle=desnuda?r2:'#2a180c'; g.fill(); tinta(.03); if(!esp&&!desnuda) caja(giro*.12-.075,.82,.15,.15,'#ffc21e',.03); } }
  if(o.bufanda){ G([-.34,1.86],[0,1.62,.34,1.86],[.36,1.72],[0,1.5,-.36,1.72]); g.closePath(); pinta('#ffc61a',-.4,.4,1.5,1.9,.05); G([.1,1.66],[.26,1.65],[.32+Math.sin(e.t*3)*.05,1.16],[.13+Math.sin(e.t*3)*.05,1.13]); g.closePath(); pinta('#ffc61a',0,.4,1.1,1.7,.05); }
  // ---- cabeza ----
  const R=o.nino?.68:.63, [VC,VO]=vista(e.t+o.semilla*.37,o.semilla), hx=giro*.05+Math.sin(e.cy)*.04+VC*.03, hy=2.3+res*2, fx=giro*.2+Math.sin(e.cy)*.08+VC*.085, oj=(VO-VC)*.05;
  g.save(); g.translate(hx,hy); g.rotate((e.cz||0)*.8+Math.sin(e.t*1.4)*.025);
  const cp=o.pelo||'#4a2e18', SO=SOs, ho=o.color;
  if(o.largo&&o.calvo){ for(const s of [-1,1]){ G([s*.5,.16],[s*.74,.0,s*.7,-.3],[s*.78,-.5,s*.66,-.62],[s*.6,-.56,s*.56,-.66],[s*.44,-.62,s*.3,-.4]); g.closePath(); pinta(cp,-.6,.6,-.8,.4); } }
  else if(o.largo){ G([-.6,.2],[-.9,-.3,-.7,-.94],[-.6,-.84],[-.5,-.96],[-.42,-.84],[-.3,-.9],[-.34,-.62,-.2,-.52],[.2,-.52],[.34,-.62,.3,-.9],[.42,-.84],[.5,-.96],[.6,-.84],[.7,-.94],[.9,-.3,.6,.2]); g.closePath(); pinta(cp,-.6,.6,-.95,.4);
    mecha(cp,[[[[-.67,-.05],[-.76,-.4,-.62,-.76]],1],[[[-.58,-.34],[-.62,-.6,-.52,-.84]]],[[[-.46,-.5],[-.46,-.66,-.38,-.8]]],[[[.67,-.05],[.76,-.4,.62,-.76]]],[[[.58,-.34],[.62,-.6,.52,-.84]],1],[[[.46,-.5],[.46,-.66,.38,-.8]]]]); }
  if(o.mono){ elip(-fx*.6,R*1.02,.24,.22); pinta(cp,-.2,.2,.5,.9); }
  if(SO==='capucha'){ elip(0,-.02,R*1.17,R*1.17); pinta(ropa,-.7,.7,-.7,.7); }
  elip(0,0,R,R*.98); { const l=g.createRadialGradient(-.18,.2,.1,0,0,R*1.1); l.addColorStop(0,cla(piel,.35)); l.addColorStop(.65,piel); l.addColorStop(1,osc(piel,.3)); g.fillStyle=esp&&!o.calvo?cp:l; peso(.04,()=>tinta(.044)); g.fill(); tinta(.044); }
  g.save(); elip(0,0,R,R*.98); g.clip();
  if(!esp){
    if(e.cara==='enojo'||e.cara==='miedo'){ const l=g.createLinearGradient(0,R,0,-R*.7), c=e.cara==='enojo'?'226,40,24':'96,140,220'; l.addColorStop(0,`rgba(${c},.85)`); l.addColorStop(.55,`rgba(${c},.45)`); l.addColorStop(1,`rgba(${c},0)`); g.fillStyle=l; g.fillRect(-R,-R,2*R,2*R); }
    if(!o.calvo&&SO!=='capucha'){ G([-.8,.12],[-.62+fx,.16,-.5+fx*.6,.34],[-.2+fx,.5,.1+fx,.36],[.34+fx,.44,.5+fx*.6,.3],[.62,.12,.8,.12],[.8,.9],[-.8,.9]); g.closePath(); g.fillStyle=cp; g.fill(); tinta(.045); if(!SO){ mecha(cp,[[[[-.44+fx*.8,.4],[-.3+fx,.58,.0,.62]]],[[[-.3+fx,.46],[-.1+fx,.6,.16,.6]],1],[[[.46+fx*.7,.38],[.34+fx,.56,.1,.62]]]]); } if(o.flequillo){ for(let i=-2;i<=2;i++){ G([i*.2+fx-.1,.5],[i*.2+fx-.02,.26,i*.2+fx+.1,.5]); g.fillStyle=cp; g.fill(); tinta(.035); } } }
    else if(o.calvo) for(const s of [-1,1]){ elip(s*(R-.02),.0,.1,.24); g.fillStyle=cp; g.fill(); tinta(.04); }
    g.globalAlpha=.3; for(const s of [-1,1]){ elip(s*.36+fx,-.17,.11,.07); g.fillStyle='#e07a4a'; g.fill(); } g.globalAlpha=1;
    const vj=o.barba?claro(o.barba):o.calvo; if(vj){ for(const y of [.4,.47]) raya(.02,osc(piel,.42),[fx-.16,y],[fx,y+.04,fx+.16,y]); for(const s of [-1,1]) raya(.02,osc(piel,.42),[fx+s*.38,.06],[fx+s*.45,.09]); }
    if(o.sucio||(T==='civil'&&o.gorra&&o.semilla%2)) for(const [x,y,a,b,q] of [[-.34,-.16,.13,.08,.4],[.3,-.3,.15,.07,-.3],[.34,.24,.07,.05,0]]){ elip(x+fx,y,a,b,q); g.fillStyle='rgba(92,58,30,.34)'; g.fill(); }
    if(!o.barba&&!vj&&o.semilla%5===2) for(const s of [-1,1]) for(const [x,y] of [[.3,-.1],[.37,-.14],[.34,-.05]]){ elip(s*x+fx,y,.014,.014); g.fillStyle=osc(piel,.4); g.fill(); }
    if(o.barba){ g.restore(); const c=o.barba, l=(T==='casaca'||T==='civil')?.86:1.02, m=Math.sin(e.t*2.2)*.012, f=fx*.8; const B=()=>{ G([-.63,.1],[-.72,-.22,-.58,-.5],[-.62,-.6],[-.44,-.66],[-.42,-.8*l+m],[-.24,-.78*l],[-.14+f*.4,-.98*l+m],[.02+f*.4,-.82*l],[.14+f*.4,-.96*l+m],[.25,-.77*l],[.42,-.8*l+m],[.45,-.65],[.62,-.6],[.58,-.5],[.72,-.22,.63,.1],[.52+f,.02,.46+f,-.2],[.34+f,-.42,f,-.41],[-.34+f,-.42,-.46+f,-.2],[-.52+f,.02,-.63,.1]); g.closePath(); };
      B(); pinta(c,-.6,.6,-.95,.1,.056); g.save(); B(); g.clip(); mecha(c,[[[[-.52,-.18],[-.56,-.4,-.5,-.6]],1],[[[-.38,-.4],[-.38,-.6,-.32,-.74]]],[[[-.16,-.48],[-.16,-.7,-.12,-.9]],1],[[[.02,-.5],[.03,-.66,.02,-.8]]],[[[.2,-.48],[.2,-.66,.24,-.76]]],[[[.38,-.38],[.42,-.55,.38,-.7]]],[[[.53,-.2],[.56,-.4,.52,-.56]]]]); g.restore(); g.save(); g.beginPath(); g.ellipse(0,0,R-.02,R*.96,0,0,2*PI); g.rect(-.5,-.9,1,.7); g.clip(); }
    // antifaz de terciopelo: cubre frente y mejillas, con dos huecos, ribete claro y costura; la barbilla queda a la vista
    if(o.mascara){ const A=(k=1)=>{ G([-.74,.5],[fx,.66,.74,.5],[.74,-.08],[.5+fx*.6,-.3*k,.16+fx,-.16],[fx,-.05,-.16+fx,-.16],[-.5+fx*.6,-.3*k,-.74,-.08]); g.closePath(); }; A(); const l=g.createLinearGradient(0,.5,0,-.25); l.addColorStop(0,'#3a3346'); l.addColorStop(1,'#1d1926'); g.fillStyle=l; g.fill(); g.lineWidth=.05; g.strokeStyle='#b89a5a'; g.stroke(); tinta(.018); for(const s of [-1,1]){ elip(s*.215+fx+oj,.05,.15,.15); g.fillStyle=piel; g.fill(); g.lineWidth=.035; g.strokeStyle='#b89a5a'; g.stroke(); } }
    // ojos, cejas y boca según la expresión
    const C=e.cara, pz=(e.t+o.semilla*.73)%2.8, parp=pz<.067||(o.semilla%3===0&&pz>.2&&pz<.267), sus=C==='sorpresa'||C==='alarma', NV=NUEVAS.includes(C);
    if(!NV) for(const s of [-1,1]){ const x=s*.215+fx+(sus?0:oj), y=.05; if(parp){ G([x-.09,y],[x,y-.04,x+.09,y]); tinta(.045); } else if(C==='alivio'&&o.semilla%2===0){ G([x-.1,y-.02],[x,y+.12,x+.1,y-.02]); tinta(.05); }
      else { const h=sus?.17:.125, w=sus?.125:.082; if(sus){ elip(x,y,w,h); g.fillStyle='#fffaf0'; g.fill(); tinta(.036); elip(x+giro*.03+oj,y,.055,.075); g.fillStyle=NEG; g.fill(); } else { elip(x,y,w,h); g.fillStyle=NEG; g.fill(); } elip(x+.025,y+.045,.024,.03); g.fillStyle='#fff'; g.fill();
        if(C==='duda'){ g.beginPath(); g.rect(x-.14,y+.03,.28,.2); g.fillStyle=piel; g.fill(); G([x-.12,y+.035],[x+.12,y+.035]); tinta(.04); } }
      const by=.27+(sus?.07:0), inc=C==='alarma'?-.06:C==='duda'?(s>0?.07:-.03):C==='alivio'?-.02:.0; G([x-s*.11,by-inc*-1*1],[x,by+.05,x+s*.11,by+inc]); g.lineWidth=.055; g.strokeStyle=o.barba?osc(o.barba,.35):osc(cp,.3); g.stroke();
      if(o.barba||o.calvo){ G([x-.08,y-.17],[x,y-.21,x+.08,y-.17]); g.globalAlpha=.5; tinta(.02); g.globalAlpha=1; } }
    if(o.falda&&o.flequillo&&!NV){ for(const s of [-1,1]) for(const d of [0,1]) raya(.026,NEG,[s*(.28+d*.012)+fx+(sus?0:oj),.12-d*.06],[s*(.37+d*.01)+fx+(sus?0:oj),.17-d*.075]); }
    const by=-.27, h=e.habla||0; G([fx-.02,-.03],[fx+.05*dir,-.1],[fx-.02,-.11]); g.globalAlpha=.65; tinta(.028); g.globalAlpha=1;
    const bg=o.bigote||(o.barba&&C!=='grito'&&C!=='risa'?o.barba:''); if(bg){ for(const s of [-1,1]){ G([fx,by+.12],[fx+s*.2,by+.16,fx+s*.34,by+.02],[fx+s*.16,by+.01,fx,by+.05]); g.closePath(); g.fillStyle=bg; g.fill(); tinta(.03); raya(.018,cla(bg,claro(bg)?.5:.35),[fx+s*.05,by+.1],[fx+s*.18,by+.12,fx+s*.27,by+.05]); } }
    const my=by-(bg?.05:0);
    if(NV) gesticula(C,g,o,e,{G,elip,tinta,fx,dir,giro,parp,cp,piel,oj,by:my-.02});
    else if(h>.12||sus){ const a=sus&&h<=.12?.1:.05+h*.12; elip(fx,my,.1+h*.03,a); g.fillStyle='#5a1410'; g.fill(); g.save(); g.clip(); elip(fx,my-a*.8,.09,a*.6); g.fillStyle='#e0605a'; g.fill(); if(h>.3){ g.fillStyle='#fff8ea'; g.fillRect(fx-.1,my+a*.5,.2,a*.5); } g.restore(); elip(fx,my,.1+h*.03,a); tinta(.036); }
    else if(C==='duda'||o.mascara){ G([fx-.12,my-.03],[fx,my+.05,fx+.12,my-.02]); tinta(.045); } else if(C==='alivio'){ G([fx-.17,my+.05],[fx,my-.14,fx+.17,my+.05]); g.closePath(); g.fillStyle='#fff8ea'; g.fill(); tinta(.042); } else { G([fx-.12,my+.01],[fx,my-.06,fx+.13,my+.03]); tinta(.045); }
    if(C==='alarma'){ G([fx+.44*dir,.3],[fx+.36*dir,.14,fx+.44*dir,.12],[fx+.52*dir,.14,fx+.44*dir,.3]); g.closePath(); g.fillStyle='#8ad0f0'; g.fill(); tinta(.026); }
    if(o.gafas&&C!=='grito') { for(const s of [-1,1]){ elip(s*.215+fx,.05,.185,.185); g.fillStyle='rgba(255,255,255,.22)'; g.fill(); g.lineWidth=.045; g.strokeStyle='#33200f'; g.stroke(); } G([fx-.04,.07],[fx,.1,fx+.04,.07]); g.stroke(); }
  }
  g.globalAlpha=.5; g.strokeStyle='#ffe0a0'; g.lineWidth=.04; g.beginPath(); g.arc(0,0,R-.07,PI*.72,PI*1.12); g.stroke(); g.globalAlpha=1; g.restore(); if(o.barba&&!esp){ g.beginPath(); g.ellipse(0,0,R,R*.98,0,-.16,PI+.16); tinta(.05); } else { elip(0,0,R,R*.98); tinta(.05); } if(o.falda&&o.flequillo&&!esp) for(const s of [-1,1]){ elip(s*.6,-.24,.045,.06); g.fillStyle='#ffcf3a'; g.fill(); tinta(.024); }
  // ---- sombreros ----
  const ala=(w,h,y,c)=>{ elip(fx*.4,y,w,h); pinta(c,-w,w,y-h,y+h); }, copa=(w0,w1,y,h,c)=>{ G([-w0+fx*.3,y],[-w1+fx*.3,y+h],[fx*.3,y+h+.08,w1+fx*.3,y+h],[w0+fx*.3,y],[fx*.3,y-.08,-w0+fx*.3,y]); g.closePath(); pinta(c,-w0,w0,y,y+h); }, cinta=(w,y,c)=>{ G([-w+fx*.3,y+.1],[fx*.3,y+.02,w+fx*.3,y+.1],[w+fx*.3,y],[fx*.3,y-.08,-w+fx*.3,y]); g.closePath(); g.fillStyle=c; g.fill(); tinta(.03); };
  const cupula=(c,y=.16,r=.7,alto=.62)=>{ G([-r,y],[-r*1.02,y+alto,0,y+alto],[r*1.02,y+alto,r,y],[0,y-.12,-r,y]); g.closePath(); pinta(c,-r,r,y,y+alto); };
  if(o.gorra){ const c=o.gorra; if(T==='civil'){ G([-.7,.26],[-.84,.62,-.3,.74],[.2,.84,.62,.62],[.82,.5,.7,.26],[0,.16,-.7,.26]); g.closePath(); pinta(c,-.7,.7,.2,.8); G([-.1,.76],[-.3,.5,-.32,.24]); tinta(.026); G([.2,.77],[.3,.5,.28,.24]); tinta(.026); elip(.05,.79,.05,.035); g.fillStyle=cla(c,.2); g.fill(); tinta(.024); for(const [x,y] of [[-.5,.5],[-.42,.42],[.48,.5],[.42,.4]]) raya(.018,cla(c,.35),[x,y],[x+.07,y+.05]);  G([dir*.1,.24],[dir*.6,.3,dir*.92,.13],[dir*.6,.06,dir*.06,.18]); g.closePath(); pinta(osc(c,.25),-.7,.7,.1,.4); }
    else { G([-.6,.34],[-.86,.68],[0,.96,.86,.68],[.6,.34]); g.closePath(); pinta(c,-.7,.7,.3,.9); G([-.62,.4],[0,.28,.62,.4],[.62,.24],[0,.12,-.62,.24]); g.closePath(); g.fillStyle='#a81e1e'; g.fill(); tinta(.045); if(!esp){ G([-.5+fx,.24],[fx,.04,.5+fx,.24],[fx,.18,-.5+fx,.24]); g.closePath(); g.fillStyle=NEG; g.fill(); tinta(.04); elip(fx,.52,.07,.07); g.fillStyle='#ffd23a'; g.fill(); tinta(.03); } } }
  if(SO==='copa'){ copa(.44,.5,.4,.82,'#241c1c'); raya(.045,'rgba(255,240,220,.38)',[-.32+fx*.3,.62],[-.38+fx*.3,1.1]); raya(.02,'rgba(255,240,220,.28)',[-.24+fx*.3,.62],[-.29+fx*.3,1.1]); cinta(.45,.44,'#7a1e1e'); ala(.82,.11,.38,'#241c1c'); }
  if(SO==='bombin'){ cupula(ho||'#3a2a20',.34,.56,.52); cinta(.55,.36,NEG); ala(.76,.1,.32,ho||'#3a2a20'); }
  if(SO==='paja'||SO==='explorador'){ const c=SO==='paja'?'#e4bc62':'#c29252'; copa(.46,.38,.38,.42,c); cinta(.47,.42,'#6a3416'); ala(.98,.15,.36,c); raya(.022,osc(c,.4),[-.18+fx*.3,.82],[fx*.3,.7,.16+fx*.3,.82]); punt(osc(c,.45),[-.86,.33],[0,.2,.86,.33]); if(SO==='paja'){ g.globalAlpha=.4; for(let i=-4;i<5;i++){ G([i*.2,.28],[i*.17,.44]); tinta(.016); } g.globalAlpha=1; } }
  if(SO==='corona'){ G([-.46,.42],[-.54,.92],[-.27,.68],[0,1.0],[.27,.68],[.54,.92],[.46,.42],[0,.3,-.46,.42]); g.closePath(); pinta('#ffc822',-.5,.5,.4,1); [['#d02a3a',0],['#2a70d0',-.26],['#2a9a5a',.26]].forEach(([c,x])=>{ elip(x,.52,.055,.06); g.fillStyle=c; g.fill(); tinta(.024); }); }
  if(SO==='casco'){ const c=ho||'#8a9098'; cupula(c,.34,.7,.6); raya(.05,cla(c,.5),[-.5,.5],[-.44,.74,-.22,.84]); if(T!=='civil'){ if(T==='tunica'){ raya(.13,NEG,[fx,.28],[fx,.92]); raya(.08,cla(c,.2),[fx,.28],[fx,.91]); } else { raya(.02,osc(c,.45),[.1,.9],[.2,.62,.18,.34]); } } G([-.74,.38],[0,.26,.74,.38],[.74,.26],[0,.14,-.74,.26]); g.closePath(); pinta(osc(ho||'#8a9098',.2),-.7,.7,.1,.45,.05); for(let i=-3;i<=3;i++){ elip(i*.2,.245+Math.abs(i)*.014-.01,.02,.02); g.fillStyle=NEG; g.fill(); } }
  if(SO==='cresta'){ G([-.5,.62],[-.3,1.16,.1,1.14],[.52,1.1,.6,.6],[0,.95,-.5,.62]); g.closePath(); pinta('#c8281e',-.5,.6,.6,1.2); cupula('#d8a83e',.32,.7,.52); G([-.74,.38],[0,.26,.74,.38],[.74,.26],[0,.14,-.74,.26]); g.closePath(); pinta('#a87a24',-.7,.7,.1,.45,.05); for(const s of [-1,1]){ G([s*.6,.1],[s*.68,-.3],[s*.44,-.36],[s*.5,.06]); g.closePath(); pinta('#d8a83e',-.7,.7,-.4,.1,.05); } }
  if(SO==='nemes'){ for(const s of [-1,1]){ G([s*.62,.2],[s*.9,-.72],[s*.48,-.8],[s*.52,.1]); g.closePath(); pinta('#e8b820',-.8,.8,-.8,.2); for(let i=0;i<4;i++){ G([s*.56,-.1-i*.17],[s*(.7+i*.05),-.12-i*.17]); g.lineWidth=.06; g.strokeStyle='#2a50a8'; g.stroke(); } } cupula('#e8b820',.2,.71,.56); elip(fx,.4,.07,.1); g.fillStyle='#d02a2a'; g.fill(); tinta(.03); }
  if(SO==='turbante'){ const c=ho||'#ece2cc'; elip(0,.48,.72,.36); pinta(c,-.7,.7,.2,.9); for(const q of [-.3,0,.3]){ G([-.6,.42+q*.3],[q,.8,.62,.42-q*.3]); tinta(.03); } elip(fx,.5,.07,.09); g.fillStyle='#d02a3a'; g.fill(); tinta(.03); }
  if(SO==='pirata'||SO==='tricornio'){ const c=ho||'#241c1c'; G([-.92,.34],[-.6,.92,0,.9],[.6,.92,.92,.34],[.4,.5,0,.24],[-.4,.5,-.92,.34]); g.closePath(); pinta(c,-.9,.9,.3,.9); G([-.8,.42],[-.35,.56,0,.34],[.35,.56,.8,.42]); g.lineWidth=.04; g.strokeStyle='#e8b830'; g.stroke(); if(SO==='pirata'){ elip(0,.66,.1,.1); g.fillStyle='#fff8ea'; g.fill(); tinta(.03); } }
  if(SO==='capucha'){ g.beginPath(); g.ellipse(0,-.02,R*1.08,R*1.08,0,esp?0:PI*.02,esp?2*PI:PI*.98); if(esp) pinta(ropa,-.7,.7,-.7,.7); else { G([-.7,-.05],[-.72,.74,0,.74],[.72,.74,.7,-.05],[.5,.42,fx,.42],[-.5,.42,-.7,-.05]); g.closePath(); pinta(ropa,-.7,.7,0,.8); } }
  if(SO==='capucho'){ const c=ho||'#6a7a3a'; G([-.66,.24],[-.5,.9,-.5*dir,1.12],[.4,1.02,.66,.24],[0,.12,-.66,.24]); g.closePath(); pinta(c,-.6,.6,.2,1.1); G([-.7,.34],[0,.2,.7,.34],[.7,.18],[0,.04,-.7,.18]); g.closePath(); pinta(cla(c,.3),-.7,.7,.1,.4,.05); }
  if(SO==='cofia'){ const c=ho||'#f6f0e2'; G([-.7,.06],[-.82,.78,0,.8],[.82,.78,.7,.06],[.4,.44,0,.42],[-.4,.44,-.7,.06]); g.closePath(); pinta(c,-.7,.7,0,.8); }
  if(SO==='laurel') for(let i=0;i<9;i++){ const a=PI*(.08+i*.105); elip(Math.cos(a)*.62,Math.sin(a)*.5+.08,.12,.06,a+.9); g.fillStyle='#6aa83a'; g.fill(); tinta(.03); }
  if(SO==='esfera'){ elip(0,0,.84,.84); g.fillStyle='rgba(190,225,255,.2)'; g.fill(); tinta(.06); g.lineWidth=.05; g.strokeStyle='rgba(255,255,255,.8)'; g.beginPath(); g.arc(0,0,.7,PI*.62,PI*.86); g.stroke(); }
  g.restore();
  // ---- brazos (delante) ----
  const L=.98, manga=T==='traje_espacial'?'#eef2f6':null;
  if(e.pos==='cruza'&&!manga){ for(const s of [-1,1]){ const y=1.3+s*dir*.05; G([s*.42,hombro],[s*.72,1.36],[-s*.2,y]); g.lineWidth=.085; g.strokeStyle=NEG; g.stroke(); elip(-s*.2,y,.075,.075); g.fillStyle=NEG; g.fill(); } return; }
  for(const [s,b0] of [[-1,e.bL],[1,e.bR]]){ let b=b0; if(e.pos&&s===dir){ const m=e.pos==='explica'?Math.sin(e.t*4.6)*.1:Math.sin(e.t*1.8)*.03, hx=s*.74, hy=(e.pos==='explica'?1.42:1.28)+m; if(e.pos==='mano') enMano(g,o.mano,hx,hy,s,{G,tinta,elip}); miembro(s*(.41+ancho),hombro,hx,hy,L*.86,-s,manga?.23:.085,manga); elip(hx,hy,.08,.08); g.fillStyle=NEG; g.fill(); if(e.pos==='explica') for(const q of [.5,1,1.5]){ G([hx,hy],[hx+s*Math.cos(q)*.15,hy+Math.sin(q)*.15]); tinta(.045); } continue; } const sx=s*(.41+ancho), hx2=sx+Math.sin(b.z)*L*.88+dir*(-Math.sin(b.x))*L*.86, hy2=hombro-Math.cos(b.z)*Math.cos(b.x)*L*.86, q=Math.abs(b.x)+Math.abs(b.z)<.4, tx=q&&o.semilla%3===1?s*.5:hx2+(q?s*.1:0), ty=q&&o.semilla%3===1?.98:hy2;
    miembro(sx,hombro,tx,ty,L,q?-s*1:-s*(b.z*s>1.2&&b.z*s<2?-1:1),manga?.23:.085,manga); elip(tx,ty,.075,.075); g.fillStyle=manga?'#c8d0d8':NEG; g.fill(); if(manga) tinta(.05); if(b.x<-1.2&&b.x>-1.8){ G([tx,ty],[tx+dir*.17,ty+.02]); tinta(.06); } }
}
// objeto que lleva en la mano: ayuda a saber quién es de un vistazo
function enMano(g,n,x,y,s,{G,tinta,elip}){
  const rell=(c,w=.045)=>{ g.closePath(); g.fillStyle=c; g.fill(); tinta(w); }, palo=(y0,y1,c,w=.1)=>{ for(const [q,k] of [[w,NEG],[w-.055,c]]){ G([x,y0],[x,y1]); g.lineWidth=q; g.strokeStyle=k; g.stroke(); } }, rect=(a,b,w,h,c,l=.045)=>{ g.beginPath(); g.roundRect(a,b,w,h,.03); g.fillStyle=c; g.fill(); tinta(l); };
  if(n==='baston'){ palo(.06,y+.05,'#6a3e20'); elip(x,y+.08,.09,.08); g.fillStyle='#f0c040'; g.fill(); tinta(.035); }
  if(n==='cetro'){ palo(y-.5,y+.6,'#f0c040'); elip(x,y+.7,.14,.14); g.fillStyle='#d83a4a'; g.fill(); tinta(.045); }
  if(n==='lanza'){ palo(.05,2.75,'#9a6434'); G([x,3.15],[x+.13,2.8],[x,2.68],[x-.13,2.8]); rell('#c8d2da'); }
  if(n==='fusil'){ palo(y-.75,y+1.15,'#6a747e',.09); G([x-.06,y+.35],[x+.07,y+.35],[x+.1,y-.5],[x+.16,y-.85],[x-.08,y-.85]); rell('#8a4a24'); }
  if(n==='horca'){ palo(.05,2.2,'#9a6434'); for(const d of [-.17,0,.17]){ G([x,2.15],[x+d,2.2,x+d,2.65]); tinta(.05); } }
  if(n==='pico'){ palo(y-.55,y+.75,'#9a6434'); G([x-.48,y+.52],[x,y+.98,x+.48,y+.52],[x,y+.8,x-.48,y+.52]); rell('#8a94a0'); }
  if(n==='martillo'){ palo(y-.25,y+.45,'#9a6434'); rect(x-.22,y+.4,.44,.2,'#8a94a0'); }
  if(n==='libro'){ rect(x-.2,y-.06,.42,.52,'#b83a34'); rect(x-.12,y+.18,.26,.12,'#f0d070',.025); }
  if(n==='libreta'){ rect(x-.17,y-.03,.34,.46,'#fff8e6'); for(let i=0;i<3;i++){ G([x-.1,y+.32-i*.1],[x+.1,y+.32-i*.1]); tinta(.022); } }
  if(n==='tablilla'){ rect(x-.21,y-.05,.42,.56,'#b07a44'); rect(x-.15,y,.3,.42,'#fff8ee',.025); rect(x-.08,y+.42,.16,.09,'#a8b4be',.03); }
  if(n==='frasco'){ G([x-.06,y+.55],[x-.06,y+.32],[x-.2,y],[x+.2,y],[x+.06,y+.32],[x+.06,y+.55]); rell('#e8f6fa'); G([x-.13,y+.15],[x-.19,y+.02],[x+.19,y+.02],[x+.13,y+.15]); rell('#58c088',.03); }
  if(n==='plano'){ g.save(); g.translate(x,y); g.rotate(-s*.35); g.translate(-x,-y); rect(x-.1,y-.4,.2,.95,'#8fc0e8'); elip(x,y+.55,.1,.05); g.fillStyle='#e8f4ff'; g.fill(); tinta(.035); g.restore(); }
  if(n==='bolsa'){ elip(x,y-.22,.23,.24); g.fillStyle='#c89a4a'; g.fill(); tinta(); G([x-.1,y+.02],[x+.1,y+.02]); tinta(.07); elip(x,y-.22,.1,.1); g.fillStyle='#ffd84a'; g.fill(); tinta(.03); }
  if(n==='catalejo'){ g.save(); g.translate(x,y); g.rotate(s*.35); rect(-.12,-.09,.34*s>0?.34:.34,.18,'#c8922c'); rect(s>0?.2:-.4,-.07,.28,.14,'#8a5a30'); g.restore(); }
}
function base(THREE,o){
  const G=new THREE.Group(); o.semilla=o.semilla??Math.floor(rnd((parseInt((o.ropa||'#123456').slice(1),16)%997)+(vivos.length))*60);
  const mat=new THREE.MeshBasicMaterial({transparent:true,alphaTest:.35,side:THREE.DoubleSide,fog:false,toneMapped:false}); const m=new THREE.Mesh(new THREE.PlaneGeometry(CW/S,CH/S),mat); m.castShadow=true; m.visible=false;
  const pie=new THREE.Group(); pie.add(m); m.position.y=CH/S/2-50/S; G.add(pie);
  const sb=document.createElement('canvas'); sb.width=sb.height=64; { const c=sb.getContext('2d'), r=c.createRadialGradient(32,32,4,32,32,32); r.addColorStop(0,'rgba(20,8,2,.6)'); r.addColorStop(1,'rgba(20,8,2,0)'); c.fillStyle=r; c.fillRect(0,0,64,64); }
  const so=new THREE.Mesh(new THREE.PlaneGeometry(2.1,1),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(sb),transparent:true,depthWrite:false})); so.rotation.x=-PI/2; so.position.y=.03; G.add(so);
  let ctx=null, tex=null, clave='';
  const pinta=e=>{ if(!ctx){ const cv=document.createElement('canvas'); cv.width=CW; cv.height=CH; ctx=cv.getContext('2d'); tex=new THREE.CanvasTexture(cv); tex.colorSpace=THREE.SRGBColorSpace; tex.anisotropy=4; mat.map=tex; mat.needsUpdate=true; m.visible=true; }
    e.t=Math.round(e.t*15)/15; const k=JSON.stringify(e); if(k!==clave){ clave=k; dibuja(ctx,o,e); tex.needsUpdate=true; } mat.color.set(o.tinte||tono); };
  const v={G,pie}; vivos.push(v); return {G,pinta:e=>{ v.e={...e}; pinta(e); },pie:(v.re=ry=>v.e&&pinta({...v.e,ry,inc:-(v.e.inc||0)}),pie)};
}
const eje=()=>({x:0,y:0,z:0,set(a,b,c){ this.x=a; this.y=b; this.z=c; }});
const q2=v=>Math.round(v*50)/50;
const TINTA={
 kit(THREE){ const K=MASCOTA3D.kit(THREE);
  if(!TINTA._m){ const cv=document.createElement('canvas'); cv.width=cv.height=512; const g=cv.getContext('2d'); g.fillStyle='#fff'; g.fillRect(0,0,512,512); for(let i=0;i<70;i++){ const x=rnd(i)*512,y=rnd(i*3)*512,r=30+rnd(i*7)*110; const l=g.createRadialGradient(x,y,0,x,y,r); l.addColorStop(0,i%3?'rgba(90,50,20,.16)':'rgba(255,255,255,.35)'); l.addColorStop(1,'rgba(90,50,20,0)'); g.fillStyle=l; g.fillRect(0,0,512,512); } g.strokeStyle='rgba(60,30,10,.09)'; for(let i=0;i<150;i++){ const x=rnd(i*11)*512,y=rnd(i*13)*512; g.lineWidth=1+rnd(i)*2; g.beginPath(); g.moveTo(x,y); g.lineTo(x+(rnd(i*5)-.5)*16,y+20+rnd(i*17)*90); g.stroke(); }
    TINTA._m=new THREE.CanvasTexture(cv); TINTA._m.wrapS=TINTA._m.wrapT=THREE.RepeatWrapping; TINTA._m.colorSpace=THREE.SRGBColorSpace; }
  const M=c=>{ const q=new THREE.Color(c); if(q.g>q.r*1.08&&q.g>q.b*1.08) q.lerp(new THREE.Color('#b08a4c'),window.CINE&&CINE.on?.2:.42); const H=window.MAT&&MAT.on&&(!window.EP||EP.mate!==false); if(H){ const n=MAT.clase(q); const br=n==='oro'?'#fff0b8':n==='metal'?'#c8d4e0':0, m=MAT.mat(THREE,n==='veta'?n:'yeso',MAT.apaga(THREE,q,n==='oro'?.9:.7),{rel:n==='veta'?.5:.3,f:n==='veta'?.8:br?.4:.7,...(br?{brillo:br}:{})}); m.gradientMap=null; if(n==='veta') m.userData.otra=()=>m.userData.lisa||(m.userData.lisa=MAT.mat(THREE,'yeso',m.color,{rel:.3,f:.6})); return m; } const m=new THREE.MeshLambertMaterial({color:q,map:TINTA._m}); m.gradientMap=null; return window.CINE&&CINE.on?CINE.gasta(THREE,m,window.PLANO&&!window.PROPS?.08:.19):m; };
  return {...K,M,O:(geo,mat,g=.045)=>{ const H=window.MAT&&MAT.on, q=geo.parameters; if(H&&geo.type==='BoxGeometry'&&q.widthSegments===1&&Math.max(q.width,q.height,q.depth)>.3&&Math.min(q.width,q.height,q.depth)>.04) geo=MAT.caja(THREE,q.width,q.height,q.depth,!mat.map||!!mat.userData.mate); if(H&&mat.userData.otra&&/Sphere|Icosa|Dodeca/.test(geo.type)) mat=mat.userData.otra(); const m=K.O(geo,mat,H&&!mat.isMeshBasicMaterial?0:g*.42); m.receiveShadow=true; return m; }}; },
 persona(THREE,scene,o={}){ const {G,pinta}=base(THREE,o); const ud={pL:{rotation:eje()},pR:{rotation:eje()},bL:{rotation:eje()},bR:{rotation:eje()},ca:{rotation:eje()}}; o.nino=(o.s||1)<1; G.userData=ud;
  G.cara=(c,t)=>pinta({t,ry:q2(G.rotation.y),cara:c||'normal',pL:q2(ud.pL.rotation.x),pR:q2(ud.pR.rotation.x),bL:{x:q2(ud.bL.rotation.x),z:q2(ud.bL.rotation.z)},bR:{x:q2(ud.bR.rotation.x),z:q2(ud.bR.rotation.z)},cy:q2(ud.ca.rotation.y),cz:q2(ud.cz||0),habla:0,inc:q2(ud.inc||0),pos:ud.pos==='mano'&&!o.mano?'explica':ud.pos||''}); G.scale.setScalar(o.s||1); scene.add(G); return G; },
 crear(THREE,scene,o={}){ const {G,pinta}=base(THREE,{ropa:'#8a5a32',traje:'civil',cuello:'#f6ecd4',pelo:'#5a3416',sombrero:'explorador',bufanda:1,gafas:1,piel:'#f6c79c',semilla:2}); G.scale.setScalar(o.s||1); scene.add(G);
  G.pose=(tipo,t=0)=>{ const e={t,ry:G.rotation.y>-.2?.05:-.5,cara:'normal',pL:0,pR:0,bL:{x:0,z:-.25},bR:{x:0,z:.25},cy:q2(Math.sin(t*.9)*.2),cz:0,habla:G.voz>.12?q2(G.voz):0};
   if(tipo==='saluda'){ e.bR.z=q2(2.5+Math.sin(t*9)*.35); e.cz=.08; } if(tipo==='señala') e.bL={x:-1.5,z:0}; if(tipo==='pregunta'){ e.bL={x:0,z:q2(-1.75+Math.sin(t*3)*.12)}; e.bR={x:0,z:q2(1.75-Math.sin(t*3)*.12)}; e.cz=q2(Math.sin(t*2)*.12); }
   pinta(e); }; return G; },
 tono(c){ tono=c; },
 // los dibujos miran siempre a cámara
 mira(cam){ for(const v of vivos){ let p=v.G, vis=true; while(p){ if(!p.visible) vis=false; p=p.parent; } if(!vis) continue; if(v.G.rotation.z>1){ v.G.rotation.y=0; v.pie.rotation.y=0; continue; } const x=v.G.position.x, z=v.G.position.z; const a=Math.atan2(cam.position.x-x,cam.position.z-z); if(Math.abs(a)>1.3) v.re(q2(v.G.rotation.y-a)); v.pie.rotation.set(0,a-v.G.rotation.y,0); } } };
let MASCOTA3D=null; window.TINTA=TINTA;
TINTA.activa=()=>{ if(MASCOTA3D) return; MASCOTA3D=window.MASCOTA; window.MASCOTA=TINTA; };
})();
