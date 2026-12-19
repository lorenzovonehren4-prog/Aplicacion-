// El ejército que sobró — versión 3D: soldados low-poly con el mismo personaje en todo el vídeo, tomas de dron y planos de seguimiento.
const {clamp,lerp,k01,eio,eout,rnd,cartel}=TRES;
const TARDE=false;
TRES.run({ hot:/^(ejército|guerra|soldados|80|81|79|liechtenstein|1866|paso|montaña|nada|batalla|herido|semanas|vino|castillo|oficial|amigo|leyenda|1868|disolvió|ejército|más)$/i,
 titles:[[0.1,4.2,'¿SABÍAS QUE...?<small>EL EJÉRCITO QUE SOBRÓ</small>',150]],
 bigs:[[6.2,9.6,'1866<small>LIECHTENSTEIN</small>',250],[9.9,11.3,'80 HOMBRES',150],[17.0,19.4,'¿EL CAOS?',200],[21.3,24.6,'NI UN HERIDO',150],
   [32.8,33.6,'79',330],[33.6,34.25,'80',330],[34.25,35.1,'81',330],[35.4,38.9,'UN OFICIAL AMIGO',130],[41.6,45,'1868<small>FIN DEL EJÉRCITO</small>',230]],
 temblor:t=>(t>16.5&&t<18.8)?1.1:0,
 setup({THREE,scene,cam}){
  const V=(x,y,z)=>new THREE.Vector3(x,y,z);
  const M=(c,o={})=>new THREE.MeshStandardMaterial({color:c,roughness:.92,flatShading:true,...o});
  scene.background=new THREE.Color('#9ccbea'); scene.fog=new THREE.Fog('#cfe3ee',140,520);
  const hemi=new THREE.HemisphereLight('#fff6e6','#6f8a5a',1.15); scene.add(hemi);
  const sol=new THREE.DirectionalLight('#ffe9c8',2.7); sol.position.set(70,90,40); sol.castShadow=true; sol.shadow.mapSize.set(2048,2048);
  Object.assign(sol.shadow.camera,{left:-110,right:110,top:110,bottom:-110,far:400}); scene.add(sol); scene.add(sol.target);
  // ---- terreno: valle con un camino que serpentea ----
  const px=z=>Math.sin(z*.045)*9;
  const CZ=-120, CX=px(CZ)+30, GY=9, HZ=-150;
  const alt0=(x,z)=>{ const d=Math.abs(x-px(z)); const m=Math.pow(d/52,1.75)*44; const n=(Math.sin(x*.11+z*.07)+Math.sin(x*.05-z*.13))*1.6+Math.sin(z*.03)*2; return Math.max(0,m+n*(d>9?1:.12)); };
  const alt=(x,z)=>{ const y=alt0(x,z), r=Math.hypot(x-CX,z-CZ), w=clamp((78-r)/28,0,1), e=w*w*(3-2*w); return lerp(y,GY,e); };
  const geo=new THREE.PlaneGeometry(520,520,90,90); geo.rotateX(-Math.PI/2); const P=geo.attributes.position, col=[];
  for(let i=0;i<P.count;i++){ const x=P.getX(i), z=P.getZ(i), y=alt(x,z); P.setY(i,y); const c=new THREE.Color(y>30?'#e9eef2':y>20?'#9a948c':y>9?'#6f9a52':'#86b35c'); if(Math.abs(x-px(z))<3.2) c.set('#bba884'); col.push(c.r,c.g,c.b); }
  geo.setAttribute('color',new THREE.Float32BufferAttribute(col,3)); geo.computeVertexNormals();
  const terr=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({vertexColors:true,flatShading:true,roughness:1})); terr.receiveShadow=true; scene.add(terr);
  // pinos
  const pinos=new THREE.Group(); scene.add(pinos);
  for(let i=0;i<260;i++){ const z=(rnd(i)-.5)*400, x=px(z)+(rnd(i*3)>.5?1:-1)*(12+rnd(i*5)*60); const y=alt(x,z); if(y>22||Math.hypot(x-CX,z-CZ)<95) continue; const g=new THREE.Group(); const h=4+rnd(i*7)*4;
    const tr=new THREE.Mesh(new THREE.CylinderGeometry(.25,.35,1.4,5),M('#5a3d24')); tr.position.y=.7; const c1=new THREE.Mesh(new THREE.ConeGeometry(1.9,h*.7,7),M('#2f6b3a')); c1.position.y=1.4+h*.35; const c2=new THREE.Mesh(new THREE.ConeGeometry(1.4,h*.55,7),M('#3a7a44')); c2.position.y=1.4+h*.7;
    g.add(tr,c1,c2); g.position.set(x,y,z); g.traverse(m=>m.castShadow=true); pinos.add(g); }
  // ---- personaje: el soldado del canal (mismo en todo el vídeo) ----
  function soldado(az='#2d5fb4',o={}){ const g=new THREE.Group(); const piel=M('#f0c8a0');
    const pierL=new THREE.Mesh(new THREE.BoxGeometry(.34,.9,.38),M('#f4f4f4')), pierR=pierL.clone(); pierL.position.set(-.2,.45,0); pierR.position.set(.2,.45,0);
    const cu=new THREE.Mesh(new THREE.CylinderGeometry(.46,.5,1.1,8),M(az)); cu.position.y=1.45; const cin=new THREE.Mesh(new THREE.CylinderGeometry(.5,.5,.12,8),M('#f2e6c8')); cin.position.y=1.15;
    const ca=new THREE.Mesh(new THREE.IcosahedronGeometry(.42,1),piel); ca.position.y=2.35;
    const sh=new THREE.Mesh(new THREE.CylinderGeometry(.34,.4,.55,8),M(o.gorra||'#1c2a52')); sh.position.y=2.85; const pl=new THREE.Mesh(new THREE.SphereGeometry(.09,6,5),M('#ffd23a')); pl.position.set(0,3.2,.1);
    const brL=new THREE.Mesh(new THREE.BoxGeometry(.2,.95,.22),M(az)), brR=brL.clone(); brL.geometry=brL.geometry.clone(); brL.geometry.translate(0,-.4,0); brR.geometry=brL.geometry; brL.position.set(-.62,1.85,0); brR.position.set(.62,1.85,0);
    const fus=new THREE.Mesh(new THREE.BoxGeometry(.09,1.9,.09),M('#4a3220')); fus.position.set(.62,1.55,.15); fus.rotation.x=.1;
    g.add(pierL,pierR,cu,cin,ca,sh,pl,brL,brR,fus); g.userData={pierL,pierR,brL,brR,ca,fus}; g.traverse(m=>m.castShadow=true); g.scale.setScalar(o.s||1); return g; }
  function anda(s,t,v=1){ const u=s.userData, a=Math.sin(t*7*v); u.pierL.rotation.x=a*.6; u.pierR.rotation.x=-a*.6; u.brL.rotation.x=-a*.5; u.brR.rotation.x=a*.5; s.position.y+=Math.abs(a)*.12; }
  const colores=['#2d5fb4','#2a58a8','#3466bd'];
  const ejercito=[...Array(80)].map((_,i)=>{ const s=soldado(colores[i%3]); scene.add(s); return s; });
  const oficial=soldado('#b3262e',{gorra:'#f2f0ea',s:1.12}); scene.add(oficial); const comand=soldado('#1d2f66',{gorra:'#111',s:1.15}); scene.add(comand);
  const colocar=(s,x,z,ry=0)=>{ s.position.set(x,alt(x,z),z); s.rotation.y=ry; };
  // ---- decorados ----
  const hito=new THREE.Mesh(new THREE.BoxGeometry(1.2,3,.8),M('#a79f94')); hito.castShadow=true; scene.add(hito); { const z=-30; hito.position.set(px(z)+5,alt(px(z)+5,z)+1.5,z); }
  const cabana=new THREE.Group(); { const b=new THREE.Mesh(new THREE.BoxGeometry(9,5,7),M('#8a5a36')); b.position.y=2.5; const t=new THREE.Mesh(new THREE.ConeGeometry(7,3.4,4),M('#6a3a22')); t.rotation.y=Math.PI/4; t.scale.set(1,1,.8); t.position.y=6.6; cabana.add(b,t); cabana.traverse(m=>m.castShadow=true); const z=HZ; cabana.position.set(px(z)-14,alt(px(z)-14,z),z); scene.add(cabana); }
  const mesa=new THREE.Mesh(new THREE.BoxGeometry(5,.25,2.2),M('#6a4a2a')); mesa.castShadow=true; { const z=HZ+8, x=px(z)-5; mesa.position.set(x,alt(x,z)+1.5,z); scene.add(mesa); for(let i=0;i<5;i++){ const c=new THREE.Mesh(new THREE.CylinderGeometry(.18,.14,.5,7),M(i%2?'#b3262e':'#e8d9b5')); c.position.set(x-1.8+i*.9,alt(x,z)+1.9,z+(i%2?.5:-.5)); scene.add(c); } }
  // castillo de Vaduz (simplificado) en una loma
  const castillo=new THREE.Group(); { const m1=M('#e7dcc4'), m2=M('#b5502e'); const mk=(w,h,d,x,y,z,mm)=>{ const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),mm||m1); b.position.set(x,y+h/2,z); castillo.add(b); return b; };
    mk(26,13,14,0,0,0); mk(8,22,8,-11,0,-2); mk(7,26,7,11,0,3); mk(14,8,10,2,13,-1); 
    for(const [x,h,z] of [[-11,22,-2],[11,26,3]]){ const t=new THREE.Mesh(new THREE.ConeGeometry(6,8,8),m2); t.position.set(x,h+4,z); castillo.add(t); }
    const pu=new THREE.Mesh(new THREE.BoxGeometry(5,8,.6),M('#4a3220')); pu.position.set(0,4,7.2); castillo.add(pu); castillo.traverse(m=>m.castShadow=m.receiveShadow=true);
    }
  castillo.position.set(CX,GY,CZ); scene.add(castillo);
  const cs={}; ['79','80','81','?','OFICIAL'].forEach(k=>{ cs[k]=cartel(k,{size:110,col:'#fff',alto:2.6}); cs[k].visible=false; scene.add(cs[k]); });
  const humoMat=M('#58525a'); const nubes=[...Array(14)].map((_,i)=>{ const m=new THREE.Mesh(new THREE.IcosahedronGeometry(1,1),humoMat); m.visible=false; scene.add(m); return m; });
  // ---- utilidades de cámara y luz ----
  const mira=(p,o)=>{ const g=alt(p.x,p.z)+3; if(p.y<g) p.y=g; cam.position.copy(p); cam.lookAt(o); };
  const dia=(h=0.45,c='#9ccbea',inte=2.7)=>{ if(TARDE){ h=.07+h*.22; if(c==='#9ccbea') c='#f1b27e'; inte*=1.05; } sol.color.set(TARDE?'#ff9a4d':'#ffe9c8'); hemi.color.set(TARDE?'#ffd2a8':'#fff6e6'); const a=h*Math.PI; sol.position.set(Math.cos(a)*90,Math.sin(a)*90+10,40); sol.intensity=inte; scene.background.set(c); scene.fog.color.set(c).lerp(new THREE.Color('#ffffff'),.3); sol.target.position.set(0,0,-40); };
  // formación de columna: 20 filas × 4, avanzando por el camino
  function columna(t,vel=7,z0=70){ ejercito.forEach((s,i)=>{ const f=Math.floor(i/4), c=i%4; const z=z0-(vel*t)-f*2.6; const x=px(z)+(c-1.5)*1.7; colocar(s,x,z,Math.atan2(px(z-1)-px(z),-1)+Math.PI); s.visible=true; anda(s,t+i*.13); }); oficial.visible=false; comand.visible=false; }
  function reposo(){ ejercito.forEach(s=>s.visible=false); oficial.visible=false; comand.visible=false; nubes.forEach(n=>n.visible=false); Object.values(cs).forEach(c=>c.visible=false); }
  return [
   // 0 — dron sobre la columna que marcha por el valle
   (k,t)=>{ reposo(); dia(.35); columna(t); const a=eio(k01(k,0,5.6)); const zc=70-7*t-20; mira(V(px(zc)+lerp(60,26,a),lerp(95,38,a),zc+lerp(70,34,a)),V(px(zc),2,zc)); },
   // 1 — el castillo: grúa ascendente, «unos 80 hombres»
   (k,t)=>{ reposo(); dia(.4); ejercito.forEach((s,i)=>{ const x=CX-30+(i%20)*3.1, z=CZ+18+Math.floor(i/20)*3; colocar(s,x,z,0); s.visible=true; s.userData.brR.rotation.x=0; s.userData.brL.rotation.x=0; });
        const a=eio(k01(k,0,5.2)); mira(V(lerp(CX-70,CX+30,a),lerp(7,52,a),lerp(CZ+80,CZ+62,a)),V(CX,lerp(8,20,a),CZ+4)); },
   // 2 — marcha hacia el paso: plano de seguimiento lateral
   (k,t)=>{ reposo(); dia(.42); columna(t+3,7,70); const zc=70-7*(t+3)-12; const a=k01(k,0,4.7); mira(V(px(zc)-lerp(16,22,a),lerp(5,9,a),zc+6),V(px(zc),3,zc-6)); },
   // 3 — ¿el caos?: cielo tormentoso, crash zoom y temblor
   (k,t)=>{ reposo(); const z=-30; dia(.12,'#6b5a5e',1.6); hemi.intensity=.7; ejercito.forEach((s,i)=>{ const x=px(z)+((i%8)-3.5)*1.9, zz=z-Math.floor(i/8)*2.6; colocar(s,x,zz+4,Math.PI); s.visible=true; s.userData.brR.rotation.x=-2.4; s.userData.brL.rotation.x=-2.4; });
        nubes.forEach((n,i)=>{ const e=eout(k01(k,.3+i*.05,2)); n.visible=e>0; n.position.set(px(-70)+(rnd(i)-.5)*40,12+rnd(i*3)*18,-75-rnd(i*7)*20); n.scale.setScalar(2+e*5+rnd(i)*2); });
        const c=eio(k01(k,0,2.8)); mira(V(px(z),lerp(8,4,c),lerp(30,6,c)),V(px(-70),lerp(14,8,c),-75)); },
   // 4 — nada: sol, calma, los soldados se relajan frente a la cabaña
   (k,t)=>{ reposo(); dia(.45); hemi.intensity=1.15; ejercito.forEach((s,i)=>{ const x=px(HZ+8)-6+((i%10)-4.5)*1.9, z=HZ+8+Math.floor(i/10)*2.2+3; colocar(s,x,z,Math.PI*.9+Math.sin(i)*.3); s.visible=true; s.userData.brR.rotation.x=-.4; s.userData.brL.rotation.x=.1; s.position.y+=Math.abs(Math.sin(t*1.4+i))*.05; });
        const a=eio(k01(k,0,5)); mira(V(px(HZ+8)+lerp(30,13,a),lerp(7,4.5,a),HZ+8+lerp(30,15,a)),V(px(HZ+8)-6,9,HZ+8+4)); },
   // 5 — semanas: sol acelerado, órbita en torno a la cabaña
   (k,t)=>{ reposo(); const h=.1+k01(k,0,3.4)*.8; dia(h,h<.2||h>.85?'#e8a878':'#9ccbea',2.4); ejercito.forEach((s,i)=>{ const x=px(HZ+8)-6+((i%10)-4.5)*1.9, z=HZ+8+Math.floor(i/10)*2.2+3; colocar(s,x,z,Math.PI*.9); s.visible=true; s.userData.brR.rotation.x=-.4; });
        const a=k*.42; mira(V(px(HZ+8)-5+Math.cos(a)*36,15,HZ+8+Math.sin(a)*36),V(px(HZ+8)-5,3,HZ+8)); },
   // 6 — la cuenta delante del castillo: 79, 80, 81
   (k,t)=>{ reposo(); dia(.4); const fz=CZ+18; ejercito.forEach((s,i)=>{ colocar(s,CX-31+i*.78,fz,0); s.visible=true; s.userData.brR.rotation.x=0; s.userData.brL.rotation.x=0; });
        comand.visible=true; colocar(comand,CX-34.5,fz-3,Math.PI/2); const n=t<32.8?-1:t<33.6?0:t<34.25?1:2; const lab=['79','80','81']; for(let q=0;q<3;q++){ const c=cs[lab[q]]; c.visible=(n===q); c.position.set(CX-31+(78+q)*.78,GY+6.5,fz); }
        oficial.visible=t>=34.25; colocar(oficial,CX-31+81*.78,fz,0); const e=eio(k01(k,0,6)); mira(V(lerp(CX-44,CX+40,e),lerp(8,11,e),fz+lerp(22,26,e)),V(lerp(CX-20,CX+22,e),GY+9,fz)); },
   // 7 — el oficial amigo: primer plano orbitando
   (k,t)=>{ reposo(); dia(.38); oficial.visible=true; const oz=CZ+18; colocar(oficial,CX,oz,.4); oficial.userData.brL.rotation.z=Math.sin(t*5)*.5+.9; for(let i=0;i<14;i++){ const s=ejercito[i]; s.visible=true; colocar(s,CX-8+(i%7)*2.4,oz-4-Math.floor(i/7)*2.6,0); }
        const a=-.6+k*.22; mira(V(CX+Math.sin(a)*9,GY+lerp(4.5,7,eio(k01(k,0,4))),oz+Math.cos(a)*9),V(CX,GY+3.3,oz)); },
   // 8 — fin: el dron sube y se aleja; vuelve a la imagen inicial (bucle)
   (k,t)=>{ reposo(); dia(.35); ejercito.forEach((s,i)=>{ const f=Math.floor(i/4), c=i%4, z=70-7*t*.0-f*2.6, x=px(z)+(c-1.5)*1.7; colocar(s,x,z,Math.PI); s.visible=true; anda(s,t+i*.13); });
        const a=eio(k01(k,0,5.7)); const zc=70-20; mira(V(px(zc)+lerp(12,60,a),lerp(18,95,a),zc+lerp(20,70,a)),V(px(zc),2,zc)); }
  ];
 }});
