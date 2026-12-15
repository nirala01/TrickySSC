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
    S=[sh(a,e) for a,e in zip(w,c)]; r=''.join(mv(a,d) for a,d in zip(x,S)); u=len(set(S))==1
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
