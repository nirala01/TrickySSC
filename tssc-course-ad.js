/* tssc-course-ad.js — TSSC-COURSEAD-V1 (2026-12-24)
   The matching mock series, advertised on the typing pages (typing-test.html and the three exam typing pages).
   <div data-cad="cgl|chsl|ntpc"></div>  or  tsscCourseAd.fill(root) after adding such a div.
   - Price comes from config/pricing (tssc-pricing.js); if it cannot be read, no price is shown.
   - A student who already holds that series is never sold it again: the box just opens their mocks.
   - Any error leaves the plain box. Nothing here can affect a typing test. */
(function(){
  'use strict';
  var H='https://trickyssc.com/',S={
    cgl:{key:'ssc-cgl-mocks',c:'#C2410C',tag:'SSC CGL Tier 2 mock tests',h:'The typing test only qualifies. Your Tier 2 marks decide the rank.',p:'100 full SSC CGL Tier 2 mocks with the 2026 section timing, in Hindi and English.',free:'Mock 1 to 4 are free.',url:'ssc-cgl-tier-2-mock-test.html',b:'Take a free Tier 2 mock',x:[['ssc-cgl-tier-2-pyq.html','Tier 2 previous papers, free']]},
    chsl:{key:'ssc-chsl-mocks',c:'#4338CA',tag:'SSC CHSL Tier 2 mock tests',h:'The typing test only qualifies. Your Tier 2 marks decide the merit.',p:'40 full SSC CHSL Tier 2 mocks, 10 of them refresher mocks with the latest current affairs, in Hindi and English.',free:'Mock 1 and 2 are free.',url:'ssc-chsl-tier-2-mock-test.html',b:'Take a free Tier 2 mock',x:[['ssc-chsl-pyq.html','SSC CHSL previous papers, free']]},
    ntpc:{key:'rrb-ntpc-mocks',c:'#1D4ED8',tag:'RRB NTPC mock tests',h:'For RRB NTPC, clear the CBT first. Typing comes after joining.',p:'110 full RRB NTPC mocks: 60 CBT 1 and 50 CBT 2, in Hindi and English.',free:'Mock 1 to 3 are free.',url:'rrb-ntpc-mock-test.html',b:'Take a free NTPC mock',x:[['rrb-ntpc-ug-mock-test.html','12th level: NTPC UG mocks'],['rrb-ntpc-pyq.html','NTPC previous papers, free']]}
  };
  var CSS='.cad{display:flex;flex-wrap:wrap;align-items:center;gap:14px 24px;background:#fff;border:1px solid #E2E8F0;border-left:6px solid var(--cad);border-radius:14px;padding:18px 22px;margin:0;font-family:Hind,system-ui,sans-serif;color:#1A202C;text-align:left}.cad-t{flex:1 1 320px;min-width:0}.cad small{display:block;font-size:13.5px;font-weight:600;color:var(--cad)}.cad b.cad-h{display:block;font:700 20px/1.3 "Baloo 2",Hind,sans-serif;margin:2px 0 4px}.cad p{margin:0;font-size:15.5px;line-height:1.5;color:#475569}.cad p b{color:#1A202C}.cad-b{display:flex;flex-direction:column;gap:9px;align-items:stretch;flex:0 1 auto}.cad-b a{font-size:15px;font-weight:600;color:var(--cad);text-align:center;text-decoration:none;padding:3px 4px}.cad-b a:hover{text-decoration:underline}.cad-b a.cad-p{background:var(--cad);color:#fff;border-radius:10px;padding:12px 20px;white-space:nowrap}.cad-b a.cad-p:hover{filter:brightness(.92);text-decoration:none}.cad a:focus-visible{outline:3px solid #1D4ED8;outline-offset:2px}.cads{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}.cads .cad{height:100%;align-content:space-between;border-left:1px solid #E2E8F0;border-top:5px solid var(--cad)}.cads .cad-b{flex:1 1 100%}@media(max-width:560px){.cad{padding:16px}.cad-b{flex:1 1 100%}}@media print{.cad{display:none!important}}';
  var state={own:null,price:{}};
  function css(){if(document.getElementById('cadCss'))return;var s=document.createElement('style');s.id='cadCss';s.textContent=CSS;document.head.appendChild(s)}
  function box(k){
    var a=S[k],own=state.own&&state.own[a.key],pr=state.price[a.key];
    return '<aside class="cad" style="--cad:'+a.c+'" aria-label="'+a.tag+'"><div class="cad-t"><small>'+(own?'Your pass is active':a.tag)+'</small><b class="cad-h">'+a.h+'</b><p>'+a.p+(own?'':' <b>'+a.free+(pr?' The full series is \u20B9'+pr.price+(pr.days>=360&&pr.days<=370?' for a year.':'.'):'')+'</b>')+'</p></div><div class="cad-b"><a class="cad-p" data-cadk="'+k+'" href="'+H+a.url+'">'+(own?'Open my mocks':a.b)+'</a>'+a.x.map(function(x){return '<a data-cadk="'+k+'" href="'+H+x[0]+'">'+x[1]+'</a>'}).join('')+'</div></aside>';
  }
  function fill(root){css();[].forEach.call((root||document).querySelectorAll('[data-cad]'),function(e){if(S[e.dataset.cad])e.innerHTML=box(e.dataset.cad)});more()}
  /* price and passes: once per page, only when a box is on it */
  var asked=false;
  function more(){
    if(asked||!document.querySelector('[data-cad] .cad'))return;asked=true;
    var redraw=function(){[].forEach.call(document.querySelectorAll('[data-cad]'),function(e){if(S[e.dataset.cad]&&!e.contains(document.activeElement))e.innerHTML=box(e.dataset.cad)})};
    script('/tssc-pricing.js',function(){return window.TSSC_PRICING}).then(function(){return window.TSSC_PRICING.load()}).then(function(cat){
      if(cat.fallback)return;for(var k in S){var p=(cat.products||[]).filter(function(p){return p.live!==false&&!/^p-upgrade-/.test(p.id)&&p.grants.filter(function(g){return g!=='ssc-cgl-dashboard'}).join()===S[k].key&&p.price>0})[0];if(p)state.price[S[k].key]={price:p.price,days:p.durationDays}}redraw()}).catch(function(){});
    passes().then(function(m){if(m){state.own=m;redraw()}}).catch(function(){});
  }
  function script(src,has){return new Promise(function(ok,no){if(has())return ok();var s=document.createElement('script');s.src=src;s.onload=function(){ok()};s.onerror=no;document.head.appendChild(s)})}
  /* same reading and same session cache as the mock pages (tssc_ent_v2_<uid>) */
  function live(g){if(!g||g.active!==true)return false;var e=g.expiresAt;if(!e)return true;var t=e.toDate?e.toDate().getTime():e.seconds?e.seconds*1000:Date.parse(e);return !isFinite(t)||t>Date.now()}
  function passes(){
    var u;try{u=JSON.parse(localStorage.getItem('tssc_user')||'null')}catch(e){}if(!u||!u.uid)return Promise.resolve(null);
    var K='tssc_ent_v2_'+u.uid;try{var o=JSON.parse(sessionStorage.getItem(K)||'null');if(o&&o.m&&Date.now()-(o.ts||0)<3e5)return Promise.resolve(o.m)}catch(e){}
    var F='https://www.gstatic.com/firebasejs/10.7.1/firebase-';
    return Promise.all([import(F+'app.js'),import(F+'auth.js'),import(F+'firestore.js'),script('/tssc-pricing.js',function(){return window.TSSC_SERIES_ALL})]).then(function(x){
      var app=x[0].getApps().length?x[0].getApps()[0]:x[0].initializeApp({apiKey:"AIzaSyC4kjEYEZ6Zit9su9V5xpUhMd7vLhE90zA",authDomain:"trickyssc-17bb3.firebaseapp.com",projectId:"trickyssc-17bb3",storageBucket:"trickyssc-17bb3.firebasestorage.app",messagingSenderId:"450627057220",appId:"1:450627057220:web:366267bf437d94f20c6e11"});
      return new Promise(function(ok,no){var off=x[1].onAuthStateChanged(x[1].getAuth(app),function(f){setTimeout(function(){off()},0);if(!f)return ok(null);x[2].getDoc(x[2].doc(x[2].getFirestore(app),'entitlements',f.uid)).then(function(sn){
        var d=sn.exists()?sn.data()||{}:{},mods=d.modules||{},all=live(d.allAccess)||live(mods['all-mocks']),m={};(window.TSSC_SERIES_ALL||[]).forEach(function(k){m[k]=all||live(mods[k])});
        try{sessionStorage.setItem('tssc_ent_v2_'+f.uid,JSON.stringify({ts:Date.now(),m:m}))}catch(e){}ok(m)},no)})})});
  }
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-cadk]');if(a)try{gtag('event','course_ad_click',{course:a.dataset.cadk,to:a.getAttribute('href')})}catch(x){}});
  window.tsscCourseAd={fill:fill};
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){fill()});else fill();
})();
