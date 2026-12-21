from lib import *

PORTS = table(["Protocol", "Full form", "Use", "Port"], [
  ["HTTP", "HyperText Transfer Protocol", "Web pages", "80"],
  ["HTTPS", "HTTP Secure", "Secure web pages (padlock)", "443"],
  ["FTP", "File Transfer Protocol", "File transfer", "20 / 21"],
  ["SMTP", "Simple Mail Transfer Protocol", "<b>Sending</b> e-mail", "25"],
  ["POP3", "Post Office Protocol v3", "<b>Receiving</b> e-mail (downloads it)", "110"],
  ["IMAP", "Internet Message Access Protocol", "Receiving e-mail (keeps it on server)", "143"],
  ["DNS", "Domain Name System", "Turns names into IP addresses", "53"],
  ["SSH / Telnet", "Secure Shell / Telnet", "Remote login (SSH is encrypted)", "22 / 23"]])

OSI = table(["#", "OSI layer", "Job / device"], [
  ["7", "Application", "User services — HTTP, FTP, SMTP, DNS"],
  ["6", "Presentation", "Translation, encryption, compression"],
  ["5", "Session", "Opens, manages and closes sessions"],
  ["4", "Transport", "End-to-end delivery — TCP, UDP"],
  ["3", "Network", "Routing and IP addresses — <b>router</b>"],
  ["2", "Data Link", "MAC addresses, frames — <b>switch, bridge</b>"],
  ["1", "Physical", "Bits over cables and signals — <b>hub, repeater</b>"]])

EN = f"""
{box("key","Where it comes in CGL","Networking and Internet give the most questions in the CGL Tier 2 Computer module. Expect full forms, protocols, network types, devices, OSI layers and security terms.")}

<h2>1. Types of networks (by area)</h2>
{table(["Type", "Covers", "Example"], [
  ["PAN — Personal Area Network", "A few metres", "Bluetooth between phone and earbuds"],
  ["LAN — Local Area Network", "A room, building or campus", "Office or school computer lab"],
  ["MAN — Metropolitan Area Network", "A city", "City-wide cable TV network"],
  ["WAN — Wide Area Network", "Countries and continents", "The Internet (largest WAN)"]])}
{box("trick","Size order","<b>PAN &lt; LAN &lt; MAN &lt; WAN</b> — 'Please Leave My Window'.")}

<h2>2. Topologies</h2>
{table(["Topology", "Shape", "Key point"], [
  ["Bus", "All on one main cable (backbone)", "Cheap; if the backbone breaks, the whole network fails"],
  ["Star", "All connected to a central hub/switch", "Most common in LANs; hub failure stops everything"],
  ["Ring", "Each connected to two neighbours in a circle", "Data travels in one direction (token passing)"],
  ["Mesh", "Every device linked to every other", "Most reliable; costly. Links needed = n(n − 1)/2"],
  ["Tree", "Star networks joined in a hierarchy", "Combination of bus and star"]])}

<h2>3. Network devices</h2>
{table(["Device", "What it does"], [
  ["Hub", "Sends data to <b>all</b> ports (not intelligent)"],
  ["Switch", "Sends data only to the right device using <b>MAC address</b>"],
  ["Router", "Connects <b>different networks</b>; picks the best path using <b>IP address</b>"],
  ["Modem", "<b>Mo</b>dulator–<b>Dem</b>odulator: converts digital ↔ analog signals"],
  ["Repeater", "Boosts a weak signal over long distances"],
  ["Bridge", "Joins two LAN segments"],
  ["Gateway", "Connects networks that use <b>different protocols</b>"]])}

<h2>4. OSI model — 7 layers</h2>
{OSI}
{box("trick","Hook (from layer 1 up)","'<b>P</b>lease <b>D</b>o <b>N</b>ot <b>T</b>hrow <b>S</b>ausage <b>P</b>izza <b>A</b>way' — Physical, Data Link, Network, Transport, Session, Presentation, Application.")}

<h2>5. Protocols and ports</h2>
{PORTS}
{box("trick","E-mail hook","<b>S</b>MTP = <b>S</b>end. POP3 and IMAP = receive.")}

<h2>6. Addresses and the web</h2>
{ul(["<b>IPv4</b> address = <b>32 bits</b> (e.g. 192.168.1.1). <b>IPv6</b> = <b>128 bits</b>. <b>MAC</b> address = 48 bits, burnt into the network card.",
     "<b>URL</b> = Uniform Resource Locator, e.g. https://www.trickyssc.com/index.html → protocol, domain name, path.",
     "<b>WWW</b> was invented by <b>Tim Berners-Lee</b> (1989). <b>ARPANET</b> (1969, USA) was the forerunner of the Internet.",
     "<b>ISP</b> = Internet Service Provider. <b>VoIP</b> = Voice over Internet Protocol. <b>HTML</b> = HyperText Markup Language.",
     "E-mail: <b>CC</b> = carbon copy (everyone sees), <b>BCC</b> = blind carbon copy (hidden from others)."])}

<h2>7. Security terms</h2>
{table(["Term", "Meaning"], [
  ["Virus", "Attaches to a file/program and spreads when it runs"],
  ["Worm", "Spreads by itself across networks — needs no host file"],
  ["Trojan horse", "Looks useful but does harm in the background"],
  ["Ransomware", "Locks or encrypts your data and demands money"],
  ["Spyware / Keylogger", "Secretly records your activity or keystrokes"],
  ["Phishing", "Fake e-mails or sites that steal passwords and bank details"],
  ["Firewall", "Blocks unauthorised traffic between a network and the Internet"],
  ["Encryption", "Turns data into code so only the right person can read it"]])}
{box("trap","Traps","Router works on IP addresses; switch on MAC addresses. · SMTP sends, POP3/IMAP receive. · The Internet is the largest WAN. · A worm does not need a host file; a virus does.")}

<h2>8. Practice questions</h2>
{practice([
 "Which device connects two different networks and chooses the best path?",
 "Which protocol is used to send e-mail?",
 "How many bits are there in an IPv6 address?",
 "Which topology connects every device to every other device?",
 "Who invented the World Wide Web?",
 "What is the default port of HTTPS?",
 "Which OSI layer deals with routing?"],
 "Answers:", ["Router", "SMTP", "128", "Mesh", "Tim Berners-Lee", "443", "Network layer (layer 3)"])}
"""

HI = f"""
{box("key","CGL में कहाँ आता है","CGL Tier 2 के कंप्यूटर मॉड्यूल में सबसे ज़्यादा प्रश्न नेटवर्किंग और इंटरनेट से आते हैं। पूर्ण रूप, प्रोटोकॉल, नेटवर्क के प्रकार, डिवाइस, OSI परतें और सुरक्षा शब्द अपेक्षित हैं।")}

<h2>1. नेटवर्क के प्रकार (क्षेत्र के अनुसार)</h2>
{table(["प्रकार", "क्षेत्र", "उदाहरण"], [
  ["PAN — Personal Area Network", "कुछ मीटर", "फ़ोन और ईयरबड के बीच ब्लूटूथ"],
  ["LAN — Local Area Network", "एक कमरा, इमारत या परिसर", "ऑफ़िस या स्कूल की कंप्यूटर लैब"],
  ["MAN — Metropolitan Area Network", "एक शहर", "शहर-व्यापी केबल टीवी नेटवर्क"],
  ["WAN — Wide Area Network", "देश और महाद्वीप", "इंटरनेट (सबसे बड़ा WAN)"]])}
{box("trick","आकार का क्रम","<b>PAN &lt; LAN &lt; MAN &lt; WAN</b> — 'Please Leave My Window'।")}

<h2>2. टोपोलॉजी</h2>
{table(["टोपोलॉजी", "आकार", "मुख्य बात"], [
  ["बस", "सभी एक मुख्य केबल (बैकबोन) पर", "सस्ती; बैकबोन टूटे तो पूरा नेटवर्क बंद"],
  ["स्टार", "सभी एक केंद्रीय हब/स्विच से जुड़े", "LAN में सबसे आम; हब खराब तो सब बंद"],
  ["रिंग", "हर डिवाइस वृत्त में दो पड़ोसियों से जुड़ा", "डेटा एक दिशा में चलता है (टोकन पासिंग)"],
  ["मेश", "हर डिवाइस हर दूसरे से जुड़ा", "सबसे विश्वसनीय; महँगी। आवश्यक लिंक = n(n − 1)/2"],
  ["ट्री", "स्टार नेटवर्क पदानुक्रम में जुड़े", "बस और स्टार का मेल"]])}

<h2>3. नेटवर्क डिवाइस</h2>
{table(["डिवाइस", "क्या करता है"], [
  ["हब", "डेटा <b>सभी</b> पोर्ट पर भेजता है (बुद्धिमान नहीं)"],
  ["स्विच", "<b>MAC पते</b> से डेटा केवल सही डिवाइस को भेजता है"],
  ["राउटर", "<b>अलग-अलग नेटवर्क</b> जोड़ता है; <b>IP पते</b> से सबसे अच्छा रास्ता चुनता है"],
  ["मॉडेम", "<b>Mo</b>dulator–<b>Dem</b>odulator: डिजिटल ↔ एनालॉग सिग्नल बदलता है"],
  ["रिपीटर", "लंबी दूरी पर कमज़ोर सिग्नल को मज़बूत करता है"],
  ["ब्रिज", "दो LAN खंडों को जोड़ता है"],
  ["गेटवे", "<b>अलग प्रोटोकॉल</b> वाले नेटवर्कों को जोड़ता है"]])}

<h2>4. OSI मॉडल — 7 परतें</h2>
{OSI.replace("<th>OSI layer</th>", "<th>OSI परत</th>").replace("<th>Job / device</th>", "<th>काम / डिवाइस</th>")}
{box("trick","याद रखें (परत 1 से ऊपर)","'<b>P</b>lease <b>D</b>o <b>N</b>ot <b>T</b>hrow <b>S</b>ausage <b>P</b>izza <b>A</b>way' — Physical, Data Link, Network, Transport, Session, Presentation, Application।")}

<h2>5. प्रोटोकॉल और पोर्ट</h2>
{PORTS.replace("<th>Protocol</th>", "<th>प्रोटोकॉल</th>").replace("<th>Full form</th>", "<th>पूर्ण रूप</th>").replace("<th>Use</th>", "<th>उपयोग</th>").replace("<th>Port</th>", "<th>पोर्ट</th>")}
{box("trick","ई-मेल ट्रिक","<b>S</b>MTP = <b>S</b>end (भेजना)। POP3 और IMAP = प्राप्त करना।")}

<h2>6. पते और वेब</h2>
{ul(["<b>IPv4</b> पता = <b>32 बिट</b> (जैसे 192.168.1.1)। <b>IPv6</b> = <b>128 बिट</b>। <b>MAC</b> पता = 48 बिट, नेटवर्क कार्ड में स्थायी।",
     "<b>URL</b> = Uniform Resource Locator, जैसे https://www.trickyssc.com/index.html → प्रोटोकॉल, डोमेन नाम, पाथ।",
     "<b>WWW</b> का आविष्कार <b>टिम बर्नर्स-ली</b> ने किया (1989)। <b>ARPANET</b> (1969, अमेरिका) इंटरनेट का अग्रदूत था।",
     "<b>ISP</b> = Internet Service Provider। <b>VoIP</b> = Voice over Internet Protocol। <b>HTML</b> = HyperText Markup Language।",
     "ई-मेल: <b>CC</b> = कार्बन कॉपी (सब देखते हैं), <b>BCC</b> = ब्लाइंड कार्बन कॉपी (दूसरों से छिपी)।"])}

<h2>7. सुरक्षा शब्द</h2>
{table(["शब्द", "अर्थ"], [
  ["वायरस", "किसी फ़ाइल/प्रोग्राम से जुड़कर उसके चलने पर फैलता है"],
  ["वर्म", "नेटवर्क पर अपने-आप फैलता है — होस्ट फ़ाइल की ज़रूरत नहीं"],
  ["ट्रोजन हॉर्स", "उपयोगी दिखता है पर पीछे से नुकसान करता है"],
  ["रैनसमवेयर", "डेटा लॉक/एन्क्रिप्ट करके पैसे माँगता है"],
  ["स्पाइवेयर / कीलॉगर", "आपकी गतिविधि या कीस्ट्रोक चुपके से रिकॉर्ड करता है"],
  ["फ़िशिंग", "नकली ई-मेल या साइट से पासवर्ड और बैंक विवरण चुराना"],
  ["फ़ायरवॉल", "नेटवर्क और इंटरनेट के बीच अनधिकृत ट्रैफ़िक रोकता है"],
  ["एन्क्रिप्शन", "डेटा को कूट में बदलना ताकि केवल सही व्यक्ति पढ़ सके"]])}
{box("trap","जाल","राउटर IP पते पर, स्विच MAC पते पर काम करता है। · SMTP भेजता है, POP3/IMAP प्राप्त करते हैं। · इंटरनेट सबसे बड़ा WAN है। · वर्म को होस्ट फ़ाइल नहीं चाहिए; वायरस को चाहिए।")}

<h2>8. अभ्यास प्रश्न</h2>
{practice([
 "कौन-सा डिवाइस दो अलग नेटवर्क जोड़ता है और सबसे अच्छा रास्ता चुनता है?",
 "ई-मेल भेजने के लिए कौन-सा प्रोटोकॉल प्रयोग होता है?",
 "IPv6 पते में कितने बिट होते हैं?",
 "किस टोपोलॉजी में हर डिवाइस हर दूसरे डिवाइस से जुड़ा होता है?",
 "वर्ल्ड वाइड वेब का आविष्कार किसने किया?",
 "HTTPS का डिफ़ॉल्ट पोर्ट क्या है?",
 "कौन-सी OSI परत रूटिंग करती है?"],
 "उत्तर:", ["राउटर", "SMTP", "128", "मेश", "टिम बर्नर्स-ली", "443", "नेटवर्क परत (परत 3)"])}
"""

CHAPTER = {
  "dense": ("en","hi"),
  "slug": "networking-internet", "subject": "computer",
  "title": {"en": "Networking & Internet — Tricky Notes", "hi": "नेटवर्किंग और इंटरनेट — ट्रिकी नोट्स"},
  "sub": {"en": "Network types, topologies, devices, OSI layers, protocols and ports, IP/URL basics and security terms",
          "hi": "नेटवर्क प्रकार, टोपोलॉजी, डिवाइस, OSI परतें, प्रोटोकॉल और पोर्ट, IP/URL और सुरक्षा शब्द"},
  "en": EN, "hi": HI,
  "test": "ssc-cgl-computer-networking-questions.html", "notes": "networking-internet-notes.html", "hub": None,  # TSSC-PDFNOTES-V1: Computer on the hub = the 23-chapter notes only
  "caption": {"en": ["PAN < LAN < MAN < WAN (Internet = largest WAN)",
                     "Router → IP address · Switch → MAC address",
                     "SMTP sends mail · POP3/IMAP receive",
                     "IPv4 = 32 bits · IPv6 = 128 bits"],
              "hi": "हिंदी PDF भी साथ में है।"},
  "quiz": [
    {"q": {"en": "Which protocol is used to SEND e-mail?", "hi": "ई-मेल भेजने के लिए कौन-सा प्रोटोकॉल प्रयोग होता है?"},
     "o": ["POP3", "IMAP", "SMTP", "FTP"], "a": 2, "e": "SMTP = Simple Mail Transfer Protocol (send). POP3/IMAP receive."},
    {"q": {"en": "An IPv6 address is how many bits long?", "hi": "IPv6 पता कितने बिट का होता है?"},
     "o": ["32", "64", "128", "48"], "a": 2, "e": "IPv4 = 32 bits, IPv6 = 128 bits, MAC = 48 bits."},
    {"q": {"en": "Which device forwards data using MAC addresses?", "hi": "कौन-सा डिवाइस MAC पते से डेटा आगे भेजता है?"},
     "o": ["Hub", "Switch", "Router", "Modem"], "a": 1, "e": "Switch → MAC (layer 2); router → IP (layer 3)."}],
}
