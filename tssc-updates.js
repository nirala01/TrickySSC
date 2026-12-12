/* ============================================================================
   tssc-updates.js — TSSC-UPDATES-V1 (2026-12-12)
   Fills the home page "SSC, Railway & UP Police exam updates" box from /exam-updates.json.
   - Each row's tag and text are worked out from today's date (IST) and the row's phases,
     so "Exam on now", "Form closed", "Held" switch by themselves on their dates.
   - Rows past their hideAfter date disappear.
   - The rows already written in index.html are the fallback (and what search engines read);
     this script only replaces them when the JSON loads.
   To change what students see: edit exam-updates.json only.
   ========================================================================== */
(function () {
  'use strict';
  var STATUS = {
    upcoming: ['Upcoming',    '#E0E7FF', '#3730A3'],
    soon:     ['Exam soon',   '#FEF3C7', '#92400E'],
    live:     ['Exam on now', '#DCFCE7', '#166534'],
    form:     ['Form open',   '#DCFCE7', '#166534'],
    closed:   ['Form closed', '#F1F5F9', '#334155'],
    awaited:  ['Awaited',     '#FFEDD5', '#9A3412'],
    held:     ['Held',        '#F1F5F9', '#334155'],
    key:      ['Answer key',  '#EDE9FE', '#5B21B6'],
    result:   ['Result',      '#DCFCE7', '#166534']
  };
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function todayIST() { return new Date(Date.now() + 19800000).toISOString().slice(0, 10); }
  function fmt(d) { var p = String(d || '').split('-'); return p.length === 3 ? (+p[2]) + ' ' + MON[+p[1] - 1] + ' ' + p[0] : ''; }
  function pick(it, day) {
    if (it.phases && it.phases.length) {
      for (var i = 0; i < it.phases.length; i++) {
        var ph = it.phases[i];
        if ((!ph.from || day >= ph.from) && (!ph.to || day <= ph.to)) return ph;
      }
      return it.phases[it.phases.length - 1];
    }
    return { status: it.status, text: it.text };
  }
  function row(it, day) {
    var ph = pick(it, day), st = STATUS[ph.status] || STATUS.awaited;
    var li = document.createElement('li');
    var a = document.createElement('a');
    a.className = 'up-row'; a.href = it.href || '#';
    if (/^https?:/.test(a.getAttribute('href')) && a.getAttribute('href').indexOf('trickyssc.com') < 0) { a.target = '_blank'; a.rel = 'noopener'; }
    var s = document.createElement('span'), b = document.createElement('b'), sm = document.createElement('small');
    b.textContent = it.title; sm.textContent = ph.text || '';
    s.appendChild(b); s.appendChild(sm);
    var tag = document.createElement('span');
    tag.className = 'th-tag'; tag.textContent = st[0];
    tag.style.background = st[1]; tag.style.color = st[2];
    a.appendChild(s); a.appendChild(tag); li.appendChild(a);
    return li;
  }
  function paint(data) {
    var box = document.getElementById('h-updates'); if (!box || !data || !data.items) return;
    var day = todayIST(), lists = {}, any = {};
    var uls = box.querySelectorAll('ul.up-list[data-cat]');
    for (var i = 0; i < uls.length; i++) lists[uls[i].getAttribute('data-cat')] = document.createDocumentFragment();
    data.items.forEach(function (it) {
      if (!it || !lists[it.cat] || (it.hideAfter && day > it.hideAfter)) return;
      lists[it.cat].appendChild(row(it, day)); any[it.cat] = 1;
    });
    for (var j = 0; j < uls.length; j++) {
      var c = uls[j].getAttribute('data-cat');
      if (!any[c]) continue;                       // nothing in the JSON for this tab: keep the page's own rows
      uls[j].innerHTML = ''; uls[j].appendChild(lists[c]);
    }
    var up = document.getElementById('h-updated');
    if (up && data.updated) up.textContent = 'Updated ' + fmt(data.updated);
  }
  function load() {
    var url = '/exam-updates.json?h=' + Math.floor(Date.now() / 36e5);   // fresh every hour
    try {
      fetch(url, { cache: 'no-cache' }).then(function (r) { return r.ok ? r.json() : null; }).then(paint).catch(function () {});
    } catch (e) {}
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', load); else load();
})();
