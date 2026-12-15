# more solved templates (2021 s3 onwards); same contract as tm.py: (computed answer or None, lines)
from tm import TM,t,n,fr,mix,mixl,F
from math import lcm,gcd,factorial,isqrt
import re
DE=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']; DH=['रविवार','सोमवार','मंगलवार','बुधवार','गुरुवार','शुक्रवार','शनिवार']
def b(e,h): return e+' ¦ '+h
def same(x): return x
def jn(x,s=',\\ '): return s.join(n(v) for v in x)
@t
def chain(sp,rep,*p):
    # A buys, spends rep, then resales at p1,p2.. percent; final price sp
    v=F(sp); L=[b(f'g Final price $= {n(sp)}$; go back step by step',f'g अंतिम मूल्य $= {n(sp)}$; पीछे की ओर चलें')]; code=['c','d','e']
    for i,q in enumerate(reversed(p)):
        q=F(q); u=v*100/(100+q); w=('profit','लाभ') if q>0 else ('loss','हानि')
        L.append(b(f'{code[i]} Before the {w[0]} of {n(abs(q))}%: ${n(v)} \\times \\frac{{100}}{{{n(100+q)}}} = {n(u)}$',f'{n(abs(q))}% {w[1]} से पहले: ${n(v)} \\times \\frac{{100}}{{{n(100+q)}}} = {n(u)}$')); v=u
    r=v-F(rep)
    if F(rep): L.append(b(f'a Subtract the repairs: ${n(v)} - {n(rep)} = {n(r)}$',f'मरम्मत घटाएँ: ${n(v)} - {n(rep)} = {n(r)}$'))
    else: L.append(f'a ${n(r)}$')
    return r,L+[b('T Work back from the last price; remove repairs at the end.' if F(rep) else 'T Work back from the last price.','अंतिम मूल्य से पीछे चलें; मरम्मत अंत में घटाएँ।' if F(rep) else 'अंतिम मूल्य से पीछे चलें।')]
@t
def passed(N,bp,gf,bf):
    N,bp,gf,bf=map(F,(N,bp,gf,bf));B=N*bp/100;G=N-B;x=B*(100-bf)/100;y=G*(100-gf)/100
    return x+y,[b(f'g Boys $= {n(bp)}\\%$ of ${n(N)} = {n(B)}$; girls $= {n(G)}$',f'लड़के $= {n(N)}$ का ${n(bp)}\\% = {n(B)}$; लड़कियाँ $= {n(G)}$'),b(f'1 Boys passed: ${n(100-bf)}\\%$ of ${n(B)} = {n(x)}$',f'उत्तीर्ण लड़के: ${n(B)}$ का ${n(100-bf)}\\% = {n(x)}$'),b(f'2 Girls passed: ${n(100-gf)}\\%$ of ${n(G)} = {n(y)}$',f'उत्तीर्ण लड़कियाँ: ${n(G)}$ का ${n(100-gf)}\\% = {n(y)}$'),f'a ${n(x)} + {n(y)} = {n(x+y)}$',b('T Change fail % into pass % first.','पहले अनुत्तीर्ण % को उत्तीर्ण % में बदलें।')]
@t
def groups(T,*a):
    # T then n1:r1 n2:r2 n3:r3 and index*count asked e.g. =1x1
    T=F(T);*g,q=a;g=[tuple(map(int,x.split(':'))) for x in g];i,k=map(int,q[1:].split('x'));s=sum(x*y for x,y in g);u=T/s;r=g[i-1][1]*k*u
    nm=[('men','पुरुष'),('women','महिला'),('boys','लड़का')]
    return r,[b('g Shares: man, woman, boy $= '+' : '.join(str(y) for x,y in g)+'$',' '.join(['हिस्से: पुरुष, महिला, लड़का $= ']+[' : '.join(str(y) for x,y in g)+'$'])),b('c Total parts $= '+' + '.join(f'{x} \\times {y}' for x,y in g)+f' = {s}$','कुल भाग $= '+' + '.join(f'{x} \\times {y}' for x,y in g)+f' = {s}$'),b(f'd One part $= \\frac{{{n(T)}}}{{{s}}} = {n(u)}$',f'एक भाग $= \\frac{{{n(T)}}}{{{s}}} = {n(u)}$'),f'a ${g[i-1][1]*k} \\times {n(u)} = {n(r)}$',b('T Number × share of each group gives the parts.','संख्या × हिस्सा = उस समूह के भाग।')]
def ev(x):
    # x like 72/4-2 -> steps
    P=re.split(r'([+-])',x.replace(' ','')); out=[]
    v=[]
    for p in P:
        if p in '+-': v.append(p)
        else:
            q=re.split(r'([*/])',p); r=F(q[0])
            for o,w in zip(q[1::2],q[2::2]): r=r*F(w) if o=='*' else r/F(w)
            v.append(n(r))
    tot=F(v[0])
    for o,w in zip(v[1::2],v[2::2]): tot=tot+F(w) if o=='+' else tot-F(w)
    tex=x.replace('*',' \\times ').replace('/',' \\div ').replace('+',' + ').replace('-',' - ')
    s=f'{tex}'
    if len(v)<len(re.findall(r'[\d.]+|[+*/-]',x)) and len(v)>1: s+=' = '+' '.join(v)
    return tot,s+f' = {n(tot)}'
@t
def sign(l,r):
    A,a=ev(l);B,c=ev(r);assert A==B,(l,r,A,B)
    return None,[b('n Put the signs of the option in place of * and follow BODMAS','विकल्प के चिह्न * की जगह रखें और BODMAS से हल करें'),b(f'1 Left side: ${a}$',f'बायाँ पक्ष: ${a}$'),b(f'2 Right side: ${c}$',f'दायाँ पक्ष: ${c}$'),b('a Both sides are equal, so this set of signs is correct','दोनों पक्ष समान हैं, अतः यही चिह्न सही हैं'),b('T Do × and ÷ first; then match the two sides.','पहले × और ÷ करें; फिर दोनों पक्ष मिलाएँ।')]
@t
def factp(p,N):
    p,N=int(p),int(N);L=[];k=p
    while k<=N: L.append((k,N//k));k*=p
    s=sum(x[1] for x in L)
    return s,[b(f'n Count the multiples of {", ".join(str(x[0]) for x in L)} up to {N}',f'{N} तक {", ".join(str(x[0]) for x in L)} के गुणज गिनें'),'c $'+',\\ '.join(f'\\lfloor {N}/{a} \\rfloor = {c}' for a,c in L)+'$','d $'+' + '.join(str(c) for a,c in L)+f' = {s}$',b(f'a Highest power of {p} $= {s}$',f'{p} की उच्चतम घात $= {s}$'),b(f'T Divide again and again by {p} and add the quotients.',f'बार-बार {p} से भाग दें और भागफल जोड़ें।')]
@t
def gpn(a,r,l):
    a,r,l=F(a),F(r),F(l);k=1;x=a
    while x!=l: x*=r;k+=1; assert k<60
    return k,[f'g $a = {n(a)},\\ r = {n(r)},\\ T_n = {n(l)}$','f $T_n = a r^{n-1}$',f'c ${n(r)}^{{n-1}} = \\frac{{{n(l)}}}{{{n(a)}}} = {n(l/a)} = {n(r)}^{{{k-1}}}$',f'a $n = {k-1} + 1 = {k}$',b('T Number of terms = power + 1.','पदों की संख्या = घात + 1।')]
@t
def apn(a,d,l):
    a,d,l=F(a),F(d),F(l);k=(l-a)/d+1
    return k,[f'g $a = {n(a)},\\ d = {n(d)},\\ T_n = {n(l)}$','f $n = \\frac{T_n - a}{d} + 1$',f'c $\\frac{{{n(l)} - {n(a)}}}{{{n(d)}}} = {n(k-1)}$',f'a $n = {n(k-1)} + 1 = {n(k)}$',b('T Do not forget the + 1.','+ 1 जोड़ना न भूलें।')]
@t
def apt(a,d,k):
    a,d,k=F(a),F(d),F(k);l=a+(k-1)*d
    return l,[f'g $a = {n(a)},\\ d = {n(d)},\\ n = {n(k)}$','f $T_n = a + (n - 1)d$',f'c $(n-1)d = {n(k-1)} \\times {n(d)} = {n((k-1)*d)}$',f'a $T_{{{n(k)}}} = {n(a)} + {n((k-1)*d)} = {n(l)}$',b('T The common difference is added one time less than the number of terms.','सार्व अंतर, पदों की संख्या से एक कम बार जुड़ता है।')]
A=lambda c:ord(c.upper())-64
def sh(x,y): 
    d=(A(y)-A(x))%26; return d if d<=13 else d-26
def sg(d): return f'+{d}' if d>0 else f'−{-d}' if d<0 else '+0'
def mv(c,d): return chr((A(c)-1+d)%26+65)
@t
def shift(w,c,x,code='0'):
    S=[sh(a,e) for a,e in zip(w,c)]; lo=x.islower(); mv=lambda q,d:(lambda z:z.lower() if lo else z)(chr((A(q)-1+d)%26+65)); r=''.join(mv(a,d) for a,d in zip(x,S)); u=len(set(S))==1
    P=', '.join(sg(d) for d in S)
    return r,[b(f'c Compare {w} and {c} letter by letter',f'{w} और {c} को अक्षर-दर-अक्षर मिलाएँ'),'n '+', '.join(f'{a}→{e} ({sg(d)})' for a,e,d in zip(w,c,S)),'p '+', '.join(f'{a}→{mv(a,d)}' for a,d in zip(x,S)),f'a {x} → {r}',b(f'T Every letter moves {sg(S[0])}.' if u else f'T Pattern of steps: {P}.',f'हर अक्षर {sg(S[0])} चलता है।' if u else f'चाल का क्रम: {P}।')]
@t
def rshift(w,c,x):
    # word reversed, then shifted
    R=w[::-1];S=[sh(a,e) for a,e in zip(R,c)];X=x[::-1]; r=''.join(mv(a,d) for a,d in zip(X,S)); P=', '.join(sg(d) for d in S); u=len(set(S))==1
    return r,[b(f'n Write {w} in reverse: {R}',f'{w} को उल्टा लिखें: {R}'),'c '+', '.join(f'{a}→{e} ({sg(d)})' for a,e,d in zip(R,c,S)),b(f'p Reverse of {x}: {X}',f'{x} का उल्टा: {X}'),'a '+', '.join(f'{a}→{mv(a,d)}' for a,d in zip(X,S))+f' = {r}',b('T Reverse first, then move '+(sg(S[0]) if u else P)+'.','पहले उल्टा करें, फिर '+(sg(S[0]) if u else P)+' चलें।')]
@t
def opp(w,c,x):
    r=''.join(chr(155-ord(a)) for a in x); assert c==''.join(chr(155-ord(a)) for a in w),(w,c)
    return r,[b('n Each letter is replaced by its opposite letter (sum of places = 27)','हर अक्षर की जगह उसका विपरीत अक्षर आता है (स्थानों का योग = 27)'),'c '+', '.join(f'{a}↔{e}' for a,e in zip(w,c)),'p '+', '.join(f'{a}↔{e}' for a,e in zip(x,r)),f'a {x} → {r}',b('T Opposite pairs: AZ, BY, CX, DW, EV, FU, GT, HS, IR, JQ, KP, LO, MN.','विपरीत जोड़े: AZ, BY, CX, DW, EV, FU, GT, HS, IR, JQ, KP, LO, MN।')]
@t
def ropp(w,c,x):
    o=lambda s:''.join(chr(155-ord(a)) for a in s[::-1]); assert c==o(w),(w,c,o(w)); r=o(x)
    return r,[b(f'n Write the word in reverse ({w} → {w[::-1]}), then take the opposite letters',f'शब्द को उल्टा लिखें ({w} → {w[::-1]}), फिर विपरीत अक्षर लें'),'c '+', '.join(f'{a}↔{e}' for a,e in zip(w[::-1],c)),b(f'p Reverse of {x}: {x[::-1]}',f'{x} का उल्टा: {x[::-1]}'),'a '+', '.join(f'{a}↔{e}' for a,e in zip(x[::-1],r))+f' = {r}',b('T Opposite letters add up to 27.','विपरीत अक्षरों के स्थानों का योग 27 होता है।')]
@t
def oppodd(*p):
    r=[x for x in p if A(x[0])+A(x[1])==27]; assert len(r)==1,r; r=r[0]
    return r,[b('n In the given pairs, the two letters are opposites: the places add up to 27','दिए गए युग्मों में दोनों अक्षर विपरीत हैं: स्थानों का योग 27 है'),'c '+', '.join(f'{x}: {A(x[0])} + {A(x[1])} = {A(x[0])+A(x[1])}' for x in p if x!=r),f'd {r}: {A(r[0])} + {A(r[1])} = 27 ✓',b(f'a {r} is of the same type',f'{r} उसी प्रकार का है'),b('T Opposite letters: sum of places = 27.','विपरीत अक्षर: स्थानों का योग = 27।')]
@t
def posc(w,c,x):
    assert ''.join(str(A(a)) for a in w)==c; r=''.join(str(A(a)) for a in x)
    return r,[b('n Each letter is replaced by its place in the alphabet','हर अक्षर की जगह वर्णमाला में उसका स्थान लिखा है'),f'c {w}: '+', '.join(f'{a} = {A(a)}' for a in w)+f' → {c}','p '+', '.join(f'{a} = {A(a)}' for a in x),f'a {x} → {r}',b('T Remember EJOTY: 5, 10, 15, 20, 25.','EJOTY याद रखें: 5, 10, 15, 20, 25।')]
@t
def boat(v,r,m):
    v,r,m=F(v),F(r),F(m);d=v+r;u=v-r;T=m/60;D=T*d*u/(d+u)
    return D,[b(f'g Downstream $= {n(v)} + {n(r)} = {n(d)}$ km/h; upstream $= {n(v)} - {n(r)} = {n(u)}$ km/h',f'अनुप्रवाह $= {n(v)} + {n(r)} = {n(d)}$ km/h; ऊर्ध्वप्रवाह $= {n(v)} - {n(r)} = {n(u)}$ km/h'),b(f'w Total time $= {n(m)}$ min $= {fr(T)}$ h',f'कुल समय $= {n(m)}$ मिनट $= {fr(T)}$ घंटे'),f'p $\\frac{{D}}{{{n(d)}}} + \\frac{{D}}{{{n(u)}}} = {fr(T)}$',f'a $D = {fr(T)} \\times \\frac{{{n(d)} \\times {n(u)}}}{{{n(d)} + {n(u)}}} = {n(D)}$ km',b('T Distance = time × (product ÷ sum) of the two speeds.','दूरी = समय × (दोनों चालों का गुणनफल ÷ योग)।')]
@t
def disc(sp,d,c):
    sp,d,c=F(sp),F(d),F(c);M=sp*100/(100-d);C=M*c/100
    return C,[b(f'g SP $= {n(sp)}$ is ${n(100-d)}\\%$ of the marked price',f'विक्रय मूल्य $= {n(sp)}$, अंकित मूल्य का ${n(100-d)}\\%$ है'),b(f'c Marked price $= {n(sp)} \\times \\frac{{100}}{{{n(100-d)}}} = {n(M)}$',f'अंकित मूल्य $= {n(sp)} \\times \\frac{{100}}{{{n(100-d)}}} = {n(M)}$'),b(f'd CP $= {n(c)}\\%$ of ${n(M)}$',f'क्रय मूल्य $= {n(M)}$ का ${n(c)}\\%$'),f'a $= {n(C)}$',b(f'T CP : SP = {n(c)} : {n(100-d)}, so CP $= {n(sp)} \\times \\frac{{{n(c)}}}{{{n(100-d)}}}$.',f'क्रय : विक्रय = {n(c)} : {n(100-d)}, अतः क्रय मूल्य $= {n(sp)} \\times \\frac{{{n(c)}}}{{{n(100-d)}}}$।')]
@t
def nxt(av,*x):
    av=F(av);x=[F(i) for i in x];k=len(x)+1;s=sum(x);r=av*k-s
    return r,[b(f'g Total needed for {k} months $= {k} \\times {n(av)} = {n(av*k)}$',f'{k} महीनों का आवश्यक योग $= {k} \\times {n(av)} = {n(av*k)}$'),b('c Sum of '+str(k-1)+' months $= '+' + '.join(map(n,x))+f'$',f'{k-1} महीनों का योग $= '+' + '.join(map(n,x))+'$'),f'e $= {n(s)}$',f'a ${n(av*k)} - {n(s)} = {n(r)}$',b(f'T Add the differences from {n(av)}: '+', '.join(sg(int(i-av)) for i in x)+f' = {sg(int(s-av*(k-1)))}; change the sign and add {n(av)}.',f'{n(av)} से अंतर जोड़ें: '+', '.join(sg(int(i-av)) for i in x)+f' = {sg(int(s-av*(k-1)))}; चिह्न बदलकर {n(av)} में जोड़ें।')]
@t
def day(d,k):
    i=DE.index(d);k=int(k);q,r=divmod(abs(k),7);s=1 if k>0 else -1;j=(i+s*r)%7
    w=('after','बाद','forward','आगे') if k>0 else ('before','पहले','back','पीछे')
    return DE[j],[b('n The same day comes again every 7 days','हर 7 दिन बाद वही दिन आता है'),f'c ${abs(k)} \\div 7$: ${abs(k)} = 7 \\times {q} + {r}$',b(f'd Odd days $= {r}$, so go {r} {w[2]} from {d}',f'विषम दिन $= {r}$, अतः {DH[i]} से {r} दिन {w[3]} जाएँ'),b(f'a {d} {sg(s*r)} = {DE[j]}',f'{DH[i]} {sg(s*r)} = {DH[j]}'),b(f'T Use only the remainder after dividing by 7.','7 से भाग देकर केवल शेषफल लें।')]
@t
def lcmf(a,c,d,e,m='lcm'):
    a,c,d,e=map(int,(a,c,d,e));g1=F(a,c);g2=F(d,e);a,c,d,e=g1.numerator,g1.denominator,g2.numerator,g2.denominator
    if m=='lcm': x,y=lcm(a,d),gcd(c,e);w='\\frac{\\text{LCM of numerators}}{\\text{HCF of denominators}}';wh='\\frac{\\text{अंशों का LCM}}{\\text{हरों का HCF}}'
    else: x,y=gcd(a,d),lcm(c,e);w='\\frac{\\text{HCF of numerators}}{\\text{LCM of denominators}}';wh='\\frac{\\text{अंशों का HCF}}{\\text{हरों का LCM}}'
    W=('LCM','HCF') if m=='lcm' else ('HCF','LCM'); r=F(x,y)
    return (n(r) if r.denominator==1 else f'{x}/{y}'),[b(f'f {W[0]} of fractions $= {w}$',f'भिन्नों का {W[0]} $= {wh}$'),b(f'1 {W[0]} of {a} and {d} $= {x}$',f'{a} और {d} का {W[0]} $= {x}$'),b(f'2 {W[1]} of {c} and {e} $= {y}$',f'{c} और {e} का {W[1]} $= {y}$'),f'a $\\frac{{{x}}}{{{y}}}'+(f' = {n(r)}$' if r.denominator==1 else '$'),b(f'T For {W[0]} of fractions: {W[0]} on top, {W[1]} below.',f'भिन्नों के {W[0]} में: ऊपर {W[0]}, नीचे {W[1]}।')]
@t
def div11(p):
    i=p.index('N') if 'N' in p else p.index('x');q=p.replace(p[i],'?');L=len(p)
    f=lambda k:sum((1 if j%2==0 else -1)*(k if c in 'Nx' else int(c)) for j,c in enumerate(p))
    r=[k for k in range(10) if f(k)%11==0][0]
    o=[c for j,c in enumerate(p) if j%2==0];e=[c for j,c in enumerate(p) if j%2==1]; so=sum(int(c) for c in o if c.isdigit());se=sum(int(c) for c in e if c.isdigit()); v=p[i]
    return r,[b('n A number is divisible by 11 if (sum of odd places − sum of even places) is 0 or a multiple of 11','(विषम स्थानों का योग − सम स्थानों का योग) 0 या 11 का गुणज हो तो संख्या 11 से विभाज्य है'),f'1 ${" + ".join(o)} = {so}'+(f' + {v}$' if i%2==0 else '$'),f'2 ${" + ".join(e)} = {se}'+(f' + {v}$' if i%2 else '$'),b(f'a For ${v} = {r}$ the difference is ${f(r)}$ ✓',f'${v} = {r}$ रखने पर अंतर ${f(r)}$ ✓'),b(f'T Add alternate digits and make the two sums equal (or 11 apart).','एक छोड़कर एक अंक जोड़ें और दोनों योग बराबर (या 11 का अंतर) करें।')]
@t
def ser(*a):
    # number series with '?' last or inside; optional hint lines given separately; shows first and second differences
    x=[F(i) for i in a];d=[q-p for p,q in zip(x,x[1:])];e=[q-p for p,q in zip(d,d[1:])]
    return None,[b('w Find the differences of the neighbours','पास-पास के पदों का अंतर निकालें'),'c $'+',\\ '.join((f'{n(v)}' if v<0 else f'+{n(v)}') for v in d)+'$',b('n Differences of these: $'+',\\ '.join((f'{n(v)}' if v<0 else f'+{n(v)}') for v in e)+'$','इनके अंतर: $'+',\\ '.join((f'{n(v)}' if v<0 else f'+{n(v)}') for v in e)+'$')]
@t
def turn(st,*a):
    # start direction, then signed degrees (+ clockwise)
    N=['North','East','South','West'];H=['उत्तर','पूर्व','दक्षिण','पश्चिम'];i=N.index(st);c=sum(F(x) for x in a if F(x)>0);k=-sum(F(x) for x in a if F(x)<0);z=c-k;j=int((i+z/90)%4) ; assert z%90==0
    w=('clockwise','दक्षिणावर्त') if z>0 else ('anti-clockwise','वामावर्त')
    return N[j],[b(f'g Start facing {st}',f'आरंभ में मुख {H[i]} की ओर है'),b(f'c Clockwise ${n(c)}^\\circ$, anti-clockwise ${n(k)}^\\circ$',f'दक्षिणावर्त ${n(c)}^\\circ$, वामावर्त ${n(k)}^\\circ$'),b(f'd Net turn $= {n(abs(z))}^\\circ$ {w[0]}',f'शुद्ध घुमाव $= {n(abs(z))}^\\circ$ {w[1]}'),b(f'a {n(abs(z))}° {w[0]} from {st} = {N[j]}',f'{H[i]} से {n(abs(z))}° {w[1]} = {H[j]}'),b('T Subtract the two turns; only the net angle matters.','दोनों घुमाव घटाएँ; केवल शुद्ध कोण चाहिए।')]
@t
def peel(p):
    return p[1:-1] if len(p)>2 else p,[]
@t
def swapk(w,c,x,k='4'):
    k=int(k); add=lambda s:''.join(mv(a,k) for a in s); sw=lambda s:s[1]+s[0]+s[2]+s[4]+s[3]; assert sw(add(w))==c,(w,c,sw(add(w))); a=add(x);r=sw(a); z=add(w)
    return r,[b(f'c Move {w} by {sg(k)}: {", ".join(z)}',f'{w} को {sg(k)} चलाएँ: {", ".join(z)}'),b(f'n {z[:2]} {z[2]} {z[3:]} → swap the first pair and the last pair: {c[:2]} {c[2]} {c[3:]} ✓',f'{z[:2]} {z[2]} {z[3:]} → पहले और अंतिम जोड़े को आपस में बदलें: {c[:2]} {c[2]} {c[3:]} ✓'),f'p {x} {sg(k)}: {", ".join(a)}',b(f'a Swap: {r[:2]} {r[2]} {r[3:]} = {r}',f'अदला-बदली: {r[:2]} {r[2]} {r[3:]} = {r}'),b(f'T The middle letter only gets {sg(k)}: {x[2]} → {r[2]}.',f'बीच के अक्षर में केवल {sg(k)}: {x[2]} → {r[2]}।')]
@t
def cutw(k,*w):
    # alternate series of words, k letters removed from both ends each time
    k=int(k);p=w[-2];a=p[k:-k]; m=len(w); o=[w[i] for i in range(m%2,m,2)];q=[w[i] for i in range((m+1)%2,m,2)]
    for L in (o+[a],q):
        for x,y in zip(L,L[1:]): assert x[k:-k]==y,(x,y)
    N={1:('one letter is','एक-एक अक्षर हटता'),2:('two letters are','दो-दो अक्षर हटते'),3:('three letters are','तीन-तीन अक्षर हटते')}[k]; hi='है' if k==1 else 'हैं'
    return a,[b('n Two series run alternately','दो शृंखलाएँ बारी-बारी से चलती हैं'),'1 '+' → '.join(q),'2 '+' → '.join(o)+' → ?',b(f'c Each time {N[0]} removed from both ends',f'हर बार दोनों सिरों से {N[1]} {hi}'),b(f'a {p} gives {a}',f'{p} से {a} बनता है'),b('T Look at the term two places back and cut both ends.','दो स्थान पीछे का पद देखें और दोनों सिरे काटें।')]
@t
def queue(a,m,r):
    a,m,r=int(a),int(m),int(r);B_=a+m+1;z=B_-r
    return z,[b(f'g A is at place {a} from the front',f'A आरंभ से {a}वें स्थान पर है'),b(f'c {m} persons are between, so B $= {a} + {m} + 1 = {B_}$',f'बीच में {m} व्यक्ति हैं, अतः B $= {a} + {m} + 1 = {B_}$'),b(f'd The first {r} persons leave',f'पहले {r} व्यक्ति हट जाते हैं'),f'a B $= {B_} - {r} = {z}$',b(f'T {m} persons between → add {m+1}.',f'बीच में {m} व्यक्ति → {m+1} जोड़ें।')]
@t
def rowt(y,t_,k,m):
    # t_ is k-th to the right/left of y (extreme); m persons on the far side
    k,m=int(k),int(m)
    return k+1+m,[b(f'g Person {y} is at the end of the row: place 1',f'व्यक्ति {y} पंक्ति के छोर पर है: स्थान 1'),b(f'c Person {t_} is at place $1 + {k} = {k+1}$ from that end',f'{t_} उस छोर से $1 + {k} = {k+1}$ स्थान पर है'),b(f'd {m} persons are beyond {t_}',f'{t_} के आगे {m} व्यक्ति और हैं'),b(f'a Total $= {k+1} + {m} = {k+1+m}$',f'कुल $= {k+1} + {m} = {k+1+m}$'),b('T Place from one end + persons on the other side = total.','एक छोर से स्थान + दूसरी ओर के व्यक्ति = कुल।')]
@t
def abc(p,k,m='R',rev=''):
    # normal alphabet: p-th letter from left, then k right/left ; rev: letter p given, alphabet reversed
    k=int(k)
    if rev:
        i=A(p); j=i-k if m=='R' else i+k; z=chr(64+j); D=('right','दाईं') if m=='R' else ('left','बाईं')
        return z,[b('n In the reversed alphabet (Z to A) right and left change places','उल्टी वर्णमाला (Z से A) में दायाँ और बायाँ बदल जाते हैं'),b(f'g In the normal order {p} = {i}',f'सामान्य क्रम में {p} = {i}'),b(f'c {k} to the {D[0]} in the reversed order: ${i} {"-" if m=="R" else "+"} {k} = {j}$',f'उल्टे क्रम में {D[1]} ओर {k}: ${i} {"-" if m=="R" else "+"} {k} = {j}$'),f'a {j} = {z}',b('T Reversed alphabet: going right means subtract.','उल्टी वर्णमाला: दाईं ओर जाना = घटाना।')]
    i=int(p); j=i+k if m=='R' else i-k; z=chr(64+j); D=('right','दाईं') if m=='R' else ('left','बाईं')
    return z,[b(f'g Letter number {i} from the left = {chr(64+i)}',f'बाएँ से {i}वाँ अक्षर = {chr(64+i)}'),b(f'n Going {D[0]} means {"adding" if m=="R" else "subtracting"}',f'{D[1]} ओर जाना = {"जोड़ना" if m=="R" else "घटाना"}'),f'c ${i} {"+" if m=="R" else "-"} {k} = {j}$',f'a {j} = {z}',b('T EJOTY = 5, 10, 15, 20, 25.','EJOTY = 5, 10, 15, 20, 25।')]
@t
def pipeC(T,x,y):
    T,x,y=F(T),F(x),F(y);d=x/T;l=1-d;ab=y/l;c=1/(1/T-1/ab)
    return c,[b(f'c Filled in {n(x)} h $= \\frac{{{n(x)}}}{{{n(T)}}} = {fr(d)}$; left $= {fr(l)}$',f'{n(x)} घंटे में भरा $= \\frac{{{n(x)}}}{{{n(T)}}} = {fr(d)}$; शेष $= {fr(l)}$'),b(f'd A + B fill ${fr(l)}$ in {n(y)} h, so the full tank in ${n(ab)}$ h',f'A + B, ${fr(l)}$ भाग {n(y)} घंटे में भरते हैं, अतः पूरी टंकी ${n(ab)}$ घंटे में'),f'p C $= \\frac{{1}}{{{n(T)}}} - \\frac{{1}}{{{n(ab)}}} = \\frac{{1}}{{{n(c)}}}$',b(f'a C alone takes ${n(c)}$ h',f'C अकेले ${n(c)}$ घंटे लेगा'),b('T C = (A + B + C) − (A + B).','C = (A + B + C) − (A + B)।')]
@t
def eff(a,p):
    a,p=F(a),F(p);r=a*100/(100+p)
    return r,[b(f'g Work of A : B in a day $= 100 : {n(100+p)} = {F(100,1)/gcd(100,int(100+p))} : {F(100+p)/gcd(100,int(100+p))}$',f'एक दिन का कार्य A : B $= 100 : {n(100+p)} = {F(100,1)/gcd(100,int(100+p))} : {F(100+p)/gcd(100,int(100+p))}$'),b('n Days are in the opposite ratio','दिन विपरीत अनुपात में होते हैं'),f'p B $= {n(a)} \\times \\frac{{100}}{{{n(100+p)}}}$',b(f'a $= {n(r)}$ days',f'$= {n(r)}$ दिन'),b('T More efficient → fewer days; so the answer is less than the days of A.','अधिक कुशल → कम दिन; अतः उत्तर A के दिनों से कम होगा।')]
@t
def saving(s,*p):
    s=F(s);p=[F(x) for x in p];q=100-sum(p);r=s*100/q
    return r,[b('c Total spending $= '+' + '.join(n(x) for x in p)+f' = {n(sum(p))}\\%$','कुल खर्च $= '+' + '.join(n(x) for x in p)+f' = {n(sum(p))}\\%$'),b(f'd Saving $= 100 - {n(sum(p))} = {n(q)}\\%$',f'बचत $= 100 - {n(sum(p))} = {n(q)}\\%$'),f'p ${n(q)}\\% = {n(s)}$',f'a $100\\% = {n(s)} \\times \\frac{{100}}{{{n(q)}}} = {n(r)}$',b('T All the percents are of the income, so just add them.','सभी प्रतिशत आय पर हैं, इसलिए सीधे जोड़ें।')]
@t
def unit(a,p,c,q):
    a,p,c,q=map(int,(a,p,c,q));u=a%10;v=c%10;x=pow(u,(p%4) or 4,10);y=pow(v,(q%4) or 4,10)
    return x*y%10,[b('n Only the last digits matter; powers repeat after every 4','केवल अंतिम अंक देखें; घात हर 4 के बाद दोहराती है'),f'1 ${p} = 4 \\times {p//4} + {p%4}$: ${u}^{{{(p%4) or 4}}} \\to {x}$',f'2 ${q} = 4 \\times {q//4} + {q%4}$: ${v}^{{{(q%4) or 4}}} \\to {y}$',b(f'a ${x} \\times {y} = {x*y}$: units digit {x*y%10}',f'${x} \\times {y} = {x*y}$: इकाई अंक {x*y%10}'),b('T Divide the power by 4 and use the remainder.','घात को 4 से भाग दें और शेषफल लें।')]
@t
def coins(T,ask,*v):
    # ask: each|total ; v in rupees
    T=F(T);v=[F(x) for x in v];s=sum(v);k=T/s;r=k if ask=='each' else k*len(v)
    return r,[b('g Let there be $x$ coins of each kind','माना प्रत्येक प्रकार के $x$ सिक्के हैं'),'p $'+' + '.join(n(x)+'x' for x in v)+f' = {n(T)}$',f'e ${n(s)}x = {n(T)} \\Rightarrow x = {n(k)}$',(b(f'a Coins of one kind $= {n(k)}$',f'एक प्रकार के सिक्के $= {n(k)}$') if ask=='each' else b(f'a All coins $= {len(v)} \\times {n(k)} = {n(r)}$',f'कुल सिक्के $= {len(v)} \\times {n(k)} = {n(r)}$')),b(f'T One set of {len(v)} coins = ₹{n(s)}; divide the total by it.',f'{len(v)} सिक्कों का एक सेट = ₹{n(s)}; कुल राशि को इससे भाग दें।')]
@t
def cit(k,T,m):
    k,T,m=int(k),int(T),int(m);e=0;x=1
    while x<m: x*=k;e+=1
    assert x==m
    return T*e,[b(f'g In {T} years the amount becomes {k} times',f'{T} वर्ष में राशि {k} गुना होती है'),b('n In compound interest it is multiplied again and again','चक्रवृद्धि ब्याज में यह बार-बार गुणा होती है'),f'c ${m} = {k}^{{{e}}}$',b(f'a Time $= {e} \\times {T} = {T*e}$ years',f'समय $= {e} \\times {T} = {T*e}$ वर्ष'),b(f'T Write {m} as a power of {k}, then multiply the power by {T}.',f'{m} को {k} की घात में लिखें, फिर घात को {T} से गुणा करें।')]
@t
def add9(N,d='9'):
    d=int(d);s=sum(int(c) for c in N);r=(-s)%d
    return r,[b(f'n Divisible by {d} when the sum of the digits is divisible by {d}',f'अंकों का योग {d} से विभाज्य हो तो संख्या {d} से विभाज्य है'),'c $'+' + '.join(N)+f' = {s}$',b(f'd The next multiple of {d} is ${s+r}$',f'{d} का अगला गुणज ${s+r}$ है'),f'a ${s+r} - {s} = {r}$',b('T Only the sum of the digits is needed, not the division.','केवल अंकों का योग चाहिए, भाग देने की ज़रूरत नहीं।')]
@t
def cask(k,a,c):
    # k litres replaced twice; wine:water a:c
    k,a,c=int(k),int(a),int(c);w=isqrt(a);t_=isqrt(a+c); assert w*w==a and t_*t_==a+c; x=F(k*t_,t_-w)
    return x,[b(f'g Wine left : total $= {a} : {a+c}$',f'शेष शराब : कुल $= {a} : {a+c}$'),f'f $\\left(1 - \\frac{{{k}}}{{x}}\\right)^2 = \\frac{{{a}}}{{{a+c}}}$',f'e $1 - \\frac{{{k}}}{{x}} = \\frac{{{w}}}{{{t_}}} \\Rightarrow \\frac{{{k}}}{{x}} = \\frac{{{t_-w}}}{{{t_}}}$',f'a $x = {n(x)}$',b('T Done two times → take the square root.','दो बार किया → वर्गमूल लें।')]
# question wording that repeats in the 2021 papers: '@@name args' in the notes sets both texts
QT={'twosch':('Mr. Jacob invested Rs.{0} divided into two different schemes A and B at simple interest rate of {1}% and {2}% respectively. If the total amount of simple interest earned in 2 years is Rs.{3}, what was the amount invested in scheme A? (In Rs.)','श्री जेकॉब ने क्रमशः {1}% और {2}% की साधारण ब्याज दर पर दो अलग-अलग योजनाओं A और B में Rs.{0} का निवेश किया। यदि 2 वर्षों में अर्जित साधारण ब्याज की कुल राशि Rs.{3} है, तो योजना A में निवेश की गई राशि क्या थी? (Rs. में)'),
'bridge':('A train takes {0} seconds to cross a bridge of length {1} m. If the same train takes {2} seconds to cross a man standing on the bridge, find the length of the train. (In m)','एक ट्रेन को {1} m लंबे पुल को पार करने में {0} सेकंड का समय लगता है। यदि वही ट्रेन पुल पर खड़े व्यक्ति को पार करने में {2} सेकंड लेती है, तो ट्रेन की लंबाई ज्ञात कीजिए। (m में)'),
'lossgain':('When the article sold at the rate of Rs.{0} earned a profit of {1}% more than that of the loss incurred when the same article sold at the rate of Rs.{2}. Find the cost price of the article. (In Rs.)','एक वस्तु को जब Rs.{0} के मूल्य पर बेचा जाता है, तो उसी वस्तु को Rs.{2} में बेचे जाने से होने वाली हानि से {1}% अधिक लाभ प्राप्त होता है। वस्तु का क्रय मूल्य ज्ञात कीजिए। (Rs. में)'),
'boat':('Ajay rows {0} kmph in still water. If the river is running at {1} kmph, it takes him {2} minutes to row to a place and back. How far is the place from the starting point? (In km)','अजय शांत जल में {0} kmph की गति से नाव खेता है। यदि नदी के प्रवाह की गति {1} kmph है, तो उसे एक स्थान तक नाव खेकर जाने और वापस आने में {2} मिनट लगते हैं। वह स्थान आरंभ बिंदु से कितना दूर है? (km में)'),
'disc':('The selling price of the table is Rs.{0} after a discount of {1}%. If the cost price is {2}% of the marked price, then what is the cost price? (In Rs.)','{1}% की छूट के बाद एक टेबल का विक्रय मूल्य Rs.{0} है। यदि क्रय मूल्य, अंकित मूल्य का {2}% है, तो क्रय मूल्य कितना है? (Rs. में)'),
'nxt':('A grocer has a sale of Rs.{1}, Rs.{2}, Rs.{3}, Rs.{4} and Rs.{5} for 5 consecutive months. How much sale must he have in the sixth month so that he gets an average sale of Rs.{0}? (In Rs.)','एक किराने की दुकान की 5 क्रमागत महीनों की बिक्री Rs.{1}, Rs.{2}, Rs.{3}, Rs.{4} और Rs.{5} है। छठे महीने में उसकी बिक्री कितनी होनी चाहिए ताकि उसकी औसत बिक्री Rs.{0} हो? (Rs. में)'),
'cp':('A data card when sold for Rs.{0} fetches a profit of {1}%. Find the cost price of the data card. (In Rs.)','एक डेटा कार्ड को Rs.{0} में बेचने पर {1}% का लाभ प्राप्त होता है। डेटा कार्ड का क्रय मूल्य ज्ञात कीजिए। (Rs. में)'),
'sphere':('Find the surface area of the sphere whose radius is {0} cm and π = 3.14. (In cm²)','उस गोले का पृष्ठीय क्षेत्रफल ज्ञात कीजिए जिसकी त्रिज्या {0} cm और π = 3.14 है। (cm² में)'),
'hemi':('Find the total surface area of the hemisphere whose radius is {0} cm and π = 3.14. (In cm²)','उस अर्धगोले का कुल पृष्ठीय क्षेत्रफल ज्ञात कीजिए जिसकी त्रिज्या {0} cm और π = 3.14 है। (cm² में)'),
'chain':('A bought an article and spent Rs.{1} on its repairs. He then sold it to B at a profit of {2}%. B sold it to C at a loss of {3}%. C finally sold it for Rs.{0} at a profit of {4}%. How much did A pay for the article? (In Rs.)','A ने एक वस्तु खरीदी और उसकी मरम्मत पर Rs.{1} खर्च किए। फिर उसने इसे {2}% के लाभ पर B को बेच दिया। B ने इसे {3}% की हानि पर C को बेचा। अंत में C ने इसे {4}% के लाभ पर Rs.{0} में बेचा। वस्तु के लिए A ने कितना भुगतान किया? (Rs. में)'),
'meet':('A train started from station A and proceeded towards station B at a speed of {0} kmph. {1} minutes later, another train started from station B and proceeded towards station A at {2} kmph. If the distance between the two stations is {3} km, at what distance from station A will the trains meet? (In km)','एक ट्रेन स्टेशन A से चली और {0} kmph की गति से स्टेशन B की ओर बढ़ी। {1} मिनट बाद, स्टेशन B से एक और ट्रेन चली और स्टेशन A की ओर {2} kmph की गति से बढ़ी। यदि दोनों स्टेशनों के बीच की दूरी {3} km है, तो ट्रेनें स्टेशन A से कितनी दूरी पर मिलेंगी? (km में)'),
'work':('A, B and C can complete a piece of work in {0}, {1} and {2} days respectively. Working together, they will complete the same work in how many days?','A, B और C क्रमशः {0}, {1} और {2} दिनों में एक कार्य को पूरा कर सकते हैं। एक साथ कार्य करते हुए, वे उसी कार्य को कितने दिनों में पूरा करेंगे?'),
'cyc3':('A can do a piece of work in {0} days, B can do it in {1} days and C can do the same work alone in {2} days. On the first day A worked alone, on the second day B and C worked together and on the third day A and C worked together. If they repeat the cycle, then in how many days can the total work be completed?','A एक कार्य को {0} दिनों में, B उसी कार्य को {1} दिनों में और C उसी कार्य को अकेले {2} दिनों में पूरा कर सकता है। पहले दिन A ने अकेले कार्य किया, दूसरे दिन B और C ने एक साथ कार्य किया और तीसरे दिन A और C ने एक साथ कार्य किया। यदि वे इसी चक्र को दोहराते हैं तो कुल कार्य कितने दिनों में पूरा होगा?'),
'pipeC':('Three pipes A, B and C can fill a cistern in {0} hours. After working together for {1} hours, C is closed, then A and B filled the remaining part in {2} hours. Find the number of hours taken by C alone to fill the cistern.','तीन पाइप A, B और C एक टंकी को {0} घंटों में भर सकते हैं। {1} घंटे तक एक साथ खुला रखने के बाद, C को बंद कर दिया गया, फिर A और B ने शेष भाग को {2} घंटों में भर दिया। टंकी को अकेले भरने में C द्वारा लिए गए घंटों की संख्या ज्ञात कीजिए।'),
'eff':('A can do a piece of work in {0} days. B is {1}% more efficient than A. Find the number of days taken by B to do the same piece of work.','A एक कार्य को {0} दिनों में कर सकता है। B, A की तुलना में {1}% अधिक कुशल है। उसी कार्य को करने के लिए B द्वारा लिए गए दिनों की संख्या ज्ञात कीजिए।'),
'saving':('Rakesh spends {1}% of his monthly income on his household expenditure, {2}% on books, {3}% on clothes and saves the rest. On counting, he comes to know that he has finally saved Rs.{0}. Find his monthly income. (In Rs.)','राकेश अपनी मासिक आय का {1}% अपने घरेलू खर्च पर, {2}% किताबों पर, {3}% कपड़ों पर खर्च करता है और शेष की बचत करता है। गणना करने पर, उसे पता चलता है कि उसने अंततः Rs.{0} की बचत की। उसकी मासिक आय ज्ञात कीजिए। (Rs. में)'),
'hcf':('Find the highest length which can be used to measure exactly the lengths {0} m, {1} m, {2} m and {3} m.','वह उच्चतम लंबाई ज्ञात कीजिए जिसका उपयोग {0} m, {1} m, {2} m और {3} m की लंबाई को पूर्णतः मापने के लिए किया जा सकता है।'),
'queue':('A stands in the {0}th position from the front of the queue and there are {1} persons between A and B. B stands after A. If the first {2} persons are removed from the queue then what is the position of B from the front of the queue?','A, पंक्ति के आरंभ से {0}वें स्थान पर खड़ा है तथा A और B के बीच {1} व्यक्ति हैं। B, A के बाद खड़ा है। यदि पहले {2} व्यक्तियों को पंक्ति से हटा दिया जाता है तो पंक्ति के आरंभ से B कौन-से स्थान पर होगा?'),
'cask':('{0} litres are drawn from a cask full of wine and it is then filled with water. This operation is performed once more. The ratio of the quantity of wine now left in the cask to that of the water is {1}:{2}. How much wine did the cask hold originally? (In litres)','शराब से भरे पीपे में से {0} लीटर शराब निकाली जाती है और फिर उसे पानी से भर दिया जाता है। यह क्रिया एक बार फिर की जाती है। पीपे में अब शेष शराब की मात्रा का पानी की मात्रा से अनुपात {1}:{2} है। पीपे में मूल रूप से कितनी शराब थी? (लीटर में)'),
'passed':('In a college there are {0} students, of which {1}% are boys. If {2}% of the girls and {3}% of the boys failed in the examination, then find the number of students who passed in the examination.','एक कॉलेज में {0} छात्र हैं, जिनमें {1}% लड़के हैं। यदि {2}% लड़कियाँ और {3}% लड़के परीक्षा में अनुत्तीर्ण हो गए, तो परीक्षा में उत्तीर्ण होने वाले छात्रों की संख्या ज्ञात कीजिए।'),
'halfci':('What is the difference between the compound interests on Rs.{0} for 1 year at {1}% per annum compounded yearly and half-yearly? (In Rs.)','वार्षिक और अर्धवार्षिक रूप से संयोजित {1}% वार्षिक दर पर 1 वर्ष के लिए Rs.{0} पर अर्जित चक्रवृद्धि ब्याजों के बीच कितना अंतर है? (Rs. में)'),
'sitimes':('A sum of money invested at simple interest becomes {0} times itself in {1} years. Find in how many years it will become {2} times itself at the same rate of interest.','साधारण ब्याज पर निवेश किया गया धन {1} वर्षों में अपने आप का {0} गुना हो जाता है। ज्ञात कीजिए कि उसी ब्याज दर पर कितने वर्षों में यह धन अपने आप का {2} गुना हो जाएगा।'),
'day':('Today is {0}. After {1} days, it will be:','आज {0h} है। {1} दिनों के बाद कौन-सा दिन होगा?')}
def qtext(k,a):
    d=lambda s:s.replace('{0h}',DH[DE.index(a[0])] if a and a[0] in DE else '')
    return tuple(d(x).format(*a) for x in QT[k])
@t
def tunnel(L,v,s):
    L,v,s=F(L),F(v),F(s);m=v*5/18;r=m*s-L
    return r,[b(f'g Speed $= {n(v)} \\times \\frac{{5}}{{18}} = {n(m)}$ m/s',f'चाल $= {n(v)} \\times \\frac{{5}}{{18}} = {n(m)}$ m/s'),b('n Distance covered = train + tunnel','तय दूरी = ट्रेन + सुरंग'),b(f'c Distance in {n(s)} s $= {n(m)} \\times {n(s)} = {n(m*s)}$ m',f'{n(s)} s में दूरी $= {n(m)} \\times {n(s)} = {n(m*s)}$ m'),b(f'a Length $= {n(m*s)} - {n(L)} = {n(r)}$ m',f'लंबाई $= {n(m*s)} - {n(L)} = {n(r)}$ m'),b('T Take away the length of the train at the end.','अंत में ट्रेन की लंबाई घटाना न भूलें।')]
@t
def over(a,c,v,w):
    a,c,v,w=map(F,(a,c,v,w));d=v-w;m=d*5/18;r=(a+c)/m
    return r,[b(f'g Same direction: relative speed $= {n(v)} - {n(w)} = {n(d)}$ km/h',f'समान दिशा: सापेक्ष चाल $= {n(v)} - {n(w)} = {n(d)}$ km/h'),f'c ${n(d)} \\times \\frac{{5}}{{18}} = {fr(m)}$ m/s',b(f'd Total length $= {n(a)} + {n(c)} = {n(a+c)}$ m',f'कुल लंबाई $= {n(a)} + {n(c)} = {n(a+c)}$ m'),f'a ${n(a+c)} \\div {fr(m)} = {n(r)}$ s',b('T Same direction → subtract the speeds, add the lengths.','समान दिशा → चालें घटाएँ, लंबाइयाँ जोड़ें।')]
@t
def markp(cp,d,p):
    cp,d,p=F(cp),F(d),F(p);s=cp*(100+p)/100;m=s*100/(100-d)
    return m,[b(f'g CP $= {n(cp)}$, profit $= {n(p)}\\%$, discount $= {n(d)}\\%$',f'क्रय मूल्य $= {n(cp)}$, लाभ $= {n(p)}\\%$, छूट $= {n(d)}\\%$'),b(f'c SP $= {n(cp)} \\times {n((100+p)/100)} = {n(s)}$',f'विक्रय मूल्य $= {n(cp)} \\times {n((100+p)/100)} = {n(s)}$'),b(f'd SP is ${n(100-d)}\\%$ of the marked price',f'विक्रय मूल्य, अंकित मूल्य का ${n(100-d)}\\%$ है'),b(f'a Marked price $= {n(s)} \\times \\frac{{100}}{{{n(100-d)}}} = {n(m)}$',f'अंकित मूल्य $= {n(s)} \\times \\frac{{100}}{{{n(100-d)}}} = {n(m)}$'),b(f'T MP : CP = {n(100+p)} : {n(100-d)}.',f'अंकित : क्रय = {n(100+p)} : {n(100-d)}।')]
@t
def remd(D,r,d):
    D,r,d=int(D),int(r),int(d);assert D%d==0
    return r%d,[b(f'g Number $= {D}k + {r}$',f'संख्या $= {D}k + {r}$'),b(f'n ${D} = {d} \\times {D//d}$, so ${D}k$ leaves no remainder',f'${D} = {d} \\times {D//d}$, अतः ${D}k$ से शेष नहीं बचता'),b(f'c Only {r} is to be divided by {d}',f'अब केवल {r} को {d} से भाग देना है'),f'a ${r} = {d} \\times {r//d} + {r%d}$',b(f'T If the second divisor divides the first, just divide the old remainder.','दूसरा भाजक पहले को विभाजित करे तो केवल पुराने शेषफल को भाग दें।')]
@t
def midt(N,a,k,x,l,y):
    N,a,k,x,l,y=map(F,(N,a,k,x,l,y));T=N*a;r=T-k*x-l*y
    return (r if k+l<N else -r),[b(f'g Total of {n(N)} $= {n(N)} \\times {n(a)} = {n(T)}$',f'{n(N)} का योग $= {n(N)} \\times {n(a)} = {n(T)}$'),b(f'1 First {n(k)}: ${n(k)} \\times {n(x)} = {n(k*x)}$',f'पहले {n(k)}: ${n(k)} \\times {n(x)} = {n(k*x)}$'),b(f'2 Last {n(l)}: ${n(l)} \\times {n(y)} = {n(l*y)}$',f'अंतिम {n(l)}: ${n(l)} \\times {n(y)} = {n(l*y)}$'),(f'a ${n(T)} - {n(k*x)} - {n(l*y)} = {n(r)}$' if k+l<N else f'a ${n(k*x)} + {n(l*y)} - {n(T)} = {n(-r)}$'),b('T Use the gaps from the average instead of big totals.','बड़े योग की जगह औसत से अंतर लेकर भी करें।')]
@t
def fillm(a,c,u='h'):
    a,c=F(a),F(c);x=a*c/(c-a);r=x/60 if u=='h' else x
    return r,[b(f'g In one minute: filled $\\frac{{1}}{{{n(a)}}}$, emptied $\\frac{{1}}{{{n(c)}}}$',f'एक मिनट में: भरा $\\frac{{1}}{{{n(a)}}}$, खाली $\\frac{{1}}{{{n(c)}}}$'),f'p $\\frac{{1}}{{{n(a)}}} - \\frac{{1}}{{{n(c)}}} = \\frac{{1}}{{{n(x)}}}$',b(f'c Time $= {n(x)}$ minutes',f'समय $= {n(x)}$ मिनट'),b(f'a ${n(x)} \\div 60 = {n(r)}$ hours',f'${n(x)} \\div 60 = {n(r)}$ घंटे'),b('T The answer is asked in hours: divide by 60 at the end.','उत्तर घंटों में है: अंत में 60 से भाग दें।')]
@t
def diffq(d,q,r,w='L'):
    d,q,r=int(d),int(q),int(r);x=F(d-r,q-1);y=x+d
    return (y if w=='L' else x),[b('g Let the smaller number $= x$',f'माना छोटी संख्या $= x$'),b(f'n Larger $= {q}x + {r}$',f'बड़ी $= {q}x + {r}$'),f'p ${q}x + {r} - x = {d} \\Rightarrow {q-1}x = {d-r}$',b(f'a $x = {n(x)}$, larger $= {n(x)} + {d} = {n(y)}$',f'$x = {n(x)}$, बड़ी $= {n(x)} + {d} = {n(y)}$'),b('T Larger − smaller = (quotient − 1) × smaller + remainder.','बड़ी − छोटी = (भागफल − 1) × छोटी + शेषफल।')]
@t
def cyl(r,h):
    r,h=F(r),F(h);v=F(22,7)*r*r*h
    return v,[b(f'g $r = {n(r)}$ cm, $h = {n(h)}$ cm',f'$r = {n(r)}$ cm, $h = {n(h)}$ cm'),b('f Volume of a cylinder $= \\pi r^2 h$','बेलन का आयतन $= \\pi r^2 h$'),f'p $\\frac{{22}}{{7}} \\times {n(r)} \\times {n(r)} \\times {n(h)}$',f'a $= 22 \\times {n(r/7)} \\times {n(r)} \\times {n(h)} = {n(v)}$ cm³',b('T Cancel 7 with the radius first.','पहले 7 को त्रिज्या से काटें।')]
@t
def arts(a,c):
    a,c=F(a),F(c);r=(a-c)/c*100;w=('Gain','लाभ') if r>0 else ('Loss','हानि')
    return abs(r),[b('g Let the CP of one article $= 1$','माना एक वस्तु का क्रय मूल्य $= 1$'),b(f'c CP of {n(c)} articles $= {n(c)}$; their SP $= {n(a)}$',f'{n(c)} वस्तुओं का क्रय मूल्य $= {n(c)}$; विक्रय मूल्य $= {n(a)}$'),b(f'd {w[0]} $= {n(abs(a-c))}$',f'{w[1]} $= {n(abs(a-c))}$'),f'a $\\frac{{{n(abs(a-c))}}}{{{n(c)}}} \\times 100 = {n(abs(r))}\\%$',b('T Difference ÷ number of articles sold × 100.','अंतर ÷ बेची गई वस्तुओं की संख्या × 100।')]
@t
def joinm(a,c):
    a,c=F(a),F(c);y=12*a/c;x=12-y
    return x,[b('n Equal profit → capital × time is equal','बराबर लाभ → पूंजी × समय बराबर'),f'p ${n(a)} \\times 12 = {n(c)} \\times t$',b(f'e $t = {n(y)}$ months',f'$t = {n(y)}$ महीने'),b(f'a Joined after $12 - {n(y)} = {n(x)}$ months',f'$12 - {n(y)} = {n(x)}$ महीने बाद जुड़ा'),b('T The answer is 12 − t, not t.','उत्तर 12 − t है, t नहीं।')]
@t
def two(a,c):
    a,c=F(a),F(c);L=F(lcm(int(a),int(c)));x,y=L/a,L/c;r=L/(x+y)
    return mix(r),[b(f'g Total work = LCM $= {n(L)}$ units',f'कुल कार्य = LCM $= {n(L)}$ इकाई'),b(f'c One day: A $= {n(x)}$, B $= {n(y)}$',f'एक दिन: A $= {n(x)}$, B $= {n(y)}$'),f'd A + B $= {n(x+y)}$',b(f'a $\\frac{{{n(L)}}}{{{n(x+y)}}} = {mixl(r)}$ days',f'$\\frac{{{n(L)}}}{{{n(x+y)}}} = {mixl(r)}$ दिन'),b('T Two persons: product ÷ sum.','दो व्यक्ति: गुणनफल ÷ योग।')]
@t
def meetrow(a,c):
    a,c=int(a),int(c)
    return a+c,[b(f'g X is at place {a} from the left',f'X बाएँ से {a}वें स्थान पर है'),b(f'd Y is at place {c} from the right',f'Y दाएँ से {c}वें स्थान पर है'),b('n X and Y stand side by side, with no one between them','X और Y पास-पास खड़े हैं, बीच में कोई नहीं'),f'a ${a} + {c} = {a+c}$',b('T Side by side and not crossed → just add.','पास-पास हों और पार न किया हो → सीधे जोड़ें।')]
@t
def vowout(w,i,k,rep=''):
    # remove vowels, sort; i-th from right then k to the left
    i,k=int(i),int(k);c=[x for x in w if x not in 'AEIOU'];s=sorted(c);z=s[-(i+k)]
    return z,[b(f'c Without vowels: {" ".join(c)}',f'स्वर हटाने पर: {" ".join(c)}'),b(f'd In order: {" ".join(s)}',f'क्रम में: {" ".join(s)}'),b(f'n Place {i} from the right, then {k} left = place {i+k} from the right',f'दाएँ से {i}वाँ, फिर {k} बाएँ = दाएँ से {i+k}वाँ'),b(f'a Place {i+k} from the right = {z}',f'दाएँ से {i+k}वाँ = {z}'),b(f'T Left of a right count → add: {i} + {k} = {i+k}.',f'दाएँ की गिनती से बाएँ जाना → जोड़ें: {i} + {k} = {i+k}।')]
QT.update({'tunnel':('A train of length {0} m which travels at a speed of {1} kmph crosses a tunnel in {2} seconds. Find the length of the tunnel. (In metres)','{0} m लंबी एक ट्रेन {1} kmph की चाल से चलते हुए एक सुरंग को {2} सेकंड में पार करती है। उस सुरंग की लंबाई ज्ञात करें। (मीटर में)'),
'cyl':('Find the volume of the cylinder whose radius is {0} cm and height is {1} cm. (In cm³ and use π = 22/7)','उस बेलन का आयतन ज्ञात करें जिसकी त्रिज्या {0} cm और ऊँचाई {1} cm है। (cm³ में और π = 22/7 का उपयोग कीजिए)')})
@t
def zeros(N):
    N=int(N);L=[];k=5
    while k<=N: L.append((k,N//k));k*=5
    s=sum(c for a,c in L)
    return s,[b('n Zeros at the end = number of 5s in the factorial','अंत के शून्य = क्रमगुणित में 5 की संख्या'),'c $'+',\\ '.join(f'\\lfloor {N}/{a} \\rfloor = {c}' for a,c in L)+'$','d $'+' + '.join(str(c) for a,c in L)+'$',f'a $= {s}$',b('T Divide by 5 again and again and add the quotients.','बार-बार 5 से भाग दें और भागफल जोड़ें।')]
@t
def twodis(sp,*d):
    sp=F(sp);f=F(1);L=[]
    for x in d: f*=(100-F(x))/100; L.append(n((100-F(x))/100))
    m=sp/f
    return m,[b(f'g After discounts of '+' and '.join(n(x)+'%' for x in d),'छूट '+' और '.join(n(x)+'%' for x in d)+' के बाद'),'c $'+' \\times '.join(L)+f' = {n(f)}$',b(f'p ${n(f)} \\times \\text{{MP}} = {n(sp)}$',f'${n(f)} \\times$ अंकित मूल्य $= {n(sp)}$'),b(f'a MP $= \\frac{{{n(sp)}}}{{{n(f)}}} = {n(m)}$',f'अंकित मूल्य $= \\frac{{{n(sp)}}}{{{n(f)}}} = {n(m)}$'),b('T Multiply the remaining parts, do not add the discounts.','बचे हुए भागों का गुणा करें, छूट को जोड़ें नहीं।')]
@t
def resell(s,l,g):
    s,l,g=F(s),F(l),F(g);c=s*100/(100-l);r=c*(100+g)/100
    return r,[b(f'g ${n(s)}$ is ${n(100-l)}\\%$ of CP',f'${n(s)}$, क्रय मूल्य का ${n(100-l)}\\%$ है'),b(f'c CP $= {n(s)} \\times \\frac{{100}}{{{n(100-l)}}} = {n(c)}$',f'क्रय मूल्य $= {n(s)} \\times \\frac{{100}}{{{n(100-l)}}} = {n(c)}$'),b(f'd New SP $= {n(100+g)}\\%$ of CP',f'नया विक्रय मूल्य $= $ क्रय मूल्य का ${n(100+g)}\\%$'),f'a ${n(c)} \\times {n((100+g)/100)} = {n(r)}$',b(f'T Directly: ${n(s)} \\times \\frac{{{n(100+g)}}}{{{n(100-l)}}}$.',f'सीधे: ${n(s)} \\times \\frac{{{n(100+g)}}}{{{n(100-l)}}}$।')]
@t
def sia(P,r,t_):
    P,r,t_=F(P),F(r),F(t_);i=P*r*t_/100
    return P+i,['f $\\text{SI} = \\frac{P \\times R \\times T}{100}$',f'p $\\frac{{{n(P)} \\times {n(r)} \\times {n(t_)}}}{{100}}$',f'c SI $= {n(i)}$',b(f'a Amount $= {n(P)} + {n(i)} = {n(P+i)}$',f'मिश्रधन $= {n(P)} + {n(i)} = {n(P+i)}$'),b('T Amount = principal + interest; add P at the end.','मिश्रधन = मूलधन + ब्याज; अंत में P जोड़ें।')]
@t
def opptr(a,c,v,w):
    a,c,v,w=map(F,(a,c,v,w));d=v+w;m=d*5/18;r=(a+c)/m
    return r,[b(f'g Opposite direction: relative speed $= {n(v)} + {n(w)} = {n(d)}$ km/h',f'विपरीत दिशा: सापेक्ष चाल $= {n(v)} + {n(w)} = {n(d)}$ km/h'),f'c ${n(d)} \\times \\frac{{5}}{{18}} = {fr(m)}$ m/s',b(f'd Total length $= {n(a)} + {n(c)} = {n(a+c)}$ m',f'कुल लंबाई $= {n(a)} + {n(c)} = {n(a+c)}$ m'),f'a ${n(a+c)} \\div {fr(m)} = {n(r)}$ s',b('T Opposite direction → add the speeds and add the lengths.','विपरीत दिशा → चालें जोड़ें और लंबाइयाँ जोड़ें।')]
@t
def half2(T,a,c):
    T,a,c=F(T),F(a),F(c);av=2*a*c/(a+c);r=av*T
    return r,[b('n Equal distances → average speed $= \\frac{2ab}{a + b}$','समान दूरियाँ → औसत चाल $= \\frac{2ab}{a + b}$'),f'p $\\frac{{2 \\times {n(a)} \\times {n(c)}}}{{{n(a)} + {n(c)}}}$',f'c $= \\frac{{{n(2*a*c)}}}{{{n(a+c)}}}$ km/h',b(f'a Distance $= \\frac{{{n(2*a*c)}}}{{{n(a+c)}}} \\times {n(T)} = {n(r)}$ km',f'दूरी $= \\frac{{{n(2*a*c)}}}{{{n(a+c)}}} \\times {n(T)} = {n(r)}$ km'),b('T The time cancels with the sum of the speeds.','समय, चालों के योग से कट जाता है।')]
@t
def mgr(k,a,d):
    k,a,d=F(k),F(a),F(d);r=(k+1)*(a+d)-k*a
    return r,[b(f'g Old total $= {n(k)} \\times {n(a)} = {n(k*a)}$',f'पुराना योग $= {n(k)} \\times {n(a)} = {n(k*a)}$'),b(f'c New total $= {n(k+1)} \\times {n(a+d)} = {n((k+1)*(a+d))}$',f'नया योग $= {n(k+1)} \\times {n(a+d)} = {n((k+1)*(a+d))}$'),f'p ${n((k+1)*(a+d))} - {n(k*a)}$',f'a $= {n(r)}$',b(f'T New average + old number × rise: ${n(a+d)} + {n(k)} \\times {n(d)} = {n(r)}$.',f'नया औसत + पुरानी संख्या × वृद्धि: ${n(a+d)} + {n(k)} \\times {n(d)} = {n(r)}$।')]
@t
def factors(N):
    N=int(N);m=N;p=2;L=[]
    while m>1:
        e=0
        while m%p==0: m//=p;e+=1
        if e: L.append((p,e))
        p+=1
    r=1
    for _,e in L: r*=e+1
    return r,[b('n Write the number as a product of primes','संख्या को अभाज्य गुणनखंडों में लिखें'),f'c ${N} = '+' \\times '.join(f'{p}^{{{e}}}' for p,e in L)+'$',b('f Number of factors = product of (power + 1)','गुणनखंडों की संख्या = (घात + 1) का गुणनफल'),'a $'+' \\times '.join(str(e+1) for _,e in L)+f' = {r}$',b('T Add 1 to each power, then multiply.','हर घात में 1 जोड़ें, फिर गुणा करें।')]
@t
def addmilk(T,a,c,d,e):
    T,a,c,d,e=map(F,(T,a,c,d,e));u=T/(a+c);M=u*a;W=u*c;r=W*d/e-M
    return r,[b(f'g Milk $= {n(T)} \\times \\frac{{{n(a)}}}{{{n(a+c)}}} = {n(M)}$, water $= {n(W)}$',f'दूध $= {n(T)} \\times \\frac{{{n(a)}}}{{{n(a+c)}}} = {n(M)}$, पानी $= {n(W)}$'),b(f'n Water does not change: {n(e)} parts $= {n(W)}$',f'पानी नहीं बदलता: {n(e)} भाग $= {n(W)}$'),b(f'c New milk $= {n(d)}$ parts $= {n(W)} \\times \\frac{{{n(d)}}}{{{n(e)}}} = {n(W*d/e)}$',f'नया दूध $= {n(d)}$ भाग $= {n(W)} \\times \\frac{{{n(d)}}}{{{n(e)}}} = {n(W*d/e)}$'),b(f'a Milk added $= {n(W*d/e)} - {n(M)} = {n(r)}$ litres',f'मिलाया दूध $= {n(W*d/e)} - {n(M)} = {n(r)}$ लीटर'),b('T Fix the part that does not change (water).','जो भाग नहीं बदलता (पानी), उसे स्थिर मानें।')]
@t
def betw(p,k,q):
    # A midway: P p-th from front, Q q-th from end, k persons between P and A
    p,k,q=int(p),int(k),int(q);m=2*k+1
    return p+m+q,[b(f'g P is at place {p} from the front, Q at place {q} from the end',f'P आरंभ से {p}वें और Q अंत से {q}वें स्थान पर है'),b(f'c {k} persons between P and A, so {k} between A and Q also',f'P और A के बीच {k}, अतः A और Q के बीच भी {k}'),b(f'd Between P and Q: ${k} + 1 + {k} = {m}$ persons',f'P और Q के बीच: ${k} + 1 + {k} = {m}$ व्यक्ति'),b(f'a Total $= {p} + {m} + {q} = {p+m+q}$',f'कुल $= {p} + {m} + {q} = {p+m+q}$'),b('T Front place + persons between + end place.','आरंभ का स्थान + बीच के व्यक्ति + अंत का स्थान।')]
@t
def altcap(w,i,k):
    # alternate capitals from left, reverse; i-th from right, then k left
    i,k=int(i),int(k);z=''.join(c.upper() if j%2==0 else c.lower() for j,c in enumerate(w));v=z[::-1];r=v[-(i+k)]
    return r,[b(f'c New word: {" ".join(z)}',f'नया शब्द: {" ".join(z)}'),b(f'd Reverse: {" ".join(v)}',f'उल्टा: {" ".join(v)}'),b(f'n Place {i} from the right, then {k} left = place {i+k} from the right',f'दाएँ से {i}वाँ, फिर {k} बाएँ = दाएँ से {i+k}वाँ'),b(f'a Place {i+k} from the right = {r}',f'दाएँ से {i+k}वाँ = {r}'),b(f'T After reversing, the right count = the left count of the old word.','उल्टा करने पर दाएँ की गिनती = पुराने शब्द में बाएँ की गिनती।')]
QT.update({'saving2':('',''),
'resell':('When a plot is sold for Rs.{0}, the owner loses {1}%. At what price must that plot be sold in order to gain {2}%? (In Rs.)','जब एक भूखंड (प्लॉट) को Rs.{0} में बेचा जाता है, तो मालिक को {1}% की हानि होती है। {2}% लाभ प्राप्त करने के लिए उस भूखंड (प्लॉट) को किस मूल्य पर बेचना चाहिए? (Rs. में)'),
'lossg2':('The loss incurred by selling an article at Rs.{2} is {1}% of the gain attained by selling the same article at Rs.{0}. Find the cost price of the article. (In Rs.)','Rs.{2} में एक वस्तु को बेचने से जो हानि हुई है, वह उसी वस्तु को Rs.{0} में बेचकर प्राप्त होने वाले लाभ का {1}% है। उस वस्तु का क्रय मूल्य ज्ञात कीजिए। (Rs. में)'),
'cisiP':('The difference between the interest earned on the same amount invested under compound interest and simple interest at the same rate of interest for 2 years is Rs.{0}. If the rate of interest is {1}% p.a. then find the amount invested. (In Rs.)','2 वर्ष के लिए समान ब्याज दर पर निवेश की गई राशि पर प्राप्त चक्रवृद्धि ब्याज और साधारण ब्याज के बीच का अंतर Rs.{0} है। यदि ब्याज की दर {1}% प्रति वर्ष है तो निवेश की गई राशि ज्ञात कीजिए। (Rs. में)'),
'betw':('Person A is standing exactly in-between P and Q in a queue. P is {0}th from the front of the queue and Q is {2}th from the end of the queue. P and A have {1} persons between them. What is the total number of people in the queue?','व्यक्ति A एक पंक्ति में P और Q के ठीक बीच में खड़ा है। P, पंक्ति के आरंभ से {0}वें स्थान पर है और Q, पंक्ति के अंत से {2}वें स्थान पर है। P और A के बीच {1} व्यक्ति हैं। पंक्ति में कुल कितने व्यक्ति हैं?')})
@t
def lossg2(a,p,c): return TM['lossgain'](a,p,c,'loss')
@t
def lates(a,c,m): return TM['late'](a,c,m)
@t
def ciint(r,k,I):
    r,I=F(r),F(I);k=int(k);f=((100+r)/100)**k;P=I/(f-1)
    return P,[f'g $R = {n(r)}\\%,\\ n = {k}$, CI $= {n(I)}$',f'f $\\text{{CI}} = P\\left[\\left(1 + \\frac{{R}}{{100}}\\right)^n - 1\\right]$',f'c $({n((100+r)/100)})^{{{k}}} - 1 = {n(f-1)}$',f'a $P = \\frac{{{n(I)}}}{{{n(f-1)}}} = {n(P)}$',b(f'T CI for {k} years at {n(r)}% = {n((f-1)*100)}% of P.',f'{n(r)}% पर {k} वर्ष का चक्रवृद्धि ब्याज = P का {n((f-1)*100)}%।')]
@t
def bags(x):
    x=F(x);l=x*x/100
    return None,[b('n Same SP, same % profit and loss → always a loss','समान विक्रय मूल्य, समान % लाभ और हानि → सदैव हानि'),'f Loss % $= \\frac{x^2}{100}$ ¦ हानि % $= \\frac{x^2}{100}$',f'p $\\frac{{{n(x)}^2}}{{100}} = \\frac{{{n(x*x)}}}{{100}}$',b(f'a Loss $= {n(l)}\\%$',f'हानि $= {n(l)}\\%$'),b('T The selling price is not needed.','विक्रय मूल्य की ज़रूरत नहीं।')]
@t
def remsq(d,r,p='2'):
    d,r,p=int(d),int(r),int(p);z=r**p%d
    return z,[b(f'g Number $= {d}k + {r}$',f'संख्या $= {d}k + {r}$'),b('n The remainder of the power depends only on the remainder','घात का शेषफल केवल शेषफल पर निर्भर है'),f'c ${r}^{{{p}}} = {r**p}$',f'a ${r**p} = {d} \\times {r**p//d} + {z}$',b(f'T Take the power of the remainder, then divide by {d}.',f'शेषफल की घात लें, फिर {d} से भाग दें।')]
@t
def leastrem(dg,r,*x):
    r=int(r);x=[int(i) for i in x];L=lcm(*x);m=10**(int(dg)-1);k=-(-m//L);
    while L*(k-1)+r>=m: k-=1
    v=L*k+r
    return v,[b(f'c LCM of {", ".join(map(str,x))} $= {L}$',f'{", ".join(map(str,x))} का LCM $= {L}$'),b(f'd Smallest multiple of {L} with {dg} digits: ${L} \\times {k} = {L*k}$',f'{dg} अंकों का {L} का सबसे छोटा गुणज: ${L} \\times {k} = {L*k}$'),b(f'n Add the remainder {r}',f'शेषफल {r} जोड़ें'),f'a ${L*k} + {r} = {v}$',b('T LCM × k + remainder.','LCM × k + शेषफल।')]
@t
def spd(a,c,d):
    a,c,d=F(a),F(c),F(d);t_=d/(c-a)
    return c*t_,[b(f'g Extra speed $= {n(c)} - {n(a)} = {n(c-a)}$ km/h',f'अतिरिक्त चाल $= {n(c)} - {n(a)} = {n(c-a)}$ km/h'),b(f'n The extra ${n(d)}$ km is covered by this extra speed in the same time',f'उतने ही समय में ${n(d)}$ km अतिरिक्त, इसी अतिरिक्त चाल से तय होता है'),b(f'c Time $= \\frac{{{n(d)}}}{{{n(c-a)}}} = {n(t_)}$ h',f'समय $= \\frac{{{n(d)}}}{{{n(c-a)}}} = {n(t_)}$ घंटे'),b(f'a Distance $= {n(c)} \\times {n(t_)} = {n(c*t_)}$ km',f'दूरी $= {n(c)} \\times {n(t_)} = {n(c*t_)}$ km'),b('T Time = extra distance ÷ extra speed.','समय = अतिरिक्त दूरी ÷ अतिरिक्त चाल।')]
@t
def pl2(s,p,s2):
    s,p,s2=F(s),F(p),F(s2);c=s*100/(100+p);d=(s2-c)/c*100;w=('profit','लाभ') if d>0 else ('loss','हानि')
    return None,[b(f'g ${n(s)}$ is ${n(100+p)}\\%$ of CP',f'${n(s)}$, क्रय मूल्य का ${n(100+p)}\\%$ है'),b(f'c CP $= {n(s)} \\times \\frac{{100}}{{{n(100+p)}}} = {n(c)}$',f'क्रय मूल्य $= {n(s)} \\times \\frac{{100}}{{{n(100+p)}}} = {n(c)}$'),b(f'd At ${n(s2)}$: {w[0]} $= {n(abs(s2-c))}$',f'${n(s2)}$ पर: {w[1]} $= {n(abs(s2-c))}$'),b(f'a $\\frac{{{n(abs(s2-c))}}}{{{n(c)}}} \\times 100 = {n(abs(d))}\\%$ {w[0]}',f'$\\frac{{{n(abs(s2-c))}}}{{{n(c)}}} \\times 100 = {n(abs(d))}\\%$ {w[1]}'),b('T First find the CP, then compare the new price with it.','पहले क्रय मूल्य निकालें, फिर नए मूल्य से तुलना करें।')]
@t
def midrow(k):
    k=int(k)
    return 2*k-1,[b(f'g He is at place {k} from the right',f'वह दाएँ से {k}वें स्थान पर है'),b(f'n In the middle → he is at place {k} from the left also',f'मध्य में है → बाएँ से भी {k}वाँ है'),f'p ${k} + {k} - 1$',f'a $= {2*k-1}$',b('T Middle place: 2 × place − 1.','मध्य स्थान: 2 × स्थान − 1।')]
@t
def oddev(op,k,*s):
    # odd +op, even -op (op may be like 2 or 3:-3 ), k = R5 / L5
    a,c=(op.split(':')+[None])[:2]; a=int(a); c=int(c) if c else -a; s=[int(i) for i in s]; z=[i+a if i%2 else i+c for i in s]; v=sorted(z); q=int(k[1:]); r=v[-q] if k[0]=='R' else v[q-1]
    side_=('right','दाएँ',v[::-1][:q]) if k[0]=='R' else ('left','बाएँ',v[:q])
    f=lambda L:' '.join(map(str,L))
    return r,[b(f'n Odd {sg(a)}, even {sg(c)}',f'विषम {sg(a)}, सम {sg(c)}'),b(f'c New sequence: {f(z)}',f'नया अनुक्रम: {f(z)}'),b(f'd Ascending: {f(v)}',f'आरोही: {f(v)}'),b(f'a From the {side_[0]}: {", ".join(map(str,side_[2]))} → number {q} is {r}',f'{side_[1]} से: {", ".join(map(str,side_[2]))} → {q}वीं संख्या {r} है'),b(f'T Only {q} numbers from the {side_[0]} end are needed.',f'केवल {side_[1]} छोर की {q} संख्याएँ चाहिए।')]
QT.update({'lates':('A travels from X to Y at a speed of {0} kmph and reaches {2} minutes late. If he travels at a speed of {1} kmph, he reaches early by {2} minutes. Find the distance between X and Y. (In km)','A, X से Y तक {0} kmph की चाल से यात्रा करता है और {2} मिनट देरी से पहुँचता है। यदि वह {1} kmph की चाल से यात्रा करता, तो {2} मिनट जल्दी पहुँचता। X और Y के बीच की दूरी ज्ञात कीजिए। (km में)'),
'markp':('A tradesman marks the price of his goods such that after allowing a discount of {1}%, he earns a profit of {2}%. What is the marked price of an article whose cost price is Rs.{0}? (In Rs.)','एक व्यापारी अपने माल का मूल्य इस प्रकार अंकित करता है कि {1}% की छूट देने के बाद भी, वह {2}% का लाभ प्राप्त करता है। Rs.{0} के क्रय मूल्य वाली वस्तु का अंकित मूल्य ज्ञात कीजिए। (Rs. में)'),
'ciint':('A sum of money is invested at {0}% per annum compounding annually for {1} years. If the interest received is Rs.{2}, find the principal. (In Rs.)','एक धनराशि को {1} वर्षों के लिए {0}% वार्षिक चक्रवृद्धि ब्याज दर पर निवेश किया जाता है। यदि प्राप्त ब्याज Rs.{2} है, तो मूलधन ज्ञात कीजिए। (Rs. में)'),
'spd':('If a man drives at {1} kmph instead of {0} kmph, he will travel {2} km more. Find the distance travelled by him when he travels at {1} kmph. (In km)','यदि एक आदमी {0} kmph के बजाय {1} kmph पर गाड़ी चलाता है, तो वह {2} km अधिक यात्रा करेगा। जब वह {1} kmph की चाल से यात्रा करता है तो उसके द्वारा तय की गई दूरी ज्ञात कीजिए। (km में)')})
