'use strict';
// ---- küçük araçlar
const $=(s,k=document)=>k.querySelector(s), $$=(s,k=document)=>[...k.querySelectorAll(s)];
function el(t,a={},...c){const [ad,...sn]=t.split('.');const e=document.createElement(ad||'div');if(sn.length)e.className=sn.join(' ');
  for(const k in a){const v=a[k];if(v==null||v===false)continue;if(k==='onclick')e.addEventListener('click',v);else if(k==='html')e.innerHTML=v;else if(k==='style')e.style.cssText=v;else e.setAttribute(k,v===true?'':v);}
  for(const x of c.flat(9)){if(x==null||x===false)continue;e.append(x);}return e;}
const bekle=ms=>new Promise(r=>setTimeout(r,ms));
const rast=n=>Math.floor(Math.random()*n), sec=a=>a[rast(a.length)];
function kar(a){a=[...a];for(let i=a.length-1;i>0;i--){const j=rast(i+1);[a[i],a[j]]=[a[j],a[i]];}return a;}
const al=(a,n)=>kar(a).slice(0,n);
const kucuk=s=>s.replace(/I/g,'ı').replace(/İ/g,'i').toLowerCase(), buyuk=s=>s.replace(/i/g,'İ').replace(/ı/g,'I').toUpperCase();
const UNLU='aeıioöuüâîû';
function hecele(w){ // Türkçe heceleme: her ünlü bir hece; iki ünlü arasındaki son ünsüz sonrakine gider
  const h=[...w],u=[];h.forEach((c,i)=>{if(UNLU.includes(kucuk(c)))u.push(i);});if(u.length<2)return[w];
  const k=[0];for(let i=1;i<u.length;i++){k.push(u[i]-u[i-1]>1?u[i]-1:u[i]);}
  return k.map((b,i)=>h.slice(b,k[i+1]??h.length).join(''));}
const heceler=s=>s.split(' ').flatMap(hecele);
function uzak(a,b){a=kucuk(a);b=kucuk(b);const d=Array.from({length:a.length+1},(_,i)=>[i]);for(let j=1;j<=b.length;j++)d[0][j]=j;
  for(let i=1;i<=a.length;i++)for(let j=1;j<=b.length;j++)d[i][j]=Math.min(d[i-1][j]+1,d[i][j-1]+1,d[i-1][j-1]+(a[i-1]===b[j-1]?0:1));return d[a.length][b.length];}
const benzerlik=(a,b)=>uzak(a,b)-(kucuk(a)[0]===kucuk(b)[0]?.8:0)-(kucuk(a).slice(-1)===kucuk(b).slice(-1)?.3:0)+Math.abs(a.length-b.length)*.25;
const gunNo=(d=new Date())=>Math.floor((d-d.getTimezoneOffset()*6e4)/864e5);

// ---- parıltı ve konfeti
const Parlak={c:null,x:null,p:[],on:false,
  kur(){this.c=$('#parlak');this.x=this.c.getContext('2d');const b=()=>{const r=Math.min(devicePixelRatio||1,2);this.r=r;this.c.width=innerWidth*r;this.c.height=innerHeight*r;};b();addEventListener('resize',b);},
  ekle(o){this.p.push(Object.assign({t:0,o:1,d:0,vd:0,g:0},o));if(this.p.length>420)this.p.splice(0,60);if(!this.on){this.on=true;this.son=performance.now();requestAnimationFrame(t=>this.ciz(t));}},
  ciz(t){const s=Math.min(.05,(t-this.son)/1000);this.son=t;const x=this.x,r=this.r;x.clearRect(0,0,this.c.width,this.c.height);
    this.p=this.p.filter(q=>q.t<q.o);for(const q of this.p){q.t+=s;q.vy+=q.g*s;q.x+=q.vx*s;q.y+=q.vy*s;q.d+=q.vd*s;const k=1-q.t/q.o;x.save();x.translate(q.x*r,q.y*r);x.rotate(q.d);x.globalAlpha=Math.min(1,k*2);x.fillStyle=q.c;const b=q.b*r;
      if(q.s==='y'){const m=b*(.4+.6*Math.sin(Math.min(1,q.t*5)*Math.PI/2))*Math.min(1,k*1.6);x.beginPath();for(let i=0;i<8;i++){const a=i*Math.PI/4,R=i%2?m*.28:m;x.lineTo(Math.cos(a)*R,Math.sin(a)*R);}x.fill();}
      else if(q.s==='k'){x.beginPath();const m=b*.55;x.moveTo(0,m*.9);x.bezierCurveTo(-m*1.6,-m*.3,-m*.7,-m*1.4,0,-m*.5);x.bezierCurveTo(m*.7,-m*1.4,m*1.6,-m*.3,0,m*.9);x.fill();}
      else{x.scale(1,Math.cos(q.t*6+q.b));x.fillRect(-b/2,-b/3,b,b*.66);}x.restore();}
    if(this.p.length)requestAnimationFrame(t=>this.ciz(t));else{this.on=false;x.clearRect(0,0,this.c.width,this.c.height);}},
  R:['#ffd84d','#ff8ec7','#c9a2ff','#8fd6ff','#fff3b0','#ffb3d9'],
  yildiz(x,y,n=14,y1=1){for(let i=0;i<n;i++){const a=Math.random()*6.28,h=60+Math.random()*190*y1;this.ekle({x,y,vx:Math.cos(a)*h,vy:Math.sin(a)*h-40,g:160,b:7+Math.random()*12,c:sec(this.R),s:Math.random()<.75?'y':'k',o:.6+Math.random()*.7,vd:Math.random()*4-2});}},
  konfeti(n=140){for(let i=0;i<n;i++)setTimeout(()=>this.ekle({x:Math.random()*innerWidth,y:-14,vx:Math.random()*80-40,vy:120+Math.random()*170,g:40,b:9+Math.random()*9,c:sec(this.R.concat('#7be0a8','#ff7f7f')),s:'d',o:3.4,vd:Math.random()*6-3}),Math.random()*1300);},
  dugum(e,n=16){const r=e.getBoundingClientRect();this.yildiz(r.left+r.width/2,r.top+r.height/2,n);}
};
