// Chapter-wise PYQs: previous-year questions of SSC CGL, CHSL, GD, MTS and RRB NTPC grouped by chapter.
// Reads the lists the website's nightly "Build chapter-wise PYQ tests" Action publishes in /pyq-chapters/.
// TSSC-TOPQ-V1: the same screens with top: true show Top Questions (last moment revision) — the lists the
// weekly "Build Top Questions" Action publishes in /top-questions/, each chapter's tests in groups.
import 'dart:convert';

import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../ui/dark.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

import '../data.dart';
import '../test/engine.dart';
import '../test/test_screen.dart';
import '../ui/nav.dart';
import '../ui/soft.dart';
import '../ui/soft_list.dart';
import 'dash/logic.dart' show chapterLine;

const _pyqBase = 'https://trickyssc.com/pyq-chapters/';
const _topBase = 'https://trickyssc.com/top-questions/';
String _base(bool top) => top ? _topBase : _pyqBase;
// TSSC-UPCH-APP-V1 (19 Dec 2026): a course's own chapter-wise PYQs (UP Police Constable "upp", UP Police SI "upsi").
// Same screens on trickyssc.com/pyq-chapters/<folder>/ : index.json and <chapter>.json; keys cwp_ssc_<folder>_…
String _dirOf(bool top, String folder) => top ? '${_topBase}all/' : (folder.isEmpty ? '${_pyqBase}all/' : '$_pyqBase$folder/');
const _upSubjects = {'ga': 'General Knowledge', 'hindi': 'General Hindi', 'law': 'Law & Constitution', 'quant': 'Numerical & Mental Ability', 'reasoning': 'Mental Aptitude & Reasoning'};
const _groupName = {'mist': '😵 Most Mistaken', 'tough': '🔥 Toughest', 'time': '⏱️ Time-taking', 'cover': '🧩 Every Type Covered'};
const _groupLine = {
  'mist': 'Most students who tried these got them wrong.',
  'tough': 'Most students left these, and most who tried got them wrong.',
  'time': 'Solvable, but slow — practise for speed.',
  'cover': 'The other question types of this chapter, so none is missed.',
};

const _subjects = [
  ('quant', 'Quantitative Aptitude', 'pencil'),
  ('reasoning', 'Reasoning', 'puzzle'),
  ('english', 'English', 'book'),
  ('ga', 'General Awareness', 'news'),
  ('computer', 'Computer', 'clip'),
  ('hindi', 'Hindi', 'paper'),
  ('law', 'Law & Constitution', 'book'),
];

const _tagFg = [Color(0xFF1D4ED8), Color(0xFFBE185D), Color(0xFF15803D)];
const _tagBg = [Color(0xFFDBEAFE), Color(0xFFFCE7F3), Color(0xFFDCFCE7)];
const _examShort = {'ssc-cgl': 'CGL', 'ssc-chsl': 'CHSL', 'ssc-gd': 'GD', 'ssc-mts': 'MTS', 'ssc-rrb-ntpc': 'NTPC', 'rrb-ntpc': 'NTPC', 'rrb-ntpc-ug': 'NTPC UG', 'rrb-sm': 'Station Master'};

class _Ch {
  final String id, name, subject;
  final int count, tests;
  final bool hi;
  final Map<String, int> exams;
  /// TSSC-PYQLEVEL-V1: easy / moderate / hard -> (questions marked, tests). Empty = no difficulty marks in this chapter yet.
  final Map<String, (int, int)> levels;
  _Ch(this.id, this.name, this.subject, this.count, this.tests, this.hi, this.exams, this.levels);
}

Future<Map<String, List<_Ch>>> _loadIndex({bool force = false, bool top = false, String folder = ''}) async {
  final prefs = await SharedPreferences.getInstance();
  final key = top ? 'tssc_topq_index' : (folder.isEmpty ? 'tssc_pyqch_index' : 'tssc_pyqch_index_$folder');
  String? body;
  if (!force) {
    try {
      final c = jsonDecode(prefs.getString(key) ?? '{}') as Map;
      if (DateTime.now().millisecondsSinceEpoch - ((c['at'] as num?) ?? 0) < 6 * 3600 * 1000) body = c['b'] as String?;
    } catch (_) {}
  }
  if (body == null) {
    final r = await http.get(Uri.parse('${folder.isEmpty || top ? _base(top) : '$_pyqBase$folder/'}index.json?t=${DateTime.now().millisecondsSinceEpoch ~/ 600000}'));
    if (r.statusCode != 200) throw 'http';
    body = utf8.decode(r.bodyBytes);
    await prefs.setString(key, jsonEncode({'at': DateTime.now().millisecondsSinceEpoch, 'b': body}));
  }
  final j = jsonDecode(body) as Map;
  final out = <String, List<_Ch>>{};
  (j['subjects'] as Map? ?? {}).forEach((k, v) {
    out['$k'] = [
      for (final c in (v as List))
        _Ch('${c['id']}', '${c['name']}', '$k', (c['count'] as num? ?? 0).toInt(), (c['tests'] as num? ?? 0).toInt(), c['hi'] == true || folder.isNotEmpty,
            Map<String, int>.from(((c['exams'] as Map?) ?? {}).map((a, b) => MapEntry('$a', (b as num).toInt()))),
            {
              for (final e in ((c['levels'] as Map?) ?? const {}).entries)
                if (e.value is Map) '${e.key}': (((e.value as Map)['count'] as num? ?? 0).toInt(), ((e.value as Map)['tests'] as num? ?? 0).toInt()),
            })
    ];
  });
  return out;
}

// ======================================================================= subjects

class ChapterPyqScreen extends StatefulWidget {
  final User user;
  final Exam exam;
  final bool paid;
  final Set<String> attempted;
  final VoidCallback onReturn;
  final bool top;
  final String folder;
  const ChapterPyqScreen({super.key, required this.user, required this.exam, required this.paid, required this.attempted, required this.onReturn, this.top = false, this.folder = ''});

  @override
  State<ChapterPyqScreen> createState() => _ChapterPyqScreenState();
}

class _ChapterPyqScreenState extends State<ChapterPyqScreen> {
  Map<String, List<_Ch>>? _idx;
  bool _failed = false;

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load({bool force = false}) async {
    setState(() => _failed = false);
    try {
      final i = await _loadIndex(force: force, top: widget.top, folder: widget.folder);
      if (mounted) setState(() => _idx = i);
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    final idx = _idx;
    return examTheme(
      context,
      exam,
      Scaffold(
        appBar: widget.top ? softAppBar('Top Questions', sub: 'Last moment revision · SSC & Railway PYQs') : softAppBar('Chapter PYQs', sub: widget.folder.isEmpty ? 'Previous Year Questions by Chapter' : '${exam.name} · previous year questions'),
        body: _failed
            ? Center(
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  const Text('Could not load the chapters. Check your internet.'),
                  TextButton(onPressed: () => _load(force: true), child: const Text('Try again')),
                ]),
              )
            : idx == null
                ? const Center(child: CircularProgressIndicator())
                : RefreshIndicator(
                    onRefresh: () => _load(force: true),
                    child: ListView(padding: EdgeInsets.fromLTRB(16, 12, 16, 16 + MediaQuery.of(context).padding.bottom), children: [
                      Builder(builder: (_) {
                        var tests = 0, qs = 0;
                        for (final l in idx.values) {
                          for (final c in l) {
                            tests += c.tests;
                            qs += c.count;
                          }
                        }
                        return SoftSummary(
                          icon: 'folder',
                          title: '$tests tests · $qs questions',
                          progress: 1,
                          sub: widget.top
                              ? 'The PYQs students get wrong most — every question type of each chapter covered'
                              : (widget.folder.isEmpty ? 'Real questions from CGL, CHSL, GD, MTS and NTPC, chapter by chapter' : 'Real ${exam.name} questions, chapter by chapter · हिंदी + English'),
                          accent: exam.c1,
                        );
                      }),
                      const SizedBox(height: 12),
                      for (var si = 0; si < _subjects.length; si++)
                        if ((idx[_subjects[si].$1] ?? const []).isNotEmpty)
                          Builder(builder: (_) {
                            final s0 = _subjects[si];
                            final s = widget.folder.isEmpty ? s0 : (s0.$1, _upSubjects[s0.$1] ?? s0.$2, s0.$3);
                            final list = idx[s.$1]!;
                            final tests = list.fold<int>(0, (a, c) => a + c.tests);
                            return SubjectCard(
                              icon3d: s.$3,
                              title: s.$2,
                              tone: si,
                              line: SubjectCounts(list.length, tests),
                              onTap: () => Navigator.of(context).push(MaterialPageRoute(
                                builder: (_) => _ChaptersScreen(user: widget.user, exam: exam, title: s.$2, chapters: list, paid: widget.paid || hasLivePass, attempted: widget.attempted, onReturn: widget.onReturn, top: widget.top, folder: widget.folder),
                              )),
                            );
                          }),
                    ]),
                  ),
      ),
    );
  }
}

// ======================================================================= chapters of a subject

class _ChaptersScreen extends StatelessWidget {
  final User user;
  final Exam exam;
  final String title;
  final List<_Ch> chapters;
  final bool paid;
  final Set<String> attempted;
  final VoidCallback onReturn;
  final bool top;
  final String folder;
  const _ChaptersScreen({required this.user, required this.exam, required this.title, required this.chapters, required this.paid, required this.attempted, required this.onReturn, this.top = false, this.folder = ''});

  @override
  Widget build(BuildContext context) {
    final live = chapters.where((c) => c.tests > 0).toList();
    final soon = chapters.where((c) => c.tests == 0).toList();
    Widget row(_Ch c, int i) => SoftRow(
          badge: c.tests > 0 ? '${c.tests}' : '–',
          badgeSub: c.tests == 1 ? 'Test' : 'Tests',
          tone: i,
          title: c.name,
          tags: [
            for (final (k, e) in (c.exams.entries.toList()..sort((a, b) => b.value.compareTo(a.value))).take(3).indexed)
              SoftTag('${_examShort[e.key] ?? e.key} ${e.value}', _tagFg[k % 3], _tagBg[k % 3]),
          ],
          meta: '${c.count} ${top ? 'top questions' : 'questions'}${c.id.startsWith('hindi.') ? ' · हिंदी' : (c.hi ? ' · EN, हिंदी' : '')}',
          action: c.tests > 0 ? 'Open' : null,
          accent: exam.c1,
          onTap: c.tests == 0
              ? () {}
              : () => Navigator.of(context).push(MaterialPageRoute(
                    builder: (_) => _TestsScreen(user: user, exam: exam, ch: c, paid: paid || hasLivePass, attempted: attempted, onReturn: onReturn, top: top, folder: folder),
                  )),
        );
    return examTheme(
      context,
      exam,
      Scaffold(
        appBar: softAppBar(title, sub: top ? 'Top Questions' : 'Chapter-wise PYQs'),
        body: ListView(padding: EdgeInsets.fromLTRB(16, 12, 16, 16 + MediaQuery.of(context).padding.bottom), children: [
          for (var i = 0; i < live.length; i++) row(live[i], i),
          if (soon.isNotEmpty) ...[
            Padding(padding: EdgeInsets.fromLTRB(4, 8, 4, 8), child: Text('Collecting questions', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: fgc(softMuted)))),
            for (var i = 0; i < soon.length; i++) row(soon[i], i),
          ],
        ]),
      ),
    );
  }
}

// ======================================================================= tests of a chapter

class _TestsScreen extends StatefulWidget {
  final User user;
  final Exam exam;
  final _Ch ch;
  final bool paid;
  final Set<String> attempted;
  final VoidCallback onReturn;
  final bool top;
  final String folder;
  const _TestsScreen({required this.user, required this.exam, required this.ch, required this.paid, required this.attempted, required this.onReturn, this.top = false, this.folder = ''});

  @override
  State<_TestsScreen> createState() => _TestsScreenState();
}

class _TestsScreenState extends State<_TestsScreen> {
  List<(int, List<PyqRef>)>? _sets;
  Map<int, String> _group = {}; // TSSC-TOPQ-V1: test number -> group (Top Questions only)
  bool _failed = false;
  String _lv = ''; // TSSC-PYQLEVEL-V1: '' = all questions, or easy / moderate / hard
  String get _dir => _lv.isEmpty ? widget.folder : _lv;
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

  void _pickLevel(String lv) {
    if (lv == _lv) return;
    setState(() {
      _lv = lv;
      _sets = null;
    });
    _load();
  }

  Widget _levelBar(BuildContext context) {
    final ch = widget.ch, c1 = widget.exam.c1;
    Widget one(String k, String name, int count, bool on, bool enabled) => Expanded(
          child: Semantics(
            button: true,
            selected: on,
            child: InkWell(
              borderRadius: BorderRadius.circular(12),
              onTap: enabled ? () => _pickLevel(k) : null,
              child: Opacity(
                opacity: enabled ? 1 : .45,
                child: Container(
                  padding: const EdgeInsets.symmetric(vertical: 8),
                  decoration: BoxDecoration(color: on ? bgc(c1) : bgc(Colors.white), borderRadius: BorderRadius.circular(12), border: Border.all(color: on ? bgc(c1) : fgc(softMuted).withValues(alpha: .35))),
                  child: Column(mainAxisSize: MainAxisSize.min, children: [
                    FittedBox(child: Text(name, style: TextStyle(fontSize: 14, fontWeight: FontWeight.w800, color: on ? Colors.white : fgc(const Color(0xFF1A202C))))),
                    Text('$count', style: TextStyle(fontSize: 11.5, fontWeight: FontWeight.w600, color: on ? Colors.white : fgc(softMuted))),
                  ]),
                ),
              ),
            ),
          ),
        );
    return Row(children: [
      one('', 'All', ch.count, _lv.isEmpty, true),
      for (final k in const ['easy', 'moderate', 'hard']) ...[
        const SizedBox(width: 8),
        one(k, pyqLevelName(k), ch.levels[k]?.$1 ?? 0, _lv == k, (ch.levels[k]?.$2 ?? 0) > 0),
      ],
    ]);
  }

  Future<void> _load() async {
    final dir = _dir;
    setState(() => _failed = false);
    try {
      final r = await http.get(Uri.parse('${_dirOf(widget.top, dir)}${Uri.encodeComponent(widget.ch.id)}.json?t=${DateTime.now().millisecondsSinceEpoch ~/ 600000}'));
      if (r.statusCode != 200) throw 'http';
      final j = jsonDecode(utf8.decode(r.bodyBytes)) as Map;
      final sets = <(int, List<PyqRef>)>[
        for (final s in (j['sets'] as List? ?? const []))
          ((s['n'] as num).toInt(), [for (final x in (s['qs'] as List)) PyqRef('${x['en'] ?? ''}', '${x['hi'] ?? ''}', '${x['p'] ?? ''}', (x['q'] as num? ?? 0).toInt())]),
      ];
      final group = <int, String>{for (final s in (j['sets'] as List? ?? const [])) (s['n'] as num).toInt(): '${s['g'] ?? ''}'};
      if (mounted && dir == _dir) {
        setState(() {
          _sets = sets;
          _group = group;
        });
      }
    } catch (_) {
      if (mounted && dir == _dir) setState(() => _failed = true);
    }
  }

  String _key(int n) => 'cwp_ssc_${widget.top ? 'top' : (_dir.isEmpty ? 'all' : _dir)}_${widget.ch.id.replaceAll(RegExp(r'[^a-zA-Z0-9]'), '')}_T$n';

  Future<void> _open(int n, List<PyqRef> refs) async {
    final exam = widget.exam, ch = widget.ch, dir = _dir;
    var lang = 'en';
    final upFirst = widget.folder.isNotEmpty; // UP Police: हिंदी first
    // General Hindi is asked in Hindi only: no language choice (both papers carry the same Hindi text)
    final hindiOnly = ch.subject == 'hindi' || ch.id.startsWith('hindi.');
    final saved = _paused[_key(n)];
    if (saved != null) {
      lang = saved[0];
    } else if (hindiOnly && refs.any((r) => r.hi.isNotEmpty)) {
      lang = 'hi';
    } else if (ch.hi && refs.any((r) => r.hi.isNotEmpty)) {
      final picked = await showModalBottomSheet<String>(
        context: context,
        backgroundColor: bgc(Colors.white),
        shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
        builder: (c) => SafeArea(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(16, 16, 16, 12),
            child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Text('${ch.name} · ${_lv.isEmpty ? '' : '${pyqLevelName(_lv)} '}Test $n', style: baloo(18)),
              const SizedBox(height: 12),
              Row(children: [
                for (final (li, l) in (upFirst ? const [('hi', 'हिंदी'), ('en', 'English')] : const [('en', 'English'), ('hi', 'हिंदी')]).indexed) ...[
                  Expanded(
                    child: FilledButton(
                      onPressed: () => Navigator.pop(c, l.$1),
                      style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(50)),
                      child: Text(l.$2, style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
                    ),
                  ),
                  if (li == 0) const SizedBox(width: 10),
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
        mockId: '${_key(n)}_$lang',
        lang: lang,
        paid: widget.paid || hasLivePass,
        title: '${ch.name} · ${widget.top ? 'Top Questions' : 'PYQ'} ${_lv.isEmpty ? '' : '${pyqLevelName(_lv)} '}Test $n',
        loader: () => loadChapterPyqTest(chapterId: ch.id, chapterName: ch.name, subject: ch.subject, testNum: n, refs: refs, lang: lang, top: widget.top, folder: dir),
      ),
    ));
    widget.onReturn();
    final a = await loadAttempted(widget.user.uid);
    if (mounted) setState(() => _attempted = a);
    _loadPaused();
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam, ch = widget.ch;
    final sets = _sets;
    final done = sets == null ? 0 : sets.where((s) => _attempted.contains(_key(s.$1))).length;
    return examTheme(
      context,
      exam,
      Scaffold(
        appBar: softAppBar(ch.name),
        body: _failed
            ? Center(
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  const Text('Could not load the tests. Check your internet.'),
                  TextButton(onPressed: _load, child: const Text('Try again')),
                ]),
              )
            : sets == null
                ? const Center(child: CircularProgressIndicator())
                : ListView(padding: EdgeInsets.fromLTRB(16, 12, 16, 16 + MediaQuery.of(context).padding.bottom), children: [
                    if (ch.levels.isNotEmpty && !widget.top) ...[_levelBar(context), const SizedBox(height: 12)],
                    SoftSummary(
                      icon: 'folder',
                      title: '$done of ${sets.length} done',
                      progress: sets.isEmpty ? 0 : done / sets.length,
                      sub: widget.top ? '${ch.count} top questions · every question type covered' : (_lv.isEmpty ? '${ch.count} real exam questions · oldest papers first' : '${ch.levels[_lv]?.$1 ?? 0} $_lv questions marked so far · more added weekly'),
                      accent: exam.c1,
                    ),
                    const SizedBox(height: 12),
                    if (sets.isEmpty) const Padding(padding: EdgeInsets.all(30), child: Center(child: Text('No tests in this chapter yet.'))),
                    for (final (si, s) in sets.indexed) ...[
                      if (widget.top && _group[s.$1] != null && (si == 0 || _group[sets[si - 1].$1] != _group[s.$1]))
                        Padding(
                          padding: EdgeInsets.fromLTRB(4, si == 0 ? 0 : 10, 4, 8),
                          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                            Text(_groupName[_group[s.$1]] ?? 'Top Questions', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF1A202C)))),
                            if (_groupLine[_group[s.$1]] != null) Text(_groupLine[_group[s.$1]]!, style: TextStyle(fontSize: 12.5, color: fgc(softMuted))),
                          ]),
                        ),
                      Builder(builder: (_) {
                        final isDone = _attempted.contains(_key(s.$1));
                        final first = s.$2.isEmpty ? '' : s.$2.first.paper.split('·').first.trim();
                        final last = s.$2.isEmpty ? '' : s.$2.last.paper.split('·').first.trim();
                        return SoftRow(
                          badge: '${s.$1}',
                          badgeSub: 'Test',
                          tone: si,
                          title: '${_lv.isEmpty ? '' : '${pyqLevelName(_lv)} '}Test ${s.$1}',
                          tags: [const SoftTag.free(), if (isDone) const SoftTag.done()],
                          meta: '${s.$2.length} Qs · ${first == last ? first : '$first → $last'}',
                          action: _paused.containsKey(_key(s.$1)) ? 'Resume' : (isDone ? 'Re-attempt' : 'Start'),
                          resume: _paused.containsKey(_key(s.$1)),
                          done: isDone ? chapterLine(_key(s.$1)) : '',
                          accent: exam.c1,
                          onTap: () => _open(s.$1, s.$2),
                        );
                      }),
                    ],
                  ]),
      ),
    );
  }
}
