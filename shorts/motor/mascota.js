// Mascota del canal para los vídeos 3D: «Cronos», un pequeño historiador con sombrero de explorador, gafas redondas y bufanda amarilla.
// Uso dentro de setup(): const m=MASCOTA.crear(THREE,scene); m.position.set(...); y en cada toma m.pose('saluda'|'señala'|'piensa'|'sorpresa'|'pregunta'|'quieto', t).
(function(){
const MASCOTA={ crear(THREE,scene,o={}){
  const M=(c,x={})=>new THREE.MeshStandardMaterial({color:c,roughness:.85,flatShading:true,...x});
  const g=new THREE.Group(), cuerpo=new THREE.Group(); g.add(cuerpo);
  const piel=M('#f2c9a0'), traje=M('#6b4a2e'), bufanda=M('#ffd23a'), oscuro=M('#2a1d14');
  // piernas y botas
  const pg=new THREE.BoxGeometry(.32,.7,.36); pg.translate(0,-.35,0);
  const pL=new THREE.Mesh(pg,M('#4a3a2a')), pR=new THREE.Mesh(pg,M('#4a3a2a')); pL.position.set(-.2,.75,0); pR.position.set(.2,.75,0);
  for(const p of [pL,pR]){ const b=new THREE.Mesh(new THREE.BoxGeometry(.36,.22,.5),oscuro); b.position.set(0,-.62,.06); p.add(b); }
  // torso con chaqueta y bufanda
  const to=new THREE.Mesh(new THREE.CylinderGeometry(.42,.5,.95,10),traje); to.position.y=1.2;
  const bu=new THREE.Mesh(new THREE.TorusGeometry(.36,.12,6,14),bufanda); bu.rotation.x=Math.PI/2; bu.position.y=1.66;
  const cola=new THREE.Mesh(new THREE.BoxGeometry(.18,.5,.08),bufanda); cola.position.set(.22,1.42,.4); cola.rotation.z=.25;
  // cabeza grande (estilo cabezón del canal)
  const ca=new THREE.Group(); ca.position.y=2.25;
  const cr=new THREE.Mesh(new THREE.IcosahedronGeometry(.62,2),piel); ca.add(cr);
  const ojoG=new THREE.SphereGeometry(.1,10,8), blanco=M('#ffffff',{flatShading:false}), neg=M('#151515',{flatShading:false});
  const ojos=[-1,1].map(s=>{ const e=new THREE.Mesh(ojoG,blanco); e.position.set(s*.22,.06,.55); const p=new THREE.Mesh(new THREE.SphereGeometry(.055,8,6),neg); p.position.z=.07; e.add(p); ca.add(e); return e; });
  const gafas=[-1,1].map(s=>{ const r=new THREE.Mesh(new THREE.TorusGeometry(.15,.025,6,16),M('#3a2a1a')); r.position.set(s*.22,.06,.6); ca.add(r); return r; });
  const puente=new THREE.Mesh(new THREE.BoxGeometry(.14,.03,.03),M('#3a2a1a')); puente.position.set(0,.07,.62); ca.add(puente);
  const boca=new THREE.Mesh(new THREE.TorusGeometry(.12,.025,6,12,Math.PI),M('#7a2a2a')); boca.rotation.z=Math.PI; boca.position.set(0,-.2,.58); ca.add(boca);
  const bocaO=new THREE.Mesh(new THREE.SphereGeometry(.08,8,6),M('#5a1a1a')); bocaO.scale.set(1,1.2,.4); bocaO.position.set(0,-.22,.58); bocaO.visible=false; ca.add(bocaO);
  const ala=new THREE.Mesh(new THREE.CylinderGeometry(.95,.95,.06,16),M('#a07a4a')); ala.position.y=.45; const copa=new THREE.Mesh(new THREE.CylinderGeometry(.48,.56,.42,14),M('#a07a4a')); copa.position.y=.66;
  const cinta=new THREE.Mesh(new THREE.CylinderGeometry(.565,.565,.1,14),M('#5a3a1a')); cinta.position.y=.5; ca.add(ala,copa,cinta);
  // brazos con pivote en el hombro
  const bg=new THREE.BoxGeometry(.2,.75,.22); bg.translate(0,-.36,0);
  const bL=new THREE.Mesh(bg,traje), bR=new THREE.Mesh(bg,traje); bL.position.set(-.55,1.58,0); bR.position.set(.55,1.58,0);
  for(const b of [bL,bR]){ const m=new THREE.Mesh(new THREE.SphereGeometry(.13,8,6),piel); m.position.y=-.78; b.add(m); }
  cuerpo.add(pL,pR,to,bu,cola,ca,bL,bR); g.traverse(m=>{ if(m.isMesh) m.castShadow=true; });
  g.scale.setScalar(o.s||1); scene.add(g);
  g.pose=function(tipo,t=0){ // gestos sencillos y legibles en móvil
    bL.rotation.set(0,0,0); bR.rotation.set(0,0,0); ca.rotation.set(0,0,0); cuerpo.position.y=0; boca.visible=true; bocaO.visible=false; ojos.forEach(e=>e.scale.setScalar(1));
    cuerpo.position.y=Math.abs(Math.sin(t*2.2))*.04; // respiración
    if(tipo==='saluda'){ bR.rotation.z=2.6+Math.sin(t*9)*.35; }
    if(tipo==='señala'){ bR.rotation.set(-1.45,0,.35); ca.rotation.y=-.35; }
    if(tipo==='piensa'){ bR.rotation.set(-2.3,0,-.6); ca.rotation.z=.18+Math.sin(t*1.5)*.04; }
    if(tipo==='sorpresa'){ bL.rotation.z=-2.4; bR.rotation.z=2.4; boca.visible=false; bocaO.visible=true; ojos.forEach(e=>e.scale.setScalar(1.35)); cuerpo.position.y=.08+Math.abs(Math.sin(t*14))*.06; }
    if(tipo==='pregunta'){ bL.rotation.z=-.9; bR.rotation.z=.9; bL.rotation.x=bR.rotation.x=-.5; ca.rotation.z=Math.sin(t*2)*.12; }
    if(tipo==='camina'){ const a=Math.sin(t*8); pL.rotation.x=a*.6; pR.rotation.x=-a*.6; bL.rotation.x=-a*.5; bR.rotation.x=a*.5; cuerpo.position.y=Math.abs(a)*.08; }
  };
  return g; } };
window.MASCOTA=MASCOTA;
})();
