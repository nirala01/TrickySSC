# solution templates: each returns (computed answer, lines); compiler checks the answer against the key
from fractions import Fraction as F
from math import gcd,lcm,isqrt
import datetime
TM={}
def t(f): TM[f.__name__]=f; return f
def n(x):
    x=F(x); 
    if x.denominator==1: return str(x.numerator)
    s=f'{float(x):.4f}'.rstrip('0').rstrip('.'); return s
def fr(x): x=F(x); return str(x.numerator) if x.denominator==1 else r'\frac{%d}{%d}'%(x.numerator,x.denominator)
def mix(x): x=F(x); w=x.numerator//x.denominator; r=x-w; return n(x) if r==0 else f'{w}({r.numerator}/{r.denominator})'
def mixl(x): x=F(x); w=x.numerator//x.denominator; r=x-w; return str(w) if r==0 else r'%d\frac{%d}{%d}'%(w,r.numerator,r.denominator)
@t
def avgq(a,b,c):
    a,b,c=map(F,(a,b,c)); q=2*b+2*c-3*a
    return q,[f'g Total of P, Q, R $= 3 \\times {n(a)} = {n(3*a)}$ kg ¦ P, Q, R का कुल भार $= 3 \\times {n(a)} = {n(3*a)}$ kg',f'c P + Q $= 2 \\times {n(b)} = {n(2*b)}$; Q + R $= 2 \\times {n(c)} = {n(2*c)}$',f'd (P + Q) + (Q + R) has Q twice: ${n(2*b)} + {n(2*c)} = {n(2*b+2*c)}$ ¦ (P + Q) + (Q + R) में Q दो बार है: ${n(2*b)} + {n(2*c)} = {n(2*b+2*c)}$',f'a Q $= {n(2*b+2*c)} - {n(3*a)} = {n(q)}$ kg','T Q = (sum of the two pair totals) − (total of all three). ¦ Q = (दोनों जोड़ों का योग) − (तीनों का योग)।']
@t
def gpsum(a,r,k):
    a,r=F(a),F(r);k=int(k); s=a*(r**k-1)/(r-1)
    return s,[f'g $a = {n(a)},\\ r = {n(r)},\\ n = {k}$','f $S_n = \\frac{a(r^n - 1)}{r - 1}$',f'c $S_{{{k}}} = \\frac{{{n(a)}({n(r)}^{{{k}}} - 1)}}{{{n(r-1)}}} = \\frac{{{n(a)} \\times {n(r**k-1)}}}{{{n(r-1)}}} = {n(s)}$','k $'+' + '.join(n(a*r**i) for i in range(k))+f' = {n(s)}$ ✓','T For a few terms, just write them and add. ¦ कम पद हों तो पद लिखकर सीधे जोड़ लें।']
@t
def gpterm(a,r,k):
    a,r=F(a),F(r);k=int(k);s=a*r**(k-1)
    return s,[f'g $a = {n(a)},\\ r = {fr(r)},\\ n = {k}$','f $T_n = a r^{n-1}$',f'c $T_{{{k}}} = {n(a)} \\times \\left({fr(r)}\\right)^{{{k-1}}} = {n(s)}$','k $'+',\\ '.join(n(a*r**i) for i in range(k))+'$ ✓',f'T Multiply by ${fr(r)}$ again and again till the {k}th term. ¦ {k}वें पद तक ${fr(r)}$ से गुणा करते जाएँ।']
@t
def cisi(P,d):
    P,d=F(P),F(d); r2=d/P*10000; r=isqrt(int(r2))
    return r,[f'g $P = {n(P)}$, CI − SI (2 years) $= {n(d)}$ ¦ $P = {n(P)}$, 2 वर्ष का CI − SI $= {n(d)}$','f $\\text{CI} - \\text{SI} = P\\left(\\frac{R}{100}\\right)^2$',f'c $\\left(\\frac{{R}}{{100}}\\right)^2 = \\frac{{{n(d)}}}{{{n(P)}}} = \\frac{{{n(r2)}}}{{10000}}$',f'a $R = {r}\\%$',f'T In 2 years the difference is R% of R% of P: {r}% of {r}% of ₹{n(P)} = ₹{n(d)}. ¦ 2 वर्ष में अंतर = P का R% का R%: ₹{n(P)} का {r}% का {r}% = ₹{n(d)}।']
@t
def cisiP(d,r):
    d,r=F(d),F(r);P=d*10000/r**2
    return P,[f'g CI − SI (2 years) $= {n(d)}$, $R = {n(r)}\\%$ ¦ 2 वर्ष का CI − SI $= {n(d)}$, $R = {n(r)}\\%$','f $\\text{CI} - \\text{SI} = P\\left(\\frac{R}{100}\\right)^2$',f'c ${n(d)} = P \\times \\frac{{{n(r*r)}}}{{10000}}$',f'a $P = \\frac{{{n(d)} \\times 10000}}{{{n(r*r)}}} = {n(P)}$',f'T Difference = {n(r*r/100)}% of P for rate {n(r)}%. ¦ दर {n(r)}% पर अंतर = P का {n(r*r/100)}%।']
@t
def hemi(r,pi='3.14'):
    r,pi_=F(r),F(pi); a=3*pi_*r*r
    return a,[f'g $r = {n(r)}$ cm, $\\pi = {pi}$','f Total surface area $= 3\\pi r^2$ ¦ कुल पृष्ठीय क्षेत्रफल $= 3\\pi r^2$',f'c $r^2 = {n(r*r)}$',f'a $3 \\times {pi} \\times {n(r*r)} = {n(a)}$ cm²',f'T $3\\pi = {n(3*pi_)}$; multiply by $r^2$ and match the last digits. ¦ $3\\pi = {n(3*pi_)}$; इसे $r^2$ से गुणा करें और अंतिम अंक मिलाएँ।']
@t
def sphere(r,pi='3.14'):
    r=F(r);p=F(pi);a=4*p*r*r; ps='\\frac{22}{7}' if '/' in pi else pi
    return a,[f'g $r = {n(r)}$ cm, $\\pi = {ps}$','f Surface area of a sphere $= 4\\pi r^2$ ¦ गोले का पृष्ठीय क्षेत्रफल $= 4\\pi r^2$',f'c $r^2 = {n(r*r)}$',f'a $4 \\times {ps} \\times {n(r*r)} = {n(a)}$ cm²',f'T $4\\pi r^2 = \\pi(2r)^2$: use the diameter {n(2*r)}. ¦ $4\\pi r^2 = \\pi(2r)^2$: व्यास {n(2*r)} लेकर करें।']
@t
def cp(sp,p):
    sp,p=F(sp),F(p);c=sp*100/(100+p); w=('profit','लाभ') if p>0 else ('loss','हानि'); q=abs(p)
    return c,[f'g SP $= {n(sp)}$, {w[0]} $= {n(q)}\\%$ ¦ विक्रय मूल्य $= {n(sp)}$, {w[1]} $= {n(q)}\\%$',f'n SP is ${n(100+p)}\\%$ of CP ¦ विक्रय मूल्य, क्रय मूल्य का ${n(100+p)}\\%$ है',f'c CP $= {n(sp)} \\times \\frac{{100}}{{{n(100+p)}}} = {n(c)}$ ¦ क्रय मूल्य $= {n(sp)} \\times \\frac{{100}}{{{n(100+p)}}} = {n(c)}$',f'k ${n(c)} \\times {n((100+p)/100)} = {n(sp)}$ ✓',f'T Divide SP by {n((100+p)/100)}. ¦ विक्रय मूल्य को {n((100+p)/100)} से भाग दें।']
@t
def bridge(t1,b,t2):
    t1,b,t2=map(F,(t1,b,t2));v=b/(t1-t2);L=v*t2
    return L,[f'g Bridge of {n(b)} m: {n(t1)} s; a man: {n(t2)} s ¦ {n(b)} m का पुल: {n(t1)} s; आदमी: {n(t2)} s',f'n The extra ${n(t1)} - {n(t2)} = {n(t1-t2)}$ s is used for the {n(b)} m bridge ¦ अतिरिक्त ${n(t1)} - {n(t2)} = {n(t1-t2)}$ s केवल {n(b)} m पुल के लिए लगे',f'c Speed $= \\frac{{{n(b)}}}{{{n(t1-t2)}}} = {n(v)}$ m/s ¦ चाल $= \\frac{{{n(b)}}}{{{n(t1-t2)}}} = {n(v)}$ m/s',f'a Length $= {n(v)} \\times {n(t2)} = {n(L)}$ m ¦ लंबाई $= {n(v)} \\times {n(t2)} = {n(L)}$ m','T Speed = bridge ÷ time difference. ¦ चाल = पुल ÷ समय का अंतर।']
@t
def work(*d):
    d=[F(x) for x in d];L=lcm(*[int(x) for x in d]);e=[L/x for x in d];s=F(L)/sum(e); nm='ABC'
    return mix(s),[f'g Take total work = LCM $= {L}$ units ¦ कुल कार्य = LCM $= {L}$ इकाई मानें','c One day work: ¦ एक दिन का कार्य:'.split(' ¦ ')[0]+' '+', '.join(f'{nm[i]} $= {n(x)}$' for i,x in enumerate(e))+' ¦ एक दिन का कार्य: '+', '.join(f'{nm[i]} $= {n(x)}$' for i,x in enumerate(e)),'d Together $= '+' + '.join(n(x) for x in e)+f' = {n(sum(e))}$ units a day ¦ साथ में $= '+' + '.join(n(x) for x in e)+f' = {n(sum(e))}$ इकाई प्रतिदिन',f'a $\\frac{{{L}}}{{{n(sum(e))}}} = {mixl(s)}$ days ¦ $\\frac{{{L}}}{{{n(sum(e))}}} = {mixl(s)}$ दिन','T Total work = LCM, then divide by the sum of daily work. ¦ कुल कार्य = LCM, फिर दैनिक कार्य के योग से भाग दें।']
@t
def cyc3(a,b,c):
    a,b,c=map(int,(a,b,c));L=lcm(a,b,c);A,B,C=L//a,L//b,L//c;S=[A,B+C,A+C];T=sum(S);k=L//T;R=L-k*T;d=3*k;l=[]
    r=R;i=0
    while r>S[i]: r-=S[i];d+=1;i+=1
    x=d+F(r,S[i]) if r else F(d)
    return mix(x),[f'g Total work = LCM $= {L}$ units; A $= {A}$, B $= {B}$, C $= {C}$ a day ¦ कुल कार्य = LCM $= {L}$ इकाई; प्रतिदिन A $= {A}$, B $= {B}$, C $= {C}$',f'n 3 days: A $= {S[0]}$, B + C $= {S[1]}$, A + C $= {S[2]}$; total $= {T}$ units ¦ 3 दिन: A $= {S[0]}$, B + C $= {S[1]}$, A + C $= {S[2]}$; कुल $= {T}$ इकाई',f'c {k} rounds $= {3*k}$ days: ${k} \\times {T} = {k*T}$ units; left $= {R}$ ¦ {k} चक्र $= {3*k}$ दिन: ${k} \\times {T} = {k*T}$ इकाई; शेष $= {R}$']+([f'd Next day A does {S[0]}; left $= {R-S[0]}$ ¦ अगले दिन A {S[0]} करता है; शेष $= {R-S[0]}$'] if i else [])+[f'a Last part takes $\\frac{{{r}}}{{{S[i]}}}$ day: total ${mixl(x)}$ days ¦ अंतिम भाग में $\\frac{{{r}}}{{{S[i]}}}$ दिन: कुल ${mixl(x)}$ दिन',f'T Find the work of one 3-day round, then divide {L} by {T}. ¦ 3 दिन के एक चक्र का कार्य निकालें, फिर {L} को {T} से भाग दें।']
@t
def ratio3(a,b,c,d):
    a,b,c,d=map(int,(a,b,c,d));u=3*c-a-b;k=F(d,u);x=(c-a)*k
    return x,[f'g Numbers: ${a}x,\\ {b}x,\\ {c}x$ ¦ संख्याएँ: ${a}x,\\ {b}x,\\ {c}x$',f'c $3 \\times {c}x - ({a}x + {b}x) = {3*c}x - {a+b}x = {u}x$',f'd ${u}x = {d} \\Rightarrow x = {n(k)}$',f'a ${c}x - {a}x = {c-a} \\times {n(k)} = {n(x)}$',f'T {u} parts = {d}, so 1 part = {n(k)} and {c-a} parts = {n(x)}. ¦ {u} भाग = {d}, अतः 1 भाग = {n(k)} और {c-a} भाग = {n(x)}।']
@t
def lossgain(s2,p,s1,m='gain'):
    # gain mode: profit at s2 is p% more than loss at s1 ; loss mode: loss at s1 = p% of gain at s2
    s2,p,s1=F(s2),F(p),F(s1);k=(100+p)/100 if m=='gain' else 100/p
    if m=='gain':
        C=(s2+k*s1)/(1+k); L=[f'g Let CP $= x$. Profit $= {n(s2)} - x$, loss $= x - {n(s1)}$ ¦ माना क्रय मूल्य $= x$। लाभ $= {n(s2)} - x$, हानि $= x - {n(s1)}$',f'p ${n(s2)} - x = {n(k)}(x - {n(s1)})$',f'e ${n(1+k)}x = {n(s2)} + {n(k*s1)} = {n(s2+k*s1)}$']
        a=n(1+k)
    else:
        q=p/100; C=(s1+q*s2)/(1+q); L=[f'g Let CP $= x$. Loss $= x - {n(s1)}$, gain $= {n(s2)} - x$ ¦ माना क्रय मूल्य $= x$। हानि $= x - {n(s1)}$, लाभ $= {n(s2)} - x$',f'p $x - {n(s1)} = {n(q)}({n(s2)} - x)$',f'e ${n(1+q)}x = {n(s1)} + {n(q*s2)} = {n(s1+q*s2)}$']; a=n(1+q)
    return C,L+[f'a $x = {n(C)}$',f'k Profit $= {n(s2-C)}$, loss $= {n(C-s1)}$ ✓ ¦ लाभ $= {n(s2-C)}$, हानि $= {n(C-s1)}$ ✓','T Put each option as CP and compare the profit with the loss. ¦ हर विकल्प को क्रय मूल्य मानकर लाभ और हानि की तुलना करें।']
@t
def mkdn(m,d):
    m,d=F(m),F(d);r=(100+m)*(100-d)/100-100; w=('Profit','लाभ') if r>0 else ('Loss','हानि')
    return abs(r),['g Let CP $= 100$ ¦ माना क्रय मूल्य $= 100$',f'c Marked price $= 100 + {n(m)} = {n(100+m)}$ ¦ अंकित मूल्य $= 100 + {n(m)} = {n(100+m)}$',f'd SP $= {n(100+m)} \\times \\frac{{{n(100-d)}}}{{100}} = {n(100+r)}$ ¦ विक्रय मूल्य $= {n(100+m)} \\times \\frac{{{n(100-d)}}}{{100}} = {n(100+r)}$',f'a {w[0]} $= {n(abs(r))}\\%$ ¦ {w[1]} $= {n(abs(r))}\\%$',f'T Net change: $+{n(m)} - {n(d)} - \\frac{{{n(m)} \\times {n(d)}}}{{100}} = {n(r)}\\%$; the price in rupees is not needed. ¦ कुल परिवर्तन: $+{n(m)} - {n(d)} - \\frac{{{n(m)} \\times {n(d)}}}{{100}} = {n(r)}\\%$; रुपये की ज़रूरत नहीं।']
@t
def late(a,b,m):
    a,b,m=F(a),F(b),F(m);T=2*m/60;D=T*a*b/(b-a)
    return D,[f'g Time gap $= {n(m)} + {n(m)} = {n(2*m)}$ min $= {fr(T)}$ h ¦ समय का अंतर $= {n(m)} + {n(m)} = {n(2*m)}$ मिनट $= {fr(T)}$ घंटा',f'p $\\frac{{D}}{{{n(a)}}} - \\frac{{D}}{{{n(b)}}} = {fr(T)}$',f'c $D = {fr(T)} \\times \\frac{{{n(a)} \\times {n(b)}}}{{{n(b)} - {n(a)}}} = {n(D)}$ km',f'k $\\frac{{{n(D)}}}{{{n(a)}}} - \\frac{{{n(D)}}}{{{n(b)}}} = {n(T)}$ h ✓','T $D = \\frac{\\text{product of speeds}}{\\text{difference of speeds}} \\times \\text{time gap}$ ¦ दूरी = (चालों का गुणनफल ÷ चालों का अंतर) × समय का अंतर']
@t
def ap(a,d,k):
    a,d=F(a),F(d);k=int(k);l=a+(k-1)*d;s=k*(a+l)/2
    return s,[f'g $a = {n(a)},\\ d = {n(d)},\\ n = {k}$',f'c Last term $= {n(a)} + {k-1} \\times {n(d)} = {n(l)}$ ¦ अंतिम पद $= {n(a)} + {k-1} \\times {n(d)} = {n(l)}$','f $S_n = \\frac{n}{2}(a + l)$',f'a $\\frac{{{k}}}{{2}} \\times ({n(a)} + {n(l)}) = \\frac{{{k} \\times {n(a+l)}}}{{2}} = {n(s)}$','T Sum = number of terms × middle value $\\frac{a+l}{2}$. ¦ योग = पदों की संख्या × मध्य मान $\\frac{a+l}{2}$।']
@t
def hcf(*x):
    x=list(map(int,x));g=gcd(*x)
    return g,['w The greatest measure is the HCF ¦ सबसे बड़ी माप = HCF',f'c ${x[1]} - {x[0]} = {x[1]-x[0]}$, so the HCF divides {x[1]-x[0]} ¦ ${x[1]} - {x[0]} = {x[1]-x[0]}$, अतः HCF, {x[1]-x[0]} को विभाजित करेगा','k $'+',\\ '.join(f'{v} = {g} \\times {v//g}' for v in x)+'$',f'a HCF $= {g}$','T The HCF always divides the difference of the numbers. ¦ HCF सदैव संख्याओं के अंतर को विभाजित करता है।']
@t
def simul(t_,m):  # triples -> k times
    pass
@t
def sitimes(k,T,m):
    k,T,m=F(k),F(T),F(m);x=T*(m-1)/(k-1)
    return x,[f'g In {n(T)} years interest $= {n(k-1)}P$ ¦ {n(T)} वर्ष में ब्याज $= {n(k-1)}P$',f'w For {n(m)} times, interest needed $= {n(m-1)}P$ ¦ {n(m)} गुना के लिए ब्याज $= {n(m-1)}P$',f'c ${n(k-1)}P \\to {n(T)}$ years; $1P \\to {n(T/(k-1))}$ years ¦ ${n(k-1)}P \\to {n(T)}$ वर्ष; $1P \\to {n(T/(k-1))}$ वर्ष',f'a ${n(m-1)}P \\to {n(m-1)} \\times {n(T/(k-1))} = {n(x)}$ years ¦ ${n(m-1)}P \\to {n(m-1)} \\times {n(T/(k-1))} = {n(x)}$ वर्ष','T Interest is (times − 1) of P; it grows equally each year. ¦ ब्याज = (गुना − 1) × P; यह हर वर्ष समान बढ़ता है।']
@t
def word(*a):
    w,*i=a; s=[w]+list(i)
    return None,[]
@t
def alt(*w):
    w=list(w);k=len(w);p=w[k-2];a=p[1:-1]; o=[w[i] for i in range(k%2,k,2)];q=[w[i] for i in range((k+1)%2,k,2)]
    return a,['n Two series run alternately ¦ दो शृंखलाएँ बारी-बारी से चलती हैं','1 $\\text{'+'} \\to \\text{'.join(q)+'}$','2 $\\text{'+'} \\to \\text{'.join(o)+'} \\to\\ ?$','c Each time one letter is removed from both ends ¦ हर बार दोनों सिरों से एक-एक अक्षर हटता है',f'a {p} without its first and last letter = {a} ¦ {p} का पहला और अंतिम अक्षर हटाने पर = {a}',f'T Look at the term two places back ({p}) and cut one letter from each end. ¦ दो स्थान पीछे का पद ({p}) देखें और दोनों सिरों से एक अक्षर काटें।']
@t
def meet(v1,dl,v2,D):
    v1,dl,v2,D=map(F,(v1,dl,v2,D));h=v1*dl/60;r=D-h;T=r/(v1+v2);x=D-v2*T
    return x,[f'c In {n(dl)} min the first train covers ${n(v1)} \\times {fr(dl/60)} = {n(h)}$ km ¦ {n(dl)} मिनट में पहली रेलगाड़ी ${n(v1)} \\times {fr(dl/60)} = {n(h)}$ km चलती है',f'd Left: ${n(D)} - {n(h)} = {n(r)}$ km; speed together $= {n(v1)} + {n(v2)} = {n(v1+v2)}$ km/h ¦ शेष: ${n(D)} - {n(h)} = {n(r)}$ km; मिलकर चाल $= {n(v1)} + {n(v2)} = {n(v1+v2)}$ km/h',f'e Time $= \\frac{{{n(r)}}}{{{n(v1+v2)}}} = {n(T)}$ h ¦ समय $= \\frac{{{n(r)}}}{{{n(v1+v2)}}} = {n(T)}$ घंटे',f'a From A: ${n(h)} + {n(v1)} \\times {n(T)} = {n(x)}$ km ¦ A से: ${n(h)} + {n(v1)} \\times {n(T)} = {n(x)}$ km',f'T The train from B runs only {n(T)} h: ${n(D)} - {n(v2*T)} = {n(x)}$. ¦ B वाली गाड़ी केवल {n(T)} घंटे चली: ${n(D)} - {n(v2*T)} = {n(x)}$।']
@t
def halfci(P,r):
    P,r=F(P),F(r);a=P*r/100;b=P*((1+r/200)**2-1);d=b-a
    return d,[f'g $P = {n(P)}$, rate $= {n(r)}\\%$, time $= 1$ year ¦ $P = {n(P)}$, दर $= {n(r)}\\%$, समय $= 1$ वर्ष',f'1 Yearly: CI $= {n(P)} \\times {n(r)}\\% = {n(a)}$ ¦ वार्षिक: ब्याज $= {n(P)} \\times {n(r)}\\% = {n(a)}$',f'2 Half-yearly: {n(r/2)}% two times: ${n(P*r/200)} + {n((P+P*r/200)*r/200)} = {n(b)}$ ¦ अर्धवार्षिक: {n(r/2)}% दो बार: ${n(P*r/200)} + {n((P+P*r/200)*r/200)} = {n(b)}$',f'a ${n(b)} - {n(a)} = {n(d)}$',f'T Difference = {n(r/2)}% of {n(r/2)}% of P. ¦ अंतर = P के {n(r/2)}% का {n(r/2)}%।']
@t
def twosch(tot,ra,rb,I):
    tot,ra,rb,I=map(F,(tot,ra,rb,I));y=I/2;b=tot*rb/100;A=(y-b)*100/(ra-rb)
    s='-' if y<b else ''
    return A,[f'c Interest of one year $= \\frac{{{n(I)}}}{{2}} = {n(y)}$ ¦ एक वर्ष का ब्याज $= \\frac{{{n(I)}}}{{2}} = {n(y)}$',f'g If all were at {n(rb)}%: ${n(tot)} \\times {n(rb)}\\% = {n(b)}$ ¦ यदि पूरी राशि {n(rb)}% पर होती: ${n(tot)} \\times {n(rb)}\\% = {n(b)}$',f'd Difference $= {n(abs(y-b))}$, made by a rate gap of ${n(abs(ra-rb))}\\%$ on A ¦ अंतर $= {n(abs(y-b))}$, जो A पर दर के ${n(abs(ra-rb))}\\%$ अंतर से बना',f'a A $= \\frac{{{n(abs(y-b))} \\times 100}}{{{n(abs(ra-rb))}}} = {n(A)}$','T Suppose all money is in B, then divide the extra interest by the rate gap. ¦ पूरी राशि B में मानें, फिर ब्याज के अंतर को दर के अंतर से भाग दें।']
@t
def frac2(a,b,v,c,d):
    a,b,v,c,d=map(F,(a,b,v,c,d));x=v*b/a;r=x*c/d
    return r,[f'g $\\frac{{{n(a)}}}{{{n(b)}}}$ of the number $= {n(v)}$ ¦ संख्या का $\\frac{{{n(a)}}}{{{n(b)}}} = {n(v)}$',f'c Number $= {n(v)} \\times \\frac{{{n(b)}}}{{{n(a)}}} = {n(x)}$ ¦ संख्या $= {n(v)} \\times \\frac{{{n(b)}}}{{{n(a)}}} = {n(x)}$',f'p ${n(x)} \\times \\frac{{{n(c)}}}{{{n(d)}}}$',f'a $= {n(r)}$',f'T {n(c)}/{n(d)} = {n(c/d)}; multiply directly: ${n(x)} \\times {n(c/d)}$. ¦ {n(c)}/{n(d)} = {n(c/d)}; सीधे गुणा करें: ${n(x)} \\times {n(c/d)}$।']
@t
def dig(*a):  # alphabet after number
    return None,[]
@t
def grid13(*a): return None,[]
@t
def clockl(a,b,h='6'):
    a,b=int(a),int(b);L=lcm(a,b);m=L//60
    return None,['n They ring together again after the LCM of the two times ¦ दोनों फिर साथ LCM समय के बाद बजेंगी',f'c LCM of {a} and {b} $= {L}$ seconds ¦ {a} और {b} का LCM $= {L}$ सेकंड',f'd ${L} \\div 60 = {m}$ minutes ¦ ${L} \\div 60 = {m}$ मिनट',f'a 6:00 pm + {m} min = {h}:{m:02d} PM ¦ 6:00 pm + {m} मिनट = {h}:{m:02d} PM',f'T Bells ringing together → LCM. ¦ घंटियाँ एक साथ → LCM।']
