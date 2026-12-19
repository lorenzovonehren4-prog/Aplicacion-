// 1914: el giro equivocado en Sarajevo — vídeo 3D con el motor TRES.
// Avenida junto al río a lo largo del eje x; la calle lateral (la equivocada) sale hacia +z en x=0, junto al puente.
const {clamp,lerp,k01,eio,eout,rnd,cartel}=TRES;
TRES.run({ hot:/^(1914|chófer|calle|guerra|mundial|28|junio|sarajevo|heredero|austria|francisco|fernando|bomba|rebotó|equivocada|marcha|atrás|gavrilo|princip|conspiradores|fracasado|dos|sofía|primera|giro|equivocado)$/i,
 titles:[[0.1,4.6,'EN 1914<small>UN GIRO EQUIVOCADO</small>',190]],
 bigs:[[6,9.4,'28 JUNIO 1914<small>SARAJEVO</small>',150],[9.6,12.7,'FRANCISCO FERNANDO<small>HEREDERO DE AUSTRIA</small>',100],[14.6,17.3,'¡REBOTÓ!',190],
   [19.8,23,'CALLE EQUIVOCADA',120],[24,29.2,'GAVRILO PRINCIP',125],[35.3,38.6,'28 JULIO 1914<small>EMPIEZA LA GUERRA</small>',140],[38.7,41.2,'UN GIRO EQUIVOCADO',115]],
 temblor:t=>(t>14.2&&t<15.4)?1.4*Math.exp(-(t-14.2)*2.5):0,
 setup({THREE,scene,cam}){
  const V=(x,y,z)=>new THREE.Vector3(x,y,z);
  const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.9,flatShading:true,...o});
  const B=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
  scene.background=new THREE.Color('#a9cbe6'); scene.fog=new THREE.Fog('#d6e4ee',120,420);
  const hemi=new THREE.HemisphereLight('#fff5e4','#7a6a58',1.1); scene.add(hemi);
  const sol=new THREE.DirectionalLight('#ffe8c6',2.6); sol.position.set(60,90,70); sol.castShadow=true; sol.shadow.mapSize.set(2048,2048);
  Object.assign(sol.shadow.camera,{left:-90,right:90,top:90,bottom:-90,far:400}); scene.add(sol); scene.add(sol.target);
  const lienzo=(w,h,f)=>{ const cv=document.createElement('canvas'); cv.width=w; cv.height=h; f(cv.getContext('2d'),w,h); const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.SRGBColorSpace; return t; };
  const brillo=c=>lienzo(256,256,g=>{ const r=g.createRadialGradient(128,128,0,128,128,128); r.addColorStop(0,c); r.addColorStop(1,'rgba(0,0,0,0)'); g.fillStyle=r; g.fillRect(0,0,256,256); });
  const halo=(c,s)=>{ const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:brillo(c),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false})); sp.scale.set(s,s,1); return sp; };
  // ---- ciudad ----
  const suelo=new THREE.Mesh(new THREE.PlaneGeometry(900,900),M('#8a7e6c')); suelo.rotation.x=-Math.PI/2; suelo.receiveShadow=true; scene.add(suelo);
  const calle=new THREE.Mesh(new THREE.PlaneGeometry(400,10),M('#6b6560')); calle.rotation.x=-Math.PI/2; calle.position.set(0,.03,0); calle.receiveShadow=true; scene.add(calle);
  const lateral=new THREE.Mesh(new THREE.PlaneGeometry(8,160),M('#6b6560')); lateral.rotation.x=-Math.PI/2; lateral.position.set(0,.04,84); lateral.receiveShadow=true; scene.add(lateral);
  const rio=new THREE.Mesh(new THREE.PlaneGeometry(400,16),M('#4f7f8f',{roughness:.3,metalness:.2})); rio.rotation.x=-Math.PI/2; rio.position.set(0,-.6,-14); scene.add(rio);
  const muro=new THREE.Mesh(new THREE.BoxGeometry(400,1.2,1),M('#cfc2a8')); muro.position.set(0,.3,-5.8); scene.add(muro);
  const puente=new THREE.Group(); { const t=new THREE.Mesh(new THREE.BoxGeometry(6,1,18),M('#d8ccb2')); t.position.y=1.6; puente.add(t); for(const z of [-3,3]){ const a=new THREE.Mesh(new THREE.TorusGeometry(3.4,1,6,12,Math.PI),M('#d8ccb2')); a.rotation.y=Math.PI/2; a.position.set(0,-.4,z); puente.add(a); } puente.position.set(0,0,-14); puente.traverse(m=>m.castShadow=true); scene.add(puente); }
  const colEd=['#e8dcc4','#d9c09a','#c98f6a','#efe6d4','#b8a78a','#e2cfa8'], colTe=['#9a4a2e','#7a3a28','#8a5a3a'];
  function edificio(x,z,w,d,h,i){ const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),M(colEd[i%6])); b.position.set(x,h/2,z); b.castShadow=b.receiveShadow=true; scene.add(b);
    const te=new THREE.Mesh(new THREE.BoxGeometry(w+.6,.6,d+.6),M(colTe[i%3])); te.position.set(x,h+.3,z); scene.add(te);
    for(let f=0;f<Math.floor(h/3.2);f++) for(let c=0;c<Math.floor(w/2.6);c++){ const v=new THREE.Mesh(new THREE.PlaneGeometry(.9,1.4),B('#3a3a46')); v.position.set(x-w/2+1.4+c*2.6,2.2+f*3.2,z+(z>0?-d/2-.02:d/2+.02)); v.rotation.y=z>0?Math.PI:0; scene.add(v); } }
  for(let i=0;i<34;i++){ const x=-170+i*10.5; if(Math.abs(x)<7) continue; edificio(x,13,9.5,12,8+rnd(i)*7,i); }
  for(let i=0;i<10;i++){ edificio(-9.5,24+i*13,10,11,8+rnd(i*3)*6,i+3); edificio(9.5,24+i*13,10,11,8+rnd(i*5)*6,i+7); }
  const tienda=new THREE.Mesh(new THREE.BoxGeometry(3.2,.5,1.4),M('#3a6a4a')); tienda.position.set(4.6,4,19.4); scene.add(tienda);
  const letrero=cartel('DELICATESSEN',{size:60,font:'800 60px Montserrat',bg:'rgba(250,240,210,.95)',col:'#3a2a1a',stroke:false,alto:.9,depth:true}); letrero.position.set(4.6,5,19.6); scene.add(letrero);
  for(let i=0;i<40;i++){ const x=-170+i*9; if(Math.abs(x)<5) continue; const f=new THREE.Mesh(new THREE.CylinderGeometry(.08,.08,4.5,5),M('#2a2a2a')); f.position.set(x,2.25,-5); scene.add(f); const l=halo('rgba(255,230,180,.0)',1); l.position.set(x,4.6,-5); }
  // ---- personaje del canal ----
  function persona(ropa='#4a5a7a',o={}){ const g=new THREE.Group(), piel=M('#f0c8a0');
    const pL=new THREE.Mesh(new THREE.BoxGeometry(.34,.9,.38),M(o.pant||'#2a2a30')), pR=pL.clone(); pL.position.set(-.2,.45,0); pR.position.set(.2,.45,0);
    const cu=new THREE.Mesh(new THREE.CylinderGeometry(.46,o.falda?.85:.5,1.1,8),M(ropa)); cu.position.y=1.45;
    const ca=new THREE.Mesh(new THREE.IcosahedronGeometry(.42,1),piel); ca.position.y=2.35;
    const bg=new THREE.BoxGeometry(.2,.95,.22); bg.translate(0,-.4,0); const bL=new THREE.Mesh(bg,M(ropa)), bR=new THREE.Mesh(bg,M(ropa)); bL.position.set(-.62,1.85,0); bR.position.set(.62,1.85,0);
    g.add(pL,pR,cu,ca,bL,bR);
    if(o.gorro){ const a=new THREE.Mesh(new THREE.CylinderGeometry(.42,.44,.3,10),M(o.gorro)); a.position.y=2.78; g.add(a); }
    if(o.plumas){ for(let i=0;i<5;i++){ const p=new THREE.Mesh(new THREE.ConeGeometry(.09,.7,5),M('#3a9a4a')); p.position.set((i-2)*.08,3.2,0); p.rotation.z=(i-2)*.25; g.add(p); } }
    if(o.pamela){ const a=new THREE.Mesh(new THREE.CylinderGeometry(.75,.75,.05,12),M('#f4f0e8')), b=new THREE.Mesh(new THREE.CylinderGeometry(.32,.36,.3,10),M('#f4f0e8')); a.position.y=2.72; b.position.y=2.88; g.add(a,b); }
    if(o.bigote){ const b=new THREE.Mesh(new THREE.BoxGeometry(.5,.08,.1),M('#3a2a1a')); b.position.set(0,2.28,.38); g.add(b); }
    g.userData={pL,pR,bL,bR,ca}; g.traverse(m=>m.castShadow=true); g.scale.setScalar(o.s||1); scene.add(g); return g; }
  const quieto=p=>{ const u=p.userData; u.pL.rotation.x=u.pR.rotation.x=u.bL.rotation.x=u.bR.rotation.x=0; u.bL.rotation.z=u.bR.rotation.z=0; };
  // ---- el coche descapotable ----
  function coche(col='#1a1a1e'){ const g=new THREE.Group(); const c=new THREE.Mesh(new THREE.BoxGeometry(5.6,1.2,2.4),M(col,{roughness:.4,metalness:.4})); c.position.y=1.1; g.add(c);
    const capo=new THREE.Mesh(new THREE.BoxGeometry(1.8,.8,2),M(col,{roughness:.4,metalness:.4})); capo.position.set(2.4,1.6,0); g.add(capo);
    const capota=new THREE.Mesh(new THREE.BoxGeometry(1,.7,2.3),M('#2a2420')); capota.position.set(-2.6,2,0); g.add(capota);
    for(const [x,z] of [[1.9,1.25],[1.9,-1.25],[-1.9,1.25],[-1.9,-1.25]]){ const r=new THREE.Mesh(new THREE.CylinderGeometry(.62,.62,.35,14),M('#111')); r.rotation.x=Math.PI/2; r.position.set(x,.62,z); g.add(r); }
    for(const z of [-.9,.9]){ const b=new THREE.Mesh(new THREE.BoxGeometry(.04,.5,.35),M('#d9a52a')); b.position.set(3.2,2.3,z); g.add(b); }
    g.traverse(m=>m.castShadow=true); scene.add(g); return g; }
  const auto=coche(), auto2=coche('#2a2a30');
  const chofer=persona('#2a3a2a',{gorro:'#1a2a1a'}), archi=persona('#5a7a9a',{plumas:true,gorro:'#4a6a8a',bigote:true}), sofia=persona('#f2eee6',{pamela:true,falda:true});
  [chofer,archi,sofia].forEach(p=>{ p.scale.setScalar(.72); auto.add(p); }); chofer.position.set(.9,.9,-.5); archi.position.set(-1.2,1.1,-.55); sofia.position.set(-1.2,1.1,.55);
  [chofer,archi,sofia].forEach(p=>{ p.rotation.y=Math.PI/2; p.userData.pL.visible=p.userData.pR.visible=false; });
  const gente=[]; for(let i=0;i<44;i++){ const lado=i%2?1:-1, x=-120+(i>>1)*11+rnd(i)*4; if(Math.abs(x)<6) continue; const p=persona(['#6a4a3a','#3a4a6a','#7a6a4a','#4a3a3a','#e0d6c0'][i%5],{gorro:i%3?'#2a2a2a':null,pamela:i%3===0&&i%2}); p.position.set(x,0,lado>0?6.6:-6.2); p.rotation.y=lado>0?Math.PI:0; gente.push(p); }
  const princip=persona('#3a3a40',{gorro:'#1a1a1a',s:1.05}); princip.position.set(3.4,0,21.5); princip.rotation.y=-1.2;
  const bomba=new THREE.Mesh(new THREE.SphereGeometry(.28,10,8),M('#1a1a1a')); scene.add(bomba);
  const humo=[...Array(16)].map((_,i)=>{ const m=new THREE.Mesh(new THREE.IcosahedronGeometry(1,1),M(i%2?'#6a6460':'#8a8480')); m.visible=false; scene.add(m); return m; });
  const fogon=halo('rgba(255,200,120,1)',1); scene.add(fogon);
  const flecha=new THREE.Group(); { const t=new THREE.Mesh(new THREE.BoxGeometry(1.6,.2,9),B('#ff3a3a')); t.position.z=4.5; const p=new THREE.Mesh(new THREE.ConeGeometry(2,3,3),B('#ff3a3a')); p.rotation.x=Math.PI/2; p.position.z=10; flecha.add(t,p); flecha.position.set(0,.3,4); scene.add(flecha); }
  // ---- campo de batalla del final ----
  const CB=V(0,0,-900), soldados=[...Array(60)].map((_,i)=>{ const s=persona(['#5a6a4a','#6a6a5a','#4a5a6a'][i%3],{gorro:'#3a4a3a'}); return s; });
  // ---- recorrido del coche: avenida (x de -120 a 0), giro hacia +z, frena en z=18, marcha atrás ----
  function ruta(u){ // u en metros recorridos; giro de radio 4,5 m que deja el coche en el centro de la calle lateral (x=1,5)
    if(u<117) return {x:-120+u,z:0,ry:0};
    const R=4.5, L=R*Math.PI/2; if(u<117+L){ const a=(u-117)/R; return {x:-3+R*Math.sin(a),z:R*(1-Math.cos(a)),ry:-a}; }
    return {x:1.5,z:R+(u-117-L),ry:-Math.PI/2}; }
  function ponerCoche(c,u,extra=0){ const p=ruta(u); c.position.set(p.x,0,p.z); c.rotation.y=p.ry+extra; }
  const mira=(p,o)=>{ cam.position.copy(p); cam.lookAt(o); };
  const saludar=(p,t,on)=>{ quieto(p); if(on){ p.userData.bR.rotation.x=-2.6; p.userData.bR.rotation.z=Math.sin(t*6)*.3; } };
  function base(t,{dia=1}={}){ humo.forEach(h=>h.visible=false); bomba.visible=false; fogon.visible=false; flecha.visible=false; soldados.forEach(s=>s.visible=false); auto2.visible=true; princip.visible=true;
    sol.intensity=2.6*dia; hemi.intensity=1.1*dia; scene.background.set(dia<1?'#5a5050':'#a9cbe6'); scene.fog.color.set(dia<1?'#6a6060':'#d6e4ee');
    gente.forEach((p,i)=>{ saludar(p,t+i,i%4===0); }); saludar(archi,t,true); saludar(sofia,t+1,false); }
  return [
   // 0 — dron: el coche avanza por la avenida y gira por la calle equivocada (flecha roja)
   (k,t)=>{ base(t); ponerCoche(auto,96+k*6.4); ponerCoche(auto2,80+k*6.4); flecha.visible=k>2.4; flecha.rotation.y=0;
        const a=eio(k01(k,0,5.4)); mira(V(lerp(-40,-14,a),lerp(95,62,a),lerp(-40,-30,a)),V(lerp(-24,2,a),0,lerp(2,8,a))); },
   // 1 — seguimiento lateral: el archiduque y Sofía saludan entre la multitud
   (k,t)=>{ base(t); const u=20+k*5; ponerCoche(auto,u); ponerCoche(auto2,u-14); const p=ruta(u);
        mira(V(p.x+lerp(7,-3,k01(k,0,7)),lerp(3.4,4.2,k01(k,0,7)),-12.5),V(p.x-1,2,0)); },
   // 2 — la bomba rebota en la capota y explota detrás, bajo el segundo coche
   (k,t)=>{ base(t); const u=58+k*4; ponerCoche(auto,u); ponerCoche(auto2,u-12); const p=ruta(u);
        const f=k01(k,.3,1.3); bomba.visible=f>0&&k<2.1; const bx=lerp(p.x+2,p.x-2.6,f), by=1.6+Math.sin(f*Math.PI)*3.2, bz=lerp(-6,0,f); if(k<1.3) bomba.position.set(bx,by,bz); else { const g=k01(k,1.3,2.1); bomba.position.set(lerp(p.x-2.6,p.x-9,g),lerp(2.2,.3,g)+Math.sin(g*Math.PI)*1.5,lerp(0,.6,g)); }
        const e=k01(k,2.1,4); humo.forEach((h,i)=>{ h.visible=e>0; h.position.set(p.x-10+(rnd(i)-.5)*3,.8+e*(2+rnd(i*3)*4),(rnd(i*5)-.5)*3); h.scale.setScalar(.6+e*(1.6+rnd(i)*1.4)); }); fogon.visible=e>0&&e<.35; fogon.position.set(p.x-10,1.5,0); fogon.scale.setScalar(14*(1-e*2));
        mira(V(p.x+lerp(14,10,k01(k,0,4)),3.2,lerp(-12,-10,k01(k,0,4))),V(p.x-4,2,0)); },
   // 3 — cenital: el giro por la calle lateral, frena y marcha atrás
   (k,t)=>{ base(t); const u=k<4.2?108+k*7.4:139-(k-4.2)*1.2; ponerCoche(auto,u); auto2.visible=false; flecha.visible=true; flecha.position.set(0,.3,4);
        const a=eio(k01(k,0,5.4)); mira(V(lerp(-10,-4,a),lerp(40,32,a),lerp(-12,4,a)),V(lerp(-2,2,a),0,lerp(2,17,a))); },
   // 4 — Princip junto a la tienda; el coche parado a pocos metros (dolly lento por detrás)
   (k,t)=>{ base(t); ponerCoche(auto,138); auto2.visible=false; quieto(princip); princip.lookAt(1.5,0,18.4); princip.userData.ca.rotation.y=.2;
        const a=eio(k01(k,0,6)); mira(V(lerp(-3,-1,a),lerp(5.5,4.2,a),lerp(32,28.5,a)),V(lerp(1.5,2.4,a),2,lerp(18,19.5,a))); },
   // 5 — los dos disparos: destellos, la multitud se dispersa (sin mostrar heridas)
   (k,t)=>{ base(t,{dia:lerp(1,.55,k01(k,1.2,4))}); ponerCoche(auto,138); auto2.visible=false; saludar(archi,t,false); quieto(princip); princip.lookAt(1.5,0,18.4); princip.userData.bR.rotation.x=k>.5?-1.6:0;
        fogon.visible=(k>.6&&k<.75)||(k>1.05&&k<1.2); fogon.position.set(2.9,2.3,20.9); fogon.scale.setScalar(3);
        gente.forEach((p,i)=>{ const d=k01(k,1.3,4); if(d>0){ p.position.z+=(p.position.z>0?.04:-.04); p.userData.pL.rotation.x=Math.sin(t*12+i)*.6; p.userData.pR.rotation.x=-Math.sin(t*12+i)*.6; } });
        const a=eio(k01(k,0,5)); mira(V(lerp(0,1,a),lerp(7,18,a),lerp(38,52,a)),V(2,2,19)); },
   // 6 — un mes después: la guerra (columnas de soldados), y vuelta a la calle del giro (bucle)
   (k,t)=>{ base(t,{dia:.85}); ponerCoche(auto,96); auto2.visible=false;
        if(k<3.4){ soldados.forEach((s,i)=>{ s.visible=true; const f=Math.floor(i/6), c=i%6; s.position.set(CB.x-20+c*1.8+t*2.2,0,CB.z-f*2.4); s.rotation.y=Math.PI/2; s.userData.pL.rotation.x=Math.sin(t*7+i)*.6; s.userData.pR.rotation.x=-Math.sin(t*7+i)*.6; });
          const a=eio(k01(k,0,3.4)); mira(V(CB.x+t*2.2-20+lerp(-8,14,a),lerp(3,16,a),CB.z+lerp(14,22,a)),V(CB.x+t*2.2-14,2,CB.z-10)); }
        else { flecha.visible=true; const a=eio(k01(k,3.4,6.1)); mira(V(lerp(-14,-40,a),lerp(62,95,a),lerp(-30,-40,a)),V(lerp(2,-24,a),0,lerp(8,2,a))); } }
  ];
 }});
