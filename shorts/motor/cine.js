// Acabado de cine para el estilo «tinta»: sombras de contacto, enfoque, rayos de luz, color, desgaste, viento y agua viva.
// Se carga solo desde auto3d.js. EP.cine=false lo apaga.
(function(){
const T={value:0}, V={value:1};
const RUIDO=`float cH(vec3 p){ p=fract(p*.3183099+.1); p*=17.; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
float cN(vec3 x){ vec3 i=floor(x), f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mix(cH(i),cH(i+vec3(1,0,0)),f.x),mix(cH(i+vec3(0,1,0)),cH(i+vec3(1,1,0)),f.x),f.y),mix(mix(cH(i+vec3(0,0,1)),cH(i+vec3(1,0,1)),f.x),mix(cH(i+vec3(0,1,1)),cH(i+vec3(1,1,1)),f.x),f.y),f.z); }`;
const CINE={ T, V,
 // desgaste: manchas de ruido sobre cada material, sin tocar su color base
 gasta(THREE,m,k=.3){ m.onBeforeCompile=s=>{ s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vCi;').replace('#include <begin_vertex>','#include <begin_vertex>\nvCi=position;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vCi;\n'+RUIDO).replace('#include <color_fragment>',`#include <color_fragment>\n{ float n=cN(vCi*1.7)*.6+cN(vCi*6.)*.4; diffuseColor.rgb*=mix(1.-${k.toFixed(2)},1.+${(k*.45).toFixed(3)},smoothstep(.2,.8,n)); }`); };
  m.customProgramCacheKey=()=>'gasta'+k; return m; },
 // viento en mallas de instancias (hojas y hierba): se mueve más cuanto más alto está el punto
 viento(m,k=.12){ m.onBeforeCompile=s=>{ s.uniforms.uT=T; s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform float uT;').replace('#include <begin_vertex>',`#include <begin_vertex>\n#ifdef USE_INSTANCING\n{ vec3 b=instanceMatrix[3].xyz; float f=uT*1.9+b.x*.8+b.z*.6; transformed.x+=(sin(f)+.4*sin(f*2.7+b.y*3.))*${k.toFixed(3)}*(.4+position.y); transformed.z+=cos(f*1.3)*${(k*.6).toFixed(3)}; }\n#endif`); };
  m.customProgramCacheKey=()=>'viento'+k; return m; },
 // agua: red de luz (cáusticas), reflejo del cielo según el ángulo y destellos
 agua(m){ m.onBeforeCompile=s=>{ s.uniforms.uT=T; s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vCi;').replace('#include <project_vertex>','#include <project_vertex>\nvCi=(modelMatrix*vec4(transformed,1.)).xyz;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vCi; uniform float uT;\n'+RUIDO+`
float cau(vec2 p){ float t=uT*.55, c=0.; mat2 r=mat2(.8,-.6,.6,.8); for(int i=0;i<3;i++){ p=r*p*1.25+vec2(t*.35,-t*.22); vec2 q=p+vec2(sin(p.y+t),cos(p.x-t))*.6; c+=pow(1.-abs(sin(q.x)*cos(q.y)),7.); } return c*.4; }`)
   .replace('#include <dithering_fragment>',`#include <dithering_fragment>
{ float d=length(vCi-cameraPosition), cerca=exp(-d*.035); vec3 ojo=normalize(cameraPosition-vCi); float fr=pow(1.-clamp(ojo.y,0.,1.),3.); gl_FragColor.rgb=mix(gl_FragColor.rgb,vec3(.93,.87,.72)*(.35+.65*dot(gl_FragColor.rgb,vec3(.6))+.2),fr*.42); gl_FragColor.rgb+=vec3(.9,1.,.88)*cau(vCi.xz*.9)*.24*cerca; float e=smoothstep(.8,.88,cN(vec3(vCi.xz*vec2(1.9,6.5),uT*.8))); gl_FragColor.rgb+=e*.2*(.3+cerca); }`); };
  m.customProgramCacheKey=()=>'agua'; return m; },
 // árbol con ramas que se dividen y hojas sueltas
 arbol(THREE,K,rnd,sem=0,hoja='#5f8a3c'){ const g=new THREE.Group(), {M,O,cil}=K, pt=[], up=new THREE.Vector3(0,1,0), copa=new THREE.Group(); g.add(copa);
  const rama=(a,dir,l,r,n,s)=>{ const b=a.clone().addScaledVector(dir,l), m=O(cil(r*.62,r,l,7),M('#6e4628'),n>1?.05:.03); m.position.copy(a).lerp(b,.5); m.quaternion.setFromUnitVectors(up,dir); (n===3?g:copa).add(m); if(!n){ pt.push(b); return; } if(n<3) pt.push(b);
    const h=n===3?4:3; for(let i=0;i<h;i++){ const q=i/h*6.283+rnd(s+i)*1.3, d=dir.clone().multiplyScalar(.8).add(new THREE.Vector3(Math.cos(q),.32+rnd(s*3+i)*.35,Math.sin(q)).multiplyScalar(.74)).normalize(); rama(b,d,l*(.56+rnd(s*5+i)*.16),r*.6,n-1,s*3+i*7+1); } };
  rama(new THREE.Vector3(),new THREE.Vector3((rnd(sem)-.5)*.16,1,(rnd(sem+4)-.5)*.16).normalize(),1.75,.3,3,sem*11+3);
  const geo=new THREE.PlaneGeometry(.34,.24), N=Math.min(1100,pt.length*20), mt=CINE.viento(new THREE.MeshLambertMaterial({side:THREE.DoubleSide}),.16), im=new THREE.InstancedMesh(geo,mt,N), o=new THREE.Object3D(), c=new THREE.Color(hoja), osc=c.clone().multiplyScalar(.28), cla=c.clone().multiplyScalar(.8).lerp(new THREE.Color('#e8d060'),.1), q=new THREE.Color();
  let y0=9,y1=0; pt.forEach(p=>{ y0=Math.min(y0,p.y); y1=Math.max(y1,p.y); });
  for(let i=0;i<N;i++){ const p=pt[i%pt.length], a=rnd(i*3+sem)*6.283, b=Math.acos(2*rnd(i*7+sem)-1), r=.62*Math.cbrt(rnd(i*11+sem)); o.position.set(p.x+Math.sin(b)*Math.cos(a)*r,p.y+Math.cos(b)*r*.8,p.z+Math.sin(b)*Math.sin(a)*r); o.rotation.set(rnd(i)*6,rnd(i*5)*6,rnd(i*9)*6); o.scale.setScalar(.7+rnd(i*13)*.8); o.updateMatrix(); im.setMatrixAt(i,o.matrix); const h=(o.position.y-y0)/(y1-y0+.01); q.copy(osc).lerp(cla,Math.max(0,Math.min(1,h*.75+rnd(i*17)*.4))); im.setColorAt(i,q); }
  im.castShadow=true; im.frustumCulled=false; copa.add(im); g.userData.anim=t=>{ copa.rotation.z=Math.sin(t*1.1+sem)*.018; copa.rotation.x=Math.cos(t*.8+sem)*.012; }; return g; },
 // hoja de palmera curvada con el borde cortado
 palma(THREE,K,rnd,sem=0){ const g=new THREE.Group(), {M,O,cil}=K, n=9; let y=0,x=0; for(let i=0;i<n;i++){ const m=O(cil(.17+.012*(n-i),.2+.014*(n-i),.52,9),M(i%2?'#8a5c30':'#7a4e28'),.03); m.position.set(x,y+.25,0); g.add(m); y+=.48; x+=.012*i*(sem%2?1:-1); }
  const L=3, N=14, ps=[], ix=[]; for(let i=0;i<=N;i++){ const q=i/N, w=Math.sin(Math.PI*Math.min(1,q*.93+.07))*.42*(i%2?1:.62), yy=.55*Math.sin(q*2.1)-1.5*q*q*q, xx=L*q*(1-.12*q); ps.push(xx,yy-w*.45,-w, xx,yy,0, xx,yy-w*.45,w); if(i<N){ const b=i*3; ix.push(b,b+1,b+3,b+1,b+4,b+3,b+1,b+2,b+4,b+2,b+5,b+4); } }
  const geo=new THREE.BufferGeometry(); geo.setAttribute('position',new THREE.Float32BufferAttribute(ps,3)); geo.setIndex(ix); geo.computeVertexNormals(); const hs=[];
  for(let i=0;i<11;i++){ const h=new THREE.Mesh(geo,new THREE.MeshLambertMaterial({color:['#4f8f3c','#3f7a34','#6aa044'][i%3],side:THREE.DoubleSide})); h.castShadow=true; h.position.set(x,y,0); h.rotation.set(0,i*.571+rnd(i+sem)*.3,(i%2?.32:-.05)+rnd(i*3+sem)*.2,'YXZ'); h.scale.setScalar(.85+rnd(i*5+sem)*.3); g.add(h); hs.push([h,h.rotation.z]); }
  for(let i=0;i<3;i++){ const c=O(new THREE.SphereGeometry(.17,10,8),M('#6a4224'),.03); c.position.set(x+Math.cos(i*2.1)*.24,y-.12,Math.sin(i*2.1)*.24); g.add(c); }
  g.userData.anim=t=>hs.forEach(([h,z],i)=>h.rotation.z=z+Math.sin(t*1.7+i*.9+sem)*.05); return g; },
 // pase final sobre la imagen ya dibujada
 pase(THREE,R,W,H){ const rt=R.getPixelRatio(), w=Math.round(W*rt), h=Math.round(H*rt);
  const tx=new THREE.WebGLRenderTarget(w,h,{samples:4,depthTexture:new THREE.DepthTexture(w,h,THREE.UnsignedIntType)}); tx.isXRRenderTarget=true; tx.texture.colorSpace=THREE.SRGBColorSpace; tx.texture.internalFormat='RGBA8';
  const u={tC:{value:tx.texture},tD:{value:tx.depthTexture},uN:{value:.1},uF:{value:4000},foco:{value:14},px:{value:new THREE.Vector2(1/w,1/h)},uT:T,luz:{value:new THREE.Vector4(.2,1.15,0,0)},cl:{value:new THREE.Color('#ffe2a0')},fov:{value:1},uO:{value:1},uB:{value:1},uI:{value:0},uS:{value:1.06},aire:{value:new THREE.Vector4(0,0,0,0)},ca:{value:new THREE.Color('#ffd9a0')}};
  const mt=new THREE.ShaderMaterial({uniforms:u,depthTest:false,depthWrite:false,toneMapped:false,vertexShader:'varying vec2 v; void main(){ v=uv; gl_Position=vec4(position.xy,0.,1.); }',fragmentShader:`varying vec2 v; uniform sampler2D tC,tD; uniform float uN,uF,foco,uT,fov,uO,uB,uI,uS; uniform vec2 px; uniform vec4 luz,aire; uniform vec3 cl,ca;
float Z(vec2 p){ float d=texture2D(tD,p).x; return uN*uF/(uF-d*(uF-uN)); }
float ig(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
float n1(float x){ float i=floor(x), f=fract(x); f=f*f*(3.-2.*f); return mix(fract(sin(i*91.7)*4375.5),fract(sin((i+1.)*91.7)*4375.5),f); }
float coc(float z){ return clamp((z-foco-5.)/34.,0.,1.)*6.5*uB+clamp((foco*.42-z)/(foco*.3),0.,1.)*7.*uB; }
void main(){ float z=Z(v), r=coc(z), g=ig(gl_FragCoord.xy)*6.283; vec3 c=texture2D(tC,v).rgb;
 if(r>.6){ vec3 s=c; float t=1.; for(int i=0;i<18;i++){ float fi=float(i)+.5, a=fi*2.39996+g*.25, q=sqrt(fi/18.)*r*1.25; vec2 p=v+vec2(cos(a),sin(a))*q*px; float w=smoothstep(q*.35,q*.8+.5,coc(Z(p))); vec3 k=texture2D(tC,p).rgb; w*=1.+2.*smoothstep(.8,1.,dot(k,vec3(.333))); s+=k*w; t+=w; } c=s/t; }
 if(uO>0.&&z<70.){ float o=0., R=clamp(.55*fov/z,.004,.06); for(int i=0;i<12;i++){ float fi=float(i)+.5, a=fi*2.39996+g, q=sqrt(fi/12.)*R; vec2 dv=vec2(cos(a),sin(a)*px.y/px.x)*q; float d1=z-Z(v+dv), d2=z-Z(v-dv); float s=d1+d2; o+=smoothstep(.03,.35,s)*(1.-smoothstep(.8,1.8,max(abs(d1),abs(d2)))); } c*=1.-uO*.62*clamp(o/12.*1.7,0.,1.)*(1.-smoothstep(35.,70.,z))*vec3(.85,1.,1.1); }
 if(uI>0.&&z<95.){ float w=1./z, e=0.; vec2 a=px*1.7; for(int i=0;i<4;i++){ vec2 d=i==0?vec2(a.x,0.):i==1?vec2(0.,a.y):i==2?a*.72:vec2(a.x,-a.y)*.72; e=max(e,abs(1./Z(v+d)+1./Z(v-d)-2.*w)/w); } c=mix(c,vec3(.075,.04,.035),uI*smoothstep(.05,.13,e)*(1.-smoothstep(2.,5.5,r))*(1.-smoothstep(50.,95.,z))); }
 if(luz.z>0.){ vec2 d=v-luz.xy; d.y*=1.78; float a=atan(d.x,-d.y), f=n1(a*9.+uT*.07)*.6+n1(a*23.-uT*.11)*.4; f=smoothstep(.42,.9,f)*smoothstep(2.3,.3,length(d)); c+=cl*f*luz.z*smoothstep(4.,45.,z+luz.w); }
 // aire de cine (EP.aire): x bruma que se come lo lejano, y borde de luz en las siluetas, z resplandor, w polvo que flota
 if(aire.x>0.){ float q=smoothstep(9.,48.,z)*mix(.35,1.,smoothstep(.95,.55,v.y)); vec2 h=(v-vec2(luz.x,.57))*vec2(1.,1.5); float so=exp(-dot(h,h)*5.5); ${window.ATM?'q*=mix(1.,.22,step(400.,z));':''} c=mix(c,ca*(.62+.45*dot(c,vec3(.333)))+cl*so*.35,clamp(q*aire.x*(1.+.5*so),0.,.92)); c+=cl*so*aire.x*.22*smoothstep(6.,30.,z); }
 if(aire.y>0.&&z<45.){ vec2 s=normalize(vec2(luz.x-v.x,(luz.y-v.y)*1.78)); float R=clamp(.26*fov/z,.006,.034), a=Z(v+s*vec2(R,R*px.y/px.x))-z; c+=cl*(.15+dot(c,vec3(.5)))*smoothstep(.7,2.4,a)*smoothstep(.07,.26,dot(c,vec3(.333)))*aire.y*1.9*(1.-smoothstep(25.,45.,z)); }
 if(aire.z>0.){ vec3 b=vec3(0.); for(int i=0;i<20;i++){ float fi=float(i)+.5, a=fi*2.39996+g*.4, q=sqrt(fi/20.)*62.; vec3 k=texture2D(tC,v+vec2(cos(a),sin(a))*q*px).rgb; b+=k*smoothstep(.72,1.05,max(k.r,max(k.g,k.b))*.6+dot(k,vec3(.333))*.5); } c=1.-(1.-clamp(c,0.,1.))*(1.-b/20.*aire.z*1.35*mix(vec3(1.),cl,.4)); }
 if(aire.w>0.){ for(int i=0;i<14;i++){ float fi=float(i), h=fract(sin(fi*12.9898)*43758.55), j=fract(sin(fi*78.233)*12345.67); vec2 p=vec2(fract(h+uT*(.012+.02*j)+.03*sin(uT*.9+fi)),fract(j+uT*(.02+.03*h))); vec2 d=(v-p)*vec2(1.,1.78); float R=.003+.013*h*h; c+=cl*smoothstep(R,R*.35,length(d))*(.35+.65*sin(uT*2.+fi*4.)*sin(uT*2.+fi*4.))*aire.w; } }
 float l=dot(c,vec3(.299,.587,.114)); c=mix(c*vec3(.93,1.,1.07),c*vec3(1.05,1.01,.94),smoothstep(.12,.75,l)); c=mix(c,c*c*(3.-2.*c),uS<1.?.1:.22); c=mix(vec3(l),c,uS);
 gl_FragColor=vec4(clamp(c,0.,1.),1.); }`});
  const es=new THREE.Scene(), q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),mt), oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1); q.frustumCulled=false; es.add(q); const dir=new THREE.Vector3();
  return (scene,cam,o={})=>{ cam.getWorldDirection(dir); u.foco.value=o.foco||Math.max(4,Math.min(30,Math.abs(cam.position.z)/Math.max(.25,Math.abs(dir.z)))); u.uN.value=cam.near; u.uF.value=cam.far; u.fov.value=.5/Math.tan(cam.fov*Math.PI/360); u.uO.value=o.ao??1; u.uB.value=o.dof??1; u.uI.value=o.tinta||0; u.uS.value=o.color_||1.06; u.luz.value.set(...(o.rayos||[.2,1.15,0,0])); if(o.color) u.cl.value.set(o.color); u.aire.value.set(...(o.aire||[0,0,0,0])); if(o.bruma) u.ca.value.set(o.bruma);
   // rótulos sin profundidad: se dibujan al final, nítidos
   const fuera=[]; scene.traverseVisible(m=>{ if((m.isSprite||m.userData.encima)&&!m.material.depthTest) fuera.push(m); }); fuera.forEach(m=>m.visible=false);
   R.setRenderTarget(tx); R.clear(); R.render(scene,cam); R.setRenderTarget(null); R.render(es,oc);
   if(fuera.length){ fuera.forEach(m=>{ m.visible=true; m.layers.set(1); }); const b=scene.background, a=R.autoClear, l=cam.layers.mask, s=R.shadowMap.autoUpdate; scene.background=null; R.autoClear=false; R.shadowMap.autoUpdate=false; cam.layers.set(1); R.render(scene,cam); cam.layers.mask=l; scene.background=b; R.autoClear=a; R.shadowMap.autoUpdate=s; } }; } };
window.CINE=CINE;
})();
