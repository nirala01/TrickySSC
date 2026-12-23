import 'dart:convert';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../ui/dark.dart';
import '../ui/nav.dart';
import '../test/engine.dart';
import '../test/test_screen.dart';
import '../ui/soft.dart';
import '../ui/soft_list.dart';
import 'package:flutter_widget_from_html_core/flutter_widget_from_html_core.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

import '../data.dart';
import 'dash/logic.dart' show chapterLine;

const _base = 'https://trickyssc.com/ca-archive/';
const _months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const _weekdays = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];

DateTime? _dateOf(String file) {
  final m = RegExp(r'^(\d{2})-(\d{2})-(\d{4})\.html$').firstMatch(file);
  if (m == null) return null;
  return DateTime(int.parse(m[3]!), int.parse(m[2]!), int.parse(m[1]!));
}

Future<List<(String, DateTime)>> _loadDays() async {
  final r = await http.get(Uri.parse('${_base}index.json?t=${DateTime.now().millisecondsSinceEpoch ~/ 600000}'));
  if (r.statusCode != 200) throw 'http';
  final j = jsonDecode(utf8.decode(r.bodyBytes));
  final files = (j is List ? j : (j['files'] as List? ?? const [])).map((e) => '$e');
  return [
    for (final f in files)
      if (_dateOf(f) != null) (f, _dateOf(f)!)
  ]..sort((a, b) => b.$2.compareTo(a.$2));
}

Map<String, String>? _caStyles(dynamic e) {
  if (e.localName == 'h2') return {'color': cssFg('#0F172A'), 'font-size': '17px', 'margin': '12px 0 4px 0'};
  if (e.localName == 'h3') return {'color': cssFg('#0E7490'), 'font-size': '16px', 'margin': '10px 0 4px 0'};
  if (e.localName == 'h4') return {'color': cssFg('#92400E'), 'font-size': '15px', 'margin': '6px 0 4px 0'};
  // TSSC-DARK-V4: the note box and its words change together in dark mode
  if (e.classes.contains('slip')) return {'background-color': cssBg('#FEF3C7'), 'color': cssFg('#1E293B'), 'padding': '10px', 'margin': '10px 0 0 0', 'border-radius': '10px'};
  if (e.localName == 'td' || e.localName == 'th') return {'padding': '5px', 'border': '1px solid ${cssLn('#E2E8F0')}'};
  if (e.localName == 'table') return {'border-collapse': 'collapse'};
  if (e.localName == 'li') return {'margin': '0 0 4px 0'};
  if (e.localName == 'a' && AppTheme.dark) return {'color': '#93C5FD'};
  return null;
}

// ======================================================================= hub: daily + topic-wise
//
// Topic-wise current affairs:
//   trickyssc.com/ca-topics/index.json        {months: ['2026-01', ... '2026-10'], period: '...', topics: [{id, name}]}   (optional; the list below is used without it)
//                                             months = the rolling window: it sets the heading and which months' questions are asked
//   trickyssc.com/ca-topics/<topic id>.json   {parts: [{title: 'January 2026', html: '...'}]}   the notes; the website landing page reads the same file
//   questions (Firestore)                     the topic's questions: chapter-test rows with chapterId = <topic id> and year = YYYY-MM (see loadCaPool)
// Fallbacks kept for notes typed into admin-ca-notes.html: config/ca_topics and the ca_notes collection.

const _topicBase = 'https://trickyssc.com/ca-topics/';

Future<Map<String, dynamic>?> _topicJson(String name) async {
  try {
    final r = await http.get(Uri.parse('$_topicBase$name.json?t=${DateTime.now().millisecondsSinceEpoch ~/ 600000}')).timeout(const Duration(seconds: 12));
    if (r.statusCode != 200) return null;
    final j = jsonDecode(utf8.decode(r.bodyBytes));
    return j is Map<String, dynamic> ? j : null;
  } catch (_) {
    return null;
  }
}

// TSSC-CAHI-V1: every current affairs page also comes in Hindi (made by .github/workflows/ca-hindi.yml):
//   notes  trickyssc.com/ca-topics/hi/<id>.json   (same shape as the English file)
//   daily  trickyssc.com/ca-archive/hi/DD-MM-YYYY.html
// The reader's last choice is kept on the phone and used on every current affairs screen.
// TSSC-UPSYNC-V1 (19 Dec 2026): UP Police courses keep their own choice and start in Hindi; every other course is
// as before (English first). [caScope] is set by the course's Current affairs screen when it opens.
String caScope = '';
String get _caLangKey => caScope == 'up' ? 'ca_lang_up' : 'ca_lang';

Future<String> caLangGet() async {
  final up = caScope == 'up';
  try {
    final v = (await SharedPreferences.getInstance()).getString(_caLangKey);
    if (up) return v == 'en' ? 'en' : 'hi';
    return v == 'hi' ? 'hi' : 'en';
  } catch (_) {
    return up ? 'hi' : 'en';
  }
}

Future<void> caLangSet(String l) async {
  try {
    await (await SharedPreferences.getInstance()).setString(_caLangKey, l);
  } catch (_) {}
}

Widget caLangSwitch(Exam exam, String lang, ValueChanged<String> onPick) => Padding(
      padding: const EdgeInsets.fromLTRB(4, 0, 4, 10),
      child: Row(children: [
        for (final l in const [('en', 'English'), ('hi', 'हिंदी')]) ...[
          if (l.$1 == 'hi') const SizedBox(width: 8),
          ChoiceChip(
            label: Text(l.$2, style: TextStyle(fontWeight: FontWeight.w800, color: fgc(lang == l.$1 ? Colors.white : exam.ink))),
            selected: lang == l.$1,
            showCheckmark: false,
            selectedColor: bgc(const Color(0xFF0E7490)),
            backgroundColor: bgc(Colors.white),
            onSelected: (_) {
              if (lang != l.$1) onPick(l.$1);
            },
          ),
        ],
      ]),
    );

List<(String, String)> _notesParts(Map<String, dynamic>? j) => [
      for (final x in (j?['parts'] as List? ?? const []))
        if (x is Map && '${x['html'] ?? ''}'.isNotEmpty) ('${x['title'] ?? ''}', '${x['html']}'),
    ];

class CaTopic {
  final String id, name;
  const CaTopic(this.id, this.name);
}

// TSSC-CA-NOMONTH: no month is fixed in the app; the real period comes from ca-topics/index.json (months). This neutral text shows only if that file cannot be read.
const _defaultPeriod = 'Latest 12 months';
const _defaultTopics = [
  CaTopic('ca.international', 'International'),
  CaTopic('ca.national', 'National'),
  CaTopic('ca.economic', 'Economic'),
  CaTopic('ca.science-tech', 'Science and Technology'),
  CaTopic('ca.sports', 'Sports Affairs'),
  CaTopic('ca.awards', 'Awards and Honours'),
  CaTopic('ca.conferences', 'Conferences, Meetings, Fairs, Festivals and Exhibitions'),
  CaTopic('ca.appointments', 'Election and Appointments'),
  CaTopic('ca.military', 'Campaigns, Operations and Military Exercises'),
  CaTopic('ca.important-days', 'Important Days'),
  CaTopic('ca.economic-survey', 'Economic Survey'),
  CaTopic('ca.budget', 'Budget 2026'),
];

const _topicHi = {
  'ca.international': 'अंतरराष्ट्रीय',
  'ca.national': 'राष्ट्रीय',
  'ca.economic': 'आर्थिक',
  'ca.science-tech': 'विज्ञान एवं प्रौद्योगिकी',
  'ca.sports': 'खेल',
  'ca.awards': 'पुरस्कार एवं सम्मान',
  'ca.conferences': 'सम्मेलन, बैठकें, मेले, उत्सव एवं प्रदर्शनियाँ',
  'ca.appointments': 'चुनाव एवं नियुक्तियाँ',
  'ca.military': 'अभियान, ऑपरेशन एवं सैन्य अभ्यास',
  'ca.important-days': 'महत्वपूर्ण दिवस',
  'ca.economic-survey': 'आर्थिक सर्वेक्षण',
  'ca.budget': 'बजट 2026',
};

const _topicColors = [Color(0xFF4F46E5), Color(0xFFEA580C), Color(0xFF047857), Color(0xFF7C3AED), Color(0xFF0369A1), Color(0xFFBE185D)];

IconData _topicIcon(CaTopic t) {
  final k = '${t.id} ${t.name}'.toLowerCase();
  if (k.contains('budget')) return Icons.account_balance_wallet;
  if (k.contains('survey')) return Icons.insights;
  if (k.contains('international')) return Icons.public;
  if (k.contains('national')) return Icons.flag;
  if (k.contains('econom')) return Icons.trending_up;
  if (k.contains('science')) return Icons.science;
  if (k.contains('sport')) return Icons.sports_cricket;
  if (k.contains('award')) return Icons.emoji_events;
  if (k.contains('conference')) return Icons.groups;
  if (k.contains('appoint') || k.contains('election')) return Icons.how_to_vote;
  if (k.contains('military') || k.contains('campaign')) return Icons.military_tech;
  if (k.contains('days')) return Icons.event;
  return Icons.article;
}

class CurrentAffairsScreen extends StatefulWidget {
  final User user;
  final Exam exam;
  final bool paid;
  final Set<String> attempted;
  final VoidCallback onReturn;
  const CurrentAffairsScreen({super.key, required this.user, required this.exam, required this.paid, required this.attempted, required this.onReturn});

  @override
  State<CurrentAffairsScreen> createState() => _CurrentAffairsScreenState();
}

class _CurrentAffairsScreenState extends State<CurrentAffairsScreen> {
  (String, DateTime)? _latest;
  List<CaTopic> _topics = _defaultTopics;
  String _period = _defaultPeriod;
  List<String> _window = const []; // months asked in the tests; empty = all

  bool get _up => widget.exam.group == 'up';
  String _lang = 'en';

  @override
  void initState() {
    super.initState();
    caScope = _up ? 'up' : '';
    if (_up) {
      _lang = 'hi';
      caLangGet().then((l) {
        if (mounted) setState(() => _lang = l);
      });
    }
    _load();
  }

  CaBooster? _booster;

  Future<void> _load() async {
    await Future.wait([_loadLatest(), _loadTopics(), _loadBooster(), _loadSets()]);
  }

  // TSSC-CASETS-V1: more current affairs sets with no app update (UP current affairs, a yearly special, anything new).
  //   trickyssc.com/ca-topics/sets.json   {"sets": [{"file": "up-ca", "groups": ["up"], "exams": ["ssc-cgl"]}]}
  //     groups / exams = the courses that see the set (both left out = every course)
  //   trickyssc.com/ca-topics/<file>.json  {title, titleHi, sub, subHi, period, months, about, aboutHi,
  //                                         sections: [{id, name, nameHi, ready}]}
  //     a section is a normal topic: notes in ca-topics/<id>.json (Hindi: ca-topics/hi/<id>.json), questions with chapterId = <id>
  List<Map<String, dynamic>> _sets = const [];

  Future<void> _loadSets() async {
    final j = await _topicJson('sets');
    final out = <Map<String, dynamic>>[];
    for (final s in (j?['sets'] as List? ?? const [])) {
      if (s is! Map) continue;
      final file = '${s['file'] ?? ''}';
      final groups = [for (final x in (s['groups'] as List? ?? const [])) '$x'], exams = [for (final x in (s['exams'] as List? ?? const [])) '$x'];
      final mine = (groups.isEmpty && exams.isEmpty) || groups.contains(widget.exam.group) || exams.contains(widget.exam.id);
      if (file.isEmpty || !mine) continue;
      final m = await _topicJson(file);
      if (m != null && CaBooster.from(m, false) != null) out.add(m);
    }
    if (mounted) setState(() => _sets = out);
  }

  // the set in the language chosen on this screen (Hindi names are used only where the file gives them)
  CaBooster? _setOf(Map<String, dynamic> m) {
    if (_lang != 'hi') return CaBooster.from({...m, 'title': m['title'] ?? 'Current affairs', 'sub': m['sub'] ?? ''}, false);
    String pick(String k) => '${m['${k}Hi'] ?? ''}'.trim().isNotEmpty ? '${m['${k}Hi']}' : '${m[k] ?? ''}';
    return CaBooster.from({
      ...m,
      'title': pick('title').isEmpty ? 'करेंट अफेयर्स' : pick('title'),
      'sub': pick('sub'),
      'about': pick('about'),
      'sections': [
        for (final s in (m['sections'] as List? ?? const []))
          if (s is Map) {...s, 'name': '${s['nameHi'] ?? ''}'.trim().isNotEmpty ? s['nameHi'] : s['name']},
      ],
    }, false);
  }

  Widget _setCard(Map<String, dynamic> m) {
    final b = _setOf(m);
    if (b == null) return const SizedBox.shrink();
    final hi = _lang == 'hi';
    final ready = b.sections.where((s) => s.$2).length;
    return Container(
      margin: const EdgeInsets.only(top: 4, bottom: 8),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(22),
        gradient: const LinearGradient(colors: [Color(0xFF1E3A8A), Color(0xFF3B82F6)], begin: Alignment.topLeft, end: Alignment.bottomRight),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(b.title, style: baloo(20, color: Colors.white)),
        if (b.sub.isNotEmpty) ...[
          const SizedBox(height: 4),
          Text(b.sub, style: const TextStyle(color: Color(0xF2FFFFFF), fontSize: 14, fontWeight: FontWeight.w600, height: 1.4)),
        ],
        const SizedBox(height: 2),
        Text(
          ready == 0 ? (hi ? 'जल्द आ रहा है' : 'Coming soon') : '${b.period}${b.period.isEmpty ? '' : ' · '}${hi ? '$ready खंड तैयार' : '$ready of ${b.sections.length} sections ready'}',
          style: const TextStyle(color: Color(0xDDFFFFFF), fontSize: 13, fontWeight: FontWeight.w600),
        ),
        const SizedBox(height: 12),
        FilledButton.icon(
          onPressed: () async {
            await Navigator.of(context).push(MaterialPageRoute(
              builder: (_) => CaBoosterScreen(user: widget.user, exam: widget.exam, booster: b, paid: widget.paid || hasLivePass, attempted: widget.attempted, onReturn: widget.onReturn),
            ));
            if (_up && mounted) {
              final l = await caLangGet();
              if (mounted) setState(() => _lang = l);
            }
          },
          style: FilledButton.styleFrom(backgroundColor: bgc(Colors.white), foregroundColor: fgc(const Color(0xFF1E3A8A)), minimumSize: const Size.fromHeight(44)),
          icon: const Icon(Icons.menu_book, size: 18),
          label: Text(hi ? 'खोलें' : 'Open', style: const TextStyle(fontWeight: FontWeight.w800)),
        ),
      ]),
    );
  }

  // TSSC-BOOSTER-V1: railway courses read ca-topics/rrb-booster.json, SSC courses ssc-booster.json; no file = no card
  Future<void> _loadBooster() async {
    final rail = widget.exam.group == 'rrb' || widget.exam.id.startsWith('rrb-');
    if (!rail && !widget.exam.id.startsWith('ssc-')) return; // neither an SSC nor a railway course (UP Police): no Rank Booster
    final b = CaBooster.from(await _topicJson(rail ? 'rrb-booster' : 'ssc-booster'), rail);
    if (mounted) setState(() => _booster = b);
  }

  void _openBooster() {
    final b = _booster;
    if (b == null) return;
    Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => CaBoosterScreen(user: widget.user, exam: widget.exam, booster: b, paid: widget.paid || hasLivePass, attempted: widget.attempted, onReturn: widget.onReturn),
    ));
  }

  Future<void> _loadLatest() async {
    try {
      final days = await _loadDays();
      if (mounted && days.isNotEmpty) setState(() => _latest = days.first);
    } catch (_) {}
  }

  Future<void> _loadTopics() async {
    Map<String, dynamic>? m = await _topicJson('index');
    if (m == null) {
      try {
        m = (await FirebaseFirestore.instance.collection('config').doc('ca_topics').get().timeout(const Duration(seconds: 8))).data();
      } catch (_) {}
    }
    if (m == null || !mounted) return;
    final list = <CaTopic>[];
    for (final t in (m['topics'] as List? ?? const [])) {
      if (t is Map && '${t['id'] ?? ''}'.isNotEmpty) list.add(CaTopic('${t['id']}', '${t['name'] ?? t['id']}'));
    }
    final win = [for (final x in (m['months'] as List? ?? const [])) caMonthKey(x)].where((x) => x.isNotEmpty).toList()..sort();
    var p = '${m['period'] ?? ''}';
    if (p.isEmpty && win.isNotEmpty) p = '${caMonthLabel(win.first, short: true)} to ${caMonthLabel(win.last, short: true)}';
    setState(() {
      if (list.isNotEmpty) _topics = list;
      if (p.isNotEmpty) _period = p;
      _window = win;
    });
  }

  void _daily() => Navigator.of(context).push(MaterialPageRoute(builder: (_) => CaDailyScreen(exam: widget.exam)));

  void _today() {
    final d = _latest;
    if (d == null) return _daily();
    Navigator.of(context).push(MaterialPageRoute(builder: (_) => CaDayScreen(exam: widget.exam, file: d.$1, date: d.$2)));
  }

  void _read(CaTopic t) async {
    await Navigator.of(context).push(MaterialPageRoute(builder: (_) => CaTopicNotesScreen(exam: widget.exam, topic: t, period: _period)));
    if (_up && mounted) {
      final l = await caLangGet(); // the reader may have switched language inside the notes
      if (mounted) setState(() => _lang = l);
    }
  }

  void _test(CaTopic t) => Navigator.of(context).push(MaterialPageRoute(
        builder: (_) => CaTopicTestsScreen(user: widget.user, exam: widget.exam, topic: t, period: _period, window: _window, paid: widget.paid || hasLivePass, attempted: widget.attempted, onReturn: widget.onReturn),
      ));

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    return examTheme(
      context,
      exam,
      Scaffold(
        appBar: softAppBar('Current affairs'),
        body: Container(
          decoration: softBg,
          child: RefreshIndicator(
            onRefresh: _load,
            child: ListView(padding: EdgeInsets.fromLTRB(14, 10, 14, 18 + MediaQuery.of(context).padding.bottom), children: [
              if (_up)
                caLangSwitch(exam, _lang, (l) {
                  setState(() => _lang = l);
                  caLangSet(l);
                })
              else
                _dailyCard(),
              if (_booster != null) ...[const SizedBox(height: 12), _boosterCard(_booster!)],
              Padding(
                padding: EdgeInsets.fromLTRB(4, _up ? 4 : 20, 4, 2),
                child: Text(_up ? (_lang == 'hi' ? 'वार्षिक करेंट अफेयर्स' : 'Yearly current affairs') : 'Topic-wise current affairs', style: baloo(21)),
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(4, 0, 4, 10),
                child: Row(children: [
                  Icon(Icons.date_range, size: 16, color: fgc(softMuted)),
                  const SizedBox(width: 5),
                  Text(_period, style: TextStyle(fontSize: 14.5, color: fgc(softMuted), fontWeight: FontWeight.w700)),
                ]),
              ),
              for (var i = 0; i < _topics.length; i++) _topicCard(i, _topics[i]),
              for (final m in _sets) _setCard(m),
              if (_up && _sets.isEmpty) _upSoonCard(), // until sets.json gives UP a set of its own
            ]),
          ),
        ),
      ),
    );
  }

  // UP current affairs: not ready yet (same words as the website page)
  Widget _upSoonCard() {
    final hi = _lang == 'hi';
    return Container(
      margin: const EdgeInsets.only(top: 4),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(22),
        gradient: const LinearGradient(colors: [Color(0xFF1E3A8A), Color(0xFF3B82F6)], begin: Alignment.topLeft, end: Alignment.bottomRight),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Container(
          padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 3),
          decoration: BoxDecoration(color: const Color(0xFFFEF3C7), borderRadius: BorderRadius.circular(20)),
          child: Text(hi ? '⏳ जल्द आ रहा है' : '⏳ COMING SOON', style: const TextStyle(color: Color(0xFFB45309), fontSize: 12.5, fontWeight: FontWeight.w900)),
        ),
        const SizedBox(height: 8),
        Text(hi ? 'यूपी वार्षिक करेंट अफेयर्स' : 'UP yearly current affairs', style: baloo(20, color: Colors.white)),
        const SizedBox(height: 4),
        Text(
          hi ? 'उत्तर प्रदेश के पूरे साल के करेंट अफेयर्स, ${widget.exam.name} परीक्षा के लिए एक जगह। हिंदी और अंग्रेज़ी में, फ्री।' : 'The whole year of Uttar Pradesh current affairs in one place, made for the ${widget.exam.name} exam. In Hindi and English, free.',
          style: const TextStyle(color: Color(0xF2FFFFFF), fontSize: 14, fontWeight: FontWeight.w600, height: 1.4),
        ),
      ]),
    );
  }

  Widget _dailyCard() {
    final d = _latest;
    return Container(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(22),
        gradient: const LinearGradient(colors: [Color(0xFF0E7490), Color(0xFF22D3EE)], begin: Alignment.topLeft, end: Alignment.bottomRight),
        boxShadow: [BoxShadow(color: const Color(0xFF0E7490).withValues(alpha: .28), blurRadius: 20, offset: const Offset(0, 9))],
      ),
      padding: const EdgeInsets.all(16),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          const Icon(Icons.today, color: Colors.white, size: 20),
          const SizedBox(width: 6),
          Text('Daily CA Practice', style: baloo(20, color: Colors.white)),
        ]),
        const SizedBox(height: 4),
        Text(
          d == null ? '10 new questions every day, one from each topic' : '${d.$2.day} ${_months[d.$2.month - 1]} ${d.$2.year} · one question from each topic',
          style: const TextStyle(color: Color(0xF2FFFFFF), fontSize: 14, fontWeight: FontWeight.w600),
        ),
        const SizedBox(height: 12),
        Row(children: [
          Expanded(
            child: FilledButton.icon(
              onPressed: _today,
              style: FilledButton.styleFrom(backgroundColor: bgc(Colors.white), foregroundColor: fgc(const Color(0xFF0E7490)), minimumSize: const Size.fromHeight(44)),
              icon: const Icon(Icons.quiz_outlined, size: 18),
              label: const Text('Practise today', style: TextStyle(fontWeight: FontWeight.w800)),
            ),
          ),
          const SizedBox(width: 10),
          Expanded(
            child: OutlinedButton.icon(
              onPressed: _daily,
              style: OutlinedButton.styleFrom(foregroundColor: Colors.white, side: BorderSide(color: lnc(Colors.white), width: 1.4), minimumSize: const Size.fromHeight(44)),
              icon: const Icon(Icons.calendar_month, size: 18),
              label: const Text('All days', style: TextStyle(fontWeight: FontWeight.w800)),
            ),
          ),
        ]),
      ]),
    );
  }

  Widget _boosterCard(CaBooster b) {
    const c = Color(0xFFB45309);
    final ready = b.sections.where((s) => s.$2).length;
    return Container(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(22),
        gradient: const LinearGradient(colors: [Color(0xFFB45309), Color(0xFFF59E0B)], begin: Alignment.topLeft, end: Alignment.bottomRight),
        boxShadow: [BoxShadow(color: c.withValues(alpha: .28), blurRadius: 20, offset: const Offset(0, 9))],
      ),
      padding: const EdgeInsets.all(16),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          const Icon(Icons.rocket_launch, color: Colors.white, size: 20),
          const SizedBox(width: 6),
          Expanded(child: Text(b.title, style: baloo(20, color: Colors.white))),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
            decoration: BoxDecoration(color: const Color(0x33FFFFFF), borderRadius: BorderRadius.circular(20)),
            child: const Text('FREE', style: TextStyle(color: Colors.white, fontSize: 12, fontWeight: FontWeight.w900)),
          ),
        ]),
        const SizedBox(height: 4),
        Text(b.sub, style: const TextStyle(color: Color(0xF2FFFFFF), fontSize: 14, fontWeight: FontWeight.w600)),
        const SizedBox(height: 2),
        Text('${b.period} · $ready of ${b.sections.length} sections live', style: const TextStyle(color: Color(0xDDFFFFFF), fontSize: 13, fontWeight: FontWeight.w600)),
        const SizedBox(height: 12),
        Row(children: [
          Expanded(
            child: FilledButton.icon(
              onPressed: _openBooster,
              style: FilledButton.styleFrom(backgroundColor: bgc(Colors.white), foregroundColor: fgc(c), minimumSize: const Size.fromHeight(44)),
              icon: const Icon(Icons.bolt, size: 18),
              label: const Text('Open booster', style: TextStyle(fontWeight: FontWeight.w800)),
            ),
          ),
          const SizedBox(width: 10),
          Expanded(
            child: OutlinedButton.icon(
              onPressed: () => showBoosterDiff(context, b),
              style: OutlinedButton.styleFrom(foregroundColor: Colors.white, side: BorderSide(color: lnc(Colors.white), width: 1.4), minimumSize: const Size.fromHeight(44)),
              icon: const Icon(Icons.compare_arrows, size: 18),
              label: const Text('How it differs', style: TextStyle(fontWeight: FontWeight.w800)),
            ),
          ),
        ]),
      ]),
    );
  }

  Widget _topicCard(int i, CaTopic t) {
    final c = _topicColors[i % _topicColors.length];
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.fromLTRB(14, 14, 14, 12),
      decoration: softCard(glow: c),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Container(
            width: 46,
            height: 46,
            decoration: BoxDecoration(color: c.withValues(alpha: .12), borderRadius: BorderRadius.circular(14)),
            child: Icon(_topicIcon(t), color: fgc(c), size: 25),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(_up && _lang == 'hi' ? (_topicHi[t.id] ?? t.name) : t.name, style: baloo(18, height: 1.2)),
              const SizedBox(height: 2),
              Text(_period, style: TextStyle(fontSize: 13, color: fgc(softMuted), fontWeight: FontWeight.w600)),
            ]),
          ),
        ]),
        const SizedBox(height: 12),
        Row(children: [
          Expanded(
            child: OutlinedButton.icon(
              onPressed: () => _read(t),
              style: OutlinedButton.styleFrom(foregroundColor: fgc(c), side: BorderSide(color: lnc(c), width: 1.4), minimumSize: const Size.fromHeight(42)),
              icon: const Icon(Icons.menu_book, size: 18),
              label: Text(_up && _lang == 'hi' ? 'यहाँ पढ़ें' : 'Read here', style: const TextStyle(fontWeight: FontWeight.w800)),
            ),
          ),
          const SizedBox(width: 10),
          Expanded(
            child: FilledButton.icon(
              onPressed: () => _test(t),
              style: FilledButton.styleFrom(backgroundColor: bgc(c), foregroundColor: Colors.white, minimumSize: const Size.fromHeight(42)),
              icon: const Icon(Icons.quiz, size: 18),
              label: Text(_up && _lang == 'hi' ? 'टेस्ट दें' : 'Attempt test', style: const TextStyle(fontWeight: FontWeight.w800)),
            ),
          ),
        ]),
      ]),
    );
  }
}

// ======================================================================= Rank Booster (TSSC-BOOSTER-V1)
//
//   trickyssc.com/ca-topics/rrb-booster.json  (railway courses)   ssc-booster.json (SSC courses)
//     {title, sub, period, months: ['2026-01', ...], about, tip, compLabel, diff: [{k, old, new}], sections: [{id, name, ready}]}
//   compLabel (TSSC-BOOSTER-COMP): name of the compilation it is compared with, e.g. 'Jan–Nov compilation', so the label moves with the rolling window without an app update
//   each section is a normal topic: notes in ca-topics/<id>.json, questions with chapterId = <id> (see loadCaPool)

class CaBooster {
  final String title, sub, period, about, tip, comp;
  final List<String> window;
  final List<(String, String, String)> diff; // row, compilation, booster
  final List<(CaTopic, bool)> sections; // topic, live
  const CaBooster(this.title, this.sub, this.period, this.about, this.tip, this.window, this.diff, this.sections, {this.comp = 'Topic-wise compilation'});

  static CaBooster? from(Map<String, dynamic>? m, bool rail) {
    if (m == null) return null;
    final secs = <(CaTopic, bool)>[
      for (final s in (m['sections'] as List? ?? const []))
        if (s is Map && '${s['id'] ?? ''}'.isNotEmpty) (CaTopic('${s['id']}', '${s['name'] ?? s['id']}'), s['ready'] != false),
    ];
    if (secs.isEmpty) return null;
    final win = [for (final x in (m['months'] as List? ?? const [])) caMonthKey(x)].where((x) => x.isNotEmpty).toList()..sort();
    var p = '${m['period'] ?? ''}';
    if (p.isEmpty && win.isNotEmpty) p = '${caMonthLabel(win.first, short: true)} to ${caMonthLabel(win.last, short: true)}';
    return CaBooster(
      '${m['title'] ?? (rail ? 'Railway Rank Booster' : 'SSC Rank Booster')}',
      '${m['sub'] ?? 'Deeper current affairs · FREE'}',
      p,
      '${m['about'] ?? ''}',
      '${m['tip'] ?? ''}',
      win,
      [
        for (final d in (m['diff'] as List? ?? const []))
          if (d is Map) ('${d['k'] ?? ''}', '${d['old'] ?? ''}', '${d['new'] ?? ''}'),
      ],
      secs,
      comp: '${m['compLabel'] ?? ''}'.trim().isEmpty ? 'Topic-wise compilation' : '${m['compLabel']}'.trim(),
    );
  }
}

Widget _boosterDiffTable(CaBooster b) {
  Widget cell(String t, {bool head = false, Color? color}) => Padding(
        padding: const EdgeInsets.fromLTRB(8, 7, 8, 7),
        child: Text(t, style: TextStyle(fontSize: head ? 13 : 13.5, height: 1.3, fontWeight: head ? FontWeight.w900 : FontWeight.w600, color: fgc(color ?? const Color(0xFF1E293B)))),
      );
  return Table(
    columnWidths: const {0: FlexColumnWidth(0.8), 1: FlexColumnWidth(1), 2: FlexColumnWidth(1.25)},
    border: TableBorder.all(color: lnc(const Color(0xFFE2E8F0)), borderRadius: BorderRadius.circular(10)),
    defaultVerticalAlignment: TableCellVerticalAlignment.middle,
    children: [
      TableRow(decoration: BoxDecoration(color: bgc(const Color(0xFFFEF3C7))), children: [
        cell('', head: true),
        cell(b.comp, head: true, color: const Color(0xFF475569)),
        cell('Rank Booster', head: true, color: const Color(0xFF92400E)),
      ]),
      for (final r in b.diff)
        TableRow(children: [cell(r.$1, head: true), cell(r.$2, color: const Color(0xFF475569)), cell(r.$3, color: const Color(0xFF92400E))]),
    ],
  );
}

void showBoosterDiff(BuildContext context, CaBooster b) => showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      backgroundColor: bgc(Colors.white),
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
      builder: (c) => SafeArea(
        child: ConstrainedBox(
          constraints: BoxConstraints(maxHeight: MediaQuery.of(c).size.height * .85),
          child: ListView(shrinkWrap: true, padding: const EdgeInsets.fromLTRB(16, 16, 16, 12), children: [
            Text('How the Booster differs', style: baloo(20)),
            if (b.about.isNotEmpty) ...[
              const SizedBox(height: 6),
              Text(b.about, style: TextStyle(fontSize: 14, height: 1.4, color: fgc(const Color(0xFF475569)), fontWeight: FontWeight.w600)),
            ],
            const SizedBox(height: 12),
            _boosterDiffTable(b),
            if (b.tip.isNotEmpty) ...[
              const SizedBox(height: 12),
              Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Icon(Icons.lightbulb, size: 18, color: fgc(const Color(0xFFB45309))),
                const SizedBox(width: 6),
                Expanded(child: Text(b.tip, style: TextStyle(fontSize: 14, height: 1.35, color: fgc(const Color(0xFF92400E)), fontWeight: FontWeight.w700))),
              ]),
            ],
            const SizedBox(height: 12),
            FilledButton(
              onPressed: () => Navigator.pop(c),
              style: FilledButton.styleFrom(backgroundColor: bgc(const Color(0xFFB45309)), minimumSize: const Size.fromHeight(46)),
              child: const Text('Got it', style: TextStyle(fontWeight: FontWeight.w800)),
            ),
          ]),
        ),
      ),
    );

class CaBoosterScreen extends StatelessWidget {
  final User user;
  final Exam exam;
  final CaBooster booster;
  final bool paid;
  final Set<String> attempted;
  final VoidCallback onReturn;
  const CaBoosterScreen({super.key, required this.user, required this.exam, required this.booster, required this.paid, required this.attempted, required this.onReturn});

  static const _colors = [Color(0xFF7C3AED), Color(0xFF0369A1), Color(0xFF047857), Color(0xFFEA580C), Color(0xFFBE185D), Color(0xFF4F46E5)];

  IconData _icon(CaTopic t) {
    final k = '${t.id} ${t.name}'.toLowerCase();
    if (k.contains('space')) return Icons.rocket_launch;
    if (k.contains('defence') || k.contains('defense')) return Icons.military_tech;
    if (k.contains('rail')) return Icons.train;
    if (k.contains('scheme')) return Icons.volunteer_activism;
    if (k.contains('organi')) return Icons.account_balance;
    return _topicIcon(t);
  }

  @override
  Widget build(BuildContext context) {
    final b = booster;
    return examTheme(
      context,
      exam,
      Scaffold(
        appBar: softAppBar(b.title),
        body: Container(
          decoration: softBg,
          child: ListView(padding: EdgeInsets.fromLTRB(14, 10, 14, 18 + MediaQuery.of(context).padding.bottom), children: [
            if (b.diff.isEmpty && b.about.isNotEmpty)
              Container(
                padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
                decoration: softCard(glow: const Color(0xFF1E3A8A)),
                child: Text(b.about, style: TextStyle(fontSize: 14, height: 1.4, color: fgc(softMuted), fontWeight: FontWeight.w600)),
              ),
            if (b.diff.isNotEmpty)
            Container(
              padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
              decoration: softCard(glow: const Color(0xFFB45309)),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Row(children: [
                  Icon(Icons.compare_arrows, size: 20, color: fgc(const Color(0xFFB45309))),
                  const SizedBox(width: 6),
                  Expanded(child: Text('How it differs from the ${b.comp}', style: baloo(17, height: 1.2))),
                ]),
                if (b.about.isNotEmpty) ...[
                  const SizedBox(height: 6),
                  Text(b.about, style: TextStyle(fontSize: 13.5, height: 1.4, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                ],
                const SizedBox(height: 10),
                _boosterDiffTable(b),
                if (b.tip.isNotEmpty) ...[
                  const SizedBox(height: 10),
                  Text(b.tip, style: TextStyle(fontSize: 13.5, height: 1.35, color: fgc(const Color(0xFF92400E)), fontWeight: FontWeight.w800)),
                ],
              ]),
            ),
            Padding(
              padding: const EdgeInsets.fromLTRB(4, 18, 4, 2),
              child: Text('Sections', style: baloo(21)),
            ),
            Padding(
              padding: const EdgeInsets.fromLTRB(4, 0, 4, 10),
              child: Row(children: [
                Icon(Icons.date_range, size: 16, color: fgc(softMuted)),
                const SizedBox(width: 5),
                Text('${b.period} · FREE', style: TextStyle(fontSize: 14.5, color: fgc(softMuted), fontWeight: FontWeight.w700)),
              ]),
            ),
            for (var i = 0; i < b.sections.length; i++) _section(context, i, b.sections[i].$1, b.sections[i].$2),
          ]),
        ),
      ),
    );
  }

  Widget _section(BuildContext context, int i, CaTopic t, bool live) {
    final c = _colors[i % _colors.length];
    void read() => Navigator.of(context).push(MaterialPageRoute(builder: (_) => CaTopicNotesScreen(exam: exam, topic: t, period: booster.period)));
    void test() => Navigator.of(context).push(MaterialPageRoute(
          builder: (_) => CaTopicTestsScreen(user: user, exam: exam, topic: t, period: booster.period, window: booster.window, paid: paid || hasLivePass, attempted: attempted, onReturn: onReturn),
        ));
    return Opacity(
      opacity: live ? 1.0 : 0.6,
      child: Container(
        margin: const EdgeInsets.only(bottom: 12),
        padding: const EdgeInsets.fromLTRB(14, 14, 14, 12),
        decoration: softCard(glow: c),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Container(
              width: 46,
              height: 46,
              decoration: BoxDecoration(color: c.withValues(alpha: .12), borderRadius: BorderRadius.circular(14)),
              child: Icon(_icon(t), color: fgc(c), size: 25),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(t.name, style: baloo(18, height: 1.2)),
                const SizedBox(height: 2),
                Text(live ? '${booster.period} · notes + tests' : 'Coming soon', style: TextStyle(fontSize: 13, color: fgc(live ? softMuted : const Color(0xFFB45309)), fontWeight: FontWeight.w700)),
              ]),
            ),
          ]),
          if (live) ...[
            const SizedBox(height: 12),
            Row(children: [
              Expanded(
                child: OutlinedButton.icon(
                  onPressed: read,
                  style: OutlinedButton.styleFrom(foregroundColor: fgc(c), side: BorderSide(color: lnc(c), width: 1.4), minimumSize: const Size.fromHeight(42)),
                  icon: const Icon(Icons.menu_book, size: 18),
                  label: const Text('Read here', style: TextStyle(fontWeight: FontWeight.w800)),
                ),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: FilledButton.icon(
                  onPressed: test,
                  style: FilledButton.styleFrom(backgroundColor: bgc(c), foregroundColor: Colors.white, minimumSize: const Size.fromHeight(42)),
                  icon: const Icon(Icons.quiz, size: 18),
                  label: const Text('Attempt test', style: TextStyle(fontWeight: FontWeight.w800)),
                ),
              ),
            ]),
          ],
        ]),
      ),
    );
  }
}

// ======================================================================= one topic's tests

class CaTopicTestsScreen extends StatefulWidget {
  final User user;
  final Exam exam;
  final CaTopic topic;
  final String period;
  final List<String> window;
  final bool paid;
  final Set<String> attempted;
  final VoidCallback onReturn;
  const CaTopicTestsScreen({super.key, required this.user, required this.exam, required this.topic, required this.period, required this.window, required this.paid, required this.attempted, required this.onReturn});

  @override
  State<CaTopicTestsScreen> createState() => _CaTopicTestsScreenState();
}

class _CaTopicTestsScreenState extends State<CaTopicTestsScreen> {
  CaPool? _pool;
  bool _failed = false;
  late Set<String> _attempted = widget.attempted;
  Map<String, List<String>> _paused = {};
  void _loadPaused() => loadInProgress(widget.user.uid).then((r) {
        if (mounted) setState(() => _paused = r);
      });

  @override
  void initState() {
    super.initState();
    _loadPaused();
    _load();
  }

  Future<void> _load() async {
    setState(() => _failed = false);
    try {
      final p = await loadCaPool(widget.topic.id, widget.window);
      if (mounted) setState(() => _pool = p);
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  Future<void> _open(CaTest t) async {
    final exam = widget.exam, pool = _pool!;
    var lang = t.en.isNotEmpty ? 'en' : 'hi';
    final upFirst = caScope == 'up'; // UP Police: हिंदी first
    final saved = _paused[cwLbKey(pool.keyId, 1, t.num)];
    if (saved != null) {
      lang = saved[0];
    } else if (t.en.isNotEmpty && t.hi.isNotEmpty) {
      final picked = await showModalBottomSheet<String>(
        context: context,
        backgroundColor: bgc(Colors.white),
        shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
        builder: (c) => SafeArea(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(16, 16, 16, 12),
            child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Text('${widget.topic.name} · Test ${t.num}', style: TextStyle(fontSize: 17, fontWeight: FontWeight.w800, color: fgc(exam.ink))),
              const SizedBox(height: 12),
              Row(children: [
                for (final (li, l) in (upFirst ? const [('hi', 'हिंदी'), ('en', 'English')] : const [('en', 'English'), ('hi', 'हिंदी')]).indexed) ...[
                  if (li == 1) const SizedBox(width: 10),
                  Expanded(
                    child: FilledButton(
                      onPressed: () => Navigator.pop(c, l.$1),
                      style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(50)),
                      child: Text(l.$2, style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
                    ),
                  ),
                ],
              ]),
            ]),
          ),
        ),
      );
      if (picked == null || !mounted) return;
      lang = picked;
    }
    await Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => TestFlow(
        user: widget.user,
        exam: exam,
        mockId: '${cwLbKey(pool.keyId, 1, t.num)}_$lang',
        lang: lang,
        paid: widget.paid || hasLivePass,
        title: '${widget.topic.name} · Test ${t.num}',
        loader: () async => caTestPaper(pool, t, widget.topic.name, lang),
      ),
    ));
    widget.onReturn();
    final a = await loadAttempted(widget.user.uid);
    if (mounted) setState(() => _attempted = a);
    _loadPaused();
  }

  String _span(CaTest t) {
    if (t.newest.isEmpty) return '';
    final a = caMonthLabel(t.newest, short: true), b = caMonthLabel(t.oldest, short: true);
    return a == b ? a : '$a to $b';
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam, pool = _pool;
    return examTheme(
      context,
      exam,
      Scaffold(
        appBar: softAppBar(widget.topic.name),
        body: Container(
          decoration: softBg,
          child: _failed
              ? Center(
                  child: Column(mainAxisSize: MainAxisSize.min, children: [
                    const Text('Could not load the tests. Check your internet.'),
                    TextButton(onPressed: _load, child: const Text('Try again')),
                  ]),
                )
              : pool == null
                  ? const Center(child: CircularProgressIndicator())
                  : RefreshIndicator(
                      onRefresh: _load,
                      child: ListView(padding: EdgeInsets.fromLTRB(14, 10, 14, 18 + MediaQuery.of(context).padding.bottom), children: [
                        Padding(
                          padding: const EdgeInsets.fromLTRB(4, 0, 4, 12),
                          child: Text('Current affairs tests · ${widget.period}\nNewest questions first · 25 questions · 15 min or untimed · FREE',
                              style: TextStyle(fontSize: 13.5, height: 1.45, color: fgc(softMuted), fontWeight: FontWeight.w700)),
                        ),
                        if (pool.tests.isEmpty)
                          Padding(
                            padding: EdgeInsets.all(36),
                            child: Center(child: Text('Tests for this topic are being added. Please check again soon.', textAlign: TextAlign.center, style: TextStyle(fontSize: 15, color: fgc(softMuted)))),
                          ),
                        for (final t in pool.tests)
                          Builder(builder: (_) {
                            final done = _attempted.contains(cwLbKey(pool.keyId, 1, t.num));
                            final span = _span(t);
                            return SoftRow(
                              badge: '${t.num}',
                              badgeSub: 'Test',
                              tone: t.num,
                              title: 'Test ${t.num}',
                              tags: [done ? const SoftTag.done() : const SoftTag.free()],
                              meta: '${span.isEmpty ? '' : '$span · '}${t.count} Qs${t.hi.isNotEmpty && t.en.isNotEmpty ? ' · EN · हिंदी' : ''}',
                              action: _paused.containsKey(cwLbKey(pool.keyId, 1, t.num)) ? 'Resume' : (done ? 'Re-attempt' : 'Start'),
                              resume: _paused.containsKey(cwLbKey(pool.keyId, 1, t.num)),
                              done: done ? chapterLine(cwLbKey(pool.keyId, 1, t.num)) : '',
                              accent: exam.c1,
                              onTap: () => _open(t),
                            );
                          }),
                      ]),
                    ),
        ),
      ),
    );
  }
}

// ======================================================================= one topic's notes

class CaTopicNotesScreen extends StatefulWidget {
  final Exam exam;
  final CaTopic topic;
  final String period;
  const CaTopicNotesScreen({super.key, required this.exam, required this.topic, required this.period});

  @override
  State<CaTopicNotesScreen> createState() => _CaTopicNotesScreenState();
}

class _CaTopicNotesScreenState extends State<CaTopicNotesScreen> {
  List<(String, String)>? _parts; // title, html (English)
  List<(String, String)> _hiParts = const [];
  String _lang = 'en';
  bool _failed = false;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    setState(() => _failed = false);
    try {
      final got = await Future.wait([_topicJson(widget.topic.id), _topicJson('hi/${widget.topic.id}')]);
      final lang = await caLangGet();
      final fromSite = _notesParts(got[0]);
      final hi = _notesParts(got[1]);
      if (fromSite.isNotEmpty) {
        if (mounted) {
          setState(() {
            _parts = fromSite;
            _hiParts = hi;
            _lang = lang;
          });
        }
        return;
      }
      var docs = <Map<String, dynamic>>[];
      try {
        final snap = await FirebaseFirestore.instance.collection('ca_notes').where('topic', isEqualTo: widget.topic.id).get();
        docs = [for (final d in snap.docs) d.data()]..sort((a, b) => ((a['order'] as num?) ?? 0).compareTo((b['order'] as num?) ?? 0));
      } catch (_) {}
      if (mounted) setState(() => _parts = [for (final m in docs) ('${m['title'] ?? ''}', '${m['html'] ?? ''}')]);
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam, hasHi = _hiParts.isNotEmpty;
    final parts = hasHi && _lang == 'hi' ? _hiParts : _parts;
    return examTheme(
      context,
      exam,
      Scaffold(
        backgroundColor: bgc(const Color(0xFFEEF2FF)),
        appBar: softAppBar(widget.topic.name),
        body: _failed
            ? Center(
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  const Text('Could not load these notes. Check your internet.'),
                  TextButton(onPressed: _load, child: const Text('Try again')),
                ]),
              )
            : parts == null
                ? const Center(child: CircularProgressIndicator())
                : ListView(padding: EdgeInsets.fromLTRB(12, 10, 12, 16 + MediaQuery.of(context).padding.bottom), children: [
                    Padding(
                      padding: const EdgeInsets.fromLTRB(4, 0, 4, 10),
                      child: Text('Current affairs · ${widget.period}', style: TextStyle(fontSize: 14, color: fgc(const Color(0xFF475569)), fontWeight: FontWeight.w700)),
                    ),
                    if (hasHi)
                      caLangSwitch(exam, _lang, (l) {
                        setState(() => _lang = l);
                        caLangSet(l);
                      }),
                    if (parts.isEmpty)
                      Padding(
                        padding: EdgeInsets.all(36),
                        child: Center(child: Text('Notes for this topic are being added. Please check again soon.', textAlign: TextAlign.center, style: TextStyle(fontSize: 15, color: fgc(const Color(0xFF475569))))),
                      ),
                    for (final p in parts)
                      Container(
                        margin: const EdgeInsets.only(bottom: 10),
                        padding: const EdgeInsets.fromLTRB(14, 12, 14, 10),
                        decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(16), border: const Border(left: BorderSide(color: Color(0xFF0E7490), width: 4))),
                        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                          if (p.$1.isNotEmpty) ...[
                            Text(p.$1, style: TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: fgc(exam.ink), height: 1.25)),
                            const SizedBox(height: 4),
                          ],
                          HtmlWidget(darkHtml(p.$2), textStyle: TextStyle(fontSize: 15, height: 1.45, color: fgc(const Color(0xFF1E293B))), customStylesBuilder: _caStyles),
                        ]),
                      ),
                  ]),
      ),
    );
  }
}

// ======================================================================= daily list

class CaDailyScreen extends StatefulWidget {
  final Exam exam;
  const CaDailyScreen({super.key, required this.exam});

  @override
  State<CaDailyScreen> createState() => _CaDailyScreenState();
}

class _CaDailyScreenState extends State<CaDailyScreen> {
  List<(String, DateTime)>? _days;
  bool _failed = false;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    setState(() => _failed = false);
    try {
      final list = await _loadDays();
      if (mounted) setState(() => _days = list);
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    final days = _days;
    final groups = <String, List<(String, DateTime)>>{};
    for (final d in days ?? const <(String, DateTime)>[]) {
      groups.putIfAbsent('${_months[d.$2.month - 1]} ${d.$2.year}', () => []).add(d);
    }
    return examTheme(
      context,
      exam,
      Scaffold(
        backgroundColor: bgc(const Color(0xFFEEF2FF)),
        appBar: softAppBar('Daily current affairs practice'),
        body: _failed
            ? Center(
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  const Text('Could not load current affairs. Check your internet.'),
                  TextButton(onPressed: _load, child: const Text('Try again')),
                ]),
              )
            : days == null
                ? const Center(child: CircularProgressIndicator())
                : RefreshIndicator(
                    onRefresh: _load,
                    child: ListView(padding: EdgeInsets.fromLTRB(12, 10, 12, 16 + MediaQuery.of(context).padding.bottom), children: [
                      if (days.isNotEmpty) _hero(days.first),
                      for (final g in groups.entries) ...[
                        Padding(
                          padding: const EdgeInsets.fromLTRB(4, 14, 4, 8),
                          child: Text(g.key, style: TextStyle(fontSize: 17, fontWeight: FontWeight.w800, color: fgc(exam.ink))),
                        ),
                        for (final d in g.value) _row(d),
                      ],
                    ]),
                  ),
      ),
    );
  }

  void _open((String, DateTime) d) => Navigator.of(context).push(MaterialPageRoute(builder: (_) => CaDayScreen(exam: widget.exam, file: d.$1, date: d.$2)));

  Widget _hero((String, DateTime) d) => Material(
        color: Colors.transparent,
        borderRadius: BorderRadius.circular(18),
        child: Ink(
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(18),
            gradient: const LinearGradient(colors: [Color(0xFF0E7490), Color(0xFF22D3EE)], begin: Alignment.topLeft, end: Alignment.bottomRight),
          ),
          child: InkWell(
            borderRadius: BorderRadius.circular(18),
            onTap: () => _open(d),
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Row(children: [
                Expanded(
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    const Text('Latest · Daily practice', style: TextStyle(color: Color(0xEEFFFFFF), fontSize: 13.5, fontWeight: FontWeight.w600)),
                    const SizedBox(height: 2),
                    Text('${d.$2.day} ${_months[d.$2.month - 1]} ${d.$2.year}', style: const TextStyle(color: Colors.white, fontSize: 22, fontWeight: FontWeight.w900)),
                    const Text('One question from each topic', style: TextStyle(color: Color(0xEEFFFFFF), fontSize: 13.5)),
                  ]),
                ),
                CircleAvatar(radius: 20, backgroundColor: bgc(Colors.white), child: Icon(Icons.arrow_forward, color: fgc(const Color(0xFF0E7490)))),
              ]),
            ),
          ),
        ),
      );

  Widget _row((String, DateTime) d) => Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: Material(
          color: bgc(Colors.white),
          borderRadius: BorderRadius.circular(14),
          child: InkWell(
            borderRadius: BorderRadius.circular(14),
            onTap: () => _open(d),
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
              child: Row(children: [
                Container(
                  width: 48,
                  height: 48,
                  decoration: BoxDecoration(color: bgc(const Color(0xFFCFFAFE)), borderRadius: BorderRadius.circular(12)),
                  child: Column(mainAxisAlignment: MainAxisAlignment.center, children: [
                    Text('${d.$2.day}', style: TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: fgc(const Color(0xFF0E7490)), height: 1)),
                    Text(_months[d.$2.month - 1].substring(0, 3), style: TextStyle(fontSize: 12, color: fgc(const Color(0xFF0E7490)), fontWeight: FontWeight.w700)),
                  ]),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Text(_weekdays[d.$2.weekday - 1], style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
                    Text('Current affairs practice', style: TextStyle(fontSize: 13.5, color: fgc(const Color(0xFF64748B)))),
                  ]),
                ),
                Icon(Icons.chevron_right, color: fgc(const Color(0xFF0E7490))),
              ]),
            ),
          ),
        ),
      );
}

// ======================================================================= one day

class _Story {
  final String title, body;
  final List<String> tags;
  _Story(this.title, this.body, this.tags);
}

class _Mcq {
  final String q, e, topic;
  final List<String> o;
  final int a;
  _Mcq(this.q, this.o, this.a, this.e, [this.topic = '']);
}

class CaDayScreen extends StatefulWidget {
  final Exam exam;
  final String file;
  final DateTime date;
  const CaDayScreen({super.key, required this.exam, required this.file, required this.date});

  @override
  State<CaDayScreen> createState() => _CaDayScreenState();
}

class _CaDayScreenState extends State<CaDayScreen> {
  List<_Story>? _stories;
  List<_Mcq> _quiz = [];
  String? _enHtml, _hiHtml;
  String _lang = 'en';
  final Map<int, int> _picked = {};
  bool _failed = false;

  @override
  void initState() {
    super.initState();
    _load();
  }

  String _clean(String s) => s
      .replaceAll(RegExp(r'<span class="omr">.*?</span>', dotAll: true), '')
      .replaceAll(RegExp(r'<div class="scroller">'), '<div>')
      .replaceAll(RegExp(r'\s+'), ' ');

  Future<String?> _page(String path) async {
    try {
      final r = await http.get(Uri.parse('$_base$path')).timeout(const Duration(seconds: 15));
      return r.statusCode == 200 ? utf8.decode(r.bodyBytes) : null;
    } catch (_) {
      return null;
    }
  }

  Future<void> _load() async {
    setState(() => _failed = false);
    try {
      final got = await Future.wait([_page(widget.file), _page('hi/${widget.file}'), caLangGet()]);
      if (got[0] == null) throw 'http';
      _enHtml = got[0] as String;
      _hiHtml = got[1] as String?;
      _lang = got[2] as String;
      _show();
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  void _show() {
    final html = (_lang == 'hi' ? _hiHtml : null) ?? _enHtml!;
    final stories = <_Story>[];
    for (final m in RegExp(r'<article class="story[^"]*"[^>]*>(.*?)</article>', dotAll: true).allMatches(html)) {
      final a = m[1]!;
      final title = RegExp(r'<h2>(.*?)</h2>', dotAll: true).firstMatch(a)?.group(1)?.replaceAll(RegExp(r'<[^>]*>'), '').trim() ?? '';
      final tags = [for (final t in RegExp(r'<span class="tag[^"]*">([^<]*)</span>').allMatches(a)) t[1]!.trim()];
      final bi = a.indexOf('<div class="story-body">');
      var body = bi < 0 ? '' : a.substring(bi + '<div class="story-body">'.length);
      final li = body.lastIndexOf('</div>');
      if (li > 0) body = body.substring(0, li);
      stories.add(_Story(title, _clean(body), tags));
    }
    final quiz = <_Mcq>[];
    final qm = RegExp(r'var QS\s*=\s*(\[.*?\]);', dotAll: true).firstMatch(html);
    if (qm != null) {
      try {
        for (final x in jsonDecode(qm[1]!) as List) {
          quiz.add(_Mcq('${x['q']}', [for (final o in x['o'] as List) '$o'], (x['a'] as num).toInt(), '${x['e'] ?? ''}', '${(_lang == 'hi' && _hiHtml != null ? x['th'] : null) ?? x['t'] ?? ''}'));
        }
      } catch (_) {}
    }
    if (mounted) {
      setState(() {
        _stories = stories;
        _quiz = quiz;
        _picked.clear();
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam, d = widget.date;
    final stories = _stories;
    final score = _picked.entries.where((e) => e.key < _quiz.length && _quiz[e.key].a == e.value).length;
    return examTheme(
      context,
      exam,
      Scaffold(
        backgroundColor: bgc(const Color(0xFFEEF2FF)),
        appBar: softAppBar('${d.day} ${_months[d.month - 1]} ${d.year}'),
        body: _failed
            ? Center(
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  const Text('Could not load this day. Check your internet.'),
                  TextButton(onPressed: _load, child: const Text('Try again')),
                ]),
              )
            : stories == null
                ? const Center(child: CircularProgressIndicator())
                : ListView(padding: EdgeInsets.fromLTRB(12, 10, 12, 16 + MediaQuery.of(context).padding.bottom), children: [
                    if (_hiHtml != null)
                      caLangSwitch(exam, _lang, (l) {
                        _lang = l;
                        caLangSet(l);
                        _show();
                      }),
                    if (_quiz.isNotEmpty && stories.isNotEmpty) // a practice day (from 16 Dec 2026) has questions only
                      Padding(
                        padding: const EdgeInsets.only(bottom: 10),
                        child: Row(children: [
                          Expanded(child: Text(_lang == 'hi' && _hiHtml != null ? '${stories.length} विषय · ${_quiz.length} प्रश्न' : '${stories.length} topics · ${_quiz.length} MCQs', style: TextStyle(fontSize: 14, color: fgc(const Color(0xFF475569)), fontWeight: FontWeight.w600))),
                          TextButton.icon(
                            onPressed: () => Scrollable.ensureVisible(_quizKey.currentContext!, duration: const Duration(milliseconds: 400)),
                            icon: const Icon(Icons.quiz_outlined, size: 18),
                            label: const Text('Go to quiz'),
                          ),
                        ]),
                      ),
                    for (final s in stories) _story(s),
                    if (_quiz.isNotEmpty) ...[
                      Container(
                        key: _quizKey,
                        margin: const EdgeInsets.only(top: 6, bottom: 8),
                        padding: const EdgeInsets.all(14),
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(16),
                          gradient: const LinearGradient(colors: [Color(0xFF0E7490), Color(0xFF22D3EE)]),
                        ),
                        child: Row(children: [
                          Expanded(child: Text(stories.isEmpty ? 'Today\'s ${_quiz.length} questions' : 'Test yourself', style: const TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.w900))),
                          Text('$score / ${_picked.length}', style: const TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.w900)),
                        ]),
                      ),
                      for (var i = 0; i < _quiz.length; i++) _mcq(i),
                      Center(
                        child: TextButton(
                          onPressed: () => setState(_picked.clear),
                          child: const Text('Reset quiz'),
                        ),
                      ),
                    ],
                  ]),
      ),
    );
  }

  final _quizKey = GlobalKey();

  Widget _story(_Story s) => Container(
        margin: const EdgeInsets.only(bottom: 10),
        padding: const EdgeInsets.fromLTRB(14, 12, 14, 10),
        decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(16), border: const Border(left: BorderSide(color: Color(0xFF0E7490), width: 4))),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Wrap(spacing: 6, runSpacing: 4, children: [
            for (final t in s.tags.take(2))
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                decoration: BoxDecoration(color: bgc(const Color(0xFFCFFAFE)), borderRadius: BorderRadius.circular(6)),
                child: Text(t, style: TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF0E7490)))),
              ),
          ]),
          const SizedBox(height: 6),
          Text(s.title, style: TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: fgc(widget.exam.ink), height: 1.25)),
          const SizedBox(height: 4),
          HtmlWidget(
            darkHtml(s.body),
            textStyle: TextStyle(fontSize: 15, height: 1.45, color: fgc(const Color(0xFF1E293B))),
            customStylesBuilder: _caStyles,
          ),
        ]),
      );

  Widget _mcq(int i) {
    final m = _quiz[i];
    final p = _picked[i];
    return Container(
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(16)),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        if (m.topic.isNotEmpty)
          Padding(
            padding: const EdgeInsets.only(bottom: 4),
            child: Text(m.topic, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF0E7490)))),
          ),
        Text('Q${i + 1}. ${m.q}', style: const TextStyle(fontSize: 15.5, fontWeight: FontWeight.w700, height: 1.35)),
        const SizedBox(height: 8),
        for (var k = 0; k < m.o.length; k++)
          Padding(
            padding: const EdgeInsets.only(bottom: 6),
            child: Material(
              color: bgc(p == null ? const Color(0xFFF8FAFC) : (k == m.a ? const Color(0xFFDCFCE7) : (k == p ? const Color(0xFFFEE2E2) : const Color(0xFFF8FAFC)))),
              borderRadius: BorderRadius.circular(10),
              child: InkWell(
                borderRadius: BorderRadius.circular(10),
                onTap: p == null ? () => setState(() => _picked[i] = k) : null,
                child: Container(
                  padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 9),
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(10),
                    border: Border.all(color: lnc(p == null ? const Color(0xFFE2E8F0) : (k == m.a ? const Color(0xFF16A34A) : (k == p ? const Color(0xFFDC2626) : const Color(0xFFE2E8F0))))),
                  ),
                  child: Row(children: [
                    Text('${String.fromCharCode(65 + k)}  ', style: const TextStyle(fontWeight: FontWeight.w800)),
                    Expanded(child: Text(m.o[k], style: const TextStyle(fontSize: 14.5))),
                    if (p != null && k == m.a) Icon(Icons.check_circle, color: fgc(const Color(0xFF16A34A)), size: 18),
                    if (p != null && k == p && k != m.a) const Icon(Icons.cancel, color: Color(0xFFDC2626), size: 18),
                  ]),
                ),
              ),
            ),
          ),
        if (p != null && m.e.isNotEmpty)
          Container(
            margin: const EdgeInsets.only(top: 4),
            padding: const EdgeInsets.all(10),
            decoration: BoxDecoration(color: bgc(const Color(0xFFEFF6FF)), borderRadius: BorderRadius.circular(10)),
            child: Text(m.e, style: TextStyle(fontSize: 13.5, color: fgc(const Color(0xFF1E3A8A)))),
          ),
      ]),
    );
  }
}
