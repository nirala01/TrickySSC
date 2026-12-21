// TSSC-STUDYNOTES-V1: Study Notes of a course (a Home card with "open": "notes" in catalog.json).
//
// Every subject of the exam, then its chapters. Each chapter has a Notes button (no practice questions, 21 Dec 2026).
//   <read>/subjects.json  {"subjects": [{"en", "hi", "sec", "secEn", "secHi", "items": [   (sec = official section 1 to 4, shown as a heading)
//       {"n": 6, "en": "Parliament", "hi": "संसद", "hiN": 6, "enN": 306, "sub": "61 asked questions"}]}]}
// hiN / enN = the notes files <read>/<number>.json in Hindi and English. Both = a language switch inside the chapter;
// only hiN = no switch (the Hindi subject). "url" = the chapter is a page of trickyssc.com, opened inside the app.
// n = the test number of the chapter's practice questions: the tests of the card's list, mock id
// <exam id>_<tag>_mock<n>_<en|hi>. No test uploaded yet = "Practice questions soon". New notes and tests need no app update.
// TSSC-SSCNOTES-APP-V1 (21 Dec 2026): "enFirst": true at the top opens a two-language chapter in English (the SSC and
// Railway notes, flutter_app/notes/ssc); a subject with "for": [exam ids] shows only in those courses.
import 'package:flutter/material.dart';

import '../data.dart';
import '../ui/dark.dart';
import '../ui/nav.dart';
import '../ui/soft.dart';
import '../ui/soft_list.dart';
import '../ui/web_open.dart';
import 'cards.dart';

class _Chapter {
  final int n, hiN, enN;
  final String en, hi, sub, url;
  const _Chapter(this.n, this.en, this.hi, this.hiN, this.enN, this.sub, this.url);
  bool get ready => hiN > 0 || enN > 0 || url.isNotEmpty;
  static _Chapter? from(dynamic j) {
    if (j is! Map) return null;
    int whole(String k) => j[k] is num ? (j[k] as num).toInt() : 0;
    final url = '${j['url'] ?? ''}';
    return _Chapter(whole('n'), '${j['en'] ?? ''}', '${j['hi'] ?? ''}', whole('hiN'), whole('enN'), '${j['sub'] ?? ''}', url.startsWith('https://') ? url : '');
  }
}

class _Subject {
  final String en, hi;
  final List<_Chapter> items;
  // the official section of the exam this subject stands under ("sec": 1..4, "secEn", "secHi"); 0 = no sections
  final int sec;
  final String secEn, secHi;
  const _Subject(this.en, this.hi, this.items, [this.sec = 0, this.secEn = '', this.secHi = '']);
  int get ready => items.where((c) => c.ready).length;
}

class StudyNotesScreen extends StatefulWidget {
  final Exam exam;
  final String title;
  final PaperDef list;
  final int tier;
  final Listenable rev; // a test was finished
  final Map<int, MockItem> Function() tests; // the practice tests that are live, by number
  final Set<String> Function() attempted;
  final bool Function(MockItem) resuming;
  final void Function(MockItem) onStart;
  final void Function(MockItem) onRetake;
  const StudyNotesScreen({
    super.key,
    required this.exam,
    required this.title,
    required this.list,
    required this.tier,
    required this.rev,
    required this.tests,
    required this.attempted,
    required this.resuming,
    required this.onStart,
    required this.onRetake,
  });

  @override
  State<StudyNotesScreen> createState() => _StudyNotesScreenState();
}

class _StudyNotesScreenState extends State<StudyNotesScreen> {
  List<_Subject>? _subjects;
  bool _failed = false;
  bool _enFirst = false;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    setState(() => _failed = false);
    final j = await siteJson('${widget.list.read}/subjects.json');
    if (!mounted) return;
    if (j == null) {
      setState(() => _failed = true);
      return;
    }
    final out = <_Subject>[];
    for (final s in (j['subjects'] as List? ?? const [])) {
      if (s is! Map) continue;
      final only = s['for'];
      if (only is List && only.isNotEmpty && !only.contains(widget.exam.id)) continue;
      final items = <_Chapter>[];
      for (final x in (s['items'] as List? ?? const [])) {
        final c = _Chapter.from(x);
        if (c != null) items.add(c);
      }
      out.add(_Subject('${s['en'] ?? ''}', '${s['hi'] ?? ''}', items, s['sec'] is num ? (s['sec'] as num).toInt() : 0, '${s['secEn'] ?? ''}', '${s['secHi'] ?? ''}'));
    }
    setState(() {
      _subjects = out;
      _enFirst = j['enFirst'] == true;
    });
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam, subjects = _subjects;
    return examTheme(
      context,
      exam,
      Scaffold(
        backgroundColor: bgc(const Color(0xFFEEF2FF)),
        appBar: softAppBar(widget.title),
        body: _failed
            ? Center(
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  const Text('Could not load the chapters. Check your internet.'),
                  TextButton(onPressed: _load, child: const Text('Try again')),
                ]),
              )
            : subjects == null
                ? const Center(child: CircularProgressIndicator())
                : ListView(
                    padding: EdgeInsets.fromLTRB(14, 12, 14, 16 + MediaQuery.of(context).padding.bottom),
                    children: [
                      for (var i = 0; i < subjects.length; i++) ...[
                        if (subjects[i].sec > 0 && (i == 0 || subjects[i - 1].sec != subjects[i].sec)) _sectionHead(subjects[i], i == 0),
                        _subjectCard(context, subjects[i]),
                      ],
                    ],
                  ),
      ),
    );
  }

  // "Section 2" + its official name, above the subjects of that section
  Widget _sectionHead(_Subject s, bool first) {
    final exam = widget.exam;
    return Padding(
      padding: EdgeInsets.fromLTRB(2, first ? 2 : 14, 2, 8),
      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Container(
          margin: const EdgeInsets.only(top: 2),
          padding: const EdgeInsets.symmetric(horizontal: 9, vertical: 4),
          decoration: BoxDecoration(color: exam.c1, borderRadius: BorderRadius.circular(8)),
          child: Text('SECTION ${s.sec}', style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: Colors.white, letterSpacing: 0.4)),
        ),
        const SizedBox(width: 10),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(s.secEn, style: TextStyle(fontSize: 16.5, fontWeight: FontWeight.w800, color: fgc(softInk), height: 1.25)),
            if (s.secHi.isNotEmpty) Text('खंड ${s.sec}: ${s.secHi}', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600, color: fgc(const Color(0xFF475569)))),
          ]),
        ),
      ]),
    );
  }

  Widget _subjectCard(BuildContext context, _Subject s) {
    final exam = widget.exam;
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Material(
        color: bgc(Colors.white),
        borderRadius: BorderRadius.circular(18),
        elevation: 1.5,
        shadowColor: const Color(0x33000000),
        child: InkWell(
          borderRadius: BorderRadius.circular(18),
          onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => _ChapterList(home: widget, subject: s, enFirst: _enFirst))),
          child: Padding(
            padding: const EdgeInsets.fromLTRB(14, 14, 12, 14),
            child: Row(children: [
              Icon(cardTabIcon(s.en), size: 28, color: fgc(exam.c1)),
              const SizedBox(width: 12),
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(s.en, style: TextStyle(fontSize: 17, fontWeight: FontWeight.w800, color: fgc(softInk), height: 1.25)),
                  Text(s.hi, style: TextStyle(fontSize: 14.5, fontWeight: FontWeight.w600, color: fgc(const Color(0xFF475569)))),
                  const SizedBox(height: 4),
                  Text('${s.ready} of ${s.items.length} notes ready', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: fgc(s.ready > 0 ? const Color(0xFF15803D) : const Color(0xFF64748B)))),
                ]),
              ),
              Icon(Icons.chevron_right_rounded, size: 26, color: fgc(const Color(0xFF64748B))),
            ]),
          ),
        ),
      ),
    );
  }
}

class _ChapterList extends StatelessWidget {
  final StudyNotesScreen home;
  final _Subject subject;
  final bool enFirst;
  const _ChapterList({required this.home, required this.subject, this.enFirst = false});

  void _read(BuildContext context, _Chapter c) {
    if (c.url.isNotEmpty) {
      openWebInApp(c.url);
      return;
    }
    final read = home.list.read, first = c.hiN > 0 ? c.hiN : c.enN, both = c.hiN > 0 && c.enN > 0;
    Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => CardNotesScreen(
        exam: home.exam,
        title: c.hiN > 0 && c.hi.isNotEmpty ? c.hi : c.en,
        path: '$read/$first.json',
        titleEn: both ? c.en : '',
        pathEn: both ? '$read/${c.enN}.json' : '',
        enFirst: enFirst,
      ),
    ));
  }

  @override
  Widget build(BuildContext context) {
    final exam = home.exam;
    return examTheme(
      context,
      exam,
      Scaffold(
        backgroundColor: bgc(const Color(0xFFEEF2FF)),
        appBar: softAppBar(subject.en),
        body: ListenableBuilder(
          listenable: home.rev,
          builder: (context, _) {
            final tests = home.tests();
            return ListView.builder(
              padding: EdgeInsets.fromLTRB(14, 12, 14, 16 + MediaQuery.of(context).padding.bottom),
              itemCount: subject.items.length,
              itemBuilder: (context, i) => _row(context, i + 1, subject.items[i], tests[subject.items[i].n]),
            );
          },
        ),
      ),
    );
  }

  Widget _row(BuildContext context, int no, _Chapter c, MockItem? m) {
    final exam = home.exam;
    final done = m != null && isAttempted(home.attempted(), exam, m);
    final shape = RoundedRectangleBorder(borderRadius: BorderRadius.circular(12));
    const pad = EdgeInsets.symmetric(vertical: 11, horizontal: 6);
    Widget label(String t) => FittedBox(fit: BoxFit.scaleDown, child: Text(t, maxLines: 1, style: const TextStyle(fontWeight: FontWeight.w800)));
    return Container(
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
      decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(18), boxShadow: const [BoxShadow(color: Color(0x12000000), blurRadius: 10, offset: Offset(0, 3))]),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        InkWell(
          onTap: c.ready ? () => _read(context, c) : null,
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            SizedBox(width: 28, child: Text('$no', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: fgc(exam.c1)))),
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(c.en, style: TextStyle(fontSize: 16.5, fontWeight: FontWeight.w800, color: fgc(softInk), height: 1.25)),
                if (c.hi.isNotEmpty) Text(c.hi, style: TextStyle(fontSize: 14.5, fontWeight: FontWeight.w600, color: fgc(const Color(0xFF475569)))),
                if (c.sub.isNotEmpty) Text(c.sub, style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: fgc(const Color(0xFFC2410C)))),
              ]),
            ),
            if (done) const SoftTag.done(),
          ]),
        ),
        const SizedBox(height: 10),
        // TSSC-STUDYNOTES-V2 (21 Dec 2026): study notes have no practice questions; one full-width Notes button
        SizedBox(
          width: double.infinity,
          child: OutlinedButton(
            onPressed: c.ready ? () => _read(context, c) : null,
            style: OutlinedButton.styleFrom(foregroundColor: fgc(exam.c1), side: BorderSide(color: lnc(c.ready ? exam.c1 : const Color(0xFFCBD5E1)), width: 1.5), padding: pad, shape: shape),
            child: label(c.ready ? 'Notes' : 'Notes soon'),
          ),
        ),
      ]),
    );
  }
}
