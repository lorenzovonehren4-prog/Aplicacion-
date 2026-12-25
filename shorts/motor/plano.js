// Puesta en escena del estilo tinta: interiores con color y luz de ventana, marcos en primer término, primerísimos planos y marcas de cómic.
(function(){
const PLANO={ on:true,
 // paredes vivas por época [pared, suelo, zócalo]
 PARED:{ moderna:[['#1f7f78','#8a5630','#4a2c1a'],['#a83240','#8a5a34','#4a2418'],['#3a5fae','#8a5630','#3a2a20'],['#d99a2c','#8a5c38','#5a3420'],['#5f8f3c','#8a5630','#3e2a18']],
  xix:[['#1f7a74','#8a5630','#40261a'],['#a03040','#86522e','#40201a'],['#4a58a8','#80502e','#2e2430'],['#d4922c','#8a5630','#523018'],['#6d4a94','#80502e','#33203a']],
  xx:[['#2f9a98','#b07a48','#f0e8d8'],['#e2a52e','#96643a','#f4ead2'],['#58a45c','#a06c40','#eee6d2'],['#d0584a','#96603a','#f4e6d6'],['#4a7fc8','#a06c40','#eeeada']] },
 crear({THREE,W,H,rnd,lerp,clamp,k01,eio,eout,cartel}){
  const lz=(w,h,f)=>{ const c=document.createElement('canvas'); c.width=w; c.height=h; f(c.getContext('2d'),w,h); const t=new THREE.CanvasTexture(c); t.colorSpace=THREE.SRGBColorSpace; return t; };
  const suma=(tx,w,h,op)=>new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:tx,transparent:true,opacity:op,blending:THREE.AdditiveBlending,depthWrite:false,toneMapped:false,fog:false,side:THREE.DoubleSide}));
  // ---- luz de las ventanas en el suelo y lámpara colgada ----
  const cuarto=(g,luz,xs)=>{ const no=luz==='noche', c=no?'120,160,255':luz==='tormenta'?'170,195,225':'255,214,140';
   const ven=lz(256,512,(k,w,h)=>{ k.filter='blur(7px)'; k.fillStyle=`rgba(${c},1)`; for(const x of [30,134]) for(const y of [30,186,342]) k.fillRect(x,y,92,140); k.globalCompositeOperation='destination-in'; const l=k.createLinearGradient(0,0,0,h); l.addColorStop(0,'rgba(0,0,0,1)'); l.addColorStop(1,'rgba(0,0,0,.25)'); k.filter='none'; k.fillStyle=l; k.fillRect(0,0,w,h); });
   for(const x of xs){ const m=suma(ven,2.7,6.4,no?.3:.42); m.rotation.set(-Math.PI/2,0,.3); m.position.set(x+1.1,.05,-2.4); g.add(m); }
   if(luz==='sala'||no){ const cono=lz(256,256,(k,w,h)=>{ const l=k.createLinearGradient(0,0,0,h); l.addColorStop(0,'rgba(255,214,130,.95)'); l.addColorStop(1,'rgba(255,190,90,0)'); k.filter='blur(9px)'; k.fillStyle=l; k.beginPath(); k.moveTo(w*.44,8); k.lineTo(w*.56,8); k.lineTo(w*.95,h); k.lineTo(w*.05,h); k.fill(); }), m=suma(cono,8.5,8,.3); m.position.set(0,4.3,-2.6); g.add(m);
     const ch=lz(256,256,k=>{ const r=k.createRadialGradient(128,128,0,128,128,128); r.addColorStop(0,'rgba(255,214,130,1)'); r.addColorStop(1,'rgba(255,190,90,0)'); k.fillStyle=r; k.fillRect(0,0,256,256); }), s=suma(ch,9,6.5,.34); s.rotation.x=-Math.PI/2; s.position.set(0,.06,-.4); g.add(s); } };
  // ---- marcos en primer término, ya desenfocados ----
  const FT={}, tapa=n=>FT[n]||(FT[n]=lz(400,1100,(k,w,h)=>{ k.filter='blur(9px)'; k.lineCap='round'; const hoja=(x,y,a,l,c)=>{ k.save(); k.translate(x,y); k.rotate(a); k.fillStyle=c; k.beginPath(); k.ellipse(l/2,0,l/2,l*.2,0,0,7); k.fill(); k.restore(); };
   if(n==='hojas'){ k.strokeStyle='#22301a'; k.lineWidth=16; k.beginPath(); k.moveTo(-20,60); k.quadraticCurveTo(190,110,250,330); k.stroke(); for(let i=0;i<46;i++){ const q=rnd(i*3), x=lerp(-20,250,q)+(rnd(i)-.5)*150, y=lerp(40,330,q*q)+(rnd(i*7)-.5)*170; hoja(x,y,rnd(i*5)*6.3,80+rnd(i*9)*50,['#1f3a1e','#2f5426','#3f6c2c'][i%3]); } }
   else if(n==='pino'){ k.strokeStyle='#1c2a24'; k.lineWidth=14; for(let b=0;b<3;b++){ k.beginPath(); k.moveTo(-20,40+b*110); k.lineTo(250-b*50,150+b*130); k.stroke(); for(let i=0;i<16;i++){ const x=i*15, y=52+b*110+i*7; hoja(x,y,.9,70,'#1e3c34'); hoja(x,y,-.5,70,'#27493e'); } } k.fillStyle='rgba(240,246,255,.85)'; for(let i=0;i<14;i++) k.fillRect(i*17,40+(i%3)*110+i*6,34,12); }
   else if(n==='hierba'){ for(let i=0;i<34;i++){ const x=rnd(i)*300-30, l=170+rnd(i*3)*260; k.strokeStyle=['#24401e','#35602a','#4a7a34'][i%3]; k.lineWidth=18; k.beginPath(); k.moveTo(x,h+20); k.quadraticCurveTo(x+20,h-l*.6,x+(rnd(i*5)-.3)*130,h-l); k.stroke(); } }
   else if(n==='cortina'){ for(let i=0;i<6;i++){ const l=k.createLinearGradient(i*38,0,i*38+38,0); l.addColorStop(0,'#5a1a26'); l.addColorStop(.5,'#9a3040'); l.addColorStop(1,'#4a121e'); k.fillStyle=l; k.beginPath(); k.moveTo(i*38-20,-20); k.lineTo(i*38+20,-20); k.quadraticCurveTo(i*34+20,h*.5,i*20+24,h+20); k.lineTo(i*20-14,h+20); k.fill(); } }
   else if(n==='cabo'){ k.strokeStyle='#3a2414'; k.lineWidth=46; k.beginPath(); k.moveTo(60,-20); k.lineTo(20,h+20); k.stroke(); k.strokeStyle='#8a6a40'; k.lineWidth=17; for(const a of [150,250]){ k.beginPath(); k.moveTo(a,-20); k.quadraticCurveTo(a*.55,h*.45,20,h*.78); k.stroke(); } }
   else if(n==='roca'){ k.fillStyle='#231a18'; k.beginPath(); k.moveTo(-20,-20); k.lineTo(330,-20); [[230,110],[250,190],[130,300],[150,460],[70,600],[110,760],[200,900],[260,h+20]].forEach(p=>k.lineTo(...p)); k.lineTo(-20,h+20); k.fill(); }
   else if(n==='rejas'){ k.fillStyle='#1c222a'; k.fillRect(26,-20,46,h+40); k.fillRect(170,-20,46,h+40); for(const y of [130,h-190]) k.fillRect(-20,y,270,38); }
   else if(n==='farol'){ k.strokeStyle='#1c1a20'; k.lineWidth=30; k.beginPath(); k.moveTo(50,h+20); k.lineTo(50,210); k.quadraticCurveTo(54,120,170,130); k.stroke(); k.fillStyle='#1c1a20'; k.fillRect(118,130,110,26); k.fillStyle='#ffd88a'; k.fillRect(132,156,82,120); k.fillStyle='#1c1a20'; k.fillRect(118,276,110,20); } }));
  const QUE={ campo:['hojas','hierba'],selva:['hojas','hierba'],montana:['hojas','hierba'],playa:['hojas'],nieve:['pino'],hielo:['roca'],antartida:['roca'],interior:['cortina'],ciudad:['farol'],calle_nueva:['farol'],mar:['cabo'],cueva:['roca'],bunker:['rejas'],desierto:['roca'] };
  const v=new THREE.Vector3();
  const marco=(g,set,i,era)=>{ const viejo=['antigua','medieval','japon'].includes(era), L=QUE[set]; if(!L||i%3===2||viejo&&['ciudad','calle_nueva','interior','bunker'].includes(set)) return null; const n=L[(i>>1)%L.length], lado=i%2?1:-1, m=new THREE.Mesh(new THREE.PlaneGeometry(400/W,1100/W),new THREE.MeshBasicMaterial({map:tapa(n),transparent:true,depthTest:false,depthWrite:false,toneMapped:false,fog:false,side:THREE.DoubleSide})); m.renderOrder=60; m.frustumCulled=false; g.add(m); let x0=null, tn=-1;
   return (cam,t,k,dur,ver)=>{ m.visible=ver; if(!ver) return; const D=2, vh=2*D*Math.tan(cam.fov*Math.PI/360), vw=vh*W/H, s=vw*.98; const der=k/dur-.5; m.scale.set(s*-lado,s,1); m.quaternion.copy(cam.quaternion);
     const alt=n==='hierba'?-vh/2+s*550/W:n==='cortina'||n==='cabo'||n==='roca'||n==='rejas'||n==='farol'?0:vh/2-s*550/W, af=Math.sin(t*1.3)*.008; if(['cortina','cabo','roca','rejas','farol'].includes(n)) m.scale.y=vh/(1100/W)*1.04;
     v.set(lado*(vw/2-s*200/W+vw*(.0+der*.07*lado*(i%2?1:-1)+af)),alt+af,-D).applyQuaternion(cam.quaternion); m.position.copy(cam.position).add(v); }; };
  // ---- marcas de cómic sobre la cabeza ----
  const marca=(g,ge)=>{ const q=ge.find(o=>!['tumbado','cae'].includes(o.gesto)&&['sorpresa','alarma','duda','enojo','miedo'].includes(o.cara)); if(!q) return null; const s=q.cara==='duda'?'?':q.cara==='enojo'?'#!':'!', c=cartel(s,{size:150,font:'150px Lilita',col:q.cara==='enojo'?'#ff5a3a':'#ffd62e',sc:'#170d07',alto:1.25}); const e=c.scale.clone(); g.add(c);
   return (k,t,ver)=>{ const a=k01(k,.28,.46), b=1-k01(k,1.35,1.55), z=ver?eout(a)*(1+.5*Math.sin(a*Math.PI))*b:0; c.visible=z>.01; if(!c.visible) return; c.scale.set(e.x*z,e.y*z,1); c.position.set(q.p.position.x+.5,q.p.position.y+PLANO.CAB*q.base+1.05+Math.sin(t*14)*.03*b,q.p.position.z+.1); }; };
  // ---- primerísimo plano de la cara que más siente ----
  const FUERTE=['enojo','miedo','sorpresa','alarma','triste','burla','risa'];
  const elige=ge=>ge.filter(o=>FUERTE.includes(o.cara)&&!['tumbado','camina','corre','cae','salta'].includes(o.gesto)&&!o.mv&&!o.via).sort((a,b)=>FUERTE.indexOf(a.cara)-FUERTE.indexOf(b.cara))[0];
  const ojos=(cam,o,q,i)=>{ const y=o.p.position.y+PLANO.CAB*o.base, x=o.p.position.x, z=o.p.position.z, l=i%2?1:-1; cam.position.set(x+l*lerp(.9,.35,q),y+lerp(.1,-.15,q),z+lerp(4.6,3.5,q)*o.base); cam.lookAt(x,y-.2,z); };
  return {cuarto,marco,marca,elige,ojos}; } };
PLANO.CAB=2.45;
window.PLANO=PLANO;
})();
