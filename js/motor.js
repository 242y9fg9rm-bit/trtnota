/* ---------- Eser verisi ----------
   Nota: Harf + (# | b | {koma}) + oktav / süre (onaltılık birimi) ~ (bağ) : söz1;söz2
   (X) öndeki çarpma notası, z sus. Örnek koma: B{-2}4 = si bemol 2 */
/* SCORE: eser verisi, eser.html tarafindan window.SCORE olarak verilir */
/* ---------- Perde hesabı (53 koma) ---------- */
const LET = 'CDEFGAB', BASE = [0,9,18,22,31,40,49];
const TR = ['Do','Re','Mi','Fa','Sol','La','Si'];
const IV = [[0,0],[1,4],[1,9],[2,13],[2,18],[3,22],[3,27],[4,31],[5,35],[5,40],[6,44],[6,49]];
const ACC = /^([A-G])(#|b|n|\{[+-]?\d+\})?(\d)?$/;
function accVal(x){ return x==='#' ? 5 : x==='b' ? -5 : x==='n' ? 0 : parseInt(x.slice(1,-1),10); }
const komas = p => p.o*53 + BASE[p.L] + p.a;
const freqOf = p => 440*Math.pow(2,(komas(p)-252)/53);
function transpose(p,n){
  const m=((n%12)+12)%12, oc=Math.floor(n/12), [dl,dk]=IV[m];
  const K=komas(p)+dk+53*oc, idx=p.L+dl+7*(p.o+oc), L=idx%7, o=Math.floor(idx/7);
  return {L,o,a:K-(o*53+BASE[L])};
}
/* Donanım: eserin yazılı donanımı (örnek ["B{-2}"] ya da ["F#","C#"]) */
const SIG0 = [0,0,0,0,0,0,0];
(SCORE.donanim||[]).forEach(d=>{ const m=ACC.exec(d); SIG0[LET.indexOf(m[1])] = accVal(m[2]); });
/* Eski TRT yazımı: donanımda komalı si bemol varsa, düz yazılan fa diyez de komalıdır
   (si bemol 2 ile fa diyez 3, si bemol 3 ile fa diyez 2: fa diyez, si'nin tam dörtlü altıdır). */
const KOMA_FA = (SIG0[6]<0 && SIG0[6]>-5 && SCORE.komaFa!==false) ? 5+SIG0[6] : 0;
function keySig(n){
  const sig=[0,0,0,0,0,0,0];
  for(let L=0;L<7;L++){ const t=transpose({L,o:4,a:SIG0[L]},n); sig[t.L]=t.a; }
  return sig;
}
function trName(p){
  const a=p.a; let s=TR[p.L];
  if(a===5) s+=' diyez'; else if(a===-5) s+=' bemol'; else if(a) s+=(a>0?' diyez ':' bemol ')+Math.abs(a);
  return s;
}

/* ---------- Veriyi çöz ----------
   Nota: Harf + (# | b | n | {koma}) + oktav / süre (onaltılık birimi; .5 otuzikilik) + t (üçleme) + ~ (bağ) : söz1;söz2;söz3
   (X) çarpma, z sus, tek başına virgül kiriş (beam) ayırır.
   Notalar kağıtta yazıldığı gibi girilir: donanım ve ölçü içi değiştirici kendiliğinden uygulanır. */
const TOK = /^(?:\(([^)]+)\))?(z|[A-G](?:#|b|n|\{[+-]?\d+\})?\d)\/([\d.]+)(t)?(~)?(?::(.*))?$/u;
let NOTES = [];
SCORE.measures.forEach((m,mi)=>{
  const st={};
  const pitch = s => {
    const x=ACC.exec(s), L=LET.indexOf(x[1]), o=+x[3], k=L+'_'+o;
    if(x[2]) st[k] = (x[2]==='#' && L===3 && KOMA_FA) ? KOMA_FA : accVal(x[2]);
    return {L,o,a:(k in st)?st[k]:SIG0[L]};
  };
  m.notes=[]; m.manual = /(^|\s),(\s|$)/.test(m.n);
  m.n.split(/\s+/).forEach(t=>{
    if(t===','){ if(m.notes.length) m.notes[m.notes.length-1].brk=true; return; }
    const x = TOK.exec(t); if(!x) throw new Error('Okunamayan nota: '+t+' (ölçü '+(mi+1)+')');
    const syl = x[6] ? x[6].split(';') : [];
    const g = x[1] ? pitch(x[1]) : null;
    const w = +x[3];
    m.notes.push({rest:x[2]==='z', p:x[2]==='z'?null:pitch(x[2]), g, w, d: x[4] ? w*2/3 : w, tri:!!x[4], tie:!!x[5], syl, has:syl.some(Boolean), mi});
  });
  m.hasLyr = m.notes.some(n=>n.has);
});
const NLYR = Math.max(0,...SCORE.measures.map(m=>Math.max(0,...m.notes.map(n=>n.syl.length))));

/* ---------- ABC üret ---------- */
let shift = 0, KOMA_SIG = [];
/* Yalnız ses transpozesi: nota yazıldığı gibi kalır, duyulan ses yarım ses adımlarıyla kayar (akort değiştirmek gibi) */
let sesShift = 0;
const sesCarpani = () => { const m=((sesShift%12)+12)%12, oc=Math.floor(sesShift/12); return Math.pow(2,(IV[m][1]+53*oc)/53); };
function abcName(p){
  const l=LET[p.L];
  return p.o>=5 ? l.toLowerCase()+"'".repeat(p.o-5) : l+','.repeat(4-p.o);
}
function abcLen(w){ const x=w*2; return Number.isInteger(x) ? String(x) : (x*2)+'/2'; }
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
function keyLine(sig){
  const fl=[6,2,5,1,4,0,3], sh=[3,0,4,1,5,2,6], parts=[]; KOMA_SIG=[];
  const flatName='BeAdGcF', sharpName={3:'f',0:'c',4:'g',1:'d',5:'A',2:'e',6:'B'};
  fl.forEach((L,i)=>{ if(sig[L]<0){ parts.push('_'+flatName[i]); KOMA_SIG.push(sig[L]===-5?0:Math.abs(sig[L])); } });
  sh.forEach(L=>{ if(sig[L]>0){ parts.push('^'+sharpName[L]); KOMA_SIG.push(sig[L]===5?0:sig[L]); } });
  return 'K:C exp '+parts.join(' ');
}
/* Çalışma kipleri: 'nota' (tam nota), 'ritim' (yalnızca ritim, tek çizgi), 'solfej' (söz yerine nota adları) */
const OPT = { kip:'nota', adlar:true, harf:false, ezgi:true, metronom:false, say:false, artir:false, a:0, b:SCORE.measures.length-1 };
const HARF = 'CDEFGAB';
function buildAbc(perLine){
  const sig=keySig(shift), R=OPT.kip==='ritim', SF=OPT.kip==='solfej';
  let out='X:1\nM:'+(SCORE.meter||'12/8')+'\nL:1/32\n%%vocalfont IBM Plex Sans 11\n%%barnumbers 1\n'+(R?'K:C clef=perc stafflines=1':keyLine(sig))+'\n';
  if(R) KOMA_SIG=[];
  const nl = SF ? 1 : (R ? 0 : NLYR);
  const lines = perLine===1 ? SCORE.lines.flat().map(x=>[x]) : SCORE.lines;
  NOTES=[]; let curMeter=SCORE.meter||'12/8';
  for(const ln of lines){
    let mus=''; const W=[]; for(let i=0;i<nl;i++) W.push([]);
    const any=new Array(nl).fill(false); let tiedIn=false;
    for(const mi of ln){
      const m=SCORE.measures[mi], st={};
      if(m.meter){ mus+='[M:'+m.meter+']'; curMeter=m.meter; }
      const cuts=beamCuts(curMeter);
      if(m.pre) mus+=m.pre+' ';
      let pos=0, open=false, triLeft=0;
      m.notes.forEach((n,i)=>{
        if(!m.manual && cuts.has(Math.round(pos*1000)/1000)) mus+=' ';
        NOTES.push(n); n.koma=0;
        if(n.rest){ if(open){mus+=')';open=false;} mus+=' z'+abcLen(n.w)+' '; pos+=n.d; return; }
        const acc=(p,main)=>{
          const k=p.L+'_'+p.o, cur=(k in st)?st[k]:sig[p.L];
          if(cur===p.a) return '';
          st[k]=p.a;
          if(p.a===0) return '='; if(p.a===5) return '^'; if(p.a===-5) return '_';
          if(p.a===10) return '^^'; if(p.a===-10) return '__';
          if(main) n.koma=Math.abs(p.a);
          return p.a>0?'^':'_';
        };
        const next=m.notes[i+1];
        const lyr = !R && !SF;
        const startsSlur = lyr && m.hasLyr && n.has && !n.tie && next && !next.rest && !next.has;
        const endsSlur = open && (!next || next.rest || next.has);
        let s='';
        if(n.tri && triLeft===0){ s+='(3'; triLeft=3; }
        if(triLeft>0) triLeft--;
        if(startsSlur){ s+='('; open=true; }
        const tp=transpose(n.p,shift);
        if(R){ s+='B'+abcLen(n.w)+(n.tie?'-':''); }
        else{
          if(n.g){ const gp=transpose(n.g,shift); s+='{'+acc(gp,false)+abcName(gp)+'}'; }
          s+=acc(tp,true)+abcName(tp)+abcLen(n.w)+(n.tie?'-':'');
        }
        if(endsSlur){ s+=')'; open=false; }
        mus+=s; pos+=n.d;
        if(m.manual && n.brk) mus+=' ';
        if(SF){
          const ad = OPT.harf ? HARF[tp.L] : TR[tp.L].toLowerCase();
          W[0].push(OPT.adlar && !tiedIn ? ad : '*'); if(OPT.adlar) any[0]=true;
          tiedIn=n.tie;
        } else if(lyr){
          for(let v=0;v<NLYR;v++){
            const ok=x=>x&&x!=='_', t=n.syl[v];
            // üst satırı boş, alt satırı dolu notada satır kaymasın diye boşluk hecesi koy
            const later=n.syl.slice(v+1).some(ok);
            W[v].push(ok(t)?t:(later?'~':'*')); if(ok(t)) any[v]=true;
          }
        }
      });
      mus+=' '+(m.post||'|');
    }
    out+=mus+'\n';
    for(let v=0;v<nl;v++) if(any[v]) out+='w: '+W[v].join(' ')+'\n';
  }
  return out;
}

/* ---------- Çiz ---------- */
let ELS = [], lastPerLine = 0;
const scoreEl = document.getElementById('score');
const SVGNS='http://www.w3.org/2000/svg';
function komaMark(accEl, num, ust){
  if(!accEl||!num) return;
  const b=accEl.getBBox(), t=document.createElementNS(SVGNS,'text');
  // ust: donanımda arkasından başka işaret geliyorsa rakam işaretin üstüne yazılır (yana sığmaz)
  t.setAttribute('x', ust ? b.x+1 : b.x+b.width+0.5); t.setAttribute('y', ust ? b.y-1.5 : b.y+5);
  t.setAttribute('font-size','9'); t.setAttribute('font-weight','600'); t.setAttribute('class','koma');
  t.textContent=num; accEl.parentNode.appendChild(t);
}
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
  // koma rakamları: donanımda ve nota önündeki değiştiricilerde
  scoreEl.querySelectorAll('.abcjs-key-signature').forEach(g=>{
    const accs=[...g.querySelectorAll('[data-name^="accidentals"]')];
    accs.forEach((a,i)=>komaMark(a, KOMA_SIG[i], i<accs.length-1));
  });
  NOTES.forEach((n,i)=>{
    if(!n.koma) return;
    const el=ELS[i], g=el&&el.abselem&&el.abselem.elemset&&el.abselem.elemset[0];
    if(g) komaMark(g.querySelector('[data-name^="accidentals"]'), n.koma);
  });
  buildEvents();
  const k=transpose(karar0,shift);
  document.getElementById('karar').innerHTML='Karar '+trName(k)+'<small>'+(shift===0?'yazıldığı gibi':(shift>0?'+':'−')+Math.abs(shift)+' yarım ses')+'</small>';
  sesLabel();
  paint(-1); lit=-2;
}
/* ---------- Yazdır / PDF: ekranda ne varsa (transpoze, ritim ya da solfej kipi) kağıda o çıkar ---------- */
const printEl = document.getElementById('printScore');
function buildPrint(){
  if(!printEl) return;
  // her dizek ayrı svg olur, böylece sayfa sonu bir dizeği ortadan bölmez
  const vis = ABCJS.renderAbc(printEl, buildAbc(2), { responsive:'resize', add_classes:true, staffwidth:820, oneSvgPerLine:true,
    paddingtop:4, paddingbottom:4, paddingleft:0, paddingright:0 });
  const els=[];
  vis[0].lines.forEach(l=>{ if(l.staff) l.staff[0].voices[0].forEach(e=>{ if(e.el_type==='note') els.push(e); }); });
  printEl.querySelectorAll('.abcjs-key-signature').forEach(g=>{
    const accs=[...g.querySelectorAll('[data-name^="accidentals"]')];
    accs.forEach((a,i)=>komaMark(a, KOMA_SIG[i], i<accs.length-1));
  });
  NOTES.forEach((n,i)=>{
    if(!n.koma) return;
    const el=els[i], g=el&&el.abselem&&el.abselem.elemset&&el.abselem.elemset[0];
    if(g) komaMark(g.querySelector('[data-name^="accidentals"]'), n.koma);
  });
  const not=document.getElementById('printNot');
  if(not){
    const k=transpose(karar0,shift), parca=['Karar '+trName(k)];
    if(shift!==0) parca.push('transpoze '+(shift>0?'+':'−')+Math.abs(shift)+' yarım ses');
    parca.push(location.origin+location.pathname+location.search);
    not.textContent=parca.join(' · ');
  }
}
addEventListener('beforeprint', buildPrint);
(function(){ const b=document.getElementById('yazdir'); if(b) b.addEventListener('click',()=>{ buildPrint(); setTimeout(()=>window.print(),50); }); })();
function sesLabel(){
  const el=document.getElementById('sesAd'); if(!el) return;
  const yazili=transpose(karar0,shift), duyulan=transpose(yazili,sesShift);
  el.innerHTML = sesShift===0 ? 'Yazıldığı gibi<small>nota ve ses aynı</small>' : trName(yazili)+' yazılır, '+trName(duyulan)+' duyulur<small>'+(sesShift>0?'+':'−')+Math.abs(sesShift)+' yarım ses</small>';
}
const karar0 = (()=>{ const x=ACC.exec(SCORE.karar), L=LET.indexOf(x[1]); return {L,o:+x[3],a:x[2]?accVal(x[2]):SIG0[L]}; })();

/* Metronom vuruşları: usulün bölünüşü, onaltılık biriminde. Eser verisinde "metronom" ile değiştirilebilir. */
const VURUS = {'5/8':[4,6],'7/8':[4,4,6],'9/8':[4,4,4,6],'10/8':[4,6,4,6],'6/8':[6,6],'12/8':[6,6,6,6],'15/8':[6,6,6,6,6]};
function beatGroups(meter){
  const u=(SCORE.metronom||{})[meter]||VURUS[meter]; if(u) return u;
  const [a,b]=meter.split('/').map(Number), total=a*16/b, unit=b===8?2:4, g=[];
  for(let x=0;x<total;x+=unit) g.push(unit);
  return g;
}
let CLICKS=[];
/* ---------- Çalma sırası (dönüşler ve dolaplar açılır) ---------- */
let EVENTS = [], TOTAL = 0;
function buildEvents(){
  const M=SCORE.measures; let order=[];
  const ranged = OPT.a>0 || OPT.b<M.length-1;
  if(ranged){ for(let i=OPT.a;i<=OPT.b;i++) order.push(i); }
  else if(SCORE.sira) order=SCORE.sira.slice();
  else{
    let i=0, start=0, pass=1, guard=0;
    while(i<M.length && guard++<2000){
      const m=M[i];
      if(m.pre==='|:' && start!==i){ start=i; pass=1; }
      if(m.volta && m.volta!==pass){ i++; continue; }
      order.push(i);
      if(m.post===':|' && pass===1){ pass=2; i=start; continue; }
      if(m.post===':|' || m.volta===2){ pass=1; start=i+1; }
      i++;
    }
  }
  const first={}; let c=0;
  SCORE.lines.flat().forEach(mi=>{ first[mi]=c; c+=M[mi].notes.length; });
  // NOTES sırası satır düzeninden bağımsız olarak ölçü sırasıdır
  // her ölçünün usulü (ölçü içi usul değişimi sonraki ölçülere de geçer)
  const meterOf=[]; { let cm=SCORE.meter||'12/8'; M.forEach((m,i)=>{ if(m.meter) cm=m.meter; meterOf[i]=cm; }); }
  EVENTS=[]; CLICKS=[]; let t=0, prev=null;
  for(const mi of order){
    { let ct=t; beatGroups(meterOf[mi]).forEach((g,k)=>{ CLICKS.push({t:ct, acc:k===0}); ct+=g; }); }
    M[mi].notes.forEach((n,k)=>{
      const idx=first[mi]+k;
      if(prev && prev.tieOpen && !n.rest){ prev.d+=n.d; prev.idx.push(idx); prev.tieOpen=n.tie; }
      else{
        const SC=sesCarpani(), f=n.rest?0:freqOf(transpose(n.p,shift))*SC, last=EVENTS[EVENTS.length-1];
        // bağlı çalınacak mı: hece almayan nota (söz bölümü) ya da otuzikilik süsleme (saz bölümü); aynı perde yeniden vurulur
        const leg = !!(f && last && last.f && Math.abs(last.f-f)>0.01 && !n.g &&
          ((M[mi].hasLyr && !n.has) || (!M[mi].hasLyr && n.w<1 && last.w<1)));
        prev={t, d:n.d, w:n.w, idx:[idx], mi, f, gf:n.g?freqOf(transpose(n.g,shift))*SC:0, tieOpen:n.tie, leg};
        EVENTS.push(prev);
      }
      t+=n.d;
    });
  }
  TOTAL=t;
}

/* ---------- Ses: bağlama teli modeli ----------
   Üç telli bir grup: iki ince tel ve bir oktav pes bam teli. Tezene yalnızca cümlenin ilk notasına vurur;
   bağlı notalar (hece almayan notalar, çarpmalar, otuzikilik süslemeler) aynı tel üzerinde parmakla
   perde değiştirerek çalınır. Böylece tiz notalar tek tek tıklamaz, cümle halinde bağlanır. */
let ctx=null, out=null; const BUF=new Map(), LIVE=[];
function ensureCtx(){
  if(ctx) return;
  ctx=new (window.AudioContext||window.webkitAudioContext)();
  const mk=(type,f,q,g)=>{ const n=ctx.createBiquadFilter(); n.type=type; n.frequency.value=f; if(q!=null) n.Q.value=q; if(g!=null) n.gain.value=g; return n; };
  const hp=mk('highpass',85), b1=mk('peaking',240,1.1,4), b2=mk('peaking',560,1.4,3), hs=mk('highshelf',4200,null,-7), lp=mk('lowpass',7500,0.5);
  out=ctx.createGain(); out.gain.value=0.85;
  out.connect(hp); hp.connect(b1); b1.connect(b2); b2.connect(hs); hs.connect(lp); lp.connect(ctx.destination);
  // hafif oda sesi
  const sr=ctx.sampleRate, len=Math.floor(sr*0.9), ir=ctx.createBuffer(2,len,sr);
  for(let c=0;c<2;c++){ const d=ir.getChannelData(c); for(let i=0;i<len;i++) d[i]=(Math.random()*2-1)*Math.pow(1-i/len,3.2); }
  const cv=ctx.createConvolver(); cv.buffer=ir; const wet=ctx.createGain(); wet.gain.value=0.11;
  lp.connect(cv); cv.connect(wet); wet.connect(ctx.destination);
}
const STRINGS=[[0.9991,0.5],[1.0009,0.5],[0.5,0.42]];   // [frekans çarpanı, ses düzeyi]
/* segs: [{f, dur (sn)}] tek tezene vuruşuyla çalınan bağlı cümle */
function renderPhrase(segs, sr, strings){
  strings=strings||STRINGS;
  let total=0; segs.forEach(x=>total+=x.dur);
  const tail=1.6, n=Math.floor(sr*(total+tail)), y=new Float32Array(n);
  const bounds=[]; let acc=0; segs.forEach(x=>{ bounds.push(Math.floor(acc*sr)); acc+=x.dur; });
  for(const [mult,amp] of strings){
    const s=new Float32Array(n);
    let seg=-1, Di=0, C=0, S=0.5, g=0.99, apIn=0, apOut=0, lpPrev=0, ex=null, exStart=0, exGain=1;
    for(let i=0;i<n;i++){
      if(seg+1<segs.length && i>=bounds[seg+1]){
        seg++;
        const f=segs[seg].f*mult;
        S=0.5*Math.min(1, 150/f); if(S<0.03) S=0.03;         // tizlerde daha az sönüm: ses incelip kaybolmasın
        const D=sr/f-S; Di=Math.floor(D-0.1); const fr=D-Di; C=(1-fr)/(1+fr);
        g=Math.pow(10,-3/(f*(mult<1?3.6:3.0)));
        const per=Math.max(4,Math.round(sr/f));
        ex=new Float32Array(per); let lp=0; const soft=Math.min(0.85, 0.35+f/4000);   // tizde daha yumuşak tezene
        for(let k=0;k<per;k++){ lp=(1-soft)*(Math.random()*2-1)+soft*lp; ex[k]=lp; }
        const pk=Math.max(1,Math.floor(per*0.14));
        for(let k=per-1;k>=pk;k--) ex[k]-=0.7*ex[k-pk];
        exStart=i; exGain = seg===0 ? 1 : 0.16;               // ilk nota tezene, sonrakiler parmak (çarpma)
      }
      let v=0;
      if(ex && i-exStart<ex.length) v=exGain*ex[i-exStart];
      if(i>=Di+1){
        const xd=s[i-Di];
        const ap=C*xd+apIn-C*apOut; apIn=xd; apOut=ap;
        v+=g*((1-S)*ap+S*lpPrev); lpPrev=ap;
      }
      s[i]=v; y[i]+=amp*v;
    }
  }
  let mx=0; for(let i=0;i<n;i++){ const a=Math.abs(y[i]); if(a>mx) mx=a; }
  if(mx>0){ const k=0.8/mx; for(let i=0;i<n;i++) y[i]*=k; }
  return y;
}
function phraseBuf(segs){
  const key=segs.map(x=>x.f.toFixed(1)+':'+x.dur.toFixed(3)).join('|');
  let b=BUF.get(key);
  if(!b){
    const d=renderPhrase(segs,ctx.sampleRate); b=ctx.createBuffer(1,d.length,ctx.sampleRate); b.getChannelData(0).set(d);
    if(BUF.size>400) BUF.clear();
    BUF.set(key,b);
  }
  return b;
}
function voice(segs, when){
  let dur=0; segs.forEach(x=>dur+=x.dur);
  const src=ctx.createBufferSource(), g=ctx.createGain();
  src.buffer=phraseBuf(segs); g.gain.setValueAtTime(0.9,when);
  g.gain.setTargetAtTime(0, when+dur+0.05, 0.09);              // sonraki vuruşa kadar çınlasın
  src.connect(g); g.connect(out); src.start(when); src.stop(when+dur+0.8);
  const v={src,g}; LIVE.push(v); src.onended=()=>{ const i=LIVE.indexOf(v); if(i>=0) LIVE.splice(i,1); };
}

function blip(when, freq, dur, vol, type){
  const o=ctx.createOscillator(), g=ctx.createGain(); o.type=type||'sine'; o.frequency.value=freq;
  g.gain.setValueAtTime(0.0001,when); g.gain.exponentialRampToValueAtTime(vol,when+0.004); g.gain.exponentialRampToValueAtTime(0.0001,when+dur);
  o.connect(g); g.connect(ctx.destination); o.start(when); o.stop(when+dur+0.02);
}
const tok = when => { blip(when,620,0.09,0.5,'triangle'); blip(when,1240,0.04,0.18,'sine'); };   // ritim kipinde nota vuruşu
const click = (when,acc) => blip(when, acc?1900:1400, 0.035, acc?0.32:0.2, 'square');            // metronom

/* ---------- Zamanlama ---------- */
let playing=false, pos=0, anchorT=0, anchorPos=0, nextEv=0, nextCl=0, timer=null, lit=-2, bpm=SCORE.tempo;
const s16 = () => 60/bpm/(SCORE.vurus||6);
const curPos = () => playing ? anchorPos+(ctx.currentTime-anchorT)/s16() : pos;
function tick(){
  const horizon=ctx.currentTime+0.25;
  while(nextEv<EVENTS.length){
    const e=EVENTS[nextEv], when=anchorT+(e.t-anchorPos)*s16();
    if(when>horizon) break;
    if(!e.f){ nextEv++; continue; }
    if(OPT.kip==='ritim'){ if(when>ctx.currentTime-0.05) tok(Math.max(when,ctx.currentTime)); nextEv++; continue; }
    if(!OPT.ezgi){ nextEv++; continue; }
    // bu notayla başlayan bağlı cümleyi topla
    const u=s16(), segs=[]; let j=nextEv;
    do{
      const x=EVENTS[j], d=x.d*u;
      if(x.gf){ const gl=Math.min(0.07,d/3); segs.push({f:x.gf,dur:gl},{f:x.f,dur:d-gl}); }
      else segs.push({f:x.f,dur:d});
      j++;
    }while(j<EVENTS.length && EVENTS[j].leg && EVENTS[j].f);
    if(when>ctx.currentTime-0.05) voice(segs, Math.max(when,ctx.currentTime));
    nextEv=j;
  }
  while(nextCl<CLICKS.length){
    const c=CLICKS[nextCl], when=anchorT+(c.t-anchorPos)*s16();
    if(when>horizon) break;
    if(OPT.metronom && c.t>=anchorPos-1e-6 && when>ctx.currentTime-0.02) click(Math.max(when,ctx.currentTime), c.acc);
    nextCl++;
  }
  if(nextEv>=EVENTS.length && nextCl>=CLICKS.length){
    const endT=anchorT+(TOTAL-anchorPos)*s16();
    if(document.getElementById('loop').checked){
      if(endT<=horizon){   // döngü: tam vuruşunda baştan
        if(OPT.artir){ bpm=Math.min(+tempoEl.max, bpm+4); tempoEl.value=bpm; document.getElementById('tempoVal').textContent=bpm+' vuruş/dk'; }
        anchorT=endT; anchorPos=0; nextEv=0; nextCl=0;
      }
    } else if(ctx.currentTime>=endT+0.2){ stop(); pos=0; paint(-1); }
  }
}
function frame(){
  if(!playing) return;
  const p=curPos(); let i=-1;
  if(p<0 || ctx.currentTime<anchorT-0.001){ requestAnimationFrame(frame); return; }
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
/* iPhone ve iPad'de yan taraftaki sessiz anahtarı açıkken tarayıcı sesi kısılır.
   Sessiz bir ses dosyasını çalmak cihazı "müzik çalıyor" kipine alır ve ses yine duyulur. */
let sessiz=null;
function unmuteIOS(){
  try{
    if(!sessiz){
      const n=2205, buf=new ArrayBuffer(44+n*2), v=new DataView(buf), w=(o,t)=>{ for(let i=0;i<t.length;i++) v.setUint8(o+i,t.charCodeAt(i)); };
      w(0,'RIFF'); v.setUint32(4,36+n*2,true); w(8,'WAVEfmt '); v.setUint32(16,16,true); v.setUint16(20,1,true); v.setUint16(22,1,true);
      v.setUint32(24,22050,true); v.setUint32(28,44100,true); v.setUint16(32,2,true); v.setUint16(34,16,true); w(36,'data'); v.setUint32(40,n*2,true);
      sessiz=new Audio(URL.createObjectURL(new Blob([buf],{type:'audio/wav'}))); sessiz.loop=true; sessiz.setAttribute('playsinline','');
    }
    const p=sessiz.play(); if(p&&p.catch) p.catch(()=>{});
  }catch(e){}
}
let startPos=0;
function start(){
  unmuteIOS();
  try{ ensureCtx(); ctx.resume(); }catch(e){ showErr('Bu tarayıcıda ses açılamadı. Sayfayı başka bir tarayıcıda dene.'); return; }
  if(pos>=TOTAL) pos=0;
  let lead=0;
  if(OPT.say){   // başlamadan önce bir ölçü say
    let k=0; for(let i=0;i<CLICKS.length;i++){ if(CLICKS[i].acc && CLICKS[i].t<=pos+1e-6) k=i; }
    const grp=[]; let j=k; do{ grp.push(CLICKS[j]); j++; }while(j<CLICKS.length && !CLICKS[j].acc);
    const t0=grp[0].t, endM = j<CLICKS.length ? CLICKS[j].t : TOTAL;
    grp.forEach(c=>click(ctx.currentTime+0.1+(c.t-t0)*s16(), c.acc));
    lead=(endM-t0)*s16();
  }
  anchorT=ctx.currentTime+0.1+lead; anchorPos=pos; startPos=pos;
  nextEv=EVENTS.findIndex(e=>e.t>=pos-1e-6); if(nextEv<0) nextEv=EVENTS.length;
  nextCl=CLICKS.findIndex(c=>c.t>=pos-1e-6); if(nextCl<0) nextCl=CLICKS.length;
  playing=true; lit=-2; setBtn();
  timer=setInterval(tick,25); tick(); requestAnimationFrame(frame);
}
function stop(){
  if(!playing) return;
  pos=Math.max(ctx.currentTime<anchorT?startPos:0, Math.min(curPos(),TOTAL)); playing=false; clearInterval(timer); setBtn();
  const now=ctx.currentTime;
  LIVE.forEach(v=>{ try{ v.g.gain.cancelScheduledValues(now); v.g.gain.setTargetAtTime(0,now,0.03); v.src.stop(now+0.25); }catch(e){} });
  LIVE.length=0;
  try{ if(sessiz) sessiz.pause(); }catch(e){}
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
/* Çalışma kumandası. Sayfanın eski bir kopyası önbellekte kalmışsa bu düğmeler yoktur; o durumda atla, nota ve ses yine çalışsın. */
const $=id=>document.getElementById(id);
if($('olcuA') && $('kararSes')){
function refresh(){ const was=playing; if(was) stop(); pos=0; render(); if(was) setTimeout(start,220); }
document.querySelectorAll('[data-kip]').forEach(b=>b.addEventListener('click',()=>{
  OPT.kip=b.dataset.kip;
  document.querySelectorAll('[data-kip]').forEach(x=>x.setAttribute('aria-pressed', x===b));
  $('solfejOpt').hidden = OPT.kip!=='solfej'; $('ezgiWrap').hidden = OPT.kip==='ritim';
  if(OPT.kip==='ritim' && !OPT.metronom){ OPT.metronom=true; $('metronom').checked=true; }
  const was=playing; if(was) stop(); render(); if(was) setTimeout(start,220);
}));
[['adlar','adlar'],['harf','harf']].forEach(([id,k])=>$(id).addEventListener('change',e=>{ OPT[k]=e.target.checked; const was=playing; if(was) stop(); render(); if(was) setTimeout(start,220); }));
[['ezgi','ezgi'],['metronom','metronom'],['say','say'],['artir','artir']].forEach(([id,k])=>$(id).addEventListener('change',e=>{ OPT[k]=e.target.checked; }));
const NM=SCORE.measures.length, aEl=$('olcuA'), bEl=$('olcuB');
aEl.max=bEl.max=NM; aEl.value=1; bEl.value=NM; $('olcuN').textContent=NM;
function setRange(){
  let a=Math.max(1,Math.min(NM,+aEl.value||1)), b=Math.max(1,Math.min(NM,+bEl.value||NM)); if(b<a) b=a;
  aEl.value=a; bEl.value=b; OPT.a=a-1; OPT.b=b-1;
  if((a>1||b<NM) && !$('loop').checked) $('loop').checked=true;
  refresh();
}
aEl.addEventListener('change',setRange); bEl.addEventListener('change',setRange);
$('olcuTum').addEventListener('click',()=>{ aEl.value=1; bEl.value=NM; setRange(); });
$('kararSes').addEventListener('click',()=>{ try{ ensureCtx(); ctx.resume(); voice([{f:freqOf(transpose(karar0,shift))*sesCarpani(),dur:1.6}], ctx.currentTime+0.05); }catch(e){} });
}
if($('sUp')){
  const setSes=v=>{ sesShift=Math.max(-12,Math.min(12,v)); buildEvents(); sesLabel(); };
  $('sUp').addEventListener('click',()=>setSes(sesShift+1));
  $('sDown').addEventListener('click',()=>setSes(sesShift-1));
  $('sReset').addEventListener('click',()=>setSes(0));
}
let rz; addEventListener('resize',()=>{ clearTimeout(rz); rz=setTimeout(()=>{ if((scoreEl.clientWidth<560?1:2)!==lastPerLine) render(); },200); });

tempoEl.value=bpm; document.getElementById('tempoVal').textContent=bpm+' vuruş/dk';
if(window.ABCJS) render(); else showErr('Nota çizim kütüphanesi yüklenemedi. Sayfayı yenile.');
