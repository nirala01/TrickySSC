# Shared builder for the SI law sheets made on 21 Dec 2026 (BNS 1-3, Human Rights, Police and PIL).
# Same look as si_criminal_laws.py: Part 1 full coverage, Part 2 asked and likely, then a trick and a trap.
# Cells are 'EN|HI' (a cell without '|' is the same in both); the last item of a row is its tag:
# '' = not asked, '*' = likely, or PYQ refs like '12 Nov S2 Q125,C 8 Jun S1 Q24'.
import core
from core import *
_CSS='thead{break-after:avoid}tr{break-inside:avoid}tbody tr:first-child{break-before:avoid}.tight th,.tight td{padding:2px 6px!important}'
_CSS+="\n.tg.l{background:#ece4fb;color:#5b2ca0}.part{background:#1F2A44;color:#fff;font-weight:700;font-size:12pt;padding:5px 11px;border-radius:7px;margin:12px 0 4px;border-left:7px solid #F26B1D;break-after:avoid}"
_CSS+="\n.wp table{table-layout:fixed;width:100%}.wp th:nth-child(1){width:11%}.wp th:nth-child(2){width:38%}.wp th:nth-child(3){width:37%}.wp th:nth-child(4){width:14%}.wp td,.wp th{white-space:normal!important;word-wrap:break-word}"
_CSS+="\n.cv table{table-layout:fixed;width:100%}.cv th:nth-child(1){width:12%}.cv th:nth-child(2){width:12%}.cv th:nth-child(3){width:62%}.cv th:nth-child(4){width:14%}.cv td,.cv th{white-space:normal!important;word-wrap:break-word}"
_CSS+="\n.qa table{table-layout:fixed;width:100%}.qa th:nth-child(1){width:48%}.qa th:nth-child(2){width:38%}.qa th:nth-child(3){width:14%}.qa td,.qa th{white-space:normal!important;word-wrap:break-word}"
_CSS+="\n.w3 table{table-layout:fixed;width:100%}.w3 th:nth-child(1){width:16%}.w3 th:nth-child(2){width:70%}.w3 th:nth-child(3){width:14%}.w3 td,.w3 th{white-space:normal!important;word-wrap:break-word}"
_CSS+="\nh3{font-size:10.5pt;color:#1F2A44;margin:6px 0 3px;break-after:avoid}"
_t=core.tag
def tag(r,l,c=''):
    if r=='*': return '<span class="tg l">'+('Likely' if l=='en' else 'संभावित')+'</span>'
    return _t(r,l,c)
HEADS={'pt':'Point|बिंदु','rem':'Remember|याद रखें','q':'Asked about|क्या पूछा','a':'Answer|उत्तर'}
def build(S,l):
    """S: dict with title, sub, line, how (EN|HI html), parts1 [(h3, rows, head keys or labels, css class)], asked [(h3, rows)], trick, trap, constable(bool)."""
    i=0 if l=='en' else 1
    s=lambda x:x.split('|')[i] if '|' in x else x
    L=(lambda a,b:a) if l=='en' else (lambda a,b:b)
    ask=L('Asked in','कब पूछा')
    def tb(rows,head):
        h=[s(HEADS.get(x,x)) for x in head]+[ask]
        return T(h,[[s(c) for c in r[:-1]]+[tag(r[-1],l,s(r[0])+' '+s(r[-2])[:50])] for r in rows])
    Pt=lambda a:'<div class="part">'+s(a)+'</div>'
    h3=lambda a:'<h3>'+s(a)+'</h3>'
    b=legend(l,True) if (l=='hi' and S.get('constable')) else legend(l)
    b+=lib.box('key',L('How to read this sheet','यह शीट कैसे पढ़ें'),s(S['how']))
    b+=Pt('Part 1: Full coverage|भाग 1: पूरा अध्याय')
    for n,(h,rows,head,cls) in enumerate(S['parts1'],1):
        t=tb(rows,head)
        b+=h3(f'{n}. '+s(h))
        b+=(f'<div class="{cls}">{t}</div>' if cls else t)
    b+=Pt('Part 2: Asked and likely|भाग 2: पूछे गए और संभावित')
    for k,(h,rows) in enumerate(S['asked']):
        b+=h3('ABCDEFG'[k]+'. '+s(h))+'<div class="qa">'+tb(rows,['q','a'])+'</div>'
    b+=lib.box('trick',s(S['trick'][0]),s(S['trick'][1]))
    b+=lib.box('trap',s(S['trap'][0]),s(S['trap'][1]))
    return page(s(S['title']),L('Full topic first, then the asked and likely rows','पहले पूरा विषय, फिर पूछे गए और संभावित'),s(S['line']),b,l,tight=True)
def make(S,name):
    if '.tg.l{' not in core.CSS: core.CSS+=_CSS   # build_web.py resets core.CSS after each sheet
    for l in('en','hi'): core.pdf(name+'-'+l.upper(),build(S,l))
