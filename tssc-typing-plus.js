/* tssc-typing-plus.js — TSSC-TYPING-PLUS-V1 (2026-12-24)
   Detailed result and practice tools for typing-test.html, from student feedback (EzTyping comparison):
   key recorder, root cause of each mistake, side-by-side passage, speed graph, quarters, rhythm, Backspace,
   keyboard and finger speeds, grade, and the one-key-at-a-time drill used by wrong-word practice and the lessons.
   Plain functions only: the page passes data in, this file returns HTML. Nothing is sent anywhere from here. */
window.TypingPlus=(()=>{
const esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';'),avg=a=>a.reduce((x,y)=>x+y,0)/(a.length||1),rnd=(n,d=0)=>Math.round(n*10**d)/10**d;
const pl=(n,w)=>`${n} ${w}${n===1?'':'s'}`;
/* ---------- kinds of mistake ---------- */
const KIND={wrong:['Spelling',1],left:['Skipped',1],added:['Extra',1],notreached:['Not reached',1],capital:['Capitals',.5],punct:['Punctuation',.5],order:['Word order',.5],space:['Spacing',.5]};
const ORDER=Object.keys(KIND),COL={wrong:'#DC2626',left:'#0EA5E9',added:'#DB2777',notreached:'#94A3B8',capital:'#CA8A04',punct:'#7C3AED',order:'#00A86B',space:'#FF6B00'};
/* ---------- keyboard ---------- */
const SH={'!':'1','@':'2','#':'3','$':'4','%':'5','^':'6','&':'7','*':'8','(':'9',')':'0',':':';','"':"'",'<':',','>':'.','?':'/','_':'-','+':'='};
const base=c=>SH[c]||c.toLowerCase(),shifted=c=>!!SH[c]||c!==c.toLowerCase();
const ROWS=['1234567890-','qwertyuiop','asdfghjkl;\'','zxcvbnm,./'];
const FINGER=['Left little','Left ring','Left middle','Left index','Right index','Right middle','Right ring','Right little','Thumb'];
const FMAP={};['1qaz','2wsx','3edc','45rtfgvb','67yuhjnm','8ik,','9ol.','0p;\'/-='].forEach((s,i)=>[...s].forEach(c=>FMAP[c]=i));FMAP[' ']=8;
const kname=c=>c===' '?'Space':c.toUpperCase();
/* f(key) returns {c: class, s: small text, t: tooltip} */
const board=(f,o={})=>`<div class="kbd">${ROWS.map(r=>`<div>${[...r].map(k=>{const x=f(k)||{};return`<button type="button" tabindex="-1" class="${x.c||''}" ${x.t?`data-tip="${esc(x.t)}"`:''}><b>${esc(k.toUpperCase())}</b>${x.s?`<small>${x.s}</small>`:''}</button>`}).join('')}</div>`).join('')}<div>${[' ',...(o.bs?['\b']:[])].map(k=>{const x=f(k)||{};return`<button type="button" tabindex="-1" class="${k===' '?'sp':'bk'} ${x.c||''}" ${x.t?`data-tip="${esc(x.t)}"`:''}><b>${k===' '?'Space':'Backspace'}</b>${x.s?`<small>${x.s}</small>`:''}</button>`}).join('')}</div></div>`;
/* ---------- recorder: one entry per change in the box, [time, character or \b, size] ---------- */
let R=null;
function rec(box){
  if(!box._tp){box._tp=1;box.addEventListener('input',e=>{
    if(!R)return;const v=box.value,d=v.length-R.len,t=(e.timeStamp||performance.now())-R.off;R.len=v.length;
    if(d>0){const i=box.selectionStart;R.ev.push([t,d===1?v.slice(i-1,i):'',d])}else R.ev.push(d<0?[t,'\b',d]:[t,'',1]);
  })}
  R={ev:[],len:0,off:0};
}
/* TSSC-TYPING-PAUSE-V1: time spent on Pause is left out of the speed graph and rhythm */
const skip=ms=>{if(R)R.off+=ms};
const PAUSE=2000;
function sum(used){
  const ev=R&&R.ev;R=null;if(!ev||ev.length<10||used<5)return null;
  const t0=ev[0][0],n=Math.max(1,Math.ceil(used/10)),bin=Array(n).fill(0),q=[0,0,0,0],gap=[],K={},P={};let keys=0,bs=0,bt=0,ps=0,pl=0;
  ev.forEach(([t,c,d],i)=>{
    const s=(t-t0)/1000;if(d>0){keys+=d;bin[Math.min(n-1,s/10|0)]+=d;q[Math.min(3,s/used*4|0)]+=d}
    const dt=i?t-ev[i-1][0]:0,pc=i?ev[i-1][1]:'';
    if(c==='\b'){bs++;bt+=Math.min(dt,PAUSE);return}
    if(!i||!c)return;if(dt>=PAUSE){ps++;pl=Math.max(pl,dt);return}if(!pc||pc==='\b')return;
    const b=base(c);gap.push(dt);(K[b]=K[b]||[]).push(dt);const pr=base(pc)+b;(P[pr]=P[pr]||[]).push(dt);
  });
  const last=used-(n-1)*10,sp=bin.map((c,i)=>rnd(c*12/(i===n-1?Math.max(last,1):10),0));if(n>1&&last<4)sp.pop();
  const fullBins=sp.slice(0,last<10&&last>=4&&sp.length>1?-1:undefined),m=avg(fullBins),sd=Math.sqrt(avg(fullBins.map(x=>(x-m)**2)));
  const med=[...gap].sort((a,b)=>a-b)[gap.length>>1]||0,sh=[gap.filter(x=>x<med*.6).length,0,gap.filter(x=>x>med*1.6).length].map(x=>Math.round(x/(gap.length||1)*100));sh[1]=100-sh[0]-sh[2];
  const k={};for(const c in K)k[c]=[K[c].length,Math.round(avg(K[c]))];
  const prs=Object.entries(P).filter(([,a])=>a.length>=3).map(([c,a])=>[c,a.length,Math.round(avg(a))]).sort((a,b)=>b[2]-a[2]);
  return{v:1,u:used,n:keys,b:bs,bt:Math.round(bt),ps,pl:Math.round(pl),sp,q:q.map(c=>rnd(c*12/(used/4),1)),st:fullBins.length>2&&m?Math.max(0,Math.round(100*(1-sd/m))):null,sh,av:Math.round(avg(gap)),k,slow:prs.slice(0,5),fast:prs.slice(-5).reverse()};
}
/* ---------- why a word was marked wrong ---------- */
function why(s){
  const k=s.k[0],r=s.r,t=s.t;
  if(k==='left')return['Word left out'];if(k==='added')return['Not in the passage'];if(k==='notreached')return['Not reached'];if(k==='order')return['Two words swapped'];
  const out=[];if(k==='space')out.push(/\s/.test(t)?'Space inside the word':'Space missed');
  const a=k==='space'?r.replace(/\s/g,''):r,b=k==='space'?t.replace(/\s/g,''):t,n=a.length,m=b.length;
  const D=Array.from({length:n+1},(_,i)=>Array.from({length:m+1},(_,j)=>i&&j?0:i+j));
  const same=(x,y)=>x===y?0:x.toLowerCase()===y.toLowerCase()?.5:1;
  for(let i=1;i<=n;i++)for(let j=1;j<=m;j++){D[i][j]=Math.min(D[i-1][j-1]+same(a[i-1],b[j-1]),D[i-1][j]+1,D[i][j-1]+1);if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1]&&a[i-1]!==a[i-2])D[i][j]=Math.min(D[i][j],D[i-2][j-2]+1)}
  if(k==='wrong'&&D[n][m]>Math.max(2,Math.max(n,m)*.6))return['A different word'];
  const w=[];let i=n,j=m;
  while(i||j){
    if(i>1&&j>1&&a[i-1]===b[j-2]&&a[i-2]===b[j-1]&&a[i-1]!==a[i-2]&&D[i][j]===D[i-2][j-2]+1){w.push(`Swapped '${a[i-2]}${a[i-1]}'`);i-=2;j-=2}
    else if(i&&j&&D[i][j]===D[i-1][j-1]+same(a[i-1],b[j-1])){const x=a[i-1],y=b[j-1];if(x!==y)w.push(same(x,y)===.5?(x!==x.toLowerCase()?`Small '${y}' for capital`:`Capital '${y}' not needed`):`Typed '${y}' for '${x}'`);i--;j--}
    else if(i&&D[i][j]===D[i-1][j]+1)w.push(`Missed '${a[--i]}'`);
    else w.push(`Extra '${b[--j]}'`);
  }
  const cp=w.filter(x=>/ not needed$|^Small /.test(x));if(cp.length>2)return out.concat(cp[0][0]==='S'?'Small letters for capitals':'Capitals not needed',w.filter(x=>!cp.includes(x)).reverse());
  return out.concat(w.reverse());
}
/* ---------- result page ---------- */
const cls=q=>q.k.length?'k-'+q.k[0]:'';
const title=q=>q.k.map(x=>KIND[x][0]).join(', ');
const card=(h,sub,body,id='')=>`<section class="pcard"${id?` id="${id}"`:''}><h4>${h}</h4>${sub?`<p class="psub">${sub}</p>`:''}${body}</section>`;
const note=t=>`<div class="pnote">${t}</div>`,kv=(t,v)=>`<div class="kv"><span>${t}</span><b>${v}</b></div>`,qh=t=>`<div class="qh">${t}</div>`;
function key(m){return`<div class="ckey">${ORDER.map(k=>`<span class="k-${k}${m.c[k]?'':' off'}">${KIND[k][0]}<b>${m.c[k]}</b></span>`).join('')}</div>`}
function passage(S,m){
  return card('Your passage, side by side','Left is what was given, right is what you typed. Each colour is one kind of mistake.',key(m)+
  `<div class="split"><div><h3>Given passage</h3><p>${S.filter(q=>q.r).map(q=>q.k.length?`<span class="${cls(q)}" title="${title(q)}">${esc(q.r)}</span>`:esc(q.r)).join(' ')}</p></div>
  <div><h3>You typed</h3><p>${S.filter(q=>q.t||q.k[0]==='left').map(q=>!q.k.length?esc(q.t):q.t?`<span class="${cls(q)}" title="${title(q)}">${esc(q.t)}</span>`:`<span class="${cls(q)}" title="Skipped: ${esc(q.r)}">…</span>`).join(' ')||'Nothing was typed.'}</p></div></div>
  <div class="pnote"${m.c.left||m.extra||m.c.notreached?'':' hidden'}>${m.c.left?'A blue … on the right marks a word you skipped. ':''}${m.extra?`Extra spaces between words: ${m.extra}, counted under Spacing. `:''}${m.c.notreached?'Grey words were not reached.':''}</div>`,'pMark');
}
const log=S=>S.filter(q=>q.k.length&&q.k[0]!=='notreached');
function issues(S){const c={};log(S).forEach(q=>{if(['left','added','order'].includes(q.k[0]))return;why(q).forEach(w=>c[w]=(c[w]||0)+1)});return Object.entries(c).filter(([w])=>w!=='A different word').sort((a,b)=>b[1]-a[1])}
function table(S){
  const l=log(S);if(!l.length)return'';
  const row=q=>`<tr><td><span class="${cls(q)}">${title(q)}</span></td><td>${esc(q.r)||'<i>nothing</i>'}</td><td>${esc(q.t)||'<i>nothing</i>'}</td><td>${why(q).map(w=>`<em>${esc(w)}</em>`).join('')}</td></tr>`,H='<tr><th>Type</th><th>Expected</th><th>You typed</th><th>What went wrong</th></tr>';
  return card('Every mistake','',`<div class="tw"><table class="mlog">${H}${l.slice(0,15).map(row).join('')}</table></div>${l.length>15?`<details class="more"><summary>Show the other ${l.length-15}</summary><div class="tw"><table class="mlog">${H}${l.slice(15).map(row).join('')}</table></div></details>`:''}`,'pLog');
}
function top(S){const a=issues(S).filter(x=>x[1]>1).slice(0,6);return a.length?`${qh('Slips you repeated')}<div class="iss">${a.map(([w,n])=>`<span>${esc(w)}<b>${n} times</b></span>`).join('')}</div>`:''}
/* grade out of 100. TSSC-TYPING-GRADE-V2 (2026-12-31): the real score is always shown; it was held at 49 for every attempt that did not qualify, so it looked stuck */
function grade({net,target,acc,an,ok}){
  if(!an||an.u<60||an.st==null)return null;
  const p=[['Speed',Math.min(100,net/target*100),35],['Accuracy',Math.max(0,acc),35],['Steadiness',an.st,15],['Stamina',an.q[0]?Math.min(100,an.q[3]/an.q[0]*100):0,15]].map(x=>[x[0],Math.round(x[1]),x[2]]);
  const g=Math.round(p.reduce((s,x)=>s+x[1]*x[2]/100,0));
  return{g,nq:!ok,p,l:!ok?'Not qualified yet':g>=90?'Excellent':g>=75?'Very good':g>=60?'Good':g>=50?'Fair':'Needs work'};
}
const bar=(l,w,v,c='#FF6B00')=>`<div class="prow"><span class="lbl">${l}</span><span class="bar"><u style="width:${w}%;--c:${c}"></u></span><span class="val">${v}</span></div>`;
function gradeCard(x){
  if(!x)return card('Test grade','','<p>Type for at least one minute to get a grade out of 100. Attempts given before 24 December 2026 have no grade.</p>');
  return card('Test grade','',`<div class="grd"><div class="ring" style="--p:${x.g}"><b>${x.g}</b><span>out of 100</span></div><div><p class="gl">${x.l}</p>${x.p.map((p,i)=>bar(p[0],p[1],p[1],['#FF6B00','#00A86B','#0EA5E9','#7C3AED'][i])).join('')}</div></div>${note(`Speed counts for 35%, accuracy 35%, steadiness 15% and stamina 15%.${x.nq?' This grade shows your typing progress only. The attempt is still outside the qualifying limit, see Qualification status in Overview.':''}`)}`);
}
const NOREC=card('Not recorded for this attempt','','<p>The speed graph, keyboard and finger speeds are recorded while you type. This attempt was given before 24 December 2026, or was too short.</p>');
const cell=(v,w,c,u='')=>`<td><div class="bcell" style="--w:${Math.max(0,Math.min(100,w)).toFixed(1)}%;--c:${c}"><i${w>0?'':' class="z"'}></i><b>${v}</b>${u?`<small>${u}</small>`:''}</div></td>`;
function speed(an,target){
  if(!an)return NOREC;
  const f=an.q[0],e=an.q[3],d=f?Math.round((e-f)/f*100):0,sp=an.sp,av=Math.round(avg(sp)),mx=Math.max(...an.q,target,1),per=an.n?rnd(an.b/an.n*100,1):0;
  const tr=(t,c,v)=>{const x=Math.round(v)-target;return`<tr><td><span class="qsub" style="--c:${c}"><i></i>${t}</span></td>${cell(Math.round(v),v/mx*100,c,'wpm')}<td><div class="bcell"><b class="${x>=0?'good':'bad'}">${x>0?'+':x<0?'−':''}${Math.abs(x)}</b><small>wpm</small></div></td></tr>`};
  return card('Your speed during the test','Words per minute in every 10 seconds, with letters you erased later included. Point at or tap the graph for the exact value.',
    (sp.length>2?`<div class="chart" data-sp="${sp.join()}" data-tg="${target}"></div>`:'<p>Type for longer to see the graph.</p>')+`<div class="lgd"><span><i style="--c:#FF6B00"></i>Your speed</span><span><i class="ln" style="--c:#64748B"></i>Your average <b>${av}</b></span><span><i class="ln" style="--c:#DC2626"></i>Needed <b>${target}</b></span><span>Fastest <b>${Math.max(...sp)}</b></span><span>Slowest <b>${Math.min(...sp)}</b></span></div>`)+
  card('Stamina breakdown','',`<div class="qt-wrap"><table class="qtable"><thead><tr><th>Part of the test</th><th>Speed</th><th><span class="th-l">Against the needed ${target} wpm</span><span class="th-s">Against ${target} wpm</span></th></tr></thead><tbody>${tr('Full test','#475569',av)+an.q.map((v,i)=>tr(['First','Second','Third','Last'][i]+' quarter',['#FF6B00','#0EA5E9','#00A86B','#7C3AED'][i],v)).join('')}</tbody></table></div>`+
    note(Math.abs(d)<8?'You kept almost the same speed from start to end.':d<0?`You <b>slowed down by ${-d}%</b> between the first and the last quarter. Start a little slower and hold that speed.`:`You <b>sped up by ${d}%</b> towards the end. You can start faster.`))+
  `<div class="two">${card('Rhythm','',`<div class="stack" role="img" aria-label="${an.sh[0]}% quick, ${an.sh[1]}% normal, ${an.sh[2]}% slow keys"><i style="width:${an.sh[0]}%;background:#00A86B"></i><i style="width:${an.sh[1]}%;background:#94A3B8"></i><i style="width:${an.sh[2]}%;background:#DC2626"></i></div><div class="lgd"><span><i style="--c:#00A86B"></i>Quick keys <b>${an.sh[0]}%</b></span><span><i style="--c:#94A3B8"></i>Normal <b>${an.sh[1]}%</b></span><span><i style="--c:#DC2626"></i>Slow <b>${an.sh[2]}%</b></span></div><div style="height:.6rem"></div>${kv('Steadiness',an.st==null?'–':an.st+' / 100')+kv('Pauses of 2 seconds or more',an.ps)+kv('Longest pause',an.ps?rnd(an.pl/1000,1)+' s':'–')}${note('Steadiness shows how little your speed moved from one 10 seconds to the next.')}`)}
  ${card('Backspace','',kv('Times pressed',an.b)+kv('For every 100 keys',per)+kv('Time spent fixing',Math.round(an.bt/1000)+' s')+note(an.b===0?'You did not use Backspace.':per<=3?'You correct very little. That is a good habit.':per<=8?'Your corrections are at a normal level.':'You correct often. A slightly slower, cleaner first try will save time.'))}</div>`;
}
function keys(an){
  if(!an)return NOREC;
  /* keys against the student's own average */
  const per=an.n?an.b/an.n*100:0,lv=x=>{const v=x[1]/an.av;return x[0]<2?['few','Typed once']:v<.8?['q1','Quick']:v<=1.25?['q2','Normal']:v<=1.7?['q3','Slow']:['q4','Very slow']};
  const F=Array.from({length:9},()=>[0,0]);for(const c in an.k){const i=FMAP[c];if(i!=null){F[i][0]+=an.k[c][0];F[i][1]+=an.k[c][0]*an.k[c][1]}}
  const fs=F.map(x=>x[0]?Math.round(x[1]/x[0]):0),fm=Math.max(...fs,1),slowKeys=Object.entries(an.k).filter(([c,x])=>x[0]>=3&&x[1]>an.av*1.25).sort((a,b)=>b[1][1]-a[1][1]).slice(0,4).map(x=>kname(x[0]));
  const fr=fs.slice(0,8).map((v,i)=>[v,i]).filter(x=>F[x[1]][0]>=5).sort((a,b)=>b[0]-a[0])[0];
  const pr=(h,a)=>card(h,'',a.length?`<div class="tw"><table class="mlog"><tr><th>Keys</th><th>Average</th><th>Times</th></tr>${a.map(x=>`<tr><td>${esc(kname(x[0][0]))} then ${esc(kname(x[0].slice(1)))}</td><td>${x[2]} ms</td><td>${x[1]}</td></tr>`).join('')}</table></div>`:'<p>Not enough typing.</p>');
  return card('Your keyboard','Colour shows how long you took to reach each key, against your own average. The number is in milliseconds.',
    `<div class="kl"><span class="q1">Quick</span><span class="q2">Normal</span><span class="q3">Slow</span><span class="q4">Very slow</span><span>Not typed</span></div>`+
    board(c=>{if(c==='\b')return an.b?{c:per>8?'q4':per>3?'q3':'q2',s:an.b+'×',t:`Backspace: ${pl(an.b,'time')}`}:{};const x=an.k[c];if(!x)return{};const l=lv(x);return{c:l[0],s:x[1],t:`${kname(c)}: ${x[1]} ms, typed ${pl(x[0],'time')}, ${l[1].toLowerCase()}`}},{bs:1})+`<p class="tipline" aria-live="polite">Point at or tap a key for details.</p>`+
    note((slowKeys.length?`Your slowest keys are <b>${esc(slowKeys.join(', '))}</b>.`:'No key was much slower than the others.')+(fr?` Your slowest finger is the <b>${FINGER[fr[1]].toLowerCase()}</b>.`:'')))+
  card('Speed of each finger','Average time to reach a key. Shorter is faster. This assumes the standard finger for each key.',`<div class="fg">${fs.map((v,i)=>bar(FINGER[i],v/fm*100,v?v+' ms':'–',v&&v>an.av*1.25?'#DC2626':'#FF6B00')).join('')}</div>`)+
  `<div class="two">${pr('Slowest key pairs',an.slow)}${pr('Quickest key pairs',an.fast)}</div><details class="pcard more tech"><summary>Every key in numbers</summary><div class="tw"><table class="mlog"><tr><th>Key</th><th>Average</th><th>Times</th><th>Finger</th></tr>${Object.entries(an.k).sort((a,b)=>b[1][1]-a[1][1]).map(([c,x])=>`<tr><td>${esc(kname(c))}</td><td>${x[1]} ms</td><td>${x[0]}</td><td>${FINGER[FMAP[c]]||''}</td></tr>`).join('')}</table></div></details>`;
}
function chart(el){
  const sp=el.dataset.sp.split(',').map(Number),tg=+el.dataset.tg,W=Math.max(280,el.clientWidth),H=230,l=34,r=10,t=22,b=26,n=sp.length,mx=Math.ceil(Math.max(...sp,tg*1.2)/20)*20,X=i=>l+(W-l-r)*(n>1?i/(n-1):0),Y=v=>t+(H-t-b)*(1-v/mx),m=avg(sp),st=mx>120?40:20;
  const every=[1,2,3,5].find(k=>n/6/k<=W/70)||5,xs=[];for(let k=0;k*6*every<n;k++)xs.push(k*every);
  const line=sp.map((v,i)=>`${i?'L':'M'}${X(i).toFixed(1)} ${Y(v).toFixed(1)}`).join('');let ys='';for(let v=0;v<=mx;v+=st)ys+=`<line class="g" x1="${l}" x2="${W-r}" y1="${Y(v)}" y2="${Y(v)}"/><text x="${l-7}" y="${Y(v)+4}" text-anchor="end">${v}</text>`;
  el.innerHTML=`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Speed graph, from ${sp[0]} to ${sp[n-1]} words per minute, average ${Math.round(m)}">${ys}${xs.map(k=>`<text x="${X(k*6)}" y="${H-7}" text-anchor="${!k?'start':X(k*6)>W-r-14?'end':'middle'}">${k}:00</text>`).join('')}<path class="ar" d="${line}L${X(n-1)} ${Y(0)}L${X(0)} ${Y(0)}Z"/><line class="av" x1="${l}" x2="${W-r}" y1="${Y(m)}" y2="${Y(m)}"/><line class="tg" x1="${l}" x2="${W-r}" y1="${Y(tg)}" y2="${Y(tg)}"/><path class="ln" d="${line}"/><g class="cr" hidden><line y1="${t}" y2="${H-b}"/><circle r="5"/></g></svg><div class="ctip" hidden></div>`;
  const svg=el.firstChild,cr=svg.querySelector('.cr'),tip=el.lastChild;
  const mv=e=>{const q=svg.getBoundingClientRect(),i=Math.max(0,Math.min(n-1,Math.round(((e.clientX-q.left)/q.width*W-l)/(W-l-r)*(n-1)))),x=X(i);cr.removeAttribute('hidden');cr.querySelector('line').setAttribute('x1',x);cr.querySelector('line').setAttribute('x2',x);cr.querySelector('circle').setAttribute('cx',x);cr.querySelector('circle').setAttribute('cy',Y(sp[i]));tip.hidden=false;tip.innerHTML=`<b>${sp[i]} wpm</b> at ${i*10/60|0}:${String(i*10%60).padStart(2,'0')}`;tip.style.left=Math.max(56,Math.min(q.width-56,x/W*q.width))+'px'};
  svg.onpointermove=mv;svg.onpointerdown=mv;svg.onpointerleave=()=>{cr.setAttribute('hidden','');tip.hidden=true};
}
let CH=[];const draw=()=>CH.forEach(e=>e.isConnected&&e.clientWidth&&chart(e));addEventListener('resize',draw);
function wire(root){
  CH=[...root.querySelectorAll('.chart')];draw();
  root.querySelectorAll('.kbd').forEach(k=>{const p=k.nextElementSibling,s=e=>{const b=e.target.closest('[data-tip]');if(b&&p)p.textContent=b.dataset.tip};k.onpointerover=s;k.onclick=s});
}
/* ---------- drill: one key at a time, the next key is lit on the keyboard ---------- */
const wrap=(ws,n=44)=>{const o=[];let l='';ws.forEach(w=>{if(l&&(l+' '+w).length>n){o.push(l);l=w}else l=l?l+' '+w:w});if(l)o.push(l);return o};
function drill(el,o){
  const L=o.lines.map((x,i)=>i<o.lines.length-1?x+' ':x),all=L.join('').length;let a=0,p=0,ok=0,bad=0,t0=0,tl=0,act=0,miss=false,comp='';
  el.innerHTML=`<div class="bar"><button id="dX">Exit</button><b>${esc(o.title)}</b><span id="dS" class="dS"></span></div><div class="dwrap"><p class="lg" id="dN">${esc(o.note||'')}</p><div class="dbox"><div id="dT"></div><input id="dI" aria-label="Type the line shown" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false"></div><p id="dH" aria-live="polite"></p><div id="dK"></div></div>`;
  const q=i=>el.querySelector(i),I=q('#dI');
  const draw=()=>{const c=L[a][p],k=base(c),f=FMAP[k];
    q('#dT').innerHTML=L.map((x,i)=>i<a-0?'':i===a?`<p><span class="dn">${esc(x.slice(0,p))}</span><span class="dc${miss?' no':''}">${c===' '?'&nbsp;':esc(c)}</span>${esc(x.slice(p+1))}</p>`:i===a+1?`<p class="nx">${esc(x)}</p>`:'').join('');
    q('#dH').textContent=(shifted(c)?`Hold Shift with the ${f<4?'right':'left'} little finger, then press `:'Press ')+kname(k)+(f!=null?` with the ${f===8?'thumb':FINGER[f].toLowerCase()+' finger'}`:'');
    q('#dK').innerHTML=board(x=>({c:x===k?'nxt':f!=null&&FMAP[x]===f?'fam':''}));q('#dS').textContent=`${Math.round((L.slice(0,a).join('').length+p)/all*100)}% done`+(ok+bad?`, ${Math.round(ok/(ok+bad)*100)}% right`:'')};
  const feed=s=>{for(const c of s){const now=performance.now();if(!t0)t0=now;else act+=Math.min(now-tl,2000);tl=now;
    if(c===L[a][p]){ok++;miss=false;p++;if(p>=L[a].length){a++;p=0;if(a>=L.length){const mn=Math.max(act,1)/6e4;o.done({acc:Math.round(ok/(ok+bad)*100),wpm:Math.round(all/5/mn),bad});return}}}else{bad++;miss=true}}draw()};
  I.addEventListener('input',e=>{if(e.isComposing||e.inputType==='insertCompositionText'){const d=e.data||'';if(d.length>comp.length)feed(d.slice(comp.length));comp=d;return}const v=I.value;I.value='';comp='';if(v)feed(v)});
  I.addEventListener('compositionend',()=>{comp='';I.value=''});I.addEventListener('paste',e=>e.preventDefault());I.addEventListener('drop',e=>e.preventDefault());
  q('#dX').onclick=o.exit;draw();I.focus();
}
/* ---------- 10-finger lessons ---------- */
const pat=(x,y)=>[x.repeat(3),y.repeat(3),x+y+x,y+x+y,x+x,y+y,x+y,y+x].join(' ');
const LES=[['F and J',[pat('f','j')]],['D and K',[pat('d','k'),'fd jk df kj dk fj kd jf']],['S and L',[pat('s','l'),'sd lk sf lj ds kl fs jl']],['A and semicolon',[pat('a',';'),'as ;l ad ;k af ;j sa l;']],
 ['Home row words',['ask dad; a sad lad; all fall; a flask','add a salad; ask a lad; all dads fall']],['G and H',[pat('g','h'),'had gas flag half glad hall dash shall']],
 ['E and I',[pat('e','i'),'field shelf file idea like life side seal']],['R and U',[pat('r','u'),'rule sugar red user fresh hurried girl']],['T and Y',[pat('t','y'),'thirty style yet truth system they duty']],['W and O',[pat('w','o'),'world two flower work who low follow owe']],['Q and P',[pat('q','p'),'equip paper quiet people quote repeat']],
 ['V and M',[pat('v','m'),'move victim give make love time value']],['B and N',[pat('b','n'),'number behind bank nation table bring']],['C and comma',[pat('c',','),'city, code, cash, office, face, circle']],['X and full stop',[pat('x','.'),'six. next. exam. text. fix. tax. extra.']],['Z and slash',[pat('z','/'),'zero size zone prize and/or lazy frozen']],
 ['Capital letters',['India Delhi Ram Asha Kerala Monday June','The Taj Mahal is in Agra. She went to Pune.']],['Punctuation',["He said, \"It's done.\" Is it? Yes; it is.",'Rice, dal, oil: buy all three. Don\'t wait!']],['Numbers',['10 25 38 47 56 69 120 2026 1947 1950','Room 14, floor 3. Call at 10:45 on 26 June.']],
 ['Common words',['the and of to in is that for it was with as','which their there would about people between','government because important public should']],['Full sentences',['A good typist looks at the passage and not at the keys.','Keep both wrists straight, and type at a steady pace.']]
].map((x,i)=>({id:'l'+(i+1),n:i+1,name:x[0],lines:x[1]}));
return{KIND,ORDER,COL,rec,skip,sum,why,passage,table,top,grade,gradeCard,speed,keys,wire,draw,drill,wrap,LES};
})();
