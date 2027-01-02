// Materiales reales sobre la paleta de la ficha: detalle neutro + relieve (materiales.js, Poly Haven CC0), teñidos con el color que pida cada objeto.
// Sin rayas inventadas ni línea negra en el mundo: la línea gruesa es sólo del personaje. EP.mate=false vuelve al acabado anterior.
(function(){
const D=window.MATERIALES; if(!D) return; const I={}, TX={};
const carga=(k,s)=>{ const im=new Image(); im.src=s; I[k]=im; return im.decode().catch(()=>{}); };
const listo=Promise.all(Object.entries(D).flatMap(([n,[a,b]])=>[carga(n,a),carga(n+'_n',b)]));
const RU=`float mH(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x); }
float mN(vec2 x){ vec2 i=floor(x), f=fract(x); f=f*f*(3.-2.*f); return mix(mix(mH(i),mH(i+vec2(1,0)),f.x),mix(mH(i+vec2(0,1)),mH(i+vec2(1,1)),f.x),f.y); }`;
const MAT={ listo, on:true,
 tx(THREE,n,u=1,v=u,giro=0){ const k=[n,u,v,giro].join(); if(TX[k]) return TX[k]; const t=new THREE.Texture(I[n]); t.needsUpdate=true; t.wrapS=t.wrapT=THREE.RepeatWrapping; t.repeat.set(u,v); t.rotation=giro; t.anisotropy=8; if(!/_n$/.test(n)) t.colorSpace=THREE.SRGBColorSpace; return TX[k]=t; },
 // material: n textura, c color; u,v repeticiones; rel relieve; gr: true en suelos grandes (rompe la repetición y mancha suave de metros)
 mat(THREE,n,c,{u=1,v=u,giro=0,rel=.7,f=1,gr=0,brillo,...o}={}){ const m=new THREE[brillo?'MeshPhongMaterial':'MeshLambertMaterial']({...(brillo?{specular:brillo,shininess:38}:{}),color:c,map:MAT.tx(THREE,n,u,v,giro),normalMap:rel?MAT.tx(THREE,n+'_n',u,v,giro):null,...o}); if(rel) m.normalScale.set(rel,rel);
  m.onBeforeCompile=s=>{ s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+RU).replace('#include <map_fragment>',`{ vec3 q=texture2D(map,vMapUv).rgb*2.; ${gr?`q=mix(q,texture2D(map,vMapUv.yx*.41+.37).rgb*2.,.28+.34*mN(vMapUv*.7)); q*=.86+.26*mN(vMapUv*.33+7.);`:''} diffuseColor.rgb*=mix(vec3(1.),q,${f.toFixed(2)}); }`); };
  m.userData.mate=1; m.customProgramCacheKey=()=>'mate'+f+gr+(rel?1:0)+(brillo?1:0); return m; },
 // mismo detalle sobre un lienzo ya pintado (paredes con zócalo, damero, rayas). nv: cuántas veces cabe en vertical
 sobre(k,n,x0,y0,w,h,tam,f=1){ const c=document.createElement('canvas'); c.width=w; c.height=h; const g=c.getContext('2d',{willReadFrequently:true}); for(let y=0;y<h;y+=tam) for(let x=0;x<w;x+=tam) g.drawImage(I[n],x,y,tam,tam); const a=g.getImageData(0,0,w,h).data, im=k.getImageData(x0,y0,w,h), b=im.data; for(let i=0;i<b.length;i+=4) for(let j=0;j<3;j++) b[i+j]=b[i+j]*(1-f+f*a[i+j]/255*1.37); k.putImageData(im,x0,y0); },
 // el mundo va apagado para que el personaje destaque
 apaga(THREE,c,k=.7){ const q=new THREE.Color(c), h={}; q.getHSL(h,THREE.SRGBColorSpace); return q.setHSL(h.h,h.s*(h.s>.35?k:.5+k/2),h.l,THREE.SRGBColorSpace); },
 // qué es cada color cuando nadie lo dice: marrón = madera; lo demás, pintura lisa
 clase(c){ const h={}; c.getHSL(h,'srgb'); if(h.h>.095&&h.h<.16&&h.s>.55&&h.l>.42) return 'oro'; if(h.h>.5&&h.h<.7&&h.s<.2&&h.l>.3&&h.l<.82) return 'metal'; return h.h>.035&&h.h<.115&&h.s>.28&&h.l>.1&&h.l<.56?'veta':'yeso'; },
 // caja con cantos redondeados y veta a lo largo del lado más largo
 caja(THREE,w,h,d,mio){ const r=Math.min(.09,Math.min(w,h,d)*.24), g=new THREE.BoxGeometry(w,h,d,5,5,5), p=g.attributes.position, n=g.attributes.normal, uv=g.attributes.uv, H=[w/2,h/2,d/2], q=(x,e)=>{ const i=Math.round((x/(2*e)+.5)*5); return [-e,-e+r*.35,-e+r,e-r,e-r*.35,e][i]; };
  for(let i=0;i<p.count;i++){ const N=[n.getX(i),n.getY(i),n.getZ(i)], a=[q(p.getX(i),H[0]),q(p.getY(i),H[1]),q(p.getZ(i),H[2])], b=a.map((x,j)=>Math.max(-H[j]+r,Math.min(H[j]-r,x))), v=a.map((x,j)=>x-b[j]), L=Math.hypot(...v)||1; p.setXYZ(i,...b.map((x,j)=>x+v[j]/L*r)); n.setXYZ(i,v[0]/L,v[1]/L,v[2]/L);
   if(!mio){ const ej=Math.abs(N[0])>.5?[2,1]:Math.abs(N[1])>.5?[0,2]:[0,1]; uv.setXY(i,q((uv.getX(i)-.5)*2*H[ej[0]],H[ej[0]])/(2*H[ej[0]])+.5,q((uv.getY(i)-.5)*2*H[ej[1]],H[ej[1]])/(2*H[ej[1]])+.5); continue; }
   const e=[0,1,2].filter(j=>Math.abs(N[j])<.5), [s,t]=H[e[0]]>=H[e[1]]?e:[e[1],e[0]]; uv.setXY(i,a[s]*.3+H[1]*3.7+H[0],a[t]*.3+H[2]*5.1+N[0]*.37); } return g; } };
window.MAT=MAT;
})();
