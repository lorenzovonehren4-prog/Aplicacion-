// 1983: Stanislav Petrov y el botón que no pulsó — 3D, con la mascota del canal y dos ángulos por frase.
// Búnker en el origen; espacio (satélite, Tierra y Sol) en z=-5000.
const {clamp,lerp,k01,eio,eout,rnd,cartel}=TRES;
TRES.run({ hot:/^(1983|botón|guerra|nuclear|pulsarlo|26|septiembre|stanislav|petrov|misiles|alarma|cinco|estados|unidos|jefes|ataque|cientos|falsa|esperó|satélite|sol|nubes|pulsó|pulsado)$/i,
 titles:[[0.1,4.4,'EN 1983<small>EL BOTÓN QUE NO PULSÓ</small>',190]],
 bigs:[[6.1,9.8,'26 SEPT. 1983<small>STANISLAV PETROV</small>',140],[11.2,14.9,'5 MISILES',200],[15.6,19.6,'¿AVISAR?',200],[21.6,24,'¿SOLO 5?',200],
   [24.5,27.6,'FALSA ALARMA',140],[29.8,32.8,'REFLEJO DEL SOL',130],[34.6,38.6,'¿TÚ LO HABRÍAS<br>PULSADO?',115]],
 temblor:t=>(t>10.7&&t<12.6)?.9:0,
 setup({THREE,scene,cam}){
  const V=(x,y,z)=>new THREE.Vector3(x,y,z);
  const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.85,flatShading:true,...o});
  const B=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
  const hemi=new THREE.HemisphereLight('#c8d4dc','#3a4046',1.7); scene.add(hemi);
  const luz=new THREE.DirectionalLight('#dfe8ff',1.2); luz.position.set(10,30,20); luz.castShadow=true; luz.shadow.mapSize.set(2048,2048); Object.assign(luz.shadow.camera,{left:-30,right:30,top:30,bottom:-30,far:120}); scene.add(luz);
  const roja=new THREE.PointLight('#ff2a2a',0,40,1.4); roja.position.set(0,9,0); scene.add(roja); for(const x of [-10,0,10]){ const l=new THREE.PointLight('#e8f0ff',1.4,40,1.2); l.position.set(x,14,4); scene.add(l); }
  const lienzo=(w,h)=>{ const cv=document.createElement('canvas'); cv.width=w; cv.height=h; const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.SRGBColorSpace; return {cv,g:cv.getContext('2d'),t}; };
  const brillo=c=>{ const L=lienzo(256,256), r=L.g.createRadialGradient(128,128,0,128,128,128); r.addColorStop(0,c); r.addColorStop(1,'rgba(0,0,0,0)'); L.g.fillStyle=r; L.g.fillRect(0,0,256,256); L.t.needsUpdate=true; return L.t; };
  const halo=(c,s)=>{ const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:brillo(c),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false})); sp.scale.set(s,s,1); return sp; };
  // ---- búnker ----
  const suelo=new THREE.Mesh(new THREE.PlaneGeometry(60,60),M('#2e3236')); suelo.rotation.x=-Math.PI/2; suelo.receiveShadow=true; scene.add(suelo);
  const pared=new THREE.Mesh(new THREE.BoxGeometry(60,16,.5),M('#3a4046')); pared.position.set(0,8,-12); scene.add(pared);
  for(const x of [-20,20]){ const p=new THREE.Mesh(new THREE.BoxGeometry(.5,16,40),M('#353b40')); p.position.set(x,8,4); scene.add(p); }
  const techo=new THREE.Mesh(new THREE.BoxGeometry(60,.5,40),M('#24282c')); techo.position.set(0,16,4); scene.add(techo);
  // pantalla gigante con el mapa (se redibuja cada cuadro)
  const PAN=lienzo(1024,512); const pantalla=new THREE.Mesh(new THREE.PlaneGeometry(13,6.5),new THREE.MeshBasicMaterial({map:PAN.t,toneMapped:false})); pantalla.position.set(0,8.5,-11.7); scene.add(pantalla);
  const marco=new THREE.Mesh(new THREE.BoxGeometry(14,7.4,.3),M('#14181c')); marco.position.set(0,8.5,-12.05); scene.add(marco);
  function mapa(t,modo){ const g=PAN.g, W=1024, H=512; g.fillStyle='#04140a'; g.fillRect(0,0,W,H); g.strokeStyle='rgba(60,255,120,.18)'; g.lineWidth=1;
    for(let x=0;x<W;x+=64){ g.beginPath(); g.moveTo(x,0); g.lineTo(x,H); g.stroke(); } for(let y=0;y<H;y+=64){ g.beginPath(); g.moveTo(0,y); g.lineTo(W,y); g.stroke(); }
    g.fillStyle='rgba(60,255,120,.55)'; for(const [x,y,rx,ry] of [[210,170,130,80],[260,300,60,90],[560,150,90,60],[700,170,190,90],[600,300,70,90],[860,360,60,40]]){ g.beginPath(); g.ellipse(x,y,rx,ry,0,0,7); g.fill(); }
    g.fillStyle='#3cff78'; g.font='bold 30px monospace'; g.fillText('СИСТЕМА ОКО',24,40);
    if(modo==='alarma'||modo==='duda'){ const n=5; for(let i=0;i<n;i++){ const f=((t*.12)+i*.07)%1, x=lerp(330,700,f), y=170-Math.sin(f*Math.PI)*90+i*8; g.strokeStyle='rgba(255,60,60,.6)'; g.lineWidth=3; g.beginPath(); g.moveTo(330,200+i*8); g.quadraticCurveTo(515,60+i*8,x,y); g.stroke(); g.fillStyle='#ff3a3a'; g.beginPath(); g.arc(x,y,9,0,7); g.fill(); }
      if(Math.floor(t*3)%2){ g.fillStyle='#ff2a2a'; g.font='bold 96px monospace'; g.textAlign='center'; g.fillText('СТАРТ',W/2,H-60); g.textAlign='left'; } }
    if(modo==='duda'){ g.fillStyle='rgba(255,210,60,.9)'; g.font='bold 40px monospace'; g.fillText('5  ≠  100+',W-330,90); }
    if(modo==='calma'){ g.fillStyle='#3cff78'; g.font='bold 64px monospace'; g.textAlign='center'; g.fillText('ЛОЖНАЯ ТРЕВОГА',W/2,H-70); g.textAlign='left'; }
    PAN.t.needsUpdate=true; }
  // consolas con pantallitas verdes
  const consolas=[]; for(let f=0;f<2;f++) for(let i=0;i<5;i++){ const c=new THREE.Group(); const b=new THREE.Mesh(new THREE.BoxGeometry(3.2,2.2,1.6),M('#4a5258')); b.position.y=1.1; const s=new THREE.Mesh(new THREE.PlaneGeometry(2.4,1.2),B('#1aff6a')); s.position.set(0,2.3,-.5); s.rotation.x=-.3; const tapa=new THREE.Mesh(new THREE.BoxGeometry(3.2,.2,1.9),M('#3a4248')); tapa.position.y=2.25; c.add(b,s,tapa); c.position.set(-12+i*6,0,-3+f*6); c.traverse(m=>m.castShadow=true); scene.add(c); consolas.push(s); }
  // puesto de Petrov: consola con el gran botón rojo y el teléfono
  const puesto=new THREE.Group(); { const b=new THREE.Mesh(new THREE.BoxGeometry(4,2.3,2),M('#5a646a')); b.position.y=1.15; const tapa=new THREE.Mesh(new THREE.BoxGeometry(4,.2,2.3),M('#444c52')); tapa.position.y=2.35; puesto.add(b,tapa); }
  puesto.position.set(0,0,6); scene.add(puesto);
  const boton=new THREE.Mesh(new THREE.CylinderGeometry(.42,.48,.3,20),M('#e01818',{roughness:.4,emissive:'#400000'})); boton.position.set(.9,2.6,6); scene.add(boton);
  const base=new THREE.Mesh(new THREE.CylinderGeometry(.6,.6,.12,20),M('#f0d020')); base.position.set(.9,2.48,6); scene.add(base);
  const tel=new THREE.Group(); { const c=new THREE.Mesh(new THREE.BoxGeometry(.9,.35,.6),M('#b01818')); const a=new THREE.Mesh(new THREE.CapsuleGeometry(.12,.7,4,8),M('#b01818')); a.rotation.z=Math.PI/2; a.position.y=.3; tel.add(c,a); tel.userData.a=a; } tel.position.set(-1,2.6,6); scene.add(tel);
  // personajes: Petrov y la mascota
  function persona(ropa,o={}){ const g=new THREE.Group(), piel=M('#f0c8a0'); const pg=new THREE.BoxGeometry(.34,.9,.38);
    const pL=new THREE.Mesh(pg,M('#2a3026')), pR=pL.clone(); pL.position.set(-.2,.45,0); pR.position.set(.2,.45,0);
    const cu=new THREE.Mesh(new THREE.CylinderGeometry(.46,.5,1.1,8),M(ropa)); cu.position.y=1.45; const ca=new THREE.Mesh(new THREE.IcosahedronGeometry(.42,1),piel); ca.position.y=2.35;
    const gor=new THREE.Mesh(new THREE.CylinderGeometry(.5,.42,.22,12),M('#3a4a32')); gor.position.y=2.78; const vis=new THREE.Mesh(new THREE.BoxGeometry(.5,.05,.25),M('#151515')); vis.position.set(0,2.7,.38);
    const est=new THREE.Mesh(new THREE.SphereGeometry(.06,6,5),M('#d02020')); est.position.set(0,2.8,.47);
    const bg=new THREE.BoxGeometry(.2,.95,.22); bg.translate(0,-.4,0); const bL=new THREE.Mesh(bg,M(ropa)), bR=new THREE.Mesh(bg,M(ropa)); bL.position.set(-.62,1.85,0); bR.position.set(.62,1.85,0);
    g.add(pL,pR,cu,ca,gor,vis,est,bL,bR); g.userData={pL,pR,bL,bR,ca}; g.traverse(m=>m.castShadow=true); scene.add(g); return g; }
  const petrov=persona('#4a5a42'); petrov.position.set(0,0,8.2); petrov.rotation.y=Math.PI;
  const companeros=[...Array(6)].map((_,i)=>{ const p=persona('#4a5a42'); p.position.set(-12+i*4.8,0,-1.4+(i%2)*6); p.rotation.y=Math.PI; return p; });
  const cronos=MASCOTA.crear(THREE,scene,{s:.9}); cronos.position.set(3.2,0,8.4); cronos.rotation.y=-.35;
  // ---- espacio: Tierra, Sol y satélite ----
  const SP=V(0,0,-5000), esp=new THREE.Group(); esp.position.copy(SP); scene.add(esp);
  const TT=lienzo(1024,512); { const g=TT.g; g.fillStyle='#1f5fa8'; g.fillRect(0,0,1024,512); g.fillStyle='#3f8a46'; for(let i=0;i<50;i++){ g.beginPath(); g.ellipse(rnd(i)*1024,100+rnd(i*3)*320,20+rnd(i*5)*80,12+rnd(i*7)*50,rnd(i)*3,0,7); g.fill(); } g.fillStyle='rgba(255,255,255,.6)'; for(let i=0;i<120;i++){ g.beginPath(); g.ellipse(rnd(i*11)*1024,rnd(i*13)*512,10+rnd(i)*50,4+rnd(i)*10,0,0,7); g.fill(); } TT.t.needsUpdate=true; }
  const tierra=new THREE.Mesh(new THREE.SphereGeometry(40,48,32),new THREE.MeshStandardMaterial({map:TT.t,roughness:.8})); esp.add(tierra); const atm=halo('rgba(110,170,255,.55)',120); esp.add(atm);
  const solL=new THREE.DirectionalLight('#fff2dc',0); solL.position.set(SP.x+260,SP.y+80,SP.z+220); solL.target.position.copy(SP); scene.add(solL); scene.add(solL.target);
  const sol=halo('rgba(255,220,150,1)',70); sol.position.set(200,150,-200); esp.add(sol);
  const destello=halo('rgba(255,255,255,1)',1); destello.position.set(26,14,28); esp.add(destello);
  const sat=new THREE.Group(); { const c=new THREE.Mesh(new THREE.BoxGeometry(2,2,3),M('#c8c8c8',{metalness:.6,roughness:.3})); const p=new THREE.Mesh(new THREE.BoxGeometry(9,.08,2.4),M('#2a4aa8',{metalness:.4})); const an=new THREE.Mesh(new THREE.ConeGeometry(.8,1.2,10),M('#e0e0e0')); an.rotation.x=Math.PI/2; an.position.z=2; sat.add(c,p,an); } sat.position.set(10,34,52); esp.add(sat);
  const estrellas=(()=>{ const g=new THREE.BufferGeometry(), p=new Float32Array(1500*3); for(let i=0;i<1500;i++){ const a=rnd(i)*6.28, b=(rnd(i*3)-.5)*3, r=900; p[i*3]=Math.cos(a)*Math.cos(b)*r; p[i*3+1]=Math.sin(b)*r; p[i*3+2]=Math.sin(a)*Math.cos(b)*r; } g.setAttribute('position',new THREE.BufferAttribute(p,3)); return new THREE.Points(g,new THREE.PointsMaterial({color:'#fff',size:2,sizeAttenuation:false})); })(); esp.add(estrellas);
  // ---- utilidades ----
  const mira=(p,o)=>{ cam.position.copy(p); cam.lookAt(o); };
  const quieto=p=>{ const u=p.userData; u.pL.rotation.x=u.pR.rotation.x=u.bL.rotation.x=u.bR.rotation.x=0; u.bL.rotation.z=u.bR.rotation.z=0; u.ca.rotation.set(0,0,0); };
  function bunker(t,modo){ scene.background=new THREE.Color('#1a1f24'); hemi.intensity=1.7; luz.intensity=1.2; solL.intensity=0; mapa(t,modo);
    const al=modo==='alarma'||modo==='duda'; roja.intensity=al?(Math.sin(t*10)>0?6:0.5):0; consolas.forEach((s,i)=>s.material.color.set(al&&Math.floor(t*4+i)%2?'#ff3a3a':'#1aff6a'));
    [petrov,...companeros].forEach(quieto); companeros.forEach((p,i)=>{ if(al){ p.userData.ca.rotation.y=Math.sin(t*3+i)*.6; } }); cronos.visible=true; tel.userData.a.position.set(0,.3,0); }
  return [
   // 0 — el botón rojo y la mascota que lo señala (detalle y después plano medio)
   (k,t)=>{ bunker(t,'normal'); cronos.pose(k<3?'señala':'saluda',t); roja.intensity=2+Math.sin(t*3)*1.5;
        if(k<2.9){ const a=eio(k01(k,0,2.9)); mira(V(lerp(2.4,3.2,a),lerp(3.6,4.2,a),lerp(9.4,11,a)),V(.9,2.6,6)); }
        else { const a=eio(k01(k,2.9,5.8)); mira(V(lerp(7,9,a),lerp(4,5,a),lerp(14,16,a)),V(1.6,2.6,7)); } },
   // 1 — el búnker: grúa por encima de las consolas; después Petrov en su puesto
   (k,t)=>{ bunker(t,'normal'); cronos.visible=false;
        if(k<2.4){ const a=eio(k01(k,0,2.4)); mira(V(lerp(-14,-6,a),lerp(12,9,a),lerp(14,12,a)),V(0,5,-6)); }
        else { const a=eio(k01(k,2.4,4.8)); mira(V(lerp(-2.4,-1.2,a),4.2,lerp(2.6,3.4,a)),V(0,2.9,8.2)); } },
   // 2 — ¡alarma!: la pantalla muestra cinco misiles; crash zoom y temblor
   (k,t)=>{ bunker(t,'alarma'); cronos.pose('sorpresa',t); petrov.userData.ca.rotation.y=Math.PI*.0;
        if(k<2.1){ const z=eio(k01(k,0,.7)); mira(V(0,lerp(6,8.5,z),lerp(22,9,z)),V(0,8.5,-11.7)); }
        else { const a=k01(k,2.1,4.5); mira(V(lerp(-5,-3,a),5.5,lerp(16,13,a)),V(0,6.5,-11)); } },
   // 3 — ¿avisar a los jefes?: la mano junto al teléfono rojo; órbita lenta
   (k,t)=>{ bunker(t,'alarma'); cronos.pose('piensa',t); petrov.userData.bR.rotation.x=-1.1;
        if(k<2.3){ mira(V(-2.2,3.8,3.4),V(-.6,2.8,7)); } else { const a=.4+k*.18; mira(V(Math.sin(a)*6,4.4,6+Math.cos(a)*6),V(0,3,7)); } },
   // 4 — algo no cuadra: cinco no son cientos (primer plano y pantalla)
   (k,t)=>{ bunker(t,'duda'); cronos.pose('piensa',t); petrov.userData.ca.rotation.z=Math.sin(t*1.4)*.1;
        if(k<2){ const a=eio(k01(k,0,2)); mira(V(lerp(1.4,.8,a),3.4,lerp(3.6,4.4,a)),V(0,2.7,8.2)); } else { const a=eio(k01(k,2,4.3)); mira(V(lerp(2,0,a),lerp(7,8.5,a),lerp(20,10,a)),V(0,8.5,-11.7)); } },
   // 5 — lo informa como falsa alarma y espera (descuelga el teléfono; push-in lento)
   (k,t)=>{ bunker(t,k<1.4?'duda':'calma'); cronos.pose('quieto',t); petrov.userData.bR.rotation.x=-2.2; tel.userData.a.position.set(-.2,.9,1.1);
        const a=eio(k01(k,0,3.6)); mira(V(lerp(-4,-1.4,a),lerp(4.6,3.6,a),lerp(2.4,4,a)),V(-.4,2.8,8)); },
   // 6 — espacio: el satélite y el reflejo del Sol en las nubes
   (k,t)=>{ scene.background=new THREE.Color('#02030a'); hemi.intensity=.12; luz.intensity=0; roja.intensity=0; solL.intensity=2.2; cronos.visible=false; tierra.rotation.y=t*.02;
        destello.scale.setScalar(16+Math.sin(t*6)*6); const a=k*.12; sat.position.set(10+Math.cos(a)*4,34,52); sat.rotation.y=a;
        if(k<2.4){ mira(V(SP.x+26,SP.y+44,SP.z+74),V(SP.x+10,SP.y+32,SP.z+50)); } else { const b=eio(k01(k,2.4,5)); mira(V(SP.x+lerp(40,90,b),SP.y+lerp(30,40,b),SP.z+lerp(110,150,b)),V(SP.x+10,SP.y+6,SP.z+10)); } },
   // 7 — vuelta al botón: la mascota pregunta (bucle con el inicio)
   (k,t)=>{ bunker(t,'calma'); cronos.pose(k<2?'señala':'pregunta',t); roja.intensity=2+Math.sin(t*3)*1.5;
        const a=eio(k01(k,0,5.4)); mira(V(lerp(9,3,a),lerp(5,4,a),lerp(16,11,a)),V(lerp(1.6,1.4,a),2.7,lerp(7,6.6,a))); }
  ];
 }});
