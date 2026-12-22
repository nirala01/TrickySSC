# usage: python3 tools/blackbook/comp.py N WORKDIR  -> reads enN.json, keyN.txt and hiN_a..d.txt, writes setNN/src_*.txt and sol_*.txt
# hiN_*.txt, per question: [Qn] / EN: (only to replace the extracted stem) / B: phrases that start a new line, joined by ' ~ ' / H: Hindi stem
#   O: the four Hindi options joined by ' ~ ' ('=' = same as English, '!text' = this text in both languages) / ANS: (only to change the key) / M: chapterId;difficulty;concept
#   then the solution lines in the sol_*.txt format. {NOTE}, {VC}, {HASH} ... in H are the repeated Hindi instructions in MAC below.
import json,re,sys,glob,os
N=int(sys.argv[1]); W0=sys.argv[2]; K=open(f'{W0}/key{N}.txt').read().strip()
E=json.load(open(f'{W0}/en{N}.json')); OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..',f'set{N:02d}'); os.makedirs(OUT,exist_ok=True)
MAC={'{NOTE}':'(नोट: संक्रियाएँ पूर्ण संख्याओं पर की जानी चाहिए, संख्याओं को उनके घटक अंकों में तोड़े बिना। उदाहरण 13 – 13 पर जोड़ना/घटाना/गुणा करना आदि संक्रियाएँ की जा सकती हैं। 13 को 1 और 3 में तोड़कर 1 और 3 पर संक्रियाएँ करने की अनुमति नहीं है।)',
'{VC}':'प्रत्येक स्वर को अंग्रेज़ी वर्णमाला क्रम में उसके ठीक बाद वाले अक्षर से और प्रत्येक व्यंजन को उसके ठीक पहले वाले अक्षर से बदल दिया जाता है।',
'{LR}':'दी गई शृंखला को देखकर नीचे दिए गए प्रश्न का उत्तर दीजिए। गिनती केवल बाएँ से दाएँ की जानी है।',
'{SUFF}':'इस प्रश्न में एक प्रश्न के बाद (I) और (II) क्रमांकित दो कथन दिए गए हैं। आपको निर्णय करना है कि कथनों में दिए गए आँकड़े प्रश्न का उत्तर देने के लिए पर्याप्त हैं या नहीं। दोनों कथन पढ़कर उपयुक्त उत्तर चुनिए।',
'{ODDP}':'अंग्रेज़ी वर्णमाला क्रम के आधार पर, निम्नलिखित चार अक्षर-समूह युग्मों में से तीन किसी प्रकार से समान हैं और एक समूह बनाते हैं। कौन-सा युग्म उस समूह से संबंधित नहीं है?||(नोट: असंगत युग्म व्यंजनों/स्वरों की संख्या या अक्षर-समूह में उनके स्थान पर आधारित नहीं है।)',
'{ODDL}':'अंग्रेज़ी वर्णमाला क्रम के आधार पर, निम्नलिखित चार अक्षर-समूहों में से तीन किसी प्रकार से समान हैं और एक समूह बनाते हैं। कौन-सा अक्षर-समूह उस समूह से संबंधित नहीं है?||(नोट: असंगत समूह व्यंजनों/स्वरों की संख्या या अक्षर-समूह में उनके स्थान पर आधारित नहीं है।)',
'{WEEK}':'में से प्रत्येक की परीक्षा सोमवार से शुरू होकर उसी सप्ताह के रविवार को समाप्त होने वाले सप्ताह के अलग-अलग दिन है।',
'{QM}':'निम्नलिखित समीकरण में प्रश्नवाचक चिह्न (?) के स्थान पर क्या आएगा?',
'{SER}':'दी गई शृंखला में प्रश्नवाचक चिह्न (?) के स्थान पर क्या आना चाहिए?',
'{SERL}':'अंग्रेज़ी वर्णमाला क्रम के आधार पर दी गई शृंखला में ? के स्थान पर क्या आना चाहिए?',
'{PAIR}':'उस युग्म को चुनिए जो नीचे दिए गए दो युग्मों के समान पैटर्न का अनुसरण करता है। दोनों युग्म एक ही पैटर्न का अनुसरण करते हैं।',
'{NUM5}':'यह प्रश्न नीचे दी गई पाँच, तीन-अंकीय संख्याओं पर आधारित है।',
'{E697}':'(उदाहरण: 697 – पहला अंक = 6, दूसरा अंक = 9 और तीसरा अंक = 7)||(नोट: सभी संक्रियाएँ बाएँ से दाएँ की जानी हैं।)',
'{HASH}':'निम्नलिखित में से कौन-से अक्षर-समूह # और % के स्थान पर आने चाहिए ताकि :: के बाईं ओर के अक्षर-समूह युग्म के बीच का पैटर्न और संबंध वही हो जो :: के दाईं ओर है?',
'{SETS}':'नीचे संख्याओं के दो समुच्चय दिए गए हैं। प्रत्येक समुच्चय में पहली संख्या पर एक निश्चित गणितीय संक्रिया करने से दूसरी संख्या प्राप्त होती है। इसी प्रकार दूसरी संख्या पर एक निश्चित गणितीय संक्रिया करने से तीसरी संख्या प्राप्त होती है, और इसी प्रकार आगे भी। दिए गए विकल्पों में से कौन-सा उन्हीं संक्रियाओं का अनुसरण करता है?',
'{NOTE2}':'(नोट: दो/तीन अंकों की संख्या को संक्रियाओं के लिए अलग-अलग अंकों में नहीं तोड़ा जा सकता। उदाहरण के लिए, यदि 37 के बाद 10 है, तो संक्रिया 3+7 नहीं हो सकती, क्योंकि दो अंकों की संख्या को अलग-अलग अंकों में नहीं तोड़ा जा सकता।)',
'{SYL}':'दिए गए कथन और निष्कर्ष ध्यानपूर्वक पढ़िए। कथनों में दी गई जानकारी को सत्य मानते हुए, भले ही वह सामान्यतः ज्ञात तथ्यों से भिन्न प्रतीत हो, निर्णय कीजिए कि दिए गए निष्कर्षों में से कौन-सा/से कथनों का तार्किक रूप से अनुसरण करता है/करते हैं।',
'{TURN}':'(जब तक निर्दिष्ट न हो, सभी मोड़ केवल 90 डिग्री के हैं।)',
'{1DIG}':'सभी संख्याएँ केवल एक अंक की हैं।',
'{CODE}':'एक निश्चित कूट भाषा में,',
'{TRI}':'निम्नलिखित त्रिकों में अक्षरों का प्रत्येक समूह एक निश्चित तर्क के अनुसार अगले समूह से संबंधित है। दिए गए विकल्पों में से वह चुनिए जो उसी तर्क का अनुसरण करता है।',
'{SETN}':'उस समुच्चय को चुनिए जिसमें संख्याएँ उसी प्रकार संबंधित हैं जिस प्रकार निम्नलिखित समुच्चयों की संख्याएँ संबंधित हैं।',
'{LN}':'दी गई शृंखला को तार्किक रूप से पूरा करने के लिए प्रश्नवाचक चिह्न (?) के स्थान पर निम्नलिखित में से कौन-सा अक्षर-संख्या समूह आएगा?',
'{FAR}':'बिंदु A पर पुनः पहुँचने के लिए उसे कितनी दूर (न्यूनतम दूरी) और किस दिशा में गाड़ी चलानी चाहिए? (जब तक निर्दिष्ट न हो, सभी मोड़ केवल 90 डिग्री के हैं।)',
'{KIN}':'एक निश्चित कूट भाषा में,||A + B का अर्थ है ‘A, B की बहन है’,||A @ B का अर्थ है ‘A, B का भाई है’,||A - B का अर्थ है ‘A, B की पत्नी है’,||और A # B का अर्थ है ‘A, B का पिता है’।'}
W={'One':'एक','Two':'दो','Three':'तीन','Four':'चार','Five':'पाँच','Six':'छह','Seven':'सात','Eight':'आठ','Nine':'नौ','None':'कोई नहीं'}
UN=[(r' days$',' दिन'),(r' years$',' वर्ष'),(r' hours$',' घंटे'),(r' seconds$',' सेकंड'),(r' lakh$',' लाख'),(r' grams$',' ग्राम'),(r' profit$',' लाभ'),(r' loss$',' हानि')]
def en(t):
    t=t.replace('\u2126','Ω'); t=re.sub(r'([?)]|[a-z][.:]) ?\d{3,6}$',r'\1',t)      # 2024: a stray code number is printed after some stems
    t=re.sub(r'\b(c?m)2\b',r'\1²',t); t=re.sub(r'\b(c?m)3\b',r'\1³',t); t=t.replace('CO2','CO₂').replace('₹ ','₹')
    t=re.sub(r'(?<!\|) ?\((NOTE|Note|Example)',r'||(\1',t); t=re.sub(r'\(Right\) ?(?=\S)','(Right)||',t); t=re.sub(r' ?\(Left\)','||(Left)',t)
    t=re.sub(r' (?=(?:Statements?:|Conclusions?:|\((?:I|II)\):? [A-Z]|Statement I+:|Conclusion \(I+\):|Which of the following (?:is|statements are) correct|Who sits|How many (?:people|boxes) ))','||',t)
    for a,b in (('NH3','NH₃'),('H2O','H₂O'),('H2reduced','H₂ reduced'),('H2(g)','H₂(g)'),('CH2','CH₂'),('MnO2','MnO₂'),('MnCl2','MnCl₂'),('Cl2','Cl₂'),('K2','K₂'),('crosssect','cross-sect'),('singlecell','single-cell'),('singledigit','single-digit'),('single digit numbers','single-digit numbers'),('twoletter','two-letter'),('lettercluster','letter-cluster'),('evennumber','even-number'),('firstever','first-ever'),('90degree','90-degree'),('interministerial','inter-ministerial'),('ex- post','ex-post'),('five- sixth','five-sixth'),('real- life','real-life'),('90 degrees turns','90-degree turns'),('90-degrees turns','90-degree turns'),('co- chaired','co-chaired'),('‘-‘ ,','‘−’,'),('‘÷’ ,','‘÷’,'),('‘x’','‘×’')): t=t.replace(a,b)
    t=re.sub(r'\|\|\|\|+','||',t)
    t=re.sub(r'(\|\|Statements:) ([^|]+)',lambda m:m.group(1)+'||'+re.sub(r'\. (?=[A-Z])','.||',m.group(2)),t)      # every statement on its own line
    t=re.sub(r'([a-z])- ([a-z])',r'\1-\2',t).replace('\u200b','').replace(' , %',', %').replace('−‘','−’').replace('and ×’','and ‘×’')
    return t
DIR={'north':'उत्तर','south':'दक्षिण','east':'पूर्व','west':'पश्चिम'}
CON=[(r'^Only conclusion \((I+)\) follows(\.?)$',r'केवल निष्कर्ष (\1) अनुसरण करता है'),(r'^Both conclusions \(I\) and \(II\) follow(\.?)$','निष्कर्ष (I) और (II) दोनों अनुसरण करते हैं'),(r'^Neither conclusion \(I\) nor \(II\) follows(\.?)$','न तो निष्कर्ष (I) और न ही (II) अनुसरण करता है')]
def auto(t):      # 2024: also directions, conclusions, ordinals
    if t in W: return W[t]
    m=re.fullmatch(r'(\d+ km) (?:to the|towards(?: the)?) (\w+)',t)
    if m and m.group(2).lower() in DIR: return f'{m.group(1)} {DIR[m.group(2).lower()]} की ओर'
    for a,b in CON:
        if re.match(a,t): return re.sub(a,b,t)+('।' if t.endswith('.') else '')
    m=re.fullmatch(r'(\d+)(?:st|nd|rd|th)',t)
    if m: return m.group(1)+'वाँ'
    for a,b in UN:
        if re.search(a,t): return re.sub(a,b,t)
    return t
src={};sol={}
for f in sorted(glob.glob(f'{W0}/hi{N}_*.txt')):
    for m in re.finditer(r'^\[Q(\d+)\]\n(.*?)(?=^\[Q\d+\]|\Z)',open(f,encoding='utf-8').read(),re.S|re.M):
        n=int(m.group(1)); assert n not in src,('dup',n); L=[l.strip() for l in m.group(2).split('\n') if l.strip()]
        d={};s=[]
        for l in L:
            k=re.match(r'(EN|B|H|O|M|ANS): ',l)
            if k and 'M' not in d: d[k.group(1)]=l[len(k.group(0)):]
            else:
                if ' ¦ ' not in l and re.search(r'[A-Za-z]{3,}',re.sub(r'\\\(.*?\\\)','',l)):
                    if not re.search(r'[a-z]{3}',re.sub(r'\\\(.*?\\\)','',l)): l=l+' ¦ '+l
                    else: print('NOT BILINGUAL',n,l[:60])
                s.append(l)
        e=E[str(n)]; t=d.get('EN') or en(e['EN'])
        for p in d.get('B','').split(' ~ ') if 'B' in d else []:
            assert p in t,(n,'break phrase',p); t=re.sub(r' ?'+re.escape(p),lambda _:'||'+p,t,count=1)
        h=d['H']
        for a,b in MAC.items(): h=h.replace(a,b)
        assert not re.search(r'\{[A-Z][A-Z0-9]*\}',re.sub(r'\\\(.*?\\\)','',h)),(n,h[:60])      # an unknown {MACRO}; curly brackets in a sum are fine
        o=[en(e.get(x,'')) for x in 'ABCD']; hh=d['O'].split(' ~ ') if 'O' in d else ['=']*4
        assert len(hh)==4,(n,'options',hh); ls=[]
        for x,a,b in zip('ABCD',o,hh):
            b=b.strip()
            if b=='=': v=a if auto(a)==a else f'{a} | {auto(a)}'
            elif b.startswith('!'): v=b[1:]          # same text for both
            elif ' | ' in b: v=b
            else: v=f'{a} | {b}'
            assert v.strip() and not v.startswith(' |'),(n,x,'empty option'); ls.append(f'{x}: {v}')
        sec='S' if n<26 else 'M' if n<51 else 'R' if n<81 else 'G'
        src[n]='\n'.join([f'[Q{n}]',f'EN: {t.replace("||||","||")}',f'HI: {h}',*ls,f'ANS: {d.get("ANS",K[n-1])}',f'META: {sec};{d["M"]}'])
        sol[n]='\n'.join([f'[Q{n}]',*s])
for x,a,b in (('a',1,25),('b',26,50),('c',51,80),('d',81,100)):
    for nm,D in (('src',src),('sol',sol)): open(f'{OUT}/{nm}_{x}.txt','w',encoding='utf-8').write('\n\n'.join(D[n] for n in range(a,b+1) if n in D)+'\n')
for n,v in sol.items():
    L=v.split('\n')[1:]
    for i,l in enumerate(L):
        if 26<=n<=80:
            if l.startswith('F ') or l.startswith('- '): print('BAD marker',n,l[:60])
            if l.startswith('S ') and (i+1>=len(L) or L[i+1][:2] in ('S ','T ') or re.search(r'→|=| is ',l.split(' ¦ ')[0]) ): print('BAD step',n,l[:60])
        elif l[:2] not in ('- ','F ','T '): print('BAD line',n,l[:60])
    if sum(l.startswith('T ') for l in L)!=1: print('BAD trick',n)
print(N,'have',len(src),'missing',[n for n in range(1,101) if n not in src])
