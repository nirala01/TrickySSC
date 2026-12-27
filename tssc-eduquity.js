/* TSSC-EDQ-V1 (2026-12-12) — "New SSC (Eduquity)" exam interface for the website test pages.
   The student picks it (or Classic) on the instructions screen; the choice is remembered.
   Only the screen changes: marks, saved attempts, resume and the leaderboard stay exactly the same.
   Needs the bridge window.__tsscEdq and the hook window.__tsscEdqAfter that each test page sets
   inside its module (search TSSC-EDQ-V1 in the page). */
(function(){
  'use strict';
  var KEY='tssc_examui';
  var SUBJECT=/-subject\.html$/i.test(location.pathname);
  function pref(){ try{ var v=localStorage.getItem(KEY); if(v==='edq'||v==='classic') return v; }catch(_){} return SUBJECT?'classic':'edq'; }
  function setPref(v){ try{ localStorage.setItem(KEY,v); }catch(_){} apply(); }
  function B(){ return window.__tsscEdq; }
  function reviewing(){ try{ return !!(B()&&B().review()); }catch(_){ return false; } }
  function practising(){ return !!(window.__tsscPracOk&&window.tsscPrac&&window.tsscPrac.on); }   /* TSSC-SUBJPRAC-V1: without timer always uses the Classic screen */
  function on(){ return pref()==='edq' && !reviewing() && !practising(); }

  /* ───────── styles (all scoped to body.edq) ───────── */
  var css=''
  /* palette on the LEFT */
  +'body.edq #testScreen .sidebar{order:-1;border-left:0;border-right:1px solid #E2E8F0;}'
  +'body.edq #sidebarDrawer{right:auto;left:0;box-shadow:8px 0 32px rgba(0,0,0,.18);}'
  /* TSSC-EDQ-PAUSE-V1 (2026-12-15): the Pause button stays on this screen too (students asked for it: an interruption should not force a restart) */
  /* palette colours of the SSC legend */
  +'body.edq .dot.answered{background:#16A34A;border-color:#16A34A;color:#fff;}'
  +'body.edq .dot.skipped{background:#EF4444;border-color:#DC2626;color:#fff;}'
  +'body.edq .dot.marked{background:#7C3AED;border-color:#7C3AED;color:#fff;}'
  +'body.edq .dot.marked.ans::after{background:#22C55E;box-shadow:0 0 0 1.5px #fff;}'
  +'body.edq .dot.current{box-shadow:0 0 0 2.5px #0F172A;font-weight:800;}'
  +'body.edq .dot.current:not(.answered):not(.marked):not(.skipped){background:#fff;color:#0F172A;border-color:#0F172A;}'
  +'body.edq .dot.locked{opacity:.45;}'
  /* top: answered counter, candidate chip, zoom */
  +'#edqTop{display:none;align-items:center;gap:8px;}'
  +'body.edq #edqTop{display:flex;}'
  +'.edq-count{background:#F0FDF4;border:1.5px solid #BBF7D0;color:#166534;border-radius:9px;padding:4px 10px;font-size:12.5px;font-weight:700;white-space:nowrap;}'
  +'.edq-count b{font-size:14px;color:#14532D;}'
  +'.edq-cand{display:flex;align-items:center;gap:7px;}'
  +'.edq-av{width:32px;height:32px;border-radius:50%;background:#1E293B;color:#fff;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:13px;flex:none;}'
  /* the action bar above the options */
  +'#edqBar{display:none;}'
  +'body.edq #edqBar{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:12px 0 10px;padding:8px;background:#fff;border:1px solid #E2E8F0;border-radius:12px;}'
  +'#edqBar button{font:inherit;font-size:13.5px;font-weight:700;border-radius:9px;padding:9px 14px;cursor:pointer;white-space:nowrap;}'
  +'#edqBar .e-mark{background:#F5F3FF;color:#6D28D9;border:1.5px solid #C4B5FD;}'
  +'#edqBar .e-clear{background:#fff;color:#475569;border:1.5px solid #CBD5E1;}'
  +'#edqBar .e-save{background:#16A34A;color:#fff;border:1.5px solid #16A34A;margin-left:auto;}'
  +'#edqBar .e-zoom{background:#F8FAFC;color:#0F172A;border:1.5px solid #E2E8F0;padding:7px 10px;font-size:12.5px;}'
  +'#edqBar button:disabled{opacity:.45;cursor:not-allowed;}'
  /* the old buttons that moved up are hidden at the bottom */
  +'body.edq #testScreen .skip-btn-row, body.edq #testScreen #nextBtn{display:none!important;}'
  /* strict selection: a real radio circle; only the circle selects */
  +'.edq-radio{display:none;}'
  +'body.edq .option{cursor:default;}'
  +'body.edq .option:hover{transform:none;}'
  +'body.edq .option .edq-radio{display:flex;align-items:center;justify-content:center;width:40px;height:40px;min-width:40px;margin:-6px -4px -6px -8px;cursor:pointer;border-radius:50%;}'
  +'body.edq .option .edq-radio::before{content:"";width:20px;height:20px;border-radius:50%;border:2px solid #64748B;background:#fff;box-sizing:border-box;}'
  +'body.edq .option.selected .edq-radio::before{border:6px solid #2563EB;}'
  +'body.edq .option .edq-radio:hover::before{border-color:#2563EB;}'
  +'body.edq .option.selected{border-color:#93C5FD;background:#EFF6FF;box-shadow:none;}'
  +'body.edq .option.selected .opt-label{background:#DBEAFE;color:#1D4ED8;}'
  /* language switch sits on the question header */
  +'body.edq #testScreen .qNum-row{display:flex;align-items:center;gap:10px;flex-wrap:wrap;}'
  +'body.edq #testScreen .qNum-row #enToggleBtn{margin:0 0 0 auto;}'
  /* the choice card on the instructions screen */
  +'#edqPick{margin:18px 0 6px;padding:14px;border:1.5px solid #E2E8F0;border-radius:14px;background:#F8FAFC;}'
  +'#edqPick .t{font-weight:800;font-size:15px;color:#0F172A;margin-bottom:10px;}'
  +'#edqPick label{display:flex;gap:10px;align-items:flex-start;padding:10px 12px;margin-top:8px;border:1.5px solid #E2E8F0;border-radius:11px;background:#fff;cursor:pointer;}'
  +'#edqPick label.on{border-color:#2563EB;background:#EFF6FF;}'
  +'#edqPick input{margin-top:3px;width:18px;height:18px;accent-color:#2563EB;flex:none;}'
  +'#edqPick b{display:block;color:#0F172A;font-size:14px;}'
  +'#edqPick small{display:block;color:#64748B;font-size:12.5px;line-height:1.45;margin-top:2px;}'
  /* the same choice in the "Ready to start?" popup */
  +'#edqQS{margin:14px 0 4px;text-align:left;}'
  +'#edqQS .l{font-size:12.5px;font-weight:800;color:#334155;margin-bottom:8px;text-align:center;letter-spacing:.3px;text-transform:uppercase;}'
  +'#edqQS .seg{display:grid;grid-template-columns:1fr 1fr;gap:10px;}'
  +'#edqQS .seg button{position:relative;font:inherit;border:2px solid #E2E8F0;border-radius:14px;padding:14px 8px 11px;background:#fff;color:#334155;cursor:pointer;line-height:1.2;text-align:center;transition:transform .15s,box-shadow .15s,border-color .15s;box-shadow:0 2px 6px rgba(15,23,42,.06);}'
  +'#edqQS .seg button:hover{transform:translateY(-2px);border-color:#93C5FD;box-shadow:0 6px 16px rgba(37,99,235,.15);}'
  +'#edqQS .seg .ic{display:block;font-size:24px;margin-bottom:4px;}'
  +'#edqQS .seg .nm{display:block;font-size:15.5px;font-weight:900;color:#0F172A;}'
  +'#edqQS .seg .sb{display:block;font-size:11.5px;font-weight:700;color:#64748B;margin-top:3px;}'
  +'#edqQS .seg .tag{position:absolute;top:-10px;left:50%;transform:translateX(-50%);background:linear-gradient(135deg,#F59E0B,#F97316);color:#fff;font-size:10px;font-weight:900;letter-spacing:.4px;padding:3px 9px;border-radius:999px;white-space:nowrap;box-shadow:0 3px 8px rgba(249,115,22,.35);}'
  +'#edqQS .seg .tk{position:absolute;top:7px;right:8px;width:20px;height:20px;border-radius:50%;background:#fff;color:#2563EB;font-size:12px;font-weight:900;display:none;align-items:center;justify-content:center;}'
  +'#edqQS .seg button.on{border-color:transparent;background:linear-gradient(135deg,#2563EB,#7C3AED);box-shadow:0 8px 20px rgba(79,70,229,.35);}'
  +'#edqQS .seg button.on .nm{color:#fff;}'
  +'#edqQS .seg button.on .sb{color:#E0E7FF;}'
  +'#edqQS .seg button.on .tk{display:flex;}'
  +'#edqQS .seg button[data-v=classic].on{background:linear-gradient(135deg,#F97316,#EA580C);box-shadow:0 8px 20px rgba(234,88,12,.32);}'
  +'#edqQS .seg button[data-v=classic].on .sb{color:#FFEDD5;}'
  +'#edqQS .seg button[data-v=classic].on .tk{color:#EA580C;}'
  /* camera prompt */
  +'#edqCam{position:fixed;inset:0;z-index:100000;background:rgba(15,23,42,.6);display:flex;align-items:center;justify-content:center;padding:18px;}'
  +'#edqCam .box{background:#fff;border-radius:16px;max-width:400px;width:100%;padding:22px;text-align:center;box-shadow:0 20px 50px rgba(0,0,0,.3);}'
  +'#edqCam .ic{font-size:42px;}'
  +'#edqCam h3{margin:8px 0 6px;font-size:18px;color:#0F172A;}'
  +'#edqCam p{margin:0 0 16px;color:#475569;font-size:14px;line-height:1.5;}'
  +'#edqCam button{font:inherit;font-weight:800;font-size:15px;border:0;border-radius:10px;padding:12px 22px;background:#2563EB;color:#fff;cursor:pointer;width:100%;}'
  +'@media(max-width:640px){'
  +  'body.edq .edq-cand{display:none;}'
  /* TSSC-EDQ-FIT-V1 (2026-12-16): timer + Pause + Answered + Questions + Logout were wider than a phone, so the whole test screen slid left and cut the question. The top bar now always fits and the screen cannot slide sideways. */
  +  'body.edq #testScreen{overflow:clip;max-width:100vw;}'
  +  'body.edq #testScreen .topbar{padding:0 6px;gap:4px;min-width:0;}'
  +  'body.edq #testScreen .topbar-left{display:none;}'
  +  'body.edq #testScreen .topbar-center{flex:0 1 auto;gap:4px;min-width:0;justify-content:flex-start;}'
  +  'body.edq #testScreen .topbar-right{flex:0 1 auto;gap:4px;min-width:0;margin-left:auto;}'
  +  'body.edq #edqTop{gap:0;flex:none;}'
  +  'body.edq #testScreen .timer-wrap{padding-left:6px!important;padding-right:6px!important;}'
  +  'body.edq #testScreen .pause-btn{padding:5px 7px;font-size:11.5px;white-space:nowrap;}'
  +  'body.edq #testScreen #gridToggleBtn{padding:5px 8px;font-size:11.5px;gap:3px;}'
  +  'body.edq #testScreen .logout-btn{padding:5px 6px;font-size:10.5px;white-space:nowrap;}'
  +  'body.edq #testScreen .sec-timer-name{font-size:8px;letter-spacing:0;line-height:1.1;max-width:64px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;margin-bottom:0;}'
  +  'body.edq #testScreen .timer{font-size:16px;letter-spacing:.5px;}'
  +  'body.edq #testScreen .timer-wrap{padding-top:2px!important;padding-bottom:2px!important;gap:0!important;}'
  +  'body.edq .edq-count{padding:3px 5px;}'
  +  'body.edq #testScreen .logout-btn{padding:5px 5px;font-size:10px;}'
  +  'body.edq .edq-count .lbl{display:none;}'
  +  'body.edq .edq-count::before{content:"\\2713  ";font-weight:900;}'
  +  '.edq-count{padding:3px 7px;font-size:11px;}.edq-count b{font-size:12.5px;}'
  +  'body.edq #edqBar{gap:6px;padding:6px;}'
  +  '#edqBar button{padding:8px 10px;font-size:12.5px;}'
  +  '#edqBar .e-zoom{padding:6px 8px;}'
  +  'body.edq #edqBar{display:grid;grid-template-columns:1fr 1fr;}'
  +  '#edqBar .zt{display:none;}'
  +  '#edqBar .e-zooms{display:flex;gap:6px;grid-row:1;grid-column:1;}'
  +  '#edqBar .e-clear{grid-row:1;grid-column:2;}'
  +  '#edqBar .e-mark{grid-row:2;grid-column:1;white-space:normal;line-height:1.2;}'
  +  '#edqBar .e-save{grid-row:2;grid-column:2;margin-left:0;}'
  +'}'
  /* very small phones: the Questions button keeps only its icon */
  +'@media(max-width:350px){'
  +  'body.edq #testScreen #gridToggleBtn{font-size:0;gap:0;padding:5px 9px;}'
  +  'body.edq #testScreen #gridToggleBtn::before{content:"\\2630";font-size:15px;line-height:1.2;}'
  +'}';

  var zoom=1;
  try{ zoom=parseFloat(localStorage.getItem('tssc_examui_zoom'))||1; }catch(_){}

  function el(tag,cls,html){ var e=document.createElement(tag); if(cls) e.className=cls; if(html!=null) e.innerHTML=html; return e; }

  function toast(msg){
    try{
      var t=document.getElementById('edqToast');
      if(!t){ t=el('div'); t.id='edqToast';
        t.style.cssText='position:fixed;left:50%;bottom:90px;transform:translateX(-50%);z-index:99999;max-width:88vw;background:#0F172A;color:#fff;font-size:13.5px;font-weight:600;padding:10px 16px;border-radius:10px;box-shadow:0 6px 20px rgba(15,23,42,.25);text-align:center;pointer-events:none;transition:opacity .3s;';
        document.body.appendChild(t); }
      t.textContent=msg; t.style.opacity='1'; t.style.display='block';
      clearTimeout(t._h); t._h=setTimeout(function(){ t.style.opacity='0'; setTimeout(function(){ t.style.display='none'; },320); },2600);
    }catch(_){}
  }

  /* ───────── the choice on the instructions screen ───────── */
  function buildPick(){
    if(document.getElementById('edqPick')) return;
    var foot=document.querySelector('#instrScreen .instr-footer');
    if(!foot||!foot.parentNode) return;
    var box=el('div'); box.id='edqPick';
    box.innerHTML='<div class="t">🖥️ Choose your exam screen</div>'
      +'<label data-v="edq"><input type="radio" name="edqui" value="edq"><span><b>New SSC exam screen (Eduquity)</b>'
      +'<small>Same as the real SSC exam: question palette on the left, Save &amp; Next and Mark for Review above the options, Zoom, answered count at the top, select by tapping the circle. Pause is available.</small></span></label>'
      +'<label data-v="classic"><input type="radio" name="edqui" value="classic"><span><b>Classic TrickySSC screen</b>'
      +'<small>The usual TrickySSC layout with Pause and tap-anywhere options.</small></span></label>';
    foot.parentNode.insertBefore(box,foot);
    box.addEventListener('change',function(e){ if(e.target&&e.target.name==='edqui') setPref(e.target.value); });
    paintPick();
  }
  function buildQuickPick(){
    if(document.getElementById('edqQS')) return;
    var btns=document.getElementById('tqsBtns'); if(!btns||!btns.parentNode) return;
    var d=el('div'); d.id='edqQS';
    d.innerHTML='<div class="l">Choose your exam screen</div><div class="seg">'
      +'<button type="button" data-v="edq"><span class="tag">REAL EXAM LOOK</span><span class="tk">✓</span><span class="ic">🖥️</span><span class="nm">New SSC</span><span class="sb">Eduquity screen</span></button>'
      +'<button type="button" data-v="classic"><span class="tk">✓</span><span class="ic">✨</span><span class="nm">Classic</span><span class="sb">TrickySSC screen</span></button></div>';
    btns.parentNode.insertBefore(d,btns);
    d.addEventListener('click',function(e){ var b=e.target.closest&&e.target.closest('button'); if(b) setPref(b.getAttribute('data-v')); });
  }
  function paintPick(){
    var qs=document.getElementById('edqQS');
    if(qs) Array.prototype.forEach.call(qs.querySelectorAll('button'),function(b){ b.classList.toggle('on',b.getAttribute('data-v')===pref()); });
    var box=document.getElementById('edqPick'); if(!box) return;
    var v=pref();
    Array.prototype.forEach.call(box.querySelectorAll('label'),function(l){
      var me=l.getAttribute('data-v')===v; l.classList.toggle('on',me);
      var i=l.querySelector('input'); if(i) i.checked=me; });
  }

  /* ───────── test screen pieces ───────── */
  function buildTop(){
    if(document.getElementById('edqTop')) return;
    var right=document.querySelector('#testScreen .topbar-right'); if(!right) return;
    var top=el('div'); top.id='edqTop';
    top.innerHTML='<div class="edq-count" id="edqCount"><span class="lbl">Answered </span><b>0</b> / 0</div>'
      +'<div class="edq-cand"><div class="edq-av" id="edqAv">?</div></div>';
    right.insertBefore(top,right.firstChild);
  }
  function buildBar(){
    if(document.getElementById('edqBar')) return;
    var opts=document.getElementById('options'); if(!opts||!opts.parentNode) return;
    var bar=el('div'); bar.id='edqBar';
    bar.innerHTML='<span class="e-zooms"><button type="button" class="e-zoom" data-z="-1" title="Zoom out" aria-label="Zoom out">🔍− <span class="zt">Zoom Out</span></button>'
      +'<button type="button" class="e-zoom" data-z="1" title="Zoom in" aria-label="Zoom in">🔍+ <span class="zt">Zoom In</span></button></span>'
      +'<button type="button" class="e-mark">Mark for Review &amp; Next</button>'
      +'<button type="button" class="e-clear">Clear Response</button>'
      +'<button type="button" class="e-save">Save &amp; Next</button>';
    opts.parentNode.insertBefore(bar,opts);
    bar.addEventListener('click',function(e){
      var b=e.target.closest&&e.target.closest('button'); if(!b||b.disabled) return;
      if(b.classList.contains('e-zoom')) return doZoom(parseInt(b.getAttribute('data-z'),10));
      if(b.classList.contains('e-mark')) return markNext();
      if(b.classList.contains('e-clear')) return window.clearResponse&&window.clearResponse();
      if(b.classList.contains('e-save')) return saveNext();
    });
  }
  function moveLang(){
    var btn=document.getElementById('enToggleBtn'), row=document.querySelector('#testScreen .qNum-row');
    if(!btn||!row) return;
    if(on()){ if(btn.parentNode!==row) row.appendChild(btn); }
    else if(btn._home&&btn.parentNode!==btn._home.p){ btn._home.p.insertBefore(btn,btn._home.n); }
  }
  function rememberLangHome(){
    var btn=document.getElementById('enToggleBtn'); if(btn&&!btn._home) btn._home={p:btn.parentNode,n:btn.nextSibling};
  }

  function doZoom(d){
    var steps=[0.85,1,1.15,1.3,1.5,1.7];
    var k=steps.indexOf(zoom); if(k<0) k=1;
    k=Math.max(0,Math.min(steps.length-1,k+d)); zoom=steps[k];
    try{ localStorage.setItem('tssc_examui_zoom',String(zoom)); }catch(_){}
    applyZoom();
    toast('Zoom '+Math.round(zoom*100)+'%');
  }
  function applyZoom(){
    var q=document.querySelector('#testScreen .questionPanel .q-inner'); if(!q) return;
    q.style.zoom=on()&&zoom!==1?String(zoom):'';
  }

  /* SSC rules: Save & Next saves and takes the mark off; Mark for Review & Next marks and moves */
  function lastInSection(){ var b=B(); if(!b) return false; try{ return b.i>=b.sec().to; }catch(_){ return false; } }
  function saveNext(){
    var b=B(); if(!b) return window.nextQ&&window.nextQ();
    var i=b.i; if(b.m[i]) delete b.m[i];
    if(lastInSection()){ b.render(); toast('Last question of this section. Use the palette or Submit Section.'); return; }
    window.nextQ&&window.nextQ();
  }
  function markNext(){
    var b=B(); if(!b) return;
    var i=b.i; b.m[i]=true;
    if(lastInSection()){ b.render(); toast('Marked. This is the last question of this section.'); return; }
    window.nextQ&&window.nextQ();
  }

  /* strict selection: the radio circle only; tapping the chosen option again does not unselect */
  function wrapSelect(){
    if(window.__edqSelWrapped||typeof window.selectOpt!=='function') return;
    var orig=window.selectOpt;
    window.selectOpt=function(o){
      var b=B();
      if(on()&&b&&b.a[b.i]===o) return;   /* use Clear Response to remove an answer */
      return orig.apply(this,arguments);
    };
    window.__edqSelWrapped=true;
  }
  var hinted=false;
  function guardOptions(){
    var opts=document.getElementById('options'); if(!opts||opts._edq) return;
    opts._edq=true;
    opts.addEventListener('click',function(e){
      if(!on()) return;
      var opt=e.target.closest&&e.target.closest('.option'); if(!opt) return;
      if(e.target.closest('.edq-radio')) return;   /* the circle: let the option's own onclick run */
      e.stopPropagation(); e.preventDefault();
      if(!hinted){ hinted=true; toast('Tap the circle to choose an option'); }
    },true);
  }
  function addRadios(){
    var opts=document.getElementById('options'); if(!opts) return;
    Array.prototype.forEach.call(opts.querySelectorAll('.option'),function(o){
      if(!o.querySelector('.edq-radio')){ var r=el('span','edq-radio'); r.setAttribute('role','radio'); r.setAttribute('aria-label','Choose this option'); o.insertBefore(r,o.firstChild); }
      var r2=o.querySelector('.edq-radio'); if(r2) r2.setAttribute('aria-checked',o.classList.contains('selected')?'true':'false');
    });
  }

  /* after every render (called from the page's updateProgress) */
  function after(){
    try{
      document.body.classList.toggle('edq',on());
      if(!on()) { applyZoom(); moveLang(); return; }
      var b=B(); if(!b) return;
      var qs=b.q||[], a=b.a||{}, m=b.m||{};
      var n=0; for(var k in a) if(Object.prototype.hasOwnProperty.call(a,k)&&a[k]!==undefined) n++;
      var c=document.getElementById('edqCount'); if(c) c.innerHTML='<span class="lbl">Answered </span><b>'+n+'</b> / '+qs.length;
      var nm=(document.getElementById('userName')||{}).textContent||'';
      var av=document.getElementById('edqAv');
      if(av){ var ini=nm.trim().split(/\s+/).filter(Boolean).slice(0,2).map(function(w){return w[0];}).join('').toUpperCase(); av.textContent=ini||'👤'; av.title=nm||'Candidate'; }
      /* the Clear Response button is only live when there is an answer */
      var cl=document.querySelector('#edqBar .e-clear'); if(cl) cl.disabled=(a[b.i]===undefined);
      addRadios(); moveLang(); applyZoom(); paintLegend(b);
    }catch(_){}
  }
  function paintLegend(b){
    var s; try{ s=b.sec(); }catch(_){ s={from:0,to:(b.q||[]).length-1}; }
    var c={an:0,na:0,nv:0,mk:0,am:0};
    for(var i=s.from;i<=s.to;i++){
      var ans=b.a[i]!==undefined, mk=!!b.m[i];
      if(mk) c[ans?'am':'mk']++; else if(ans) c.an++; else if(b.seen(i)||i===b.i) c.na++; else c.nv++;
    }
    var row=function(st,l,v,dot){ return '<div class="legend-item"><div class="legend-dot" style="'+st+(dot?'position:relative;':'')+'">'
      +(dot?'<span style="position:absolute;top:1px;right:1px;width:5px;height:5px;border-radius:50%;background:#22C55E;box-shadow:0 0 0 1px #fff;"></span>':'')
      +'</div>'+l+'<b style="margin-left:auto;color:#0F172A;">'+v+'</b></div>'; };
    var html=row('background:#16A34A;','Answered',c.an)
      +row('background:#EF4444;','Not Answered',c.na)
      +row('background:#fff;border:1.5px solid #CBD5E1;','Not Visited',c.nv)
      +row('background:#7C3AED;','Marked for Review',c.mk)
      +row('background:#7C3AED;','Answered &amp; Marked for Review (will be evaluated)',c.am,true);
    Array.prototype.forEach.call(document.querySelectorAll('#testScreen .legend, #sidebarDrawer .legend'),function(l){ l.innerHTML=html; });
  }

  /* camera prompt at the start, like the real exam (nothing is recorded) */
  function wrapBegin(){
    if(window.__edqBeginWrapped||typeof window.beginTest!=='function') return;
    var orig=window.beginTest, asked=false;
    window.beginTest=function(){
      var self=this, args=arguments;
      if(!on()||asked||window.__tdlPass){ return orig.apply(self,args); }
      asked=true;
      var w=el('div'); w.id='edqCam';
      w.innerHTML='<div class="box"><div class="ic">📷</div><h3>Camera access</h3>'
        +'<p>In the real SSC exam, the screen asks for camera access before the paper starts. '
        +'This is a practice screen only. TrickySSC does not turn on or record your camera.</p>'
        +'<button type="button">Continue to the test</button></div>';
      document.body.appendChild(w);
      w.querySelector('button').addEventListener('click',function(){ w.remove(); orig.apply(self,args); });
    };
    window.__edqBeginWrapped=true;
  }

  function apply(){
    paintPick();
    document.body.classList.toggle('edq',on());
    if(window.__tsscEdq) try{ window.__tsscEdq.render(); }catch(_){ after(); } else after();
  }

  function init(){
    if(!document.getElementById('testScreen')) return;
    var st=el('style'); st.id='edqCss'; st.textContent=css; document.head.appendChild(st);
    rememberLangHome();
    buildPick(); buildQuickPick(); paintPick(); buildTop(); buildBar(); guardOptions();
    window.__tsscEdqAfter=after;
    var tries=0;
    (function hook(){ wrapSelect(); wrapBegin(); if((!window.__edqSelWrapped||!window.__edqBeginWrapped)&&tries++<100) setTimeout(hook,100); })();
    document.body.classList.toggle('edq',on());
  }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();
