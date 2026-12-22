// Personajes 3D del canal (estilo dibujo animado: formas redondas, sombreado en escalones, contorno y cara con expresiones).
// MASCOTA.crear(THREE,scene,{s})            -> «Cronos», el historiador del canal: m.pose(tipo,t)
// MASCOTA.persona(THREE,scene,{ropa,...})   -> personaje: p.cara('normal'|'alarma'|'duda'|'alivio'|'sorpresa', t)
(function(){
let rampa=null;
function kit(THREE){
  if(!rampa){ const d=new Uint8Array([110,110,110,255, 180,180,180,255, 232,232,232,255, 255,255,255,255]); rampa=new THREE.DataTexture(d,4,1,THREE.RGBAFormat); rampa.magFilter=rampa.minFilter=THREE.NearestFilter; rampa.needsUpdate=true; }
  const M=(c)=>new THREE.MeshToonMaterial({color:c,gradientMap:rampa});
  const tinta=new THREE.MeshBasicMaterial({color:'#140c08',side:THREE.BackSide});
  // malla con contorno (cáscara invertida un poco más grande)
  const O=(geo,mat,g=.045)=>{ const m=new THREE.Mesh(geo,mat); m.castShadow=true; m.receiveShadow=false; if(g){ geo.computeBoundingBox(); const b=geo.boundingBox, s=new THREE.Vector3(), c=new THREE.Vector3(); b.getSize(s); b.getCenter(c);
      const h=geo.clone(); h.translate(-c.x,-c.y,-c.z); h.scale((s.x+g*2)/Math.max(s.x,.001),(s.y+g*2)/Math.max(s.y,.001),(s.z+g*2)/Math.max(s.z,.001)); h.translate(c.x,c.y,c.z); m.add(new THREE.Mesh(h,tinta)); } return m; };
  const esf=(r,a=24,b=18)=>new THREE.SphereGeometry(r,a,b), cap=(r,l)=>new THREE.CapsuleGeometry(r,l,8,18), cil=(a,b,h,n=24)=>new THREE.CylinderGeometry(a,b,h,n);
  return {M,O,esf,cap,cil};
}
// cara común: ojos grandes con brillo, cejas móviles, boca (sonrisa, recta, abierta) y parpadeo
function cara(THREE,K,cabeza,R){
  const {M,O,esf}=K, blanco=new THREE.MeshBasicMaterial({color:'#ffffff'}), neg=new THREE.MeshBasicMaterial({color:'#1a120c'});
  const ojos=[-1,1].map(s=>{ const o=new THREE.Group(); o.position.set(s*R*.36,R*.08,R*.88);
    const b=new THREE.Mesh(esf(R*.2),blanco); b.scale.set(1,1.18,.55); const borde=new THREE.Mesh(esf(R*.225),new THREE.MeshBasicMaterial({color:'#140c08'})); borde.scale.set(1,1.18,.4); borde.position.z=-R*.015;
    const p=new THREE.Mesh(esf(R*.11),neg); p.position.z=R*.085; p.scale.set(1,1.15,.55); const l=new THREE.Mesh(esf(R*.038,8,8),blanco); l.position.set(R*.04,R*.055,R*.16);
    o.add(borde,b,p,l); o.userData={p,l}; cabeza.add(o); return o; });
  const cejas=[-1,1].map(s=>{ const c=new THREE.Mesh(K.cap(R*.04,R*.24),neg); c.rotation.z=Math.PI/2; const g=new THREE.Group(); g.add(c); g.position.set(s*R*.36,R*.38,R*.93); cabeza.add(g); return g; });
  const sonrisa=new THREE.Mesh(new THREE.TorusGeometry(R*.19,R*.035,8,20,Math.PI),neg); sonrisa.rotation.z=Math.PI; sonrisa.position.set(0,-R*.3,R*.93);
  const recta=new THREE.Mesh(K.cap(R*.035,R*.22),neg); recta.rotation.z=Math.PI/2; recta.position.set(0,-R*.38,R*.91);
  const abierta=new THREE.Mesh(esf(R*.15),new THREE.MeshBasicMaterial({color:'#5a1616'})); abierta.scale.set(1,1.3,.45); abierta.position.set(0,-R*.38,R*.88);
  const nariz=O(esf(R*.085,12,10),M('#e9a983'),0); nariz.position.set(0,-R*.1,R*.99);
  for(const s of [-1,1]){ const col=new THREE.Mesh(new THREE.CircleGeometry(R*.12,16),new THREE.MeshBasicMaterial({color:'#ff7f6a',transparent:true,opacity:.35})); col.position.set(s*R*.6,-R*.2,R*.8); col.rotation.y=s*.62; cabeza.add(col); }
  cabeza.add(sonrisa,recta,abierta,nariz);
  return function(tipo='normal',t=0){
    const par=((t*.9)%3.1)<.09?.12:1, ab={normal:1,alarma:1.3,duda:.92,alivio:.55,sorpresa:1.35}[tipo]??1;
    ojos.forEach(o=>{ o.scale.set(1,ab*par,1); o.userData.p.position.x=tipo==='duda'?R*.06:Math.sin(t*.7)*R*.02; });
    cejas.forEach((c,i)=>{ const s=i?1:-1; c.position.y=R*(.38+(tipo==='alarma'||tipo==='sorpresa'?.14:0)+(tipo==='duda'&&i?.12:0)); c.rotation.z=tipo==='alarma'?s*.3:tipo==='duda'?(i?-.18:-.12):tipo==='alivio'?-s*.1:0; });
    sonrisa.visible=tipo==='normal'||tipo==='alivio'; recta.visible=tipo==='duda'; abierta.visible=tipo==='alarma'||tipo==='sorpresa';
    abierta.scale.y=1.3+Math.sin(t*9)*.12; recta.rotation.z=Math.PI/2+.14; };
}
// cuerpo común: pies en y=0, cabeza en y≈2.35, brazos con pivote en el hombro
function cuerpo(THREE,K,{ropa,pant,piel='#f6c79c',R=.56,cuello='#f4f0e6'}){
  const {M,O,esf,cap,cil}=K, g=new THREE.Group(), c=new THREE.Group(); g.add(c);
  const pierna=(x)=>{ const geo=cap(.17,.46); geo.translate(0,-.36,0); const p=O(geo,M(pant)); p.position.set(x,.82,0); const bota=O(esf(.21),M('#24160e'),.035); bota.scale.set(1,.7,1.35); bota.position.set(0,-.68,.08); p.add(bota); c.add(p); return p; };
  const pL=pierna(-.21), pR=pierna(.21);
  const torso=O(cil(.34,.5,.92),M(ropa)); torso.position.y=1.24; const hombros=O(esf(.35),M(ropa),0); hombros.scale.set(1.12,.62,1); hombros.position.y=1.68;
  const cint=O(cil(.485,.5,.13),M('#2a1a10'),.02); cint.position.y=.9; const heb=new THREE.Mesh(new THREE.BoxGeometry(.17,.13,.05),M('#e8c040')); heb.position.set(0,.9,.5);
  const cu=O(cil(.2,.25,.14),M(cuello),.02); cu.position.y=1.82; c.add(torso,hombros,cint,heb,cu);
  for(let i=0;i<3;i++){ const b=new THREE.Mesh(esf(.042,8,8),M('#e8c040')); b.position.set(0,1.55-i*.2,.37+i*.036); c.add(b); }
  const ca=new THREE.Group(); ca.position.y=2.34; const cr=O(esf(R,32,24),M(piel),.05); cr.scale.set(1,.98,.96); ca.add(cr);
  for(const s of [-1,1]){ const o=O(esf(R*.17,12,10),M(piel),.025); o.position.set(s*R*.99,-R*.02,0); ca.add(o); }
  const brazo=(x)=>{ const geo=cap(.125,.46); geo.translate(0,-.34,0); const b=O(geo,M(ropa),.04); b.position.set(x,1.66,0); const puño=O(cil(.14,.14,.1),M(cuello),.015); puño.position.y=-.64; const mano=O(esf(.15),M(piel),.03); mano.position.y=-.79; b.add(puño,mano); c.add(b); return b; };
  const bL=brazo(-.52), bR=brazo(.52);
  c.add(ca); return {g,c,ca,pL,pR,bL,bR,R};
}
const MASCOTA={
 persona(THREE,scene,o={}){
  const K=kit(THREE), {M,O,esf,cil}=K, P=cuerpo(THREE,K,{ropa:o.ropa||'#4f6446',pant:o.pant||'#34402f',piel:o.piel}), R=P.R;
  const pelo=O(new THREE.SphereGeometry(R*1.04,28,14,0,Math.PI*2,0,Math.PI*.36),M(o.pelo||'#4a2e18'),.02); pelo.rotation.x=-.28; P.ca.add(pelo);
  if(o.barba){ const b=O(esf(R*.5,20,14),M(o.barba),.02); b.scale.set(1.05,.85,.6); b.position.set(0,-R*.62,R*.5); P.ca.add(b); }
  if(o.largo){ const h=O(esf(R*.9,20,14),M(o.pelo||'#4a2e18'),.025); h.scale.set(1.12,1.25,.7); h.position.set(0,-R*.3,-R*.45); P.ca.add(h); }
  if(o.falda){ const f=O(cil(.42,.82,1.0),M(o.ropa||'#a04a6a'),.035); f.position.y=.58; P.c.add(f); P.pL.visible=P.pR.visible=false; }
  const S=o.sombrero;
  if(S==='corona'){ const a=O(cil(R*.62,R*.55,R*.34,20),M('#ffcc22'),.025); a.position.y=R*1.08; P.ca.add(a); for(let i=0;i<6;i++){ const q=O(new THREE.ConeGeometry(R*.11,R*.32,8),M('#ffcc22'),.012); q.position.set(Math.cos(i*1.047)*R*.52,R*1.4,Math.sin(i*1.047)*R*.52); P.ca.add(q); } }
  if(S==='copa'){ const a=O(cil(R*1.15,R*1.15,.06),M('#161616'),.025), b=O(cil(R*.66,R*.7,R*1.1),M('#161616'),.025); a.position.y=R*.82; b.position.y=R*1.38; P.ca.add(a,b); }
  if(S==='paja'){ const a=O(cil(R*1.45,R*1.5,.07),M('#e0bc6a'),.03), b=O(cil(R*.6,R*.72,R*.55),M('#e0bc6a'),.025); a.position.y=R*.8; b.position.y=R*1.1; P.ca.add(a,b); }
  if(S==='casco'){ const a=O(new THREE.SphereGeometry(R*1.12,24,14,0,Math.PI*2,0,Math.PI*.42),M(o.color||'#8a9098'),.035); a.position.y=R*.06; a.rotation.x=-.22; P.ca.add(a); }
  if(S==='cresta'){ const a=O(new THREE.SphereGeometry(R*1.12,24,14,0,Math.PI*2,0,Math.PI*.4),M('#c8a040'),.035); a.rotation.x=-.2; const c=O(new THREE.TorusGeometry(R*.9,R*.16,8,20,Math.PI),M('#c0261e'),.02); c.rotation.y=Math.PI/2; c.position.y=R*.34; P.ca.add(a,c); }
  if(S==='nemes'){ const a=O(new THREE.SphereGeometry(R*1.12,24,14,0,Math.PI*2,0,Math.PI*.4),M('#e8b820'),.03); a.rotation.x=-.3; P.ca.add(a); for(const q of [-1,1]){ const l=O(new THREE.BoxGeometry(R*.34,R*1.3,R*.3),M('#2a50a8'),.02); l.position.set(q*R*.95,-R*.3,R*.1); P.ca.add(l); } }
  if(S==='turbante'){ const a=O(esf(R*1.08,24,16),M(o.color||'#e8e0cc'),.03); a.scale.set(1,.55,1); a.position.y=R*.72; P.ca.add(a); }
  if(S==='pirata'){ const a=O(cil(R*.5,R*1.3,R*.55,3),M('#1a1410'),.03); a.position.y=R*1.02; a.rotation.y=Math.PI; P.ca.add(a); }
  if(S==='capucha'){ const a=O(new THREE.SphereGeometry(R*1.16,24,16,0,Math.PI*2,0,Math.PI*.55),M(o.ropa||'#6a4a2a'),.03); a.rotation.x=-.55; P.ca.add(a); }
  if(S==='esfera'){ const a=new THREE.Mesh(esf(R*1.3,28,20),new THREE.MeshPhongMaterial({color:'#bfe0ff',transparent:true,opacity:.22,shininess:120})); P.ca.add(a); }
  if(o.gorra!==null){ const copa=O(cil(R*1.12,R*.86,R*.36),M(o.gorra||'#43563a'),.035); copa.position.y=R*1.04; const banda=new THREE.Mesh(cil(R*.9,R*.88,R*.18),M('#a81e1e')); banda.position.y=R*.82;
    const vis=O(new THREE.CylinderGeometry(R*.66,R*.66,.05,24,1,false,-Math.PI/2,Math.PI),M('#15100c'),.02); vis.position.set(0,R*.74,R*.62); vis.rotation.x=.16;
    const est=new THREE.Mesh(esf(R*.1,10,8),M('#ffd23a')); est.position.set(0,R*1.02,R*1.02); P.ca.add(copa,banda,vis,est); }
  const expr=cara(THREE,K,P.ca,R);
  P.g.userData={pL:P.pL,pR:P.pR,bL:P.bL,bR:P.bR,ca:P.ca}; P.g.cara=expr; expr('normal',0); P.g.scale.setScalar(o.s||1); scene.add(P.g); return P.g; },
 crear(THREE,scene,o={}){
  const K=kit(THREE), {M,O,esf,cil,cap}=K, P=cuerpo(THREE,K,{ropa:'#8a5a32',pant:'#54402c',R:.64,cuello:'#f4ecd8'}), {g,c,ca,pL,pR,bL,bR,R}=P;
  const am=M('#ffc61a'); const buf=O(new THREE.TorusGeometry(.31,.13,12,28),am,.03); buf.rotation.x=Math.PI/2; buf.position.y=1.79; c.add(buf);
  const colaG=cap(.1,.42); colaG.translate(0,-.28,0); const cola=O(colaG,am,.03); cola.position.set(.24,1.74,.36); cola.scale.z=.55; c.add(cola);
  const ala=O(cil(R*1.3,R*1.34,.09,36),M('#c29252'),.04); ala.position.y=R*.72; const copa=O(new THREE.SphereGeometry(R*.82,28,16,0,Math.PI*2,0,Math.PI/2),M('#c29252'),.04); copa.position.y=R*.74; copa.scale.y=.92;
  const cinta=new THREE.Mesh(cil(R*.835,R*.84,.15,28),M('#5a3416')); cinta.position.y=R*.84; const hat=new THREE.Group(); hat.add(ala,copa,cinta); hat.rotation.x=-.3; hat.position.z=-R*.1; ca.add(hat);
  const expr=cara(THREE,K,ca,R);
  const aro=new THREE.MeshToonMaterial({color:'#33200f',gradientMap:rampa});
  for(const s of [-1,1]){ const r=new THREE.Mesh(new THREE.TorusGeometry(R*.265,R*.032,10,32),aro); r.position.set(s*R*.36,R*.08,R*1.07); ca.add(r); }
  const puente=new THREE.Mesh(new THREE.BoxGeometry(R*.2,R*.04,R*.04),aro); puente.position.set(0,R*.1,R*1.08); ca.add(puente);
  g.scale.setScalar(o.s||1); scene.add(g);
  g.cara=expr;
  g.pose=function(tipo,t=0){
    bL.rotation.set(0,0,-.1); bR.rotation.set(0,0,.1); ca.rotation.set(0,0,0); c.position.y=Math.abs(Math.sin(t*2.2))*.04; c.scale.y=1+Math.sin(t*4.4)*.008; cola.rotation.x=Math.sin(t*3)*.12; let e='normal';
    if(tipo==='saluda'){ bR.rotation.z=2.5+Math.sin(t*9)*.35; ca.rotation.z=-.1; }
    if(tipo==='señala'){ bR.rotation.set(-1.45,0,.35); ca.rotation.y=-.3; }
    if(tipo==='piensa'){ bR.rotation.set(-2.2,0,-.55); ca.rotation.z=.16+Math.sin(t*1.5)*.04; e='duda'; }
    if(tipo==='sorpresa'){ bL.rotation.z=-2.3; bR.rotation.z=2.3; c.position.y=.1+Math.abs(Math.sin(t*14))*.06; e='sorpresa'; }
    if(tipo==='pregunta'){ bL.rotation.set(-.5,0,-1); bR.rotation.set(-.5,0,1); ca.rotation.z=Math.sin(t*2)*.12; }
    if(tipo==='camina'){ const a=Math.sin(t*8); pL.rotation.x=a*.6; pR.rotation.x=-a*.6; bL.rotation.x=-a*.5; bR.rotation.x=a*.5; c.position.y=Math.abs(a)*.08; }
    expr(e,t); };
  g.pose('quieto',0); return g; } };
MASCOTA.kit=kit;
window.MASCOTA=MASCOTA;
})();
