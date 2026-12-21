// duelos de bots en paralelo, cambiando de lado: node duel.cjs '[["nombre",{A},{B}],...]' minutosPorLado
const { chromium } = require('playwright');const M=JSON.parse(process.argv[2]),mins=+(process.argv[3]||6);
(async()=>{const b=await chromium.launch();const jobs=[];for(const [n,A,B] of M)for(const side of [0,1])jobs.push({n,A,B,side});const R={};let q=0;
 await Promise.all(Array.from({length:4},async()=>{while(q<jobs.length){const j=jobs[q++];const p=await b.newPage();const er=[];p.on('pageerror',e=>er.push(e.message));await p.goto('file://'+require('path').join(__dirname,'..','index.html'));await p.waitForTimeout(400);
  const r=await p.evaluate(({A,B,side,mins})=>{const mk=o=>Object.assign({},DIFF[o.l],o);UI.pop=UI.goal=UI.banner=UI.count=()=>{};for(const k in Fx)if(typeof Fx[k]==='function')Fx[k]=()=>{};
   Game.start({type:'quick',teamSize:1,diff:1});const a=Game.player,z=Game.cars[1];a.ai=new AI(a,1);z.ai=new AI(z,1);(side?z:a).ai.d=mk(A);(side?a:z).ai.d=mk(B);Input.player=()=>a.input;Game.player=a;
   let sc=[0,0],fl=[0,0],ht=[0,0];Game.scoreGoal=t=>{if(Game.state!=='play')return;sc[side?1-t:t]++;Game.resetKickoff();Game.stateT=0.1;};
   const os=AI.prototype.startSeq;AI.prototype.startSeq=function(t,d){const i=(this.car.team===0)!==!!side?0:1;if(!this.seq&&(t==='fly'||t==='aerial')){fl[i]++;this.fr=0;}return os.call(this,t,d);};
   const ot=Game.onTouch;Game.onTouch=function(c,pw){const i=(c.team===0)!==!!side?0:1;if(c.ai&&c.ai.seq&&/fly|aerial/.test(c.ai.seq.type)&&!c.ai.fr){c.ai.fr=1;ht[i]++;}return ot.call(this,c,pw);};
   for(let i=0;i<mins*60*240;i++){Game.step(STEP);if(i%4===0){Game.pred=predictBall(Game.ball,2.4);Game.predT=Game.simT;}Game.timeLeft=100;}
   return{sc,fl,ht};},{...j,mins});
  const o=R[j.n]||(R[j.n]={sc:[0,0],fl:[0,0],ht:[0,0],er:0});for(const k of['sc','fl','ht'])for(const i of[0,1])o[k][i]+=r[k][i];o.er+=er.length;await p.close();}}));
 for(const n in R)console.log(n.padEnd(26),R[n].sc.join(' - '),'· vuelos',R[n].fl.join('/'),'· le pegaron',R[n].ht.join('/'),R[n].er?'ERR '+R[n].er:'');await b.close();})();
