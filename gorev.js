'use strict';
// ---- okuma görevleri. Her görev {ilk:ilk denemede doğru mu, k:kelime} döndürür
const R=()=>VERI.resim, DUZ={halı:.5,seccade:.5,yatak:.42,koltuk:.42,sandalye:.52,sepet:.3,şapka:.32,bulut:.3,ağaç:.16,masa:.05,kitaplık:.03,kutu:.16,gül:.12,papatya:.12,ekmek:.2,araba:.22,kek:.2,ev:.12,fil:.2};
const boyOran=k=>{const b=VERI.kat_.boy[k];return b?b[1]/b[0]:.92;};
function sahneResmi(s){
  if(VERI.esya[s])return esyaResmi(s);if(s==='n_kurdele')return el('div.mk',{},resimEl(s));
  const m=s.match(/^(.+?)>(.+?):(üst|alt|yan)(?:&(.+?):(üst|alt|yan))?$/),k=el('div.kur');
  const koy=(w,g,x,y)=>{const r=R()[w];const i=resimEl(r);const h=g*boyOran(r);let gg=g;if(boyOran(r)>1.25)gg=g*1.1/boyOran(r);i.style.cssText=`position:absolute;width:${gg}%;left:${x-gg/2}%;bottom:${y}%`;k.append(i);return gg*boyOran(r);};
  if(m){const [,a,b,r1,c,r2]=m,yan=r1==='yan'||r2==='yan',masa=['masa','sandalye'].includes(b);const alt=r1==='alt'||r2==='alt';const alcak=alt&&!masa;
    const bg=yan?56:masa?74:alcak?52:64,bx=yan?33:50,by=alcak?38:3;const bh=koy(b,bg,bx,by);
    const yer=(w,r)=>{if(r==='üst')koy(w,yan?38:masa?40:alcak?36:42,bx,by+bh*(1-(DUZ[b]??.1)));else if(r==='alt')koy(w,masa?30:38,50,3);else koy(w,36,80,3);};yer(a,r1);if(c)yer(c,r2);return k;}
  const p=s.split('&').map(x=>{const q=x.match(/^(.+)\*(\d+)$/);return q?[q[1],+q[2]]:[x,1];});const n=p.reduce((t,x)=>t+x[1],0);
  if(n===1)return el('div.mk',{},resimEl(R()[p[0][0]]));
  k.classList.add('say');k.style.setProperty('--g',n<=2?'46%':n<=4?'42%':n<=6?'31%':'27%');for(const [w,a] of p)for(let i=0;i<a;i++)k.append(resimEl(R()[w]));return k;}
const metinDugum=(t,b='')=>el('span.met'+b,{},t);
function heceliMetin(w,c=''){const s=el('span.met'+c);w.split(' ').forEach((k,j)=>{if(j)s.append(' ');hecele(k).forEach((h,i)=>s.append(el('b.h'+(i%2),{},h)));});return s;}
let _grup=null;
function catisir(a,b){if(a===b||R()[a]&&R()[a]===R()[b])return true;if(!_grup){_grup={};VERI.grup.forEach((g,i)=>g.forEach(w=>(_grup[w]=_grup[w]||[]).push(i)));}
  const x=_grup[a],y=_grup[b];if(x&&y&&x.some(i=>y.includes(i)))return true;for(const k of ['renk','sayi']){if(VERI[k].includes(a)!==VERI[k].includes(b))return true;}return false;}
// n. bölüme kadar okunabilen kelimeler
const _kh={};
function kelimeler(n,resimli){const a=(resimli?'r':'t')+n;if(_kh[a])return _kh[a];const s=new Set();for(const b of VERI.bol){if(b.n>n)break;for(const w of b.kel||[])if(!resimli||R()[w])s.add(w);}
  if(n>=11)for(const w in R())if((!resimli||1)&&!VERI.bol[15].eylem.includes(w))s.add(w);if(!resimli&&n>=11)for(const b of VERI.bol)for(const x of b.benzer||[])if(b.n<=n)x[1].forEach(w=>s.add(w));
  return _kh[a]=[...s];}
function yakinlar(w,h,n,k=7){const s=h.filter(x=>!catisir(w,x)).map(x=>[benzerlik(w,x)+Math.random()*.6,x]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);const y=al(s.slice(0,k),n);while(y.length<n&&s.length>y.length){const q=sec(s);if(!y.includes(q))y.push(q);}return y;}
const ayrik=(w,l,n)=>{const c=[];for(const x of l){if(c.length>=n)break;if(!c.some(q=>catisir(q,x)&&R()[q]===R()[x]))c.push(x);}return c;};

// yazıyı kutuya sığdır: kelime ortadan bölünmez, gerekirse punto küçülür
function sigdir(p){if(!p.isConnected)return;for(const g of p.querySelectorAll('.sec,.hs,.kart,.taslar,.hd,.otas')){const m=[...g.querySelectorAll('.met')];if(!m.length)continue;const kap=g.classList.contains('kart')?[g]:[...g.children];
    let f=parseFloat(getComputedStyle(m[0]).fontSize),n=0;while(n++<14&&f>15&&kap.some(x=>x.scrollWidth>x.clientWidth+1)){f*=.93;m.forEach(x=>x.style.fontSize=f+'px');}}
  if(p.scrollHeight>p.clientHeight+3)p.classList.add('dar');}

class Oturum{
  constructor(p,bebek,b){this.p=p;this.bebek=bebek;this.b=b;this.kat=b.kat;this.tekrar=[];this.hiziYanlis=0;}
  async yasa(){if(!this.p.isConnected)await new Promise(()=>{});}
  async say(t,o){await this.yasa();const r=await Ses.soyle(t,o);await this.yasa();return r;}
  async bek(ms){await bekle(ms);await this.yasa();}
  koy(...c){this.p.classList.remove('dar');this.p.replaceChildren(...c.flat().filter(Boolean));this.p.scrollTop=0;queueMicrotask(()=>sigdir(this.p));}
  yon(k,ek){const t=VERI.arayuz[k];return el('div.yon',{},el('button.hop',{'aria-label':'Dinle',onclick:()=>{Ses.efekt('tik');Ses.soyle(t);}},ikon('ses')),el('span',{},ek||t));}
  async yonSoyle(k){const g=S.gor[k]||0;if(g<3||(this.kat===1&&g<6)){S.gor[k]=g+1;kaydet();return this.say(VERI.arayuz[k]);}return this.yasa();}
  dogru(e,cok){Ses.efekt('dogru');if(e)Parlak.dugum(e,cok?26:14);this.bebek&&this.bebek.gul(1200);this.hiziYanlis=0;}
  async ovgu(o=.3){if(Math.random()<o)await this.say(VERI.arayuz['d'+(1+rast(12))]);}
  async yanlis(e){Ses.efekt('yanlis');if(e){e.classList.add('yanlis');}try{navigator.vibrate&&navigator.vibrate(60);}catch(x){}this.hiziYanlis++;await this.bek(420);await this.say(VERI.arayuz['y'+(1+rast(6))]);}
  // --- seçmeli soru çekirdeği
  async sor({y,ust,secenek,bek=500,yardim,sonra,sinif='',giris,oyunSay}){
    let den=0;for(;;){await this.yasa();const kutu=el('div.sec'+(sinif?'.'+sinif:'')),s=kar(secenek(den));let ac=false;
      const yn=el('div.gov',{},this.yon(y),ust&&ust(den),kutu);this.koy(yn);kutu.classList.add('n'+s.length);
      const sv=new Promise(ok=>{s.forEach((q,i)=>{const b=el('button.se',{style:`animation-delay:${i*70}ms`,onclick:()=>{if(!ac)return;ac=false;ok([q,b]);}},q.d);q.b=b;b._ok=!!q.ok;kutu.append(b);});});
      kutu.classList.add('kapali');const t0=performance.now();
      const gir=(async()=>{if(den===0)await this.yonSoyle(y);if(giris)await giris(den);})();
      await this.bek(bek);kutu.classList.remove('kapali');ac=true;const [q,b]=await sv;await this.yasa();
      const hizli=performance.now()-t0<bek+450;
      if(q.ok){b.classList.add('dogru');s.forEach(x=>x!==q&&x.b.classList.add('sonuk'));this.dogru(b);await this.bek(380);if(sonra&&sonra[0]!=='~'&&this.b.n!==0)kelEkle(sonra);if(sonra)await this.say(sonra);await this.ovgu(den?0:sonra?.18:.4);await this.bek(180);return{ilk:den===0,den};}
      den++;Ses.sus();await this.yanlis(b);if(hizli&&this.hiziYanlis>1)await this.say(VERI.arayuz.hizli);if(yardim)await yardim(den,q);}}
  // --- yanlıştan sonra: heceleme durağı
  async heceDuragi(w,den){const h=heceler(w),k=el('div.hd');this.koy(el('div.gov',{},this.yon('hecele'),k,el('div.bosluk')));await this.say(VERI.arayuz.hecele);
    let i=0;const bz=w.split(' ');await new Promise(ok=>{let n=0;bz.forEach((kl,ki)=>{const g=el('span.hdk');hecele(kl).forEach(x=>{const no=n++;const b=el('button.hc',{onclick:async()=>{if(no!==i){b.classList.add('yanlis');setTimeout(()=>b.classList.remove('yanlis'),400);return;}b.classList.add('ok');i++;Ses.efekt('tik');const son=i===h.length;await Ses.soyle('~'+kucuk(x));if(son)ok();}},x);b._no=no;g.append(b);});k.append(g);});});
    await this.bek(250);k.classList.add('birles');if(den>=2){await this.say(VERI.arayuz.goster);await this.say(w);}await this.bek(500);}
  async cumleDuragi(t,den){const k=el('div.cd'),w=t.split(' ');let i=0;this.koy(el('div.gov',{},this.yon('sesli','Kelimelere sırayla dokun, yavaş yavaş oku.'),k));
    await new Promise(ok=>{w.forEach((x,no)=>{const b=el('button.kc',{onclick:async()=>{if(no!==i){b.classList.add('yanlis');setTimeout(()=>b.classList.remove('yanlis'),400);return;}b.classList.add('ok');i++;Ses.efekt('tik');const q=x.replace(/[.,!?:;'"’“”]/g,'');const son=i===w.length;if(this.kat<3&&(Ses.var(q)||Ses.var(kucuk(q))))await Ses.soyle(Ses.var(q)?q:kucuk(q));else await bekle(160);if(son)ok();}},heceliMetin(x));b._no=no;k.append(b);});});
    if(den>=2)await this.say(t);await this.bek(300);}
  oku(t,c=''){return el('div.kart'+c,{},metinDugum(t));}
  sure(t){return 450+Math.min(2600,t.length*(this.kat<3?55:42));}
  // --- görev türleri
  async heceduy(h){const n=this.b.n,hv=[];for(const b of VERI.bol)if(b.n<=n&&b.hece)hv.push(...b.hece);const y=()=>{const g=x=>x.replace(/ğ/g,''),s=hv.filter(x=>g(x)!==g(h)&&Math.abs(x.length-h.length)<2).map(x=>[uzak(x,h)+Math.random()*.7,x]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);return al(s.slice(0,6),3);};
    const r=await this.sor({y:'heceduy',sinif:'yazi',bek:300,ust:()=>this.dinleDugme('~'+h),giris:()=>this.say('~'+h),secenek:()=>[{d:metinDugum(h),ok:1},...y().map(x=>({d:metinDugum(x),t:x}))],yardim:async(d,q)=>{if(q.t)await this.say('~'+q.t);await this.say('~'+h);},sonra:'~'+h});return{...r,k:'~'+h};}
  dinleDugme(t){return el('button.dinle',{'aria-label':'Dinle',onclick:e=>{Ses.soyle(t);}},ikon('ses'));}
  async bas(h){const [w,r]=VERI.harf[h],ks=Object.keys(VERI.harf).filter(x=>x!==h&&x!=='ğ'&&!(h==='i'&&x==='ı')&&!(h==='ı'&&x==='i'));const y=al(ks,2).map(x=>VERI.harf[x]);
    const r_=await this.sor({y:'bas',sinif:'res',bek:300,ust:()=>el('div.cift',{},el('div.harf',{},buyuk(h)+' '+h),this.dinleDugme('#'+h)),giris:()=>this.say('#'+h),secenek:()=>[{d:el('div.mk',{},resimEl(r)),ok:1},...y.map(x=>({d:el('div.mk',{},resimEl(x[1])),t:x[0]}))],yardim:async(d,q)=>{await this.say(q.t);await this.say('#'+h);if(d>1)await this.say(w);},sonra:w});return{...r_,k:null};}
  async okubul(w){const hv=kelimeler(this.b.n,true),n=this.b.n<2?2:3;const r=await this.sor({y:'okubul',sinif:'res',bek:this.sure(w),ust:()=>this.oku(w,w.length>9?'.uzun':''),secenek:()=>[{d:sahneResmi(w),ok:1},...ayrik(w,yakinlar(w,hv,n+2),n).map(x=>({d:sahneResmi(x),t:x}))],yardim:(d)=>this.heceDuragi(w,d),sonra:w});return{...r,k:w};}
  async resimad(w,y){const hv=kelimeler(this.b.n,false);const r=await this.sor({y:'resimad',sinif:'yazi',bek:700,ust:()=>el('div.kart.gor',{},sahneResmi(w)),secenek:()=>[{d:metinDugum(w),ok:1},...(y?al(y,3):yakinlar(w,hv,3,5)).map(x=>({d:metinDugum(x),t:x}))],yardim:async(d,q)=>{if(q.t&&Ses.var(q.t)){await this.say(q.t);}await this.heceDuragi(w,d);},sonra:w});return{...r,k:w};}
  async hecekur(w){const h=heceler(w);if(h.length<2)return this.boncuk(w);const tum=kelimeler(this.b.n,false).flatMap(heceler).filter(x=>!h.includes(x)&&Math.abs(x.length-h[0].length)<2);const ek=al([...new Set(tum)],h.length>3?1:h.length>2?1:2);return this.diz(w,h,ek,'hecekur','parca');}
  async boncuk(w){const h=[...w.replace(/ /g,'')];const al_=[...new Set(VERI.bol.filter(b=>b.n<=Math.min(10,this.b.n)).flatMap(b=>b.harf||[]))].filter(x=>!h.map(kucuk).includes(x));return this.diz(w,h,al(al_,h.length>5?1:2),'boncuk','boncuk');}
  async diz(w,h,ek,y,c){let hata=0;const yer=el('div.yuvalar.'+c),tas=el('div.taslar.'+c);const parca=kar([...h.map((t,i)=>({t})),...ek.map(t=>({t,ek:1}))]);
    h.forEach(()=>yer.append(el('span.yuva')));this.koy(el('div.gov',{},this.yon(y),el('div.kart.gor.kck',{},R()[w]?sahneResmi(w):ikon('ses'),el('button.hop',{'aria-label':'Dinle',onclick:()=>Ses.soyle(w)},ikon('ses'))),yer,tas));
    (async()=>{await this.yonSoyle(y);await this.say(w);})();
    let i=0,ust=0;await new Promise(ok=>{parca.forEach((p,j)=>{const b=el('button.tas',{style:`--r:${j%6}`,onclick:async()=>{if(b.classList.contains('git'))return;if(p.t===h[i]){b.classList.add('git');const u=yer.children[i];u.textContent=p.t;u.classList.add('dolu');u.style.setProperty('--r',j%6);Ses.efekt('pop');Parlak.dugum(u,5);i++;ust=0;if(i===h.length)ok();else if(c==='parca')Ses.soyle('~'+kucuk(p.t));}else{hata++;ust++;b.classList.add('yanlis');Ses.efekt('yanlis');setTimeout(()=>b.classList.remove('yanlis'),420);if(ust>=2){const d=[...tas.children].find((x,k)=>parca[k].t===h[i]&&!x.classList.contains('git'));if(d){d.classList.add('goster');setTimeout(()=>d.classList.remove('goster'),1400);}Ses.soyle(c==='parca'&&Ses.var('~'+h[i])?'~'+h[i]:w);}}}},p.t);b._ok=()=>p.t===h[i];tas.append(b);});});
    await this.yasa();Ses.sus();yer.classList.add('tamam');this.dogru(yer);await this.bek(350);await this.say(w);await this.ovgu(.25);await this.bek(200);return{ilk:hata===0,den:hata,k:w};}
  async flas(w){const hv=kelimeler(this.b.n,false).filter(x=>x.split(' ').length===w.split(' ').length);const ms=(this.kat===1?900:650)+w.length*(this.kat===1?150:95);let bak=0;
    const kart=()=>{const m=el('div.kart.flas'),p=el('div.perde',{},'?');m.append(metinDugum(w),p);const ac=async()=>{p.classList.add('ac');Ses.efekt('parilti');await bekle(ms);p.classList.remove('ac');};const tk=el('button.kisa',{onclick:()=>{if(bak++<3)ac();}},'Bir daha göster');setTimeout(ac,500);return el('div',{},m,tk);};
    const r=await this.sor({y:'flas',sinif:'yazi',bek:ms+900,ust:kart,secenek:()=>[{d:metinDugum(w),ok:1},...yakinlar(w,hv,3,5).map(x=>({d:metinDugum(x),t:x}))],yardim:d=>this.heceDuragi(w,d),sonra:w});return{...r,k:w};}
  async duy(set){const w=sec(set);const r=await this.sor({y:'duy',sinif:'yazi',bek:300,ust:()=>this.dinleDugme(w),giris:()=>this.say(w),secenek:()=>set.map(x=>({d:metinDugum(x),ok:x===w,t:x})),yardim:async(d,q)=>{await this.say(q.t);await this.heceDuragi(w,2);},sonra:w});return{...r,k:w};}
  async cumle([t,q,h,y]){const hv=kelimeler(this.b.n,true);const ek=()=>{const l=[...y];if(l.length<3&&R()[h])l.push(...ayrik(h,yakinlar(h,hv.filter(x=>!l.includes(x)&&!kucuk(t).includes(kucuk(x))),4),3-l.length));return l.slice(0,3);};const E=ek();
    const r=await this.sor({y:q?'soru':'cumle',sinif:'res',bek:this.sure(t),ust:()=>el('div',{},this.oku(t,'.cum'),q&&el('div.soru',{},q)),secenek:()=>[{d:sahneResmi(h),ok:1},...E.map(x=>({d:sahneResmi(x)}))],yardim:d=>this.cumleDuragi(t,d),sonra:t});return{...r,k:R()[h]&&h};}
  async bosluk([t,d,y]){const tam=t.replace('___',d),[a,b]=t.split('___');const r=await this.sor({y:'bosluk',sinif:'yazi',bek:this.sure(t),ust:()=>el('div.kart.cum',{},el('span.met',{},a,el('i.bos',{},'      '),b)),secenek:()=>[{d:metinDugum(d),ok:1},...y.map(x=>({d:metinDugum(x),t:x}))],yardim:async(n,q)=>{if(q.t)await this.cumleDuragi(t.replace('___',d),n);},sonra:tam});return r;}
  // t: cümle ya da [cümle, öbür doğru dizilişler…]. İlk kelime büyük harfle, son kelime noktayla görünür.
  async sirala(t,y='sirala'){const D=(Array.isArray(t)?t:[t]).map(x=>x.split(' ')),w=D[0];let hata=0,kur=[];const yer=el('div.cyer'),tas=el('div.ctas');const p=kar(w.map((x,j)=>({x,j})));if(p.every((q,j)=>q.j===j))p.reverse();const uyar=x=>D.some(d=>d[kur.length]===x&&kur.every((k,i)=>d[i]===k));
    this.koy(el('div.gov',{},this.yon(y),yer,tas));this.yonSoyle(y);
    await new Promise(ok=>{let ust=0;p.forEach(q=>{const b=el('button.kc',{onclick:()=>{if(b.classList.contains('git'))return;if(uyar(q.x)){b.classList.add('git');yer.append(el('span.kd',{},q.x));Ses.efekt('pop');kur.push(q.x);ust=0;if(kur.length===w.length)ok();}else{hata++;ust++;b.classList.add('yanlis');Ses.efekt('yanlis');setTimeout(()=>b.classList.remove('yanlis'),420);if(ust>=2){const d=[...tas.children].find((x,k)=>uyar(p[k].x)&&!x.classList.contains('git'));d&&d.classList.add('goster');setTimeout(()=>d&&d.classList.remove('goster'),1500);}}}},q.x);b._ok=()=>uyar(q.x);tas.append(b);});});
    await this.yasa();yer.classList.add('tamam');this.dogru(yer);await this.bek(300);await this.say(kur.join(' '));await this.bek(250);return{ilk:hata<=(y==='sirala2'?1:0),den:hata};}
  async dy3(l){ // üç cümleyi üst üste doğru bilmeden geçilmez
    let ilk=true,ust=0;const bakildi=[];const yeni=()=>{const [s,d,y]=sec(l),ok=Math.random()<.5,t=sec(ok?d:y);return{s,t,ok};};
    while(ust<3){let q=yeni();for(let i=0;i<8&&bakildi.slice(-4).includes(q.t);i++)q=yeni();bakildi.push(q.t);
      const isk=el('div.isik',{},[0,1,2].map(i=>el('i'+(i<ust?'.y':''))));let sonuc=null;await this.yasa();
      const kutu=el('div.sec.dy');this.koy(el('div.gov',{},this.yon('dy'),isk,el('div.kart.gor',{},sahneResmi(q.s)),this.oku(q.t,'.cum'),kutu));if(!bakildi[1])this.yonSoyle('dy');
      kutu.classList.add('kapali');const p=new Promise(ok=>{for(const [a,v] of [['Doğru',true],['Yanlış',false]])kutu.append(el('button.se.'+(v?'evet':'hayir'),{onclick:e=>{if(!kutu.classList.contains('kapali')){kutu.classList.add('kapali');ok([v,e.currentTarget]);}}},metinDugum(a)));[...kutu.children].forEach((x,i)=>x._ok=(i===0)===q.ok);});await this.bek(this.sure(q.t));kutu.classList.remove('kapali');
      const [v,b]=await p;await this.yasa();if(v===q.ok){ust++;b.classList.add('dogru');isk.children[ust-1].classList.add('y');this.dogru(b);await this.say(q.t);await this.bek(200);}
      else{ilk=false;ust=0;await this.yanlis(b);await this.cumleDuragi(q.t,2);}}
    await this.ovgu(.6);return{ilk};}
  async emir([t,s,k,r]){let hata=0;for(;;){await this.yasa();const kal=[...s],kum=new Set(k);let bozuk=false;const iz=el('div.emr');this.koy(el('div.gov',{},this.yon('emir'),this.oku(t,'.cum'),iz));iz.classList.add('kapali');if(!hata)this.yonSoyle('emir');
      const p=new Promise(ok=>{kar(r).forEach(w=>{const b=el('button.se',{onclick:()=>{if(iz.classList.contains('kapali'))return;
        if(kal.length?kal[0]===w:kum.has(w)){if(kal.length)kal.shift();else{kum.delete(w);b.classList.add('dogru');}Ses.efekt('pop');Parlak.dugum(b,8);b.classList.remove('vur');void b.offsetWidth;b.classList.add('vur');if(!kal.length&&!kum.size){iz.classList.add('kapali');ok(b);}}
        else{iz.classList.add('kapali');bozuk=b;ok(b);}}},el('div.mk',{},resimEl(R()[w])));b._ok=()=>kal.length?kal[0]===w:kum.has(w);iz.append(b);});});await this.bek(this.sure(t));iz.classList.remove('kapali');const b=await p;await this.yasa();
      if(!bozuk){this.dogru(b,1);await this.say(t);await this.ovgu(.4);return{ilk:hata===0};}hata++;await this.yanlis(b);await this.cumleDuragi(t,hata);}}
  async bilmece([t,h,y]){const r=await this.sor({y:'bilmece',sinif:'res',bek:this.sure(t),ust:()=>this.oku(t,'.uzunca'),secenek:()=>[{d:sahneResmi(h),ok:1},...y.map(x=>({d:sahneResmi(x)}))],yardim:d=>this.cumleDuragi(t,d),sonra:h});return{...r,k:h};}
  async soru([t,q,d,y]){const r=await this.sor({y:'soru',sinif:'satir',bek:this.sure(t+q),ust:()=>el('div',{},this.oku(t,'.uzunca'),el('div.soru',{},q)),secenek:()=>[{d:metinDugum(d),ok:1},...y.map(x=>({d:metinDugum(x)}))],yardim:n=>this.cumleDuragi(t,n),sonra:t});return r;}
  async hafiza(ws){ws=al(ws,4);let ilk=true,sx=null;const kalan=new Set(ws);const a=el('div.hs'),b=el('div.hr');this.koy(el('div.gov',{},this.yon('hafiza'),el('div.hfz',{},a,b)));this.yonSoyle('hafiza');
    await new Promise(ok=>{const dn=(w,s,d)=>{const x=el('button.'+(s?'hy':'hg'),{onclick:async()=>{if(x.classList.contains('bit'))return;Ses.efekt('tik');if(!sx||sx.s===s){sx&&sx.x.classList.remove('sec');sx={w,s,x};x.classList.add('sec');return;}const y=sx;sx=null;y.x.classList.remove('sec');
        if(y.w===w){x.classList.add('bit');y.x.classList.add('bit');Ses.efekt('dogru');Parlak.dugum(x,8);kalan.delete(w);const son=!kalan.size;await Ses.soyle(w);if(son)ok();}else{ilk=false;for(const q of [x,y.x]){q.classList.add('yanlis');setTimeout(()=>q.classList.remove('yanlis'),420);}Ses.efekt('yanlis');const m=s?w:y.w;ustalik(m,false);await Ses.soyle(m);}}},d);x._w=w;return x;};
      kar(ws).forEach(w=>a.append(dn(w,true,metinDugum(w))));kar(ws).forEach(w=>b.append(dn(w,false,sahneResmi(w))));});
    await this.yasa();this.dogru(a);await this.ovgu(.6);return{ilk,k:null};}
  async sesli(t){const w=t.split(' ');let i=0;const k=el('div.cd.sesli');const mik=S.ayar.mik&&Mik.var();const bilgi=el('div.mikb');this.koy(el('div.gov',{},this.yon('sesli'),k,mik&&bilgi));await this.yonSoyle('sesli');
    const ds=w.map(x=>el('button.kc',{},x));k.append(...ds);const t0=performance.now();
    if(mik){let den=0,oran=0;while(den<2&&oran<.7){bilgi.textContent='Dinliyorum, yüksek sesle oku…';bilgi.classList.add('dinliyor');const s=await Mik.dinle(6000+w.length*1100);await this.yasa();bilgi.classList.remove('dinliyor');oran=Mik.boya(ds,w,s);den++;if(oran<.7&&den<2){bilgi.textContent='Bir daha okuyalım.';await this.say(VERI.arayuz.tekrar);}}if(oran<.7)bilgi.textContent='Şimdi kelimelere dokunarak oku.';if(oran>=.7){this.dogru(k,1);await this.say(t);return{ilk:true};}ds.forEach(d=>d.classList.remove('ok'));}
    let son=0;await new Promise(ok=>ds.forEach((d,no)=>d.onclick=()=>{const z=performance.now();if(no!==i||z-son<180)return;son=z;d.classList.add('ok');Ses.efekt('tik');i++;if(i===w.length)ok();}));
    await this.yasa();const sn=(performance.now()-t0)/1000;await this.bek(250);await this.say(t);this.dogru(k);await this.ovgu(.5);return{ilk:true,sn};}
  async olay(l){let hata=0,i=0;const yer=el('ol.oyer'),tas=el('div.otas');this.koy(el('div.gov',{},this.yon('olay'),yer,tas));this.yonSoyle('olay');const p=kar(l);if(p.every((x,j)=>x===l[j]))p.push(p.shift());
    await new Promise(ok=>p.forEach(t=>{const b=el('button.se.sat',{onclick:()=>{if(b.classList.contains('git'))return;if(t===l[i]){b.classList.add('git');yer.append(el('li',{},t));Ses.efekt('pop');i++;if(i===l.length)ok();}else{hata++;b.classList.add('yanlis');Ses.efekt('yanlis');setTimeout(()=>b.classList.remove('yanlis'),450);}}},metinDugum(t));b._ok=()=>t===l[i];tas.append(b);}));
    await this.yasa();this.dogru(yer,1);await this.ovgu(1);return{ilk:hata===0};}
  hsahne(r,sy){sy=sy||this.b.yer;const acik=sy.endsWith('-')||(this.b.ic&&!sy);sy=sy.replace('-','');const s=el('div.hsah',{style:`background-image:url(${yol(sy)})`});const n=r.length;r.forEach((k,i)=>{const kisi=k==='lila'||k[0]==='c';let d;if(k==='lila'){const b=new Bebek(el('div'));b.giy(this.bebek?{...this.bebek.d,ort:acik?null:(this.bebek.d.ort||'o_pembe'),sac:!this.bebek.d.sac||this.bebek.d.sac==='s_daginik'?'s_dalgali':this.bebek.d.sac,elb:this.bebek.d.elb==='e_pijama'&&!acik?(this.b.elb[0]||'e_cicekli'):this.bebek.d.elb}:{elb:'e_cicekli',ort:'o_pembe'});b.kok.classList.add('mini');d=el('div.hk.lila',{},b.kok);}else d=el('div.hk'+(kisi?'':'.esya'),{},resimEl(k));s.append(d);});return s;}
  async sayfa([r,t,q,d,y,sy],no,top){const ks=t.split(/\s+/).length;let den=0,gor=0;for(;;){await this.yasa();const dg=el('button.buyuk',{disabled:true},'Okudum');const t0=performance.now();
      this.koy(el('div.gov.say',{},this.hsahne(r,sy),el('div.kart.sayfa',{},el('p',{},t)),el('div.alt',{},el('span.sno',{},no+' / '+top),dg)));Ses.efekt('sayfa');if(!den&&no===1)this.yonSoyle('sayfa');
      const enaz=ks*(den||gor?170:290);const dol=el('i.dol',{style:`animation-duration:${enaz}ms`});dg.prepend(dol);setTimeout(()=>{dg.disabled=false;dol.remove();},enaz);await new Promise(ok=>dg.onclick=ok);const sn=(performance.now()-t0)/1000;await this.yasa();
      let tekrarla=false;const s=kar([{t:d,ok:1},...y.map(x=>({t:x}))]);const kutu=el('div.sec.satir');const sonuc=new Promise(ok=>s.forEach(o=>{const b=el('button.se',{onclick:()=>{if(kutu.classList.contains('kapali'))return;kutu.classList.add('kapali');ok([o,b]);}},metinDugum(o.t));b._ok=!!o.ok;kutu.append(b);}));
      this.koy(el('div.gov',{},this.hsahne(r,sy),el('div.soru.b',{},q),kutu,el('button.kisa',{onclick:()=>{tekrarla=true;don();}},'Sayfayı yeniden oku')));let don;const geri=new Promise(ok=>don=()=>ok(null));kutu.classList.add('kapali');await this.bek(this.sure(q));kutu.classList.remove('kapali');
      const c=await Promise.race([sonuc,geri]);await this.yasa();if(!c){gor=1;continue;}const [o,b]=c;
      if(o.ok){b.classList.add('dogru');this.dogru(b,1);if(den===0&&!gor&&sn>2){S.hiz.push([this.b.n,Math.round(ks/sn*60)]);S.hiz=S.hiz.slice(-60);}await this.bek(500);kelEkle(t);if(S.ayar.oku!==false)await this.say(t);return{ilk:den===0};}
      den++;await this.yanlis(b);await this.say(VERI.arayuz.sayfada);}}
  async sonSoru([q,d,y]){return this.sor({y:'soru',sinif:'satir',bek:this.sure(q),ust:()=>el('div.soru.b',{},q),secenek:()=>[{d:metinDugum(d),ok:1},...y.map(x=>({d:metinDugum(x)}))],yardim:async()=>{const say=this.b.say;let i=0;await new Promise(ok=>{const ciz=()=>{const s=say[i];this.koy(el('div.gov.say',{},this.hsahne(s[0],s[5]),el('div.kart.sayfa',{},el('p',{},s[1])),el('div.alt',{},el('span.sno',{},(i+1)+' / '+say.length),el('button.buyuk',{onclick:()=>{Ses.efekt('sayfa');i++;i<say.length?ciz():ok();}},i<say.length-1?'Sonraki sayfa':'Soruya dön'))));};ciz();});}});}
  // --- harf tanıtımı
  async harfTanit(h){const [w,r]=VERI.harf[h];const kart=el('div.hkart',{},el('div.bh',{},buyuk(h),el('span',{},h)),el('button.hop.b',{'aria-label':'Dinle',onclick:()=>Ses.dizi(['#'+h,'#'+h,w])},ikon('ses')));const res=el('div.mk.b',{},resimEl(r));const dg=el('button.buyuk',{},'Devam');
    this.koy(el('div.gov',{},this.yon('harf'),el('div.htan',{},kart,res),el('div.htk',{},...[...w].map(c=>el(kucuk(c)===h?'b':'span',{},c))),dg));dg.disabled=true;await this.yonSoyle('harf');await this.say('#'+h);await this.bek(250);await this.say('#'+h);await this.bek(200);await this.say(w);dg.disabled=false;await new Promise(ok=>dg.onclick=ok);await this.yasa();
    await this.boya(h);await this.balonlar(h);S.harf[h]=1;kaydet();}
  async boya(h){const B=300,c=el('canvas.boya',{width:B*2,height:B}),x=c.getContext('2d',{willReadFrequently:true});const t=buyuk(h)+h;this.koy(el('div.gov',{},this.yon('boya'),c,el('div.cubuk',{},el('i'))));this.yonSoyle('boya').then(()=>this.say('#'+h));
    try{await document.fonts.load('700 220px Okul',t);}catch(e){}const m=el('canvas',{width:B*2,height:B}),mx=m.getContext('2d',{willReadFrequently:true});for(const [q,rk] of [[mx,'#000'],[x,'#f1d9f0']]){q.font='700 '+(h==='m'?200:226)+'px Okul';q.textAlign='center';q.textBaseline='alphabetic';q.fillStyle=rk;q.fillText(buyuk(h),B*.52,B*.76);q.fillText(h,B*1.46,B*.76);}
    x.lineWidth=3;x.strokeStyle='#c77fc4';x.setLineDash([7,7]);x.strokeText(buyuk(h),B*.52,B*.76);x.strokeText(h,B*1.46,B*.76);x.setLineDash([]);
    const md=mx.getImageData(0,0,B*2,B).data,nk=[];for(let y=0;y<B;y+=9)for(let q=0;q<B*2;q+=9)if(md[(y*B*2+q)*4+3]>120)nk.push([q,y,0]);let dolu=0,son=null;const cz=el('canvas',{width:B*2,height:B}),zx=cz.getContext('2d');const cb=$('.cubuk i',this.p);
    await new Promise(ok=>{let bit=false;const git=e=>{if(bit)return;e.preventDefault();const r=c.getBoundingClientRect(),q=(e.clientX-r.left)/r.width*B*2,y=(e.clientY-r.top)/r.height*B;const n=son?Math.ceil(Math.hypot(q-son[0],y-son[1])/8):1;for(let i=1;i<=n;i++){const a=son?son[0]+(q-son[0])*i/n:q,b=son?son[1]+(y-son[1])*i/n:y;const g=zx.createRadialGradient(a,b,2,a,b,25);const rk=sec(['#ff6fb5','#ff9ad5','#b98cff','#ffc94d']);g.addColorStop(0,rk);g.addColorStop(1,rk+'cc');zx.fillStyle=g;zx.beginPath();zx.arc(a,b,24,0,7);zx.fill();for(const p of nk)if(!p[2]&&Math.hypot(p[0]-a,p[1]-b)<27){p[2]=1;dolu++;}}son=[q,y];
        x.save();x.clearRect(0,0,B*2,B);x.fillStyle='#f1d9f0';x.fillText(buyuk(h),B*.52,B*.76);x.fillText(h,B*1.46,B*.76);const tm=git.t||(git.t=el('canvas',{width:B*2,height:B})),tx=tm.getContext('2d');tx.globalCompositeOperation='source-over';tx.clearRect(0,0,B*2,B);tx.drawImage(cz,0,0);tx.globalCompositeOperation='destination-in';tx.drawImage(m,0,0);x.drawImage(tm,0,0);x.restore();
        if(Math.random()<.35)Parlak.ekle({x:e.clientX,y:e.clientY,vx:Math.random()*80-40,vy:-60,g:140,b:9,c:sec(Parlak.R),s:'y',o:.6});cb.style.width=Math.min(100,dolu/nk.length/.93*100)+'%';if(dolu/nk.length>.93){bit=true;ok();}};
      c.addEventListener('pointerdown',e=>{son=null;try{c.setPointerCapture(e.pointerId);}catch(x){}c._b=1;git(e);});c.addEventListener('pointermove',e=>{if(c._b||e.pointerType==='touch')git(e);});for(const q of ['pointerup','pointercancel'])c.addEventListener(q,()=>{c._b=0;son=null;});});
    await this.yasa();this.dogru(c,1);await this.bek(300);await this.say('#'+h);await this.bek(300);}
  async balonlar(h){const bil=[...new Set(VERI.bol.filter(b=>b.n<=this.b.n).flatMap(b=>b.harf||[]))].filter(x=>x!==h);const yk={b:'dp',d:'bp',p:'bd',m:'n',n:'mu',ı:'i',i:'ı',o:'öa',ö:'oü',u:'üı',ü:'uö',s:'şc',ş:'s',c:'çg',ç:'c',g:'ğ',ğ:'g',e:'a',a:'o'}[h]||'';const kr=h==='l'?'ı':h==='ı'?'l':'',ay=bil.filter(x=>x!==kr);const ce=[...yk].filter(x=>ay.includes(x));while(ce.length<4)ce.push(sec(ay.length?ay:['o']));
    const l=kar([[h,1],[h,1],[buyuk(h),1],[buyuk(h),1],[h,1],...ce.slice(0,4).map((x,i)=>[i%2?buyuk(x):x,0])]);const al_=el('div.balon');this.koy(el('div.gov',{},this.yon('balon'),el('button.hop.b',{'aria-label':'Dinle',onclick:()=>Ses.soyle('#'+h)},ikon('ses')),al_));(async()=>{await this.yonSoyle('balon');await this.say('#'+h);})();
    let kal=5;await new Promise(ok=>l.forEach(([t,d],i)=>{const b=el('button.bl',{style:`--h:${(i*47)%360};animation-delay:${-i*.43}s`,onclick:()=>{if(d){b.classList.add('pat');Ses.efekt('pop');Parlak.dugum(b,9);kal--;if(kal%2)Ses.soyle('#'+h);b.onclick=null;setTimeout(()=>b.style.visibility='hidden',220);if(!kal)ok();}else{b.classList.add('yanlis');Ses.efekt('yanlis');Ses.soyle('#'+h);setTimeout(()=>b.classList.remove('yanlis'),420);}}},t);b._ok=!!d;al_.append(b);}));await this.yasa();this.dogru(al_,1);await this.ovgu(1);}
}
// ---- isteğe bağlı mikrofon (büyükler köşesinden açılır)
const Mik={C:window.SpeechRecognition||window.webkitSpeechRecognition,var(){return !!this.C;},
  dinle(ms){return new Promise(ok=>{let b=false,s='';const son=()=>{if(!b){b=true;try{r.stop();}catch(e){}ok(s);}};const r=new this.C();r.lang='tr-TR';r.interimResults=true;r.continuous=true;r.maxAlternatives=1;r.onresult=e=>{s=[...e.results].map(x=>x[0].transcript).join(' ');};r.onerror=son;r.onend=son;setTimeout(son,ms);try{r.start();}catch(e){son();}});},
  boya(ds,w,s){const d=kucuk(s).replace(/[^a-zçğıöşü ]/g,' ').split(/\s+/).filter(Boolean);let n=0,j=0;w.forEach((x,i)=>{const q=kucuk(x).replace(/[^a-zçğıöşü]/g,'');for(let k=j;k<Math.min(d.length,j+4);k++){if(uzak(q,d[k])<=Math.max(0,Math.floor(q.length/4))){ds[i].classList.add('ok');n++;j=k+1;break;}}});return n/w.length;}};
