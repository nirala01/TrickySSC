// TSSC-UPCW-V1 (21 Dec 2026): a course's own chapter-wise tests, laid out by the sections of its exam.
//
// The list is a JSON file of the website, so a chapter gets its tests with no app update:
//   chapter-tests/<dir>.json
//   {"up": "con" | "si",
//    "sections": [{"n": 3, "en": "...", "hi": "...",
//      "chapters": [{"g": "group name (optional)", "en": "Percentage", "hi": "प्रतिशत", "sub": "quant",
//                    "ids": [["quant.percentage", ""], ...]}]}]}        ids empty = tests coming soon
// "upIds" (TSSC-UPCW-V2, 24 Dec 2026): the same, for tests stored with exam "up-police" (older builds cannot open those).
// TSSC-UPCW-V3: an id entry may carry a third value, the exam its rows are stored under: ["x.y", "", "some-exam"].
// Without it the app finds the exam from the rows, so any new chapter works with no app update.
// "ids" are chapter ids of the chapter-test bank (questions: type chapterwise); only Level 1 is shown, and the
// test is marked the course's way (UP Police: no negative marking). A second name in an id pair is shown when
// one chapter has several parts (Analogy: word, letter, number...).
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';

import '../data.dart';
import '../ui/dark.dart';
import '../ui/soft.dart';
import '../ui/soft_list.dart';
import 'cards.dart' show siteJson;
import 'chapters.dart';
import 'dash/ui.dart';

class _Row {
  final String g, en, hi, sub;
  final List<(String, String)> ids;
  _Row(this.g, this.en, this.hi, this.sub, this.ids);
}

class _Sec {
  final int n;
  final String en, hi;
  final List<_Row> rows;
  _Sec(this.n, this.en, this.hi, this.rows);
  bool get live => rows.any((r) => r.ids.isNotEmpty);
}

class CourseChapterTestsScreen extends StatefulWidget {
  final User user;
  final Exam exam;
  final String dir, title;
  final bool paid;
  final Set<String> attempted;
  final VoidCallback onReturn;
  const CourseChapterTestsScreen({super.key, required this.user, required this.exam, required this.dir, required this.title, required this.paid, required this.attempted, required this.onReturn});

  @override
  State<CourseChapterTestsScreen> createState() => _CourseChapterTestsScreenState();
}

class _CourseChapterTestsScreenState extends State<CourseChapterTestsScreen> {
  List<_Sec>? _secs;
  String _up = 'con';
  bool _failed = false;
  final _shut = <int>{}; // sections folded by the student
  final _bank = <String, String>{}; // chapter id -> exam named by the list
  late Set<String> _attempted = widget.attempted;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    setState(() => _failed = false);
    final j = await siteJson('chapter-tests/${widget.dir}.json');
    if (!mounted) return;
    if (j == null || j['sections'] is! List) {
      setState(() => _failed = true);
      return;
    }
    final secs = <_Sec>[];
    for (final s in j['sections'] as List) {
      if (s is! Map) continue;
      final rows = <_Row>[];
      for (final c in (s['chapters'] as List? ?? const [])) {
        if (c is! Map) continue;
        final ids = <(String, String)>[];
        for (final (k, key) in const ['ids', 'upIds'].indexed) {
          for (final x in (c[key] as List? ?? const [])) {
            if (x is! List || x.isEmpty || '${x[0]}'.isEmpty) continue;
            ids.add(('${x[0]}', x.length > 1 ? '${x[1]}' : ''));
            _bank['${x[0]}'] = x.length > 2 && '${x[2]}'.isNotEmpty ? '${x[2]}' : (k == 0 ? 'ssc-cgl' : 'up-police');
          }
        }
        rows.add(_Row('${c['g'] ?? ''}', '${c['en'] ?? ''}', '${c['hi'] ?? ''}', '${c['sub'] ?? ''}', ids));
      }
      secs.add(_Sec(int.tryParse('${s['n']}') ?? secs.length + 1, '${s['en'] ?? ''}', '${s['hi'] ?? ''}', rows));
    }
    setState(() {
      _up = j['up'] == 'si' ? 'si' : 'con';
      _secs = secs;
      // sections with no tests yet start folded, so the ones with tests are seen first
      _shut
        ..clear()
        ..addAll([for (final s in secs) if (!s.live) s.n]);
    });
  }

  int _doneIn(_Row r) {
    var n = 0;
    for (final id in r.ids) {
      final k = 'cw_${id.$1.replaceAll(RegExp(r'[^a-zA-Z0-9]'), '')}_L1_T';
      n += _attempted.where((a) => a.startsWith(k) && a.endsWith('_UP${_up.toUpperCase()}')).length;
    }
    return n;
  }

  Future<void> _openId(_Row r, (String, String) id) async {
    final name = r.ids.length > 1 && id.$2.isNotEmpty ? id.$2 : r.en;
    await Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => ChapterTestsScreen(
        user: widget.user,
        exam: widget.exam,
        subject: chSubjectOf(r.sub),
        chapter: ChChapter(id.$1, name, ''),
        paid: widget.paid,
        attempted: _attempted,
        up: _up,
        bank: _bank[id.$1] ?? '',
        onReturn: widget.onReturn,
      ),
    ));
    final a = await loadAttempted(widget.user.uid);
    if (mounted) setState(() => _attempted = a);
  }

  Future<void> _open(_Row r) async {
    if (r.ids.isEmpty) return;
    if (r.ids.length == 1) return _openId(r, r.ids.first);
    final exam = widget.exam;
    final picked = await showModalBottomSheet<(String, String)>(
      context: context,
      backgroundColor: bgc(Colors.white),
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
      builder: (c) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(16, 16, 16, 12),
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            Text(r.en, style: TextStyle(fontSize: 18, fontWeight: FontWeight.w800, color: fgc(exam.ink))),
            const SizedBox(height: 4),
            Text('Choose a part', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600, color: fgc(softMuted))),
            const SizedBox(height: 10),
            for (final id in r.ids)
              Padding(
                padding: const EdgeInsets.only(bottom: 8),
                child: OutlinedButton(
                  onPressed: () => Navigator.pop(c, id),
                  style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(50), alignment: Alignment.centerLeft, side: BorderSide(color: exam.c1.withValues(alpha: .5))),
                  child: Text(id.$2.isEmpty ? id.$1 : id.$2, style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: fgc(exam.c1))),
                ),
              ),
          ]),
        ),
      ),
    );
    if (picked != null && mounted) await _openId(r, picked);
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam, secs = _secs;
    return DashPage(exam: exam, title: widget.title, sub: '25 questions a test · no negative marking · FREE', onRefresh: _load, children: [
      if (_failed)
        Padding(
          padding: const EdgeInsets.all(24),
          child: Column(children: [
            const Text('Could not load the chapters. Check your internet.'),
            TextButton(onPressed: _load, child: const Text('Try again')),
          ]),
        )
      else if (secs == null)
        const Padding(padding: EdgeInsets.all(40), child: Center(child: CircularProgressIndicator()))
      else
        for (final s in secs) ...[
          _head(s),
          if (!_shut.contains(s.n))
            for (final (i, r) in s.rows.indexed) ...[
              if (r.g.isNotEmpty && (i == 0 || s.rows[i - 1].g != r.g))
                Padding(padding: const EdgeInsets.fromLTRB(4, 4, 4, 8), child: Text(r.g, style: TextStyle(fontSize: 14.5, fontWeight: FontWeight.w800, color: fgc(softMuted)))),
              _row(r, i),
            ],
        ],
    ]);
  }

  Widget _head(_Sec s) {
    final exam = widget.exam, shut = _shut.contains(s.n);
    return Padding(
      padding: const EdgeInsets.fromLTRB(0, 6, 0, 10),
      child: Material(
        color: bgc(Colors.white),
        borderRadius: BorderRadius.circular(14),
        child: InkWell(
          borderRadius: BorderRadius.circular(14),
          onTap: () => setState(() => shut ? _shut.remove(s.n) : _shut.add(s.n)),
          child: Padding(
            padding: const EdgeInsets.fromLTRB(10, 10, 6, 10),
            child: Row(children: [
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 9, vertical: 4),
                decoration: BoxDecoration(color: exam.c1, borderRadius: BorderRadius.circular(8)),
                child: Text('SECTION ${s.n}', style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: Colors.white, letterSpacing: 0.4)),
              ),
              const SizedBox(width: 10),
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(s.en, style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: fgc(softInk), height: 1.25)),
                  if (s.hi.isNotEmpty) Text(s.hi, style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w600, color: fgc(const Color(0xFF475569)))),
                  Text(s.live ? '${s.rows.where((r) => r.ids.isNotEmpty).length} of ${s.rows.length} chapters have tests' : 'Tests coming soon · ${s.rows.length} chapters',
                      style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(s.live ? const Color(0xFF15803D) : softMuted))),
                ]),
              ),
              Icon(shut ? Icons.expand_more : Icons.expand_less, color: fgc(softMuted)),
            ]),
          ),
        ),
      ),
    );
  }

  Widget _row(_Row r, int i) {
    final soon = r.ids.isEmpty;
    final done = soon ? 0 : _doneIn(r);
    return SoftRow(
      badge: '${i + 1}',
      tone: i,
      title: r.en,
      meta: r.hi,
      tags: [
        if (!soon) const SoftTag.free(),
        if (soon) const SoftTag('SOON', Color(0xFF64748B), Color(0xFFE2E8F0)),
        if (done > 0) SoftTag.done(text: '✓ $done DONE'),
      ],
      action: soon ? null : 'Tests',
      accent: widget.exam.c1,
      onTap: () => _open(r),
    );
  }
}
