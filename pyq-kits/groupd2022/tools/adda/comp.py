# usage: python3 tools/adda/comp.py <set_dir>  -> reads <set_dir>/notes.txt and key.txt (100 letters, from read.py), writes src_a..d.txt and sol_a..d.txt
# notes.txt, per question:
#   [n] chapterId;e|m|h;concept        short ids: q. = quant.  r. = reason.  g. = ga.   section comes from the chapter (physics / chemistry / biology = S, other ga.* = G); add ;S or ;G or ;R to force it
#   E: English stem / H: Hindi stem ('||' = new line)     O: four options joined by ' ~ ', each 'english | hindi' or one text for both     K: letter (only to change the key)
#   Maths / Reasoning: 'X: body' with X a title code from TT below, or 'S title ¦ शीर्षक :: body ¦ hindi body'; then 'T trick ¦ hindi'
#   Science / GK: '- point ¦ hindi' x3, 'F fact ¦ hindi' x2, 'T trick ¦ hindi'
import re,sys,os
D=sys.argv[1]; K=open(f'{D}/key.txt').read().strip(); assert len(K)==100
TT={'G':'Given ¦ दिया है','F':'Formula ¦ सूत्र','C':'Calculation ¦ गणना','R':'Result ¦ परिणाम','K':'Check ¦ जाँच','L':'Rule ¦ नियम','P':'Pattern ¦ पैटर्न','A':'Apply it ¦ लागू करें','Q':'Arrange ¦ क्रम बनाएँ','N':'Count ¦ गिनती','D':'Differences ¦ अंतर','X':'Compare ¦ तुलना','V':'Put the values ¦ मान रखें','U':'Set up ¦ समीकरण','W':'Next step ¦ अगला चरण'}
ME={'{NOTE}':'(NOTE: Operations should be performed on the whole numbers, without breaking down the numbers into their constituent digits. E.g. 13 – operations on 13 such as adding / subtracting / multiplying etc. to 13 can be performed. Breaking down 13 into 1 and 3 and then performing mathematical operations on 1 and 3 is not allowed.)',
'{TURN}':'(All turns are 90-degree turns only.)','{SYL}':'Three statements are given, followed by three conclusions numbered I, II and III. Assuming the statements to be true, even if they seem to be at variance with commonly known facts, decide which of the conclusions logically follow(s) from the statements.',
'{REL}':'Select the option that is related to the fifth number in the same way as the second number is related to the first number and the fourth number is related to the third number.','{SER}':'Which of the following numbers will replace the question mark (?) in the given series?','{SETS}':'Select the set in which the numbers are related in the same way as are the numbers of the following sets.',
'{VENN}':'Study the given diagram carefully and answer the question. The numbers in different sections indicate the number of','{ST2}':'In this question, a statement is followed by two conclusions. Which of the two conclusions is/are true with respect to the statement?'}
MH={'{NOTE}':'(नोट: संक्रियाएँ पूर्ण संख्याओं पर की जानी चाहिए, संख्याओं को उनके घटक अंकों में तोड़े बिना। उदाहरण 13 – 13 पर जोड़ना/घटाना/गुणा करना आदि संक्रियाएँ की जा सकती हैं। 13 को 1 और 3 में तोड़कर 1 और 3 पर संक्रियाएँ करने की अनुमति नहीं है।)',
'{TURN}':'(सभी मोड़ केवल 90 डिग्री के हैं।)','{SYL}':'तीन कथन और उनके बाद I, II और III क्रमांकित तीन निष्कर्ष दिए गए हैं। कथनों को सत्य मानते हुए, भले ही वे सामान्यतः ज्ञात तथ्यों से भिन्न प्रतीत हों, निर्णय कीजिए कि कौन-सा/से निष्कर्ष कथनों का तार्किक रूप से अनुसरण करता है/करते हैं।',
'{REL}':'उस विकल्प का चयन कीजिए जो पाँचवीं संख्या से उसी प्रकार संबंधित है जिस प्रकार दूसरी संख्या पहली संख्या से और चौथी संख्या तीसरी संख्या से संबंधित है।','{SER}':'दी गई शृंखला में प्रश्नवाचक चिह्न (?) के स्थान पर निम्नलिखित में से कौन-सी संख्या आएगी?','{SETS}':'उस समुच्चय का चयन कीजिए जिसमें संख्याएँ उसी प्रकार संबंधित हैं जिस प्रकार निम्नलिखित समुच्चयों की संख्याएँ संबंधित हैं।',
'{VENN}':'दिए गए आरेख का ध्यानपूर्वक अध्ययन कीजिए और प्रश्न का उत्तर दीजिए। विभिन्न भागों में दी गई संख्याएँ','{ST2}':'इस प्रश्न में एक कथन के बाद दो निष्कर्ष दिए गए हैं। कथन के संबंध में दोनों में से कौन-सा/से निष्कर्ष सत्य है/हैं?'}
XX={   # more repeated instructions: {name}: (English, Hindi)
'{SYL2}':('Three statements are given, followed by two conclusions numbered I and II. Assuming the statements to be true, even if they seem to be at variance with commonly known facts, decide which of the conclusions logically follow(s) from the statements.','तीन कथन और उनके बाद I और II क्रमांकित दो निष्कर्ष दिए गए हैं। कथनों को सत्य मानते हुए, भले ही वे सामान्यतः ज्ञात तथ्यों से भिन्न प्रतीत हों, निर्णय कीजिए कि कौन-सा/से निष्कर्ष कथनों का तार्किक रूप से अनुसरण करता है/करते हैं।'),
'{CLU}':('In the given letter-cluster pairs, the first letter-cluster is related to the second letter-cluster following a certain logic. Study the given pairs carefully, and from the given options, select the pair that follows the same logic.','दिए गए अक्षर-समूह युग्मों में, पहला अक्षर-समूह एक निश्चित तर्क के अनुसार दूसरे अक्षर-समूह से संबंधित है। दिए गए युग्मों का ध्यानपूर्वक अध्ययन कीजिए और दिए गए विकल्पों में से उस युग्म का चयन कीजिए जो उसी तर्क का अनुसरण करता है।'),
'{CODE}':('In this question, a group of numbers/symbols is coded using letters as per the table given below and the conditions which follow. The correct combination of codes following the conditions is your answer.','इस प्रश्न में, संख्याओं/प्रतीकों के एक समूह को नीचे दी गई तालिका और उसके बाद दी गई शर्तों के अनुसार अक्षरों में कूटबद्ध किया गया है। शर्तों का पालन करने वाला कूटों का सही संयोजन ही आपका उत्तर है।'),
'{APX}':('Which of the following options is the closest approximate value which will come in place of the question mark (?) in the following equation?','निम्नलिखित समीकरण में प्रश्नवाचक चिह्न (?) के स्थान पर आने वाला निकटतम सन्निकट मान निम्नलिखित में से कौन-सा है?'),
'{ST4}':('A statement is given, followed by four conclusions given in the options. Find out which conclusion is true based on the given statement.','एक कथन दिया गया है, जिसके बाद विकल्पों में चार निष्कर्ष दिए गए हैं। ज्ञात कीजिए कि दिए गए कथन के आधार पर कौन-सा निष्कर्ष सत्य है।'),
'{RSC}':('Read the given statement and conclusions carefully. Assuming that the information given in the statement is true, decide which of the given conclusions logically follow(s) from the statement.','दिए गए कथन और निष्कर्षों को ध्यानपूर्वक पढ़िए। कथन में दी गई जानकारी को सत्य मानते हुए निर्णय कीजिए कि दिए गए निष्कर्षों में से कौन-सा/से कथन का तार्किक रूप से अनुसरण करता है/करते हैं।'),
'{TWO}':('Consider the statements given below and identify the correct answer.','नीचे दिए गए कथनों पर विचार कीजिए और सही उत्तर की पहचान कीजिए।'),
'{FOL}':('Study the given series and answer the question that follows.','दी गई शृंखला का अध्ययन कीजिए और उसके बाद दिए गए प्रश्न का उत्तर दीजिए।')}
for a,(x,y) in XX.items(): ME[a]=x; MH[a]=y
XO={   # whole choices: {name}
'{F1}':'Only conclusion I follows | केवल निष्कर्ष I अनुसरण करता है','{F2}':'Only conclusion II follows | केवल निष्कर्ष II अनुसरण करता है','{FN}':'Neither conclusion I nor II follows | न तो निष्कर्ष I और न ही II अनुसरण करता है','{FB}':'Both conclusions I and II follow | निष्कर्ष I और II दोनों अनुसरण करते हैं','{FE}':'Either conclusion I or II follows | या तो निष्कर्ष I या II अनुसरण करता है','{F0}':'None of the conclusions follow | कोई भी निष्कर्ष अनुसरण नहीं करता है',
'{T1}':'Only conclusion I is true | केवल निष्कर्ष I सत्य है','{T2}':'Only conclusion II is true | केवल निष्कर्ष II सत्य है','{TN}':'Neither conclusion I nor II is true | न तो निष्कर्ष I और न ही II सत्य है','{TB}':'Both conclusions I and II are true | निष्कर्ष I और II दोनों सत्य हैं',
'{ST}':'Both the statements are true | दोनों कथन सत्य हैं','{SF}':'Both the statements are false | दोनों कथन असत्य हैं','{S1}':'Statement-I is true, and Statement-II is false | कथन-I सत्य है और कथन-II असत्य है','{S2}':'Statement-II is true, and Statement-I is false | कथन-II सत्य है और कथन-I असत्य है'}
WD={'One':'एक','Two':'दो','Three':'तीन','Four':'चार','Five':'पाँच','Zero':'शून्य','None':'कोई नहीं','East':'पूर्व','West':'पश्चिम','North':'उत्तर','South':'दक्षिण'}
def au(t):
    if t in WD: return f'{t} | {WD[t]}'
    for a,b in ((' days','दिन'),(' years','वर्ष'),(' minutes','मिनट'),(' hours','घंटे')):
        if t.endswith(a): return f'{t} | {t[:-len(a)]} {b}'
    return t
DF={'e':'easy','m':'moderate','h':'hard'}; src={}; sol={}; bad=[]
for m in re.finditer(r'^\[(\d+)\] ([^\n]*)\n(.*?)(?=^\[\d+\] |\Z)',open(f'{D}/notes.txt',encoding='utf-8').read(),re.S|re.M):
    n=int(m.group(1)); assert n not in src,('dup',n); h=m.group(2).split(';'); ch=re.sub(r'^([qrg])\.',lambda x:{'q':'quant.','r':'reason.','g':'ga.'}[x.group(1)],h[0])
    sec=h[3] if len(h)>3 else {'quant':'M','reason':'R','ga':'G'}[ch.split('.')[0]] if ch not in('ga.physics','ga.chemistry','ga.biology') else 'S'
    d={};s=[]
    for l in [x.strip() for x in m.group(3).split('\n') if x.strip()]:
        k=re.match(r'([EHOK]): (.*)',l)
        if k and k.group(1) not in d and not s: d[k.group(1)]=k.group(2); continue
        k=re.match(r'([A-Z]): (.*)',l)
        if k or (l.startswith('S ') and ' :: ' in l):
            a,b=('S '+TT[k.group(1)],k.group(2)) if k else l.split(' :: ',1)
            if ' ¦ ' not in b and not re.search(r'[a-z]{3}',re.sub(r'\\\(.*?\\\)|cosec|sin|cos|tan|sec|cot','',b)) and re.search('[A-Za-z]{3}',b): b=b+' ¦ '+b      # only capitals: same in both languages
            if re.match(r'[STF-] ',b): bad.append((n,'body starts with a marker',b[:40]))
            s+=[a,b]
        else: s.append(l)
    e,hh=d['E'],d['H']
    for a,b in ME.items(): e=e.replace(a,b)
    for a,b in MH.items(): hh=hh.replace(a,b)
    o=[XO.get(x.strip(),x.strip()) for x in d['O'].split(' ~ ')]
    if len(o)!=4: bad.append((n,'options',len(o))); continue
    src[n]='\n'.join([f'[Q{n}]','EN: '+e,'HI: '+hh]+[f'{L}: {x if " | " in x else au(x)}' for L,x in zip('ABCD',o)]+['ANS: '+d.get('K',K[n-1]),f'META: {sec};{ch};{DF[h[1]]};{h[2]}'])
    for l in s:
        if ' ¦ ' not in l and re.search(r'[A-Za-z]{3,}',re.sub(r'\\\(.*?\\\)','',l)): bad.append((n,'not bilingual',l[:50]))
        if l.count(' ¦ ')>1: bad.append((n,'two ¦',l[:50]))
    if sec in 'MR':
        if [x for x in s if x[:2] in('F ','- ')]: bad.append((n,'marker'))
    elif [x for x in s if x[:2] not in('F ','- ','T ')]: bad.append((n,'GK line',s))
    if n!=0 and re.search('[\u0900-\u097f]',e): bad.append((n,'Hindi in E'))
    sol[n]='\n'.join([f'[Q{n}]']+s)
for x,a in zip('abcd',(1,26,51,76)):
    for nm,X in(('src',src),('sol',sol)): open(f'{D}/{nm}_{x}.txt','w',encoding='utf-8').write('\n\n'.join(X[i] for i in range(a,a+25) if i in X)+'\n')
from collections import Counter
print(D,'questions',len(src),'missing',[i for i in range(1,101) if i not in src]); print(Counter(re.search(r'META: (.)',v).group(1) for v in src.values()),'should be R30 M25 S25 G20'); print('problems:',bad or 'none')
