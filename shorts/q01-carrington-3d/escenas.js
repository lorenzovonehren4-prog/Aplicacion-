// 1859: la tormenta solar de Carrington — vídeo 3D con el motor TRES.
// Decorados separados en el espacio: pueblo nocturno (0,0,0), observatorio (1000,0,0), espacio (0,0,-5000), playa tropical (-1000,0,0), campamento minero (0,0,1000), oficina de telégrafos (2000,0,0), Tierra de hoy (0,0,-9000).
const {clamp,lerp,k01,eio,eout,rnd,cartel}=TRES;
TRES.run({ hot:/^(1859|cielo|noche|telégrafos|pilas|septiembre|carrington|sol|manchas|destellos|cinco|minutos|erupción|solar|tierra|diecisiete|horas|tormenta|auroras|cuba|hawái|mineros|desayuno|amanecía|chispas|descargas|corriente|redes|satélites|volverá)$/i,
 titles:[[0.1,4.3,'EN 1859<small>EL CIELO SE ENCENDIÓ DE NOCHE</small>',190]],
 bigs:[[6.3,9.9,'1 SEPT. 1859<small>RICHARD CARRINGTON</small>',160],[12.2,14.5,'5 MINUTOS',170],[20.3,22.8,'17 HORAS',200],[23.3,26,'CUBA · HAWÁI',150],
   [28.6,31.4,'¿YA AMANECE?',150],[38,40.5,'SIN PILAS',200],[44.2,47.8,'¿CUÁNDO?',230]],
 temblor:t=>(t>31.8&&t<35.8)?.5:0,
 setup({THREE,scene,cam}){
  const V=(x,y,z)=>new THREE.Vector3(x,y,z);
  const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.92,flatShading:true,...o});
  const B=(c,o={})=>new THREE.MeshBasicMaterial({color:c,...o});
  const hemi=new THREE.HemisphereLight('#8fb0e0','#2a3040',.8); scene.add(hemi);
  const luna=new THREE.DirectionalLight('#b8c8ff',.8); luna.position.set(-60,90,40); luna.castShadow=true; luna.shadow.mapSize.set(2048,2048);
  Object.assign(luna.shadow.camera,{left:-60,right:60,top:60,bottom:-60,far:400}); scene.add(luna); scene.add(luna.target);
  const calida=new THREE.PointLight('#ffb36a',0,80,1); scene.add(calida);
  const lienzo=(w,h,f)=>{ const cv=document.createElement('canvas'); cv.width=w; cv.height=h; f(cv.getContext('2d'),w,h); const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.SRGBColorSpace; return t; };
  const brillo=(c1,c2='rgba(0,0,0,0)')=>lienzo(256,256,(g)=>{ const r=g.createRadialGradient(128,128,0,128,128,128); r.addColorStop(0,c1); r.addColorStop(1,c2); g.fillStyle=r; g.fillRect(0,0,256,256); });
  const halo=(c,s)=>{ const sp=new THREE.Sprite(new THREE.SpriteMaterial({map:brillo(c),transparent:true,blending:THREE.AdditiveBlending,depthWrite:false})); sp.scale.set(s,s,1); return sp; };
  // ---- personaje del canal: muñeco low-poly (el mismo en todas las escenas) ----
  function persona(ropa='#4a5a7a',o={}){ const g=new THREE.Group(), piel=M('#f0c8a0');
    const pL=new THREE.Mesh(new THREE.BoxGeometry(.34,.9,.38),M(o.pant||'#2a2a30')), pR=pL.clone(); pL.position.set(-.2,.45,0); pR.position.set(.2,.45,0);
    const cu=new THREE.Mesh(new THREE.CylinderGeometry(.46,.5,1.1,8),M(ropa)); cu.position.y=1.45;
    const ca=new THREE.Mesh(new THREE.IcosahedronGeometry(.42,1),piel); ca.position.y=2.35;
    const bg=new THREE.BoxGeometry(.2,.95,.22); bg.translate(0,-.4,0); const bL=new THREE.Mesh(bg,M(ropa)), bR=new THREE.Mesh(bg,M(ropa)); bL.position.set(-.62,1.85,0); bR.position.set(.62,1.85,0);
    g.add(pL,pR,cu,ca,bL,bR);
    if(o.sombrero==='copa'){ const a=new THREE.Mesh(new THREE.CylinderGeometry(.55,.55,.06,10),M('#151515')), b=new THREE.Mesh(new THREE.CylinderGeometry(.32,.34,.62,10),M('#151515')); a.position.y=2.72; b.position.y=3.02; g.add(a,b); }
    if(o.sombrero==='ala'){ const a=new THREE.Mesh(new THREE.CylinderGeometry(.75,.75,.06,10),M('#6a4a2a')), b=new THREE.Mesh(new THREE.CylinderGeometry(.34,.38,.36,10),M('#6a4a2a')); a.position.y=2.7; b.position.y=2.9; g.add(a,b); }
    if(o.barba){ const b=new THREE.Mesh(new THREE.IcosahedronGeometry(.3,0),M('#6a4a30')); b.position.set(0,2.15,.22); b.scale.set(1,.8,.6); g.add(b); }
    g.userData={pL,pR,bL,bR,ca}; g.traverse(m=>m.castShadow=true); g.scale.setScalar(o.s||1); scene.add(g); return g; }
  const quieto=p=>{ const u=p.userData; u.pL.rotation.x=u.pR.rotation.x=u.bL.rotation.x=u.bR.rotation.x=0; u.bL.rotation.z=u.bR.rotation.z=0; };
  // ---- cielo nocturno: estrellas y auroras ----
  const estrellas=(()=>{ const g=new THREE.BufferGeometry(), p=new Float32Array(2400*3); for(let i=0;i<2400;i++){ const a=rnd(i)*Math.PI*2, b=rnd(i*3)*.5*Math.PI, r=1500; p[i*3]=Math.cos(a)*Math.cos(b)*r; p[i*3+1]=Math.sin(b)*r; p[i*3+2]=Math.sin(a)*Math.cos(b)*r; }
    g.setAttribute('position',new THREE.BufferAttribute(p,3)); return new THREE.Points(g,new THREE.PointsMaterial({color:'#ffffff',size:2,sizeAttenuation:false,fog:false})); })(); scene.add(estrellas);
  const texAur=(c1,c2)=>lienzo(64,256,(g,w,h)=>{ const l=g.createLinearGradient(0,h,0,0); l.addColorStop(0,'rgba(0,0,0,0)'); l.addColorStop(.08,c1); l.addColorStop(.45,c2); l.addColorStop(1,'rgba(0,0,0,0)'); g.fillStyle=l; g.fillRect(0,0,w,h); });
  const verdeRojo=[texAur('rgba(60,220,120,.6)','rgba(220,50,110,.35)'),texAur('rgba(40,200,150,.5)','rgba(150,50,230,.3)'),texAur('rgba(230,60,80,.55)','rgba(240,110,50,.28)')];
  function auroras(n,tipo){ const g=new THREE.Group(); for(let i=0;i<n;i++){ const geo=new THREE.PlaneGeometry(700,170,90,1); const m=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({map:verdeRojo[tipo===2?2:i%2],transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,side:THREE.DoubleSide,fog:false}));
      m.userData={base:geo.attributes.position.array.slice(),fase:i*1.7,z:-380-i*80,y:120+i*20}; m.position.set((rnd(i)-.5)*200,m.userData.y,m.userData.z); g.add(m); } scene.add(g); return g; }
  function ondear(g,t,int=1){ g.children.forEach(m=>{ const p=m.geometry.attributes.position, b=m.userData.base; for(let i=0;i<p.count;i++){ const x=b[i*3]; p.setZ(i,Math.sin(x*.011+t*.5+m.userData.fase)*42+Math.sin(x*.027-t*.8)*14); p.setY(i,b[i*3+1]+Math.sin(x*.02+t)*6); } p.needsUpdate=true; m.material.opacity=int*.55; }); }
  // ---- A: pueblo nocturno con postes de telégrafo ----
  const pueblo=new THREE.Group(); scene.add(pueblo);
  { const s=new THREE.Mesh(new THREE.CircleGeometry(700,40),M('#1f2a22')); s.rotation.x=-Math.PI/2; s.receiveShadow=true; pueblo.add(s);
    for(let i=0;i<34;i++){ const w=6+rnd(i)*5, h=5+rnd(i*3)*5, x=(rnd(i*5)-.5)*160, z=-20-rnd(i*7)*110; const c=new THREE.Mesh(new THREE.BoxGeometry(w,h,w*.8),M(['#4a3a30','#5a4a3a','#3e3a40'][i%3])); c.position.set(x,h/2,z); c.castShadow=c.receiveShadow=true; pueblo.add(c);
      const t=new THREE.Mesh(new THREE.ConeGeometry(w*.75,3,4),M('#2a2020')); t.rotation.y=Math.PI/4; t.position.set(x,h+1.5,z); pueblo.add(t);
      const v=new THREE.Mesh(new THREE.PlaneGeometry(1.2,1.4),B('#ffc870')); v.position.set(x+(rnd(i)-.5)*2,h*.5,z+w*.4+.02); pueblo.add(v); }
    for(let i=0;i<14;i++){ const z=40-i*14, x=-26+Math.sin(i)*1.5; const p=new THREE.Mesh(new THREE.CylinderGeometry(.25,.32,12,6),M('#3a2a1a')); p.position.set(x,6,z); p.castShadow=true; const tr=new THREE.Mesh(new THREE.BoxGeometry(3,.3,.3),M('#3a2a1a')); tr.position.set(x,11.4,z); pueblo.add(p,tr); }
    const cable=new THREE.Mesh(new THREE.BoxGeometry(.06,.06,190),B('#111')); cable.position.set(-26,11.6,-50); pueblo.add(cable); }
  const auA=auroras(3,0);
  const chispasG=new THREE.BufferGeometry(); chispasG.setAttribute('position',new THREE.BufferAttribute(new Float32Array(300*3),3));
  const chispas=new THREE.Points(chispasG,new THREE.PointsMaterial({color:'#bfe4ff',size:.35,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false})); scene.add(chispas);
  function chispear(c,t,r=1.2,on=true){ chispas.visible=on; if(!on) return; const a=chispasG.attributes.position.array; for(let i=0;i<300;i++){ const s=Math.floor(t*24)+i*7; a[i*3]=c.x+(rnd(s)-.5)*r*2; a[i*3+1]=c.y+(rnd(s*3)-.3)*r*1.6; a[i*3+2]=c.z+(rnd(s*5)-.5)*r*2; } chispasG.attributes.position.needsUpdate=true; chispas.material.size=.2+rnd(Math.floor(t*30))*.4; }
  // ---- B: observatorio de Carrington (interior) ----
  const OB=V(1000,0,0), obs=new THREE.Group(); obs.position.copy(OB); scene.add(obs);
  { const s=new THREE.Mesh(new THREE.BoxGeometry(40,.4,40),M('#5a4632')); s.receiveShadow=true; obs.add(s);
    const pared=new THREE.Mesh(new THREE.CylinderGeometry(18,18,14,24,1,true,Math.PI*.15,Math.PI*1.3),M('#7a6a58',{side:THREE.BackSide})); pared.position.y=7; obs.add(pared);
    const cup=new THREE.Mesh(new THREE.SphereGeometry(18,24,12,0,Math.PI*2,0,Math.PI/2),M('#8a7a68',{side:THREE.BackSide})); cup.position.y=14; obs.add(cup);
    const tub=new THREE.Mesh(new THREE.CylinderGeometry(.7,.9,9,12),M('#b08a3a',{metalness:.5,roughness:.4})); tub.rotation.z=1.0; tub.position.set(-5,6.5,-2); tub.castShadow=true; obs.add(tub);
    const pie=new THREE.Mesh(new THREE.CylinderGeometry(.5,1.2,5,8),M('#3a3030')); pie.position.set(-5,2.5,-2); obs.add(pie);
    const mesa=new THREE.Mesh(new THREE.BoxGeometry(5,.3,3),M('#6a4a2a')); mesa.position.set(-6,3,5); obs.add(mesa);
    const rayo=new THREE.Mesh(new THREE.CylinderGeometry(.5,1.4,8.4,12,1,true),B('#fff1b0',{transparent:true,opacity:.18,blending:THREE.AdditiveBlending,depthWrite:false})); rayo.rotation.z=1.37; rayo.position.set(0,4.6,-1); obs.add(rayo); }
  const discoTex=lienzo(512,512,(g)=>{ g.fillStyle='#f6efe0'; g.fillRect(0,0,512,512); g.fillStyle='#fff3c4'; g.beginPath(); g.arc(256,256,230,0,7); g.fill(); g.strokeStyle='#c9b78f'; g.lineWidth=4; g.stroke();
    g.fillStyle='#2a2420'; for(const [x,y,r] of [[200,230,26],[232,250,16],[180,262,12],[300,180,10],[330,300,14]]){ g.beginPath(); g.arc(x,y,r,0,7); g.fill(); } });
  const pizarra=new THREE.Mesh(new THREE.PlaneGeometry(4,4),new THREE.MeshStandardMaterial({map:discoTex,roughness:.9})); pizarra.scale.setScalar(.7); pizarra.position.set(4.2,3.4,-.3); pizarra.rotation.y=-.25; obs.add(pizarra); { const at=new THREE.Mesh(new THREE.BoxGeometry(.2,2,.2),M('#4a3220')); at.position.set(4.2,1,-.4); obs.add(at); }
  const destellos=[halo('rgba(255,255,255,1)',1),halo('rgba(255,255,255,1)',1)]; destellos.forEach((d,i)=>{ d.position.set(3.9+i*.25,3.45+i*.12,-.15); obs.add(d); });
  const carrington=persona('#2a2a3a',{sombrero:'copa',barba:true}); carrington.position.set(OB.x+2.3,0,OB.z+1.6); carrington.rotation.y=2.4;
  // ---- C: espacio — Sol, nube solar y Tierra ----
  const SP=V(0,0,-5000), esp=new THREE.Group(); esp.position.copy(SP); scene.add(esp);
  const solTex=lienzo(512,256,(g,w,h)=>{ const l=g.createLinearGradient(0,0,0,h); l.addColorStop(0,'#ff7a1a'); l.addColorStop(.5,'#ffc24a'); l.addColorStop(1,'#ff7a1a'); g.fillStyle=l; g.fillRect(0,0,w,h);
    for(let i=0;i<900;i++){ g.fillStyle=`rgba(${rnd(i)>.5?255:200},${120+rnd(i*3)*90},20,.18)`; g.beginPath(); g.arc(rnd(i*5)*w,rnd(i*7)*h,2+rnd(i)*6,0,7); g.fill(); } g.fillStyle='#3a1a08'; for(const [x,y,r] of [[200,120,9],[215,128,6],[330,90,5]]){ g.beginPath(); g.arc(x,y,r,0,7); g.fill(); } });
  const sol=new THREE.Mesh(new THREE.SphereGeometry(90,48,32),B('#ffffff',{map:solTex})); esp.add(sol);
  const corona=halo('rgba(255,170,60,.9)',420); esp.add(corona);
  const fulgor=halo('rgba(255,255,255,1)',10); fulgor.position.set(40,30,82); esp.add(fulgor);
  const tierra=new THREE.Group(); tierra.position.set(560,0,0); esp.add(tierra);
  const tTex=lienzo(512,256,(g,w,h)=>{ g.fillStyle='#1f5fa8'; g.fillRect(0,0,w,h); g.fillStyle='#3f8a46'; for(let i=0;i<40;i++){ g.beginPath(); g.ellipse(rnd(i)*w,h*.2+rnd(i*3)*h*.6,10+rnd(i*5)*40,6+rnd(i*7)*25,rnd(i)*3,0,7); g.fill(); } g.fillStyle='rgba(255,255,255,.55)'; for(let i=0;i<60;i++){ g.beginPath(); g.ellipse(rnd(i*11)*w,rnd(i*13)*h,8+rnd(i)*30,3+rnd(i)*6,0,0,7); g.fill(); } g.fillStyle='#f0f4f8'; g.fillRect(0,0,w,14); g.fillRect(0,h-14,w,14); });
  const globo=new THREE.Mesh(new THREE.SphereGeometry(14,40,24),new THREE.MeshStandardMaterial({map:tTex,roughness:.8})); tierra.add(globo); const atm=halo('rgba(110,170,255,.7)',44); tierra.add(atm);
  const campo=new THREE.Group(); tierra.add(campo); for(let i=0;i<7;i++){ const tor=new THREE.Mesh(new THREE.TorusGeometry(20+i*6,.18,6,80),B('#6ab8ff',{transparent:true,opacity:.5,blending:THREE.AdditiveBlending,depthWrite:false})); tor.rotation.y=Math.PI/2; tor.scale.set(1.6,1,1); tor.position.x=10+i*3; campo.add(tor); }
  const solLuz=new THREE.PointLight('#fff0d8',0,2000,0); solLuz.position.copy(SP); scene.add(solLuz);
  const cmeG=new THREE.BufferGeometry(); cmeG.setAttribute('position',new THREE.BufferAttribute(new Float32Array(2500*3),3));
  const cme=new THREE.Points(cmeG,new THREE.PointsMaterial({color:'#ffb060',size:7,map:brillo('rgba(255,200,120,1)'),transparent:true,opacity:.9,blending:THREE.AdditiveBlending,depthWrite:false})); esp.add(cme);
  function nube(f){ const a=cmeG.attributes.position.array; for(let i=0;i<2500;i++){ const ang=rnd(i)*Math.PI*2, rr=Math.sqrt(rnd(i*3))*(20+f*110), lag=rnd(i*5)*.25; const x=lerp(90,560,clamp(f-lag,0,1)); a[i*3]=x; a[i*3+1]=Math.cos(ang)*rr*.8; a[i*3+2]=Math.sin(ang)*rr; } cmeG.attributes.position.needsUpdate=true; }
  // ---- D: playa tropical ----
  const PL=V(-1000,0,0), playa=new THREE.Group(); playa.position.copy(PL); scene.add(playa);
  { const ar=new THREE.Mesh(new THREE.CircleGeometry(300,40),M('#b8a880')); ar.rotation.x=-Math.PI/2; playa.add(ar); const mar=new THREE.Mesh(new THREE.PlaneGeometry(900,500),M('#123048',{roughness:.3,metalness:.3})); mar.rotation.x=-Math.PI/2; mar.position.set(0,.3,-260); playa.add(mar);
    for(let i=0;i<9;i++){ const g=new THREE.Group(); const tr=new THREE.Mesh(new THREE.CylinderGeometry(.35,.55,11,6),M('#6a4a2a')); tr.position.y=5.5; tr.rotation.z=(rnd(i)-.5)*.4; g.add(tr);
      for(let h=0;h<7;h++){ const hoja=new THREE.Mesh(new THREE.ConeGeometry(.9,7,4),M('#2a5a2a')); hoja.position.set(Math.cos(h)*2.6,10.6,Math.sin(h)*2.6); hoja.rotation.set(Math.sin(h)*1.4,0,-Math.cos(h)*1.4); g.add(hoja); }
      g.position.set(-40+i*10+rnd(i)*4,0,10+rnd(i*3)*24); g.traverse(m=>m.castShadow=true); playa.add(g); } }
  const auD=auroras(4,2);
  const isleños=[persona('#e8e0d0',{sombrero:'ala'}),persona('#c84a3a'),persona('#e8d8a0',{sombrero:'ala',s:.9})];
  // ---- E: campamento minero en las Rocosas ----
  const MN=V(0,0,1000), mina=new THREE.Group(); mina.position.copy(MN); scene.add(mina);
  { const s=new THREE.Mesh(new THREE.CircleGeometry(400,40),M('#2a2a26')); s.rotation.x=-Math.PI/2; s.receiveShadow=true; mina.add(s);
    for(let i=0;i<9;i++){ const m=new THREE.Mesh(new THREE.ConeGeometry(60+rnd(i)*40,90+rnd(i*3)*70,6),M(i%2?'#3a3c44':'#30323a')); m.position.set(-260+i*65,40,-240-rnd(i*5)*60); mina.add(m); const n=new THREE.Mesh(new THREE.ConeGeometry(22,30,6),M('#d8dee6')); n.position.set(m.position.x,m.position.y+m.geometry.parameters.height/2-14,m.position.z); mina.add(n); }
    for(let i=0;i<4;i++){ const t=new THREE.Mesh(new THREE.ConeGeometry(3.2,4.4,4),M('#c8b48a')); t.rotation.y=Math.PI/4; t.position.set(-14+i*9,2.2,-10-(i%2)*5); t.castShadow=true; mina.add(t); }
    const fuego=new THREE.Mesh(new THREE.ConeGeometry(.9,2,6),B('#ff8a2a')); fuego.position.set(0,1,0); mina.add(fuego); const fh=halo('rgba(255,150,50,.9)',10); fh.position.set(0,1.6,0); mina.add(fh);
    const sarten=new THREE.Mesh(new THREE.CylinderGeometry(.9,.8,.18,12),M('#202020',{metalness:.6})); sarten.position.set(0,2.3,0); mina.add(sarten); }
  const auE=auroras(6,0);
  const mineros=[persona('#7a3a2a',{sombrero:'ala',barba:true}),persona('#3a4a6a',{sombrero:'ala'}),persona('#5a5a3a',{sombrero:'ala',barba:true})];
  // ---- F: oficina de telégrafos ----
  const OF=V(2000,0,0), ofi=new THREE.Group(); ofi.position.copy(OF); scene.add(ofi);
  { const s=new THREE.Mesh(new THREE.BoxGeometry(30,.4,30),M('#4a3a2a')); s.receiveShadow=true; ofi.add(s); const fondo=new THREE.Mesh(new THREE.BoxGeometry(30,16,.4),M('#5a4a3a')); fondo.position.set(0,8,-8); ofi.add(fondo);
    const ventana=new THREE.Mesh(new THREE.PlaneGeometry(5,4),B('#58f0a0')); ventana.position.set(-5,8,-7.7); ofi.add(ventana); const marco=new THREE.Mesh(new THREE.BoxGeometry(5.4,4.4,.2),M('#2a1a10')); marco.position.set(-5,8,-7.85); ofi.add(marco);
    const mesa=new THREE.Mesh(new THREE.BoxGeometry(8,.3,3.4),M('#6a4a2a')); mesa.position.set(1,2.0,-4); mesa.castShadow=true; ofi.add(mesa);
    for(const [x,z] of [[-2.6,-5.4],[4.6,-5.4],[-2.6,-2.6],[4.6,-2.6]]){ const p=new THREE.Mesh(new THREE.BoxGeometry(.3,2,.3),M('#5a3a1a')); p.position.set(x,1,z); ofi.add(p); }
    const cables=new THREE.Mesh(new THREE.BoxGeometry(.08,.08,12),B('#111')); cables.rotation.y=Math.PI/2; cables.position.set(-1,7.6,-7.6); ofi.add(cables); }
  const llave=new THREE.Group(); { const b=new THREE.Mesh(new THREE.BoxGeometry(1.4,.25,.7),M('#3a2a1a')), p=new THREE.Mesh(new THREE.BoxGeometry(1.2,.12,.16),M('#c8a040',{metalness:.7,roughness:.3})); p.position.set(.1,.32,0); llave.add(b,p); llave.userData.p=p; } llave.position.set(OF.x+1.6,2.3,OF.z-3.6); scene.add(llave);
  const pilas=[...Array(4)].map((_,i)=>{ const g=new THREE.Group(); const v=new THREE.Mesh(new THREE.CylinderGeometry(.42,.42,1.2,12),new THREE.MeshStandardMaterial({color:'#9fd4e0',transparent:true,opacity:.55,roughness:.1})); const l=new THREE.Mesh(new THREE.CylinderGeometry(.36,.36,.8,12),M('#2a3a4a')); l.position.y=-.15; g.add(v,l); g.position.set(OF.x-1.8+i*1.05,2.75,OF.z-4.8); scene.add(g); return g; });
  const operador=persona('#3f5a8a',{sombrero:null,s:1.1}); operador.position.set(OF.x+1.8,0,OF.z-6.0); operador.rotation.y=0;
  const visera=new THREE.Mesh(new THREE.CylinderGeometry(.5,.55,.12,10,1,true),B('#2a8a4a',{transparent:true,opacity:.8,side:THREE.DoubleSide})); visera.position.y=2.72; operador.add(visera);
  // ---- G: la Tierra de hoy con satélites ----
  const HY=V(0,0,-9000), hoy=new THREE.Group(); hoy.position.copy(HY); scene.add(hoy);
  const globo2=new THREE.Mesh(new THREE.SphereGeometry(40,48,32),new THREE.MeshStandardMaterial({map:tTex,roughness:.8})); hoy.add(globo2); const atm2=halo('rgba(110,170,255,.6)',120); hoy.add(atm2);
  const lucesG=new THREE.BufferGeometry(); { const p=[]; for(let i=0;i<1400;i++){ const u=rnd(i)*2-1, a=rnd(i*3)*Math.PI*2, r=40.4, s=Math.sqrt(1-u*u); const x=Math.cos(a)*s*r, y=u*r*.8, z=Math.sin(a)*s*r; if(x>-5) continue; p.push(x,y,z); } lucesG.setAttribute('position',new THREE.Float32BufferAttribute(p,3)); }
  const luces=new THREE.Points(lucesG,new THREE.PointsMaterial({color:'#ffd27a',size:1.4,sizeAttenuation:false,transparent:true})); hoy.add(luces);
  const sats=[...Array(7)].map((_,i)=>{ const g=new THREE.Group(); const c=new THREE.Mesh(new THREE.BoxGeometry(1.2,1.2,1.6),M('#d8d8d8',{metalness:.6})); const p=new THREE.Mesh(new THREE.BoxGeometry(5,.06,1.4),M('#2a4aa8',{metalness:.4})); g.add(c,p); hoy.add(g); g.userData={r:52+i*4,f:i*.9,inc:(rnd(i)-.5)*1.2}; return g; });
  const solLejos=halo('rgba(255,200,120,1)',140); solLejos.position.set(360,60,-260); hoy.add(solLejos);
  // ---- utilidades ----
  const mira=(p,o)=>{ cam.position.copy(p); cam.lookAt(o); };
  const todos=[auA,auD,auE,chispas];
  function mundo(nombre){ // ambiente por decorado
    todos.forEach(g=>g.visible=false); destellos.forEach(d=>d.visible=false); cme.visible=false; calida.intensity=0; solLuz.intensity=0; estrellas.visible=true; scene.fog=null;
    luna.intensity=1.3; hemi.intensity=.8; hemi.color.set('#7fa0d0'); scene.background=new THREE.Color('#05070f');
    if(nombre==='espacio'||nombre==='hoy'){ luna.intensity=0; hemi.intensity=.08; solLuz.intensity=nombre==='espacio'?3:0; }
    if(nombre==='hoy'){ luna.intensity=1.6; luna.position.set(HY.x+300,HY.y+60,HY.z-200); luna.target.position.copy(HY); luna.color.set('#fff2dc'); } else { luna.color.set('#b8c8ff'); luna.target.position.set(0,0,0); }
    if(nombre==='obs'){ estrellas.visible=false; scene.background=new THREE.Color('#2a2016'); hemi.intensity=1.1; hemi.color.set('#ffe2b8'); calida.intensity=4; calida.position.set(OB.x+1,9,OB.z+3); luna.intensity=0; }
    if(nombre==='ofi'){ estrellas.visible=false; scene.background=new THREE.Color('#22180e'); hemi.intensity=1.1; hemi.color.set('#ffe2b8'); calida.intensity=4; calida.position.set(OF.x+1,8,OF.z+1); luna.intensity=0; }
  }
  function verdor(int){ hemi.color.set('#78e8b0'); hemi.intensity=.6+int*.5; }
  return [
   // 0 — EN 1859: grúa desde el pueblo hacia el cielo con auroras; chispas en los cables
   (k,t)=>{ mundo('pueblo'); auA.visible=true; ondear(auA,t,1); verdor(1); luna.position.set(-60,90,40); chispear(V(-26,11.6,10-Math.floor(t*3)%6*14),t,1.4);
        const a=eio(k01(k,0,5.8)); mira(V(lerp(18,8,a),lerp(4,24,a),lerp(70,90,a)),V(-10,lerp(8,70,a),-80)); },
   // 1 — Carrington en su observatorio dibuja las manchas del Sol (dolly hacia la mesa)
   (k,t)=>{ mundo('obs'); quieto(carrington); carrington.userData.bR.rotation.x=-1.1+Math.sin(t*6)*.12;
        const a=eio(k01(k,0,3.9)); mira(V(OB.x+lerp(-6,0,a),lerp(8,4.2,a),OB.z+lerp(16,7.5,a)),V(OB.x+3.3,lerp(4.5,3,a),OB.z+.6)); },
   // 2 — dos destellos blancos en la imagen del Sol: crash zoom
   (k,t)=>{ mundo('obs'); quieto(carrington); carrington.userData.bR.rotation.x=-1.6; carrington.userData.ca.rotation.x=-.25;
        const f=k01(k,.4,1.2); destellos.forEach((d,i)=>{ d.visible=f>0; const s=f*(1.1+Math.sin(t*9+i)*.25)*(i?0.8:1.2); d.scale.set(s,s,1); });
        const z=eio(k01(k,0,1.1)); mira(V(OB.x+lerp(-1.5,2.9,z),lerp(4.8,3.5,z),OB.z+lerp(8,3.4,z)),V(OB.x+4.15,3.4,OB.z-.25)); },
   // 3 — espacio: la erupción y la nube de energía rumbo a la Tierra (seguimiento)
   (k,t)=>{ mundo('espacio'); const f=k01(k,.2,5); fulgor.scale.setScalar(lerp(10,140,eout(k01(k,0,.8)))*(1-k01(k,1.6,3)*.7)); cme.visible=true; nube(f); sol.rotation.y=t*.02;
        const x=lerp(-20,400,eio(k01(k,.4,5))); mira(V(SP.x+x,SP.y+90,SP.z+640),V(SP.x+x+70,SP.y,SP.z)); },
   // 4 — 17 horas después: impacto contra el campo magnético de la Tierra
   (k,t)=>{ mundo('espacio'); cme.visible=true; nube(1+k*.05); campo.children.forEach((c,i)=>{ c.material.opacity=.3+.5*Math.abs(Math.sin(t*6+i)); c.scale.set(1.6-k01(k,0,1)*.35,1,1); }); atm.material.opacity=.7+Math.sin(t*10)*.3;
        const a=eio(k01(k,0,2.7)); mira(V(SP.x+560+lerp(-70,-34,a),SP.y+lerp(26,10,a),SP.z+lerp(60,34,a)),V(SP.x+560,SP.y,SP.z)); },
   // 5 — auroras en el trópico: playa con palmeras (órbita lenta)
   (k,t)=>{ mundo('playa'); auD.visible=true; auD.position.set(PL.x,0,PL.z); ondear(auD,t,1); hemi.color.set('#ff7a90'); hemi.intensity=.7;
        isleños.forEach((p,i)=>{ quieto(p); p.position.set(PL.x-4+i*3,0,PL.z+30); p.rotation.y=Math.PI; p.userData.ca.rotation.x=-.5; p.userData.bR.rotation.x=i===1?-2.6:0; });
        const a=-.25+k*.06; mira(V(PL.x+Math.sin(a)*26,3.5,PL.z+46+Math.cos(a)*6),V(PL.x,lerp(14,40,eio(k01(k,0,3))),PL.z-40)); },
   // 6 — mineros de las Rocosas preparan el desayuno: creen que amanece
   (k,t)=>{ mundo('mina'); auE.visible=true; auE.position.set(MN.x,0,MN.z); ondear(auE,t,1); verdor(1.1); calida.intensity=2.4; calida.position.set(MN.x,3,MN.z);
        mineros.forEach((p,i)=>{ quieto(p); const a=i*2.1+.6; p.position.set(MN.x+Math.cos(a)*3.4,0,MN.z+Math.sin(a)*3.4); p.lookAt(MN.x,0,MN.z); });
        mineros[0].userData.bR.rotation.x=-1.2+Math.sin(t*4)*.15; mineros[1].userData.bL.rotation.z=.4+Math.sin(t*2)*.4; mineros[1].userData.bR.rotation.z=-.4-Math.sin(t*2)*.4; mineros[2].userData.ca.rotation.x=-.6;
        calida.intensity=1.2; const a=1.3+k*.12; mira(V(MN.x+Math.cos(a)*19,lerp(7,9,eio(k01(k,0,5))),MN.z+Math.sin(a)*19),V(MN.x,lerp(2.5,14,eio(k01(k,2,5))),MN.z-4)); },
   // 7 — chispas en el telégrafo: el operador recibe una descarga
   (k,t)=>{ mundo('ofi'); quieto(operador); const sh=Math.floor(t*8)%3===0; chispear(V(OF.x+1.7,2.7,OF.z-3.6),t,.9); chispear.call(null,V(OF.x-1,7.6,OF.z-7.5+(rnd(Math.floor(t*6))-.5)*6),t,.9,true);
        operador.userData.bR.rotation.x=sh?-2.2:-.9; operador.userData.bL.rotation.x=sh?-2.0:-.2; operador.position.z=OF.z-6.0-(sh?.25:0); llave.userData.p.rotation.z=Math.sin(t*20)*.08;
        calida.intensity=sh?5:2; calida.color.set(sh?'#bfe4ff':'#ffb36a'); const a=eio(k01(k,0,4)); mira(V(OF.x+lerp(-3,4,a),lerp(7,5.6,a),OF.z+lerp(9,5.5,a)),V(OF.x+1.4,3.0,OF.z-4.5)); },
   // 8 — desconectan las pilas y el telégrafo sigue funcionando con la corriente del cielo
   (k,t)=>{ mundo('ofi'); calida.color.set('#ffb36a'); quieto(operador); const sale=eout(k01(k,0,1.6)); pilas.forEach((p,i)=>{ p.position.set(OF.x-1.8+i*1.05-sale*3.2,2.75+Math.sin(sale*Math.PI)*.8,OF.z-4.8+sale*(i*.3)); p.visible=true; });
        operador.userData.bR.rotation.x=-1; llave.userData.p.rotation.z=(Math.floor(t*5)%2?-.12:0)*k01(k,1.6,2); chispear(V(OF.x+1.7,2.6,OF.z-3.6),t,.3,k>1.8);
        const a=eio(k01(k,0,4.4)); mira(V(OF.x+lerp(5,2,a),lerp(6,5,a),OF.z+lerp(6,3.5,a)),V(OF.x+lerp(-.5,1.6,a),3.0,OF.z-4.2)); },
   // 9 — hoy: satélites y redes eléctricas; las luces de la Tierra parpadean (alejamiento final)
   (k,t)=>{ mundo('hoy'); globo2.rotation.y=t*.03; sats.forEach((s,i)=>{ const u=s.userData, a=t*.25+u.f; s.position.set(Math.cos(a)*u.r,Math.sin(a)*u.r*u.inc*.4,Math.sin(a)*u.r); s.rotation.y=a; });
        luces.material.opacity=k<3?1:(rnd(Math.floor(t*12))>k01(k,3,6)*.9?1:.08); const a=eio(k01(k,0,7)); mira(V(HY.x+lerp(30,90,a),HY.y+lerp(14,34,a),HY.z+lerp(120,220,a)),V(HY.x+lerp(-6,0,a),HY.y,HY.z)); }
  ];
 }});
