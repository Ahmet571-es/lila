// sayfaya enjekte edilen oyuncu: hata oranı ve hız ayarlı
window.BOT=(o={})=>{const hata=o.hata||0,hiz=o.hiz||60;const V=e=>e&&e.isConnected&&e.offsetParent!==null;const T=e=>{e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true}));e.click();};const ok=e=>typeof e._ok==='function'?e._ok():e._ok;
 window.LOG=window.LOG||[];let sonG='';if(!Ses._o){Ses._o=Ses.soyle;Ses.soyle=function(t,o){if(t&&!VERI.ses[t])LOG.push('SESYOK '+t);return Ses._o.call(Ses,t,o);};}
 const P=(e,t,x,y)=>e.dispatchEvent(new PointerEvent(t,{bubbles:true,clientX:x,clientY:y,pointerId:1,pointerType:'mouse'}));
 const tik=()=>{try{
  const p=document.querySelector('.panel');const yon=p&&p.querySelector('.yon span');const g=p&&(p.querySelector('.kart .met,.istk p,.soru,.sayfa p')||{}).textContent;const im=(yon?yon.textContent:'')+'|'+(g||'');if(im!==sonG&&im!=='|'){sonG=im;LOG.push(im);setTimeout(()=>{if(sonG!==im)return;
    const q=p.scrollHeight-p.clientHeight;if(q>4)LOG.push('TASMA '+q+' '+im);for(const e of p.querySelectorAll('.se,.kart,.tas,.kc,.istk,.met'))if(e.scrollWidth>e.clientWidth+3&&e.clientWidth>0&&getComputedStyle(e).display!=='inline')LOG.push('GENIS '+im+' '+e.className+' '+e.scrollWidth+'>'+e.clientWidth);},420);}
  if(window.DUR)return setTimeout(tik,60);
  const bo=document.querySelector('.boya');if(V(bo)){const r=bo.getBoundingClientRect();if(!bo._y){bo._y=1;P(bo,'pointerdown',r.left+2,r.top+2);bo._n=0;}for(let i=0;i<6;i++){bo._n++;const y=r.top+((bo._n*11)%r.height);P(bo,'pointermove',bo._n%2?r.left+4:r.right-4,y);}return setTimeout(tik,20);}
  const ta=document.querySelector('.tarama');if(ta&&document.querySelector('.firca')){const b=document.querySelector('.sahne .bebek').getBoundingClientRect();window._z=!window._z;P(ta,'pointermove',b.left+b.width*(window._z?.3:.7),b.top+b.height*.25);return setTimeout(tik,30);}
  if(p){
   for(const c of p.querySelectorAll('.hc,.kc'))if(c._no!=null){const s=[...p.querySelectorAll('.hc,.kc')].find(x=>!x.classList.contains('ok'));if(s)T(s);return setTimeout(tik,hiz);}
   const ses=p.querySelector('.sesli');if(ses){const s=[...ses.children].find(x=>!x.classList.contains('ok'));if(s)T(s);return setTimeout(tik,200);}
   const hf=p.querySelector('.hfz');if(hf){const a=[...hf.querySelectorAll('.hy:not(.bit)')][0];if(a){const b=[...hf.querySelectorAll('.hg:not(.bit)')].find(x=>x._w===a._w);if(!hf.querySelector('.sec'))T(a);if(b)T(b);}return setTimeout(tik,hiz*3);}
   const sen=p.querySelector('.gov>.buyuk');const l=[...p.querySelectorAll('.se,.tas,.kc,.bl')].filter(x=>V(x)&&!x.classList.contains('git')&&!x.classList.contains('pat')&&x.style.visibility!=='hidden'&&!x.closest('.kapali'));
   const bil=l.filter(x=>x._ok!==undefined);
   if(bil.length){let c=bil.find(x=>ok(x));if(Math.random()<hata){const y=bil.filter(x=>!ok(x));if(y.length)c=y[0];}if(c){T(c);return setTimeout(tik,hiz);}}
   else if(l.length&&sen&&sen.disabled){T(l[Math.floor(Math.random()*l.length)]);return setTimeout(tik,hiz);}
   const d=[...p.querySelectorAll('.buyuk')].find(x=>V(x)&&!x.disabled);if(d){T(d);return setTimeout(tik,hiz);}
  }else{const gl=document.querySelector('.hdy .se')?[...document.querySelectorAll('.hdy .se')].find(x=>x._ok):null;if(gl){T(gl);return setTimeout(tik,500);}const hk=document.querySelector('.hkutu');if(hk&&!hk._t){hk._t=1;T(hk);return setTimeout(tik,300);}
   const fo=document.querySelector('.galt2 .buyuk');if(fo&&!fo._t){fo._t=1;window.BOLUMBITTI=(window.BOLUMBITTI||0)+1;if(!o.fotoBekle)T(fo);return setTimeout(tik,300);}
   if(!o.dur){const k=[...document.querySelectorAll('.konus .buyuk')].pop();if(k&&!k._t&&!o.sonrakiyok){k._t=1;T(k);}}}
 }catch(e){LOG.push('BOTHATA '+e.message);}setTimeout(tik,hiz);};tik();};
