'use strict';
// ---- ses: kayıtlı seslendirme paketleri + üretilen efektler
const Ses={ctx:null,pk:{},an:null,simdi:null,no:0,acik:true,
  kur(){if(this.ctx){this.ctx.resume&&this.ctx.resume();return;}
    try{if(navigator.audioSession)navigator.audioSession.type='playback';}catch(e){}
    const C=window.AudioContext||window.webkitAudioContext;if(!C)return;this.ctx=new C();this.an=this.ctx.createAnalyser();this.an.fftSize=512;this.an.connect(this.ctx.destination);this.ef=this.ctx.createGain();this.ef.gain.value=.5;this.ef.connect(this.ctx.destination);
    const b=this.ctx.createBufferSource();b.buffer=this.ctx.createBuffer(1,1,22050);b.connect(this.ctx.destination);b.start();
    document.addEventListener('visibilitychange',()=>{if(document.hidden)this.sus();else this.ctx.resume&&this.ctx.resume();});},
  paket(p){if(!this.pk[p])this.pk[p]=fetch('p/'+p+'.bin?s='+(VERI.surum||1)).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer();}).catch(()=>{delete this.pk[p];return null;});return this.pk[p];},
  var(t){return !!VERI.ses[t];},
  async al(t){const s=VERI.ses[t];if(!s||!this.ctx)return null;const p=await this.paket(s[0]);if(!p)return null;return new Promise((ok)=>{try{const q=this.ctx.decodeAudioData(p.slice(s[1],s[1]+s[2]),ok,()=>ok(null));if(q&&q.catch)q.catch(()=>ok(null));}catch(e){ok(null);}});},
  sus(){this.no++;if(this.simdi){try{this.simdi.stop();}catch(e){}this.simdi=null;}},
  // metni söyle; bitince true, kesilirse false
  async soyle(t,{lila=true,hiz=1}={}){if(!t)return true;this.sus();const no=this.no;if(!this.acik){await bekle(250);return no===this.no;}
    const b=await this.al(t);if(no!==this.no)return false;if(!b){await bekle(350);return no===this.no;}
    if(this.ctx.state!=='running'){try{await Promise.race([this.ctx.resume(),bekle(300)]);}catch(e){}}
    return new Promise(ok=>{const s=this.ctx.createBufferSource();s.buffer=b;s.playbackRate.value=hiz;s.connect(this.an);this.simdi=s;this.lila=lila;let bitti=false;const son=()=>{if(bitti)return;bitti=true;if(this.simdi===s)this.simdi=null;ok(no===this.no);};s.onended=son;s.start();setTimeout(son,b.duration/hiz*1000+350);});},
  async dizi(l,ara=160,o){for(const t of l){const n=await this.soyle(t,o);if(!n)return false;const k=this.no;await bekle(ara);if(k!==this.no)return false;}return true;},
  seviye(){if(!this.an||!this.simdi||!this.lila)return 0;const d=this._d||(this._d=new Uint8Array(256));this.an.getByteTimeDomainData(d);let m=0;for(let i=0;i<256;i+=2)m+=Math.abs(d[i]-128);return m/128;},
  ton(f,s,{t=0,tip='sine',k=.25,f2=null}={}){if(!this.ctx||!this.acik)return;const x=this.ctx,z=x.currentTime+t,o=x.createOscillator(),g=x.createGain();o.type=tip;o.frequency.setValueAtTime(f,z);if(f2)o.frequency.exponentialRampToValueAtTime(f2,z+s);g.gain.setValueAtTime(.0001,z);g.gain.exponentialRampToValueAtTime(k,z+.012);g.gain.exponentialRampToValueAtTime(.0001,z+s);o.connect(g);g.connect(this.ef);o.start(z);o.stop(z+s+.05);},
  gurultu(s,{f=4000,k=.15,t=0,f2=null}={}){if(!this.ctx||!this.acik)return;const x=this.ctx,z=x.currentTime+t,n=Math.floor(x.sampleRate*s),b=x.createBuffer(1,n,x.sampleRate),d=b.getChannelData(0);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*(1-i/n);const o=x.createBufferSource(),g=x.createGain(),q=x.createBiquadFilter();q.type='bandpass';q.frequency.setValueAtTime(f,z);if(f2)q.frequency.exponentialRampToValueAtTime(f2,z+s);g.gain.value=k;o.buffer=b;o.connect(q);q.connect(g);g.connect(this.ef);o.start(z);},
  ef_:{dogru(S){[784,988,1319].forEach((f,i)=>S.ton(f,.35,{t:i*.07,k:.22,tip:'triangle'}));},yanlis(S){S.ton(300,.22,{k:.16,tip:'triangle',f2:220});},pop(S){S.ton(520,.1,{k:.3,f2:1100});},tik(S){S.ton(880,.06,{k:.12});},
    parilti(S){[1568,2093,2637,3136].forEach((f,i)=>S.ton(f,.5,{t:i*.06,k:.1}));},giy(S){S.gurultu(.35,{f:900,f2:3800,k:.35});[1047,1319,1568,2093].forEach((f,i)=>S.ton(f,.4,{t:.12+i*.06,k:.13}));},tara(S){S.gurultu(.16,{f:5200,k:.09});},sayfa(S){S.gurultu(.22,{f:2400,f2:5200,k:.22});},
    foto(S){S.gurultu(.06,{f:3000,k:.5});S.gurultu(.08,{f:1800,k:.4,t:.1});},zafer(S){[523,659,784,1047,784,1047,1319].forEach((f,i)=>S.ton(f,.42,{t:i*.12,k:.2,tip:'triangle'}));},inci(S){S.ton(1760,.18,{k:.14});S.ton(2349,.25,{t:.06,k:.12});}},
  efekt(a){if(this.ctx)this.ef_[a](this);}
};
