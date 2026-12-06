/* ---------- Eser verisi ----------
   Nota: Harf + (# | b | {koma}) + oktav / süre (onaltılık birimi) ~ (bağ) : söz1;söz2
   (X) öndeki çarpma notası, z sus. Örnek koma: B{-2}4 = si bemol 2 */
/* SCORE: eser verisi, eser.html tarafindan window.SCORE olarak verilir */
/* ---------- Perde hesabı (53 koma) ---------- */
const LET = 'CDEFGAB', BASE = [0,9,18,22,31,40,49];
const TR = ['Do','Re','Mi','Fa','Sol','La','Si'];
const IV = [[0,0],[1,4],[1,9],[2,13],[2,18],[3,22],[3,27],[4,31],[5,35],[5,40],[6,44],[6,49]];
const KEYN = ['C','Db','D','Eb','E','F','F#','G','Ab','A','Bb','B'];
const FIFTHS = [0,-5,2,-3,4,-1,6,1,-4,3,-2,5];
function parsePitch(s){
  const m = /^([A-G])(#|b|\{[+-]?\d+\})?(\d)$/.exec(s);
  const a = !m[2] ? 0 : m[2]==='#' ? 5 : m[2]==='b' ? -5 : parseInt(m[2].slice(1,-1),10);
  return {L:LET.indexOf(m[1]), o:+m[3], a};
}
const komas = p => p.o*53 + BASE[p.L] + p.a;
const freqOf = p => 440*Math.pow(2,(komas(p)-252)/53);
function transpose(p,n){
  const m=((n%12)+12)%12, oc=Math.floor(n/12), [dl,dk]=IV[m];
  const K=komas(p)+dk+53*oc, idx=p.L+dl+7*(p.o+oc), L=idx%7, o=Math.floor(idx/7);
  return {L,o,a:K-(o*53+BASE[L])};
}
function keySig(n){
  const f=FIFTHS[((n%12)+12)%12], sig=[0,0,0,0,0,0,0];
  const sh=[3,0,4,1,5,2,6], fl=[6,2,5,1,4,0,3];
  for(let i=0;i<Math.abs(f);i++) sig[(f>0?sh:fl)[i]] = f>0?5:-5;
  return sig;
}
function trName(p){
  const a=p.a; let s=TR[p.L];
  if(a===5) s+=' diyez'; else if(a===-5) s+=' bemol'; else if(a) s+=(a>0?' diyez ':' bemol ')+Math.abs(a);
  return s;
}

/* ---------- Veriyi çöz ---------- */
const TOK = /^(?:\(([^)]+)\))?(z|[A-G](?:#|b|\{[+-]?\d+\})?\d)\/(\d+)(~)?(?::(.*))?$/u;
let NOTES = [];
SCORE.measures.forEach((m,mi)=>{
  m.notes = m.n.split(/\s+/).map(t=>{
    const x = TOK.exec(t); if(!x) throw new Error('Okunamayan nota: '+t);
    const syl = x[5] ? x[5].split(';') : [];
    return {rest:x[2]==='z', p:x[2]==='z'?null:parsePitch(x[2]), g:x[1]?parsePitch(x[1]):null, d:+x[3], tie:!!x[4], syl, mi};
  });
  m.hasLyr = m.notes.some(n=>n.syl.length);
});

/* ---------- ABC üret ---------- */
let shift = 0;
function abcName(p){
  const l=LET[p.L];
  return p.o>=5 ? l.toLowerCase()+"'".repeat(p.o-5) : l+','.repeat(4-p.o);
}
function beamCuts(meter){
  let g=(SCORE.gruplar||{})[meter];
  if(!g){
    const [a,b]=meter.split('/').map(Number), total=a*16/b;
    const unit = (b===8 && a%3===0) ? 6 : (b===8 ? 2 : 4);
    g=[]; for(let t=0;t<total;t+=unit) g.push(unit);
  }
  const set=new Set(); let t=0; for(const x of g){ t+=x; set.add(t); }
  return set;
}
function buildAbc(perLine){
  const sig=keySig(shift), kn=KEYN[((shift%12)+12)%12];
  let out='X:1\nM:'+(SCORE.meter||'12/8')+'\nL:1/16\n%%vocalfont IBM Plex Sans 11\nK:'+kn+'\n';
  const lines=[]; const all=SCORE.lines.flat();
  for(let i=0;i<all.length;i+=perLine) lines.push(all.slice(i,i+perLine));
  NOTES=[]; let curMeter=SCORE.meter||'12/8';
  for(const ln of lines){
    let mus='', w1=[], w2=[], any1=false, any2=false;
    for(const mi of ln){
      const m=SCORE.measures[mi], st={};
      if(m.meter){ mus+='[M:'+m.meter+']'; curMeter=m.meter; }
      const cuts=beamCuts(curMeter);
      if(m.pre) mus+=m.pre+' ';
      let pos=0, open=false;
      m.notes.forEach((n,i)=>{
        if(cuts.has(pos)) mus+=' ';
        NOTES.push(n);
        if(n.rest){ if(open){mus+=')';open=false;} mus+=' z'+n.d+' '; pos+=n.d; return; }
        const acc=p=>{
          const k=p.L+'_'+p.o, cur=(k in st)?st[k]:sig[p.L];
          if(cur===p.a) return '';
          st[k]=p.a;
          if(p.a===0) return '='; if(p.a===5) return '^'; if(p.a===-5) return '_';
          if(p.a===10) return '^^'; if(p.a===-10) return '__';
          return '"^'+Math.abs(p.a)+'"'+(p.a>0?'^':'_');
        };
        const next=m.notes[i+1];
        const startsSlur = m.hasLyr && n.syl.length && !n.tie && next && !next.rest && !next.syl.length;
        const endsSlur = open && (!next || next.rest || next.syl.length);
        let s='';
        if(startsSlur){ s+='('; open=true; }
        if(n.g){ const gp=transpose(n.g,shift); s+='{'+acc(gp)+abcName(gp)+'}'; }
        const tp=transpose(n.p,shift);
        s+=acc(tp)+abcName(tp)+n.d+(n.tie?'-':'');
        if(endsSlur){ s+=')'; open=false; }
        mus+=s; pos+=n.d;
        w1.push(n.syl[0]||'*'); w2.push(n.syl[1]||'*');
        if(n.syl[0]) any1=true; if(n.syl[1]) any2=true;
      });
      mus+=' '+(m.post||'|');
    }
    out+=mus+'\n';
    if(any1) out+='w: '+w1.join(' ')+'\n';
    if(any2) out+='w: '+w2.join(' ')+'\n';
  }
  return out;
}

/* ---------- Çiz ---------- */
let ELS = [], lastPerLine = 0;
const scoreEl = document.getElementById('score');
function render(){
  const perLine = scoreEl.clientWidth < 560 ? 1 : 2;
  lastPerLine = perLine;
  const abc = buildAbc(perLine);
  const vis = ABCJS.renderAbc('score', abc, {
    responsive:'resize', add_classes:true, staffwidth: perLine===1 ? 420 : 820,
    paddingtop:4, paddingbottom:4, paddingleft:0, paddingright:0, selectionColor:'currentColor',
    clickListener: el => { const i=ELS.indexOf(el); if(i>=0) seekToNote(i); }
  });
  ELS=[];
  vis[0].lines.forEach(l=>{ if(l.staff) l.staff[0].voices[0].forEach(e=>{ if(e.el_type==='note') ELS.push(e); }); });
  if(ELS.length!==NOTES.length) console.warn('Nota sayısı uyuşmuyor', ELS.length, NOTES.length);
  buildEvents();
  const k=transpose(parsePitch(SCORE.karar),shift);
  document.getElementById('karar').innerHTML='Karar '+trName(k)+'<small>'+(shift===0?'yazıldığı gibi':(shift>0?'+':'−')+Math.abs(shift)+' yarım ses')+'</small>';
  paint(-1); lit=-2;
}

/* ---------- Çalma sırası (dönüşler ve dolaplar açılır) ---------- */
let EVENTS = [], TOTAL = 0;
function buildEvents(){
  const M=SCORE.measures, order=[]; let i=0, start=0, pass=1, guard=0;
  while(i<M.length && guard++<500){
    const m=M[i];
    if(m.pre==='|:' && start!==i){ start=i; pass=1; }
    if(m.volta && m.volta!==pass){ i++; continue; }
    order.push(i);
    if(m.post===':|' && pass===1){ pass=2; i=start; continue; }
    if(m.post===':|' || m.volta===2){ pass=1; start=i+1; }
    i++;
  }
  const first={}; let c=0;
  SCORE.lines.flat().forEach(mi=>{ first[mi]=c; c+=M[mi].notes.length; });
  // NOTES sırası satır düzeninden bağımsız olarak ölçü sırasıdır
  EVENTS=[]; let t=0, prev=null;
  for(const mi of order){
    M[mi].notes.forEach((n,k)=>{
      const idx=first[mi]+k;
      if(prev && prev.tieOpen && !n.rest){ prev.d+=n.d; prev.idx.push(idx); prev.tieOpen=n.tie; }
      else{
        prev={t, d:n.d, idx:[idx], mi, f:n.rest?0:freqOf(transpose(n.p,shift)), gf:n.g?freqOf(transpose(n.g,shift)):0, tieOpen:n.tie};
        EVENTS.push(prev);
      }
      t+=n.d;
    });
  }
  TOTAL=t;
}

/* ---------- Ses: çift telli tezene sesi ---------- */
let ctx=null, out=null; const BUF={}, LIVE=[];
function ensureCtx(){
  if(ctx) return;
  ctx=new (window.AudioContext||window.webkitAudioContext)();
  const hp=ctx.createBiquadFilter(); hp.type='highpass'; hp.frequency.value=110;
  const pk=ctx.createBiquadFilter(); pk.type='peaking'; pk.frequency.value=2400; pk.Q.value=0.9; pk.gain.value=4;
  const body=ctx.createBiquadFilter(); body.type='peaking'; body.frequency.value=330; body.Q.value=1.4; body.gain.value=3;
  out=ctx.createGain(); out.gain.value=0.8;
  out.connect(hp); hp.connect(body); body.connect(pk); pk.connect(ctx.destination);
}
function pluckData(freq, sr, secs){
  const n=Math.floor(sr*secs), y=new Float32Array(n);
  for(const [det,amp] of [[0.99915,0.55],[1.00085,0.55]]){
    const f=freq*det, D=sr/f-0.5, Di=Math.floor(D), fr=D-Di, len=Di+1;
    const g=Math.pow(10,-3/(f*3.2));
    const ex=new Float32Array(len); let lp=0;
    for(let i=0;i<len;i++){ lp=0.6*(Math.random()*2-1)+0.4*lp; ex[i]=lp; }
    const pkp=Math.max(1,Math.floor(len*0.17)), s=new Float32Array(n);
    for(let i=0;i<n;i++){
      let v = i<len ? ex[i]-0.75*ex[(i+len-pkp)%len] : 0;
      if(i>=Di+2){
        const a=s[i-Di]*(1-fr)+s[i-Di-1]*fr, b=s[i-Di-1]*(1-fr)+s[i-Di-2]*fr;
        v+=g*0.5*(a+b);
      }
      s[i]=v; y[i]+=amp*v;
    }
  }
  let mx=0; for(let i=0;i<n;i++) mx=Math.max(mx,Math.abs(y[i]));
  if(mx>0) for(let i=0;i<n;i++) y[i]*=0.85/mx;
  return y;
}
function bufFor(f){
  const k=f.toFixed(2);
  if(!BUF[k]){ const d=pluckData(f,ctx.sampleRate,2.4), b=ctx.createBuffer(1,d.length,ctx.sampleRate); b.getChannelData(0).set(d); BUF[k]=b; }
  return BUF[k];
}
function voice(f, when, dur){
  const src=ctx.createBufferSource(), g=ctx.createGain();
  src.buffer=bufFor(f); g.gain.setValueAtTime(0.9,when);
  g.gain.setTargetAtTime(0, when+Math.max(0.03,dur), 0.06);
  src.connect(g); g.connect(out); src.start(when); src.stop(when+dur+0.5);
  const v={src,g}; LIVE.push(v); src.onended=()=>{ const i=LIVE.indexOf(v); if(i>=0) LIVE.splice(i,1); };
}

/* ---------- Zamanlama ---------- */
let playing=false, pos=0, anchorT=0, anchorPos=0, nextEv=0, timer=null, lit=-2, bpm=SCORE.tempo;
const s16 = () => 60/bpm/(SCORE.vurus||6);
const curPos = () => playing ? anchorPos+(ctx.currentTime-anchorT)/s16() : pos;
function tick(){
  const horizon=ctx.currentTime+0.2;
  while(nextEv<EVENTS.length){
    const e=EVENTS[nextEv], when=anchorT+(e.t-anchorPos)*s16();
    if(when>horizon) break;
    if(e.f && when>ctx.currentTime-0.05){
      const d=e.d*s16(), w=Math.max(when,ctx.currentTime);
      if(e.gf){ const gl=Math.min(0.07,d/3); voice(e.gf,w,gl); voice(e.f,w+gl,d-gl); } else voice(e.f,w,d);
    }
    nextEv++;
  }
  if(curPos()>=TOTAL+1){
    if(document.getElementById('loop').checked){ pos=0; anchorPos=0; anchorT=ctx.currentTime+0.05; nextEv=0; }
    else { stop(); pos=0; paint(-1); }
  }
}
function frame(){
  if(!playing) return;
  const p=curPos(); let i=-1;
  for(let k=0;k<EVENTS.length;k++){ if(EVENTS[k].t<=p) i=k; else break; }
  if(i!==lit){ lit=i; paint(i,true); }
  requestAnimationFrame(frame);
}
function paint(i, follow){
  scoreEl.querySelectorAll('.on,.cue').forEach(n=>n.classList.remove('on','cue'));
  if(i<0||!EVENTS[i]) return;
  EVENTS[i].idx.forEach(ix=>{ const el=ELS[ix]; if(el&&el.abselem&&el.abselem.elemset) el.abselem.elemset.forEach(n=>n.classList.add(playing?'on':'cue')); });
  if(follow && Date.now()-userAt>4000){
    const el=ELS[EVENTS[i].idx[0]], n=el&&el.abselem&&el.abselem.elemset&&el.abselem.elemset[0];
    if(n){
      const r=n.getBoundingClientRect(), barEl=document.querySelector('.bar');
      const top=getComputedStyle(barEl).position==='sticky' ? barEl.getBoundingClientRect().height+10 : 10;
      const bottom=innerHeight-(innerWidth<=640?110:30);
      if(r.top<top || r.bottom>bottom) scrollBy({top:r.top-top-90,behavior:'smooth'});
    }
  }
}
let userAt=0;
['wheel','touchstart','touchmove','keydown'].forEach(ev=>addEventListener(ev,()=>{userAt=Date.now();},{passive:true}));
function setBtn(){
  document.getElementById('playTxt').textContent=playing?'Durdur':'Çal';
  document.getElementById('playIcon').setAttribute('d',playing?'M2 1h4v12H2zM8 1h4v12H8z':'M2 1l11 6-11 6z');
}
function start(){
  try{ ensureCtx(); ctx.resume(); }catch(e){ showErr('Bu tarayıcıda ses açılamadı. Sayfayı başka bir tarayıcıda dene.'); return; }
  EVENTS.forEach(e=>{ if(e.f) bufFor(e.f); if(e.gf) bufFor(e.gf); });
  if(pos>=TOTAL) pos=0;
  anchorT=ctx.currentTime+0.1; anchorPos=pos;
  nextEv=EVENTS.findIndex(e=>e.t>=pos-1e-6); if(nextEv<0) nextEv=EVENTS.length;
  playing=true; lit=-2; setBtn();
  timer=setInterval(tick,25); tick(); requestAnimationFrame(frame);
}
function stop(){
  if(!playing) return;
  pos=Math.min(curPos(),TOTAL); playing=false; clearInterval(timer); setBtn();
  const now=ctx.currentTime;
  LIVE.forEach(v=>{ try{ v.g.gain.cancelScheduledValues(now); v.g.gain.setTargetAtTime(0,now,0.03); v.src.stop(now+0.25); }catch(e){} });
  LIVE.length=0;
}
function seekToNote(ix){
  const k=EVENTS.findIndex(e=>e.idx.includes(ix)); if(k<0) return;
  const was=playing; if(was) stop();
  pos=EVENTS[k].t;
  if(was) setTimeout(start,220); else paint(k);
}
function showErr(t){ const e=document.getElementById('err'); e.textContent=t; e.hidden=false; }

/* ---------- Kumanda ---------- */
document.getElementById('play').addEventListener('click',()=>playing?stop():start());
document.getElementById('rewind').addEventListener('click',()=>{ const was=playing; if(was) stop(); pos=0; paint(-1); if(was) setTimeout(start,220); });
const tempoEl=document.getElementById('tempo');
tempoEl.addEventListener('input',()=>{
  if(playing){ const p=curPos(); anchorT=ctx.currentTime; anchorPos=p; }
  bpm=+tempoEl.value; document.getElementById('tempoVal').textContent=bpm+' vuruş/dk';
});
function setShift(v){ shift=Math.max(-7,Math.min(7,v)); render(); }
document.getElementById('tUp').addEventListener('click',()=>setShift(shift+1));
document.getElementById('tDown').addEventListener('click',()=>setShift(shift-1));
document.getElementById('tReset').addEventListener('click',()=>setShift(0));
let rz; addEventListener('resize',()=>{ clearTimeout(rz); rz=setTimeout(()=>{ if((scoreEl.clientWidth<560?1:2)!==lastPerLine) render(); },200); });

tempoEl.value=bpm; document.getElementById('tempoVal').textContent=bpm+' vuruş/dk';
if(window.ABCJS) render(); else showErr('Nota çizim kütüphanesi yüklenemedi. Sayfayı yenile.');
