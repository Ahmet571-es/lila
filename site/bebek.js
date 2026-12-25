'use strict';
// ---- Lila: katmanlı bebek. Ortak tuval 832x1248
const BW=832,BH=1248;
// süs yerleri: [genişlik, bağlanma noktası (resimde 0-1), tuvaldeki yer]
const SUS={ // baş
 t_gul:[318,.5,.62,416,120],t_altin:[236,.5,.92,416,142],t_gumus:[250,.5,.92,416,140],t_papatya:[320,.5,.62,416,120],t_hasir:[470,.5,.72,416,150],t_bere:[322,.5,.93,416,196,.74],t_inci:[330,.47,.40,416,140],
 g_kalp:[286,.5,.5,416,270],g_sari:[284,.5,.5,416,270],
 h_canta:[190,.5,.04,676,752],h_okulcanta:[210,.45,.05,676,750],h_sepet:[230,.52,.05,680,752],h_semsiye:[330,.47,.90,684,768],h_lale:[205,.5,.74,680,762],h_fener:[118,.5,.03,682,752],h_kitap:[205,.5,.5,676,772],h_hediye:[210,.5,.5,672,800],h_ucurtma:[330,.03,.88,684,770],h_balon:[250,.52,.93,680,772],h_kek:[180,.5,.72,680,776],h_asa:[210,.12,.92,676,772],h_seker:[150,.18,.92,680,776],h_ibrik:[225,.63,.10,680,760],h_ayi:[205,.5,.42,672,770],h_buyutec:[190,.14,.90,680,776],h_duduk:[165,.72,.08,684,756],h_kupa:[175,.5,.62,676,776],
 k_kelebek:[800,.5,.5,416,560],k_melek:[790,.5,.52,416,560],k_pelerin:[660,.5,0,416,392],
 p_kedi:[225],p_tavsan:[165],p_kuzu:[240],p_ordek:[165],p_kirpi:[190],p_ceylan:[215],p_kaplumbaga:[235],p_kus:[125],p_penguen:[170]};
const yol=k=>'i/'+k+'.webp';
function resimEl(k,c=''){return el('img'+(c?'.'+c:''),{src:yol(k),alt:'',draggable:'false',decoding:'async'});}
class Bebek{
  constructor(kap,{canli=false,ayna=false}={}){this.kok=el('div.bebek',{},this.arka=el('div.kt.arka'),this.govde=el('div.kt.govde'),this.bas=el('div.kt.bas',{},this.basR=el('div.kt'),this.yuz=el('div.kt.yuz'),this.ust=el('div.kt')),this.on=el('div.kt.on'),this.yan=el('div.kt.yan'));
    kap.append(this.kok);this.d={};this.canli=canli;if(canli){for(const f of ['f_kapali','f_a','f_gul']){const g=this.katman(f);g.classList.add('gizli');this[f]=g;this.yuz.append(g);}this.goz();this.agiz();}}
  katman(k){const y=VERI.kat_.yer[k];const g=resimEl(k);g.style.cssText=`left:${y[0]/BW*100}%;top:${y[1]/BH*100}%;width:${y[2]/BW*100}%`;return g;}
  sus(k){const s=SUS[k],b=VERI.kat_.boy[k],g=resimEl(k),w=s[0],h=w*b[1]/b[0]*(s[5]||1);
    if(k[0]==='p')g.style.cssText=`left:${(-36+(230-w)/2)/BW*100}%;top:${(1236-h)/BH*100}%;width:${w/BW*100}%`;
    else g.style.cssText=`left:${(s[3]-w*s[1])/BW*100}%;top:${(s[4]-h*s[2])/BH*100}%;width:${w/BW*100}%`+(s[5]?`;height:${h/BH*100}%`:'');return g;}
  giy(d){const y=Object.assign({},this.d,d);this.d=y;const koy=(k,...e)=>k.replaceChildren(...e.filter(Boolean));
    koy(this.govde,y.elb&&this.katman(y.elb));const sac=y.sac?y.sac+(y.renk&&y.renk!=='kahve'?'_'+y.renk:''):'s_topuz';
    koy(this.basR,this.katman(y.ort||sac),y.yuz&&this.katman(y.yuz));koy(this.ust,y.taki&&y.taki.length&&this.takiKat(y.taki),y.goz&&this.sus(y.goz),y.bas&&this.sus(y.bas));koy(this.arka,y.omz&&this.sus(y.omz));koy(this.on,y.el&&this.sus(y.el));koy(this.yan,y.hay&&this.sus(y.hay));return this;}
  takiKat(l){const k=kolyeCiz(l,'.tk');return k;}
  goz(){const k=()=>{if(!this.kok.isConnected){if(this.bitti)return;return setTimeout(k,3000);}if(!this.guluyor){this.f_kapali.classList.remove('gizli');setTimeout(()=>this.f_kapali.classList.add('gizli'),130);}setTimeout(k,2200+Math.random()*3200);};setTimeout(k,1500);}
  agiz(){let on=false,son=0;const k=t=>{if(this.bitti)return;if(t-son>70){son=t;const s=this.kok.isConnected?Ses.seviye():0,y=s>2.2&&!this.guluyor&&(!on||Math.random()<.72);if(y!==on){on=y;this.f_a.classList.toggle('gizli',!y);}}requestAnimationFrame(k);};requestAnimationFrame(k);}
  gul(ms=1300){if(!this.canli)return;this.guluyor=true;this.f_a.classList.add('gizli');this.f_gul.classList.remove('gizli');this.kok.classList.add('sevin');clearTimeout(this._g);this._g=setTimeout(()=>{this.guluyor=false;this.f_gul.classList.add('gizli');this.kok.classList.remove('sevin');},ms);}
  merkez(){const r=this.kok.getBoundingClientRect();return[r.left+r.width/2,r.top+r.height*.4];}
}
// eşyanın küçük resmi (seçenek kartları için)
function esyaResmi(k,zemin={}){const t=k[0];
  if(t==='e'){const b=new Bebek(el('div'));b.giy({elb:k,sac:zemin.sac||'s_topuz',ort:zemin.ort,renk:zemin.renk});b.kok.classList.add('mini');return el('div.mk.mk-e',{},b.kok);}
  if(t==='o'||t==='s'){const b=new Bebek(el('div'));b.giy(t==='o'?{ort:k}:{sac:k,renk:zemin.renk});b.kok.classList.add('mini','yakin');return el('div.mk.mk-b',{},b.kok);}
  return el('div.mk',{},resimEl(k));}
// tek resim (doku çizimi): albüm fotoğrafını kaydetmek için
async function bebekCiz(d,yer,W=900,H=1400){const c=el('canvas',{width:W,height:H}),x=c.getContext('2d');const yk=s=>new Promise(r=>{const i=new Image();i.onload=()=>r(i);i.onerror=()=>r(null);i.src=yol(s);});
  const z=await yk(yer);if(z){const o=Math.max(W/z.width,H/z.height);x.drawImage(z,(W-z.width*o)/2,(H-z.height*o)*.85,z.width*o,z.height*o);}
  const bh=H*.86,q=bh/BH,ox=(W-BW*q)/2,oy=H*.115;const kat=async k=>{if(!k)return;const i=await yk(k),y=VERI.kat_.yer[k];if(i)x.drawImage(i,ox+y[0]*q,oy+y[1]*q,y[2]*q,y[2]*q*i.height/i.width);};
  const sus=async k=>{if(!k)return;const i=await yk(k),s=SUS[k];if(!i)return;const w=s[0],h=w*i.height/i.width*(s[5]||1);if(k[0]==='p')x.drawImage(i,ox+(-36+(230-w)/2)*q,oy+(1236-h)*q,w*q,h*q);else x.drawImage(i,ox+(s[3]-w*s[1])*q,oy+(s[4]-h*s[2])*q,w*q,h*q);};
  await sus(d.omz);await kat(d.elb);await kat(d.ort||(d.sac||'s_topuz')+(d.renk&&d.renk!=='kahve'?'_'+d.renk:''));await kat(d.yuz||'f_gul');await sus(d.goz);await sus(d.bas);await sus(d.el);await sus(d.hay);return c;}
