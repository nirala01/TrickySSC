import '../app_rating.dart';
import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../ui/dark.dart';
import '../ui/soft.dart';
import '../ui/nav.dart';
import 'package:scrollable_positioned_list/scrollable_positioned_list.dart';

import '../data.dart';
import 'engine.dart';
import '../screens/dashboard.dart';
import '../screens/dash/analysis.dart';
import '../screens/dash/logic.dart' show scopeOf, chapterIdFor;
import '../screens/chapters.dart' show loadAllChapterNames;
import 'topic_notes.dart';
import '../screens/dash/pages.dart' show DashCtx;
import 'compare.dart';
import 'leaderboard.dart';
import 'report.dart';
import 'render.dart';
import '../revision.dart';
import 'solve_again.dart';
import 'exam_ui.dart';

class ResultScreen extends StatefulWidget {
  final User user;
  final Exam exam;
  final Paper paper;
  final Progress progress;
  final Result result;
  final String title;
  const ResultScreen({super.key, required this.user, required this.exam, required this.paper, required this.progress, required this.result, required this.title});

  @override
  State<ResultScreen> createState() => _ResultScreenState();
}

class _ResultScreenState extends State<ResultScreen> {
  bool _saving = true;
  bool _failed = false;
  Compare? _cmp;
  Map<String, dynamic>? _att; // the saved attempt: once it is here the full Test analysis is shown

  void _loadCompare() => Compare.load(widget.paper, widget.progress).then((c) {
        if (mounted && c != null) setState(() => _cmp = c);
      });

  Result get r => widget.result;

  @override
  void initState() {
    super.initState();
    _save(first: true);
  }

  // Rating (and, for a student with no pass, the Full Access offer) as a small popup over the result.
  bool _asked = false;
  void _askRating() {
    if (_asked) return;
    _asked = true;
    Future.delayed(const Duration(milliseconds: 700), () {
      if (mounted) showRatePopup(context, exam: widget.exam, paper: widget.paper, title: widget.title);
    });
  }

  Future<void> _save({bool first = false}) async {
    setState(() {
      _saving = true;
      _failed = false;
    });
    if (r.correct + r.wrong == 0) {
      await clearProgress(widget.user.uid, widget.paper.rules.mockId, widget.paper.partD);
      if (mounted) setState(() => _saving = false);
      return;
    }
    try {
      await saveResult(widget.user, widget.exam, widget.paper, widget.progress, r);
      if (first) await countDailyTest(widget.user);
      if (first) AppRating.testFinished();
      await clearProgress(widget.user.uid, widget.paper.rules.mockId, widget.paper.partD);
      Map<String, dynamic>? att;
      try {
        if ((r.attemptId ?? '').isNotEmpty) {
          final raw = (await FirebaseFirestore.instance.collection('attempts').doc(r.attemptId).get()).data();
          att = raw == null ? null : meritNorm(raw); // SSC CGL Tier II: 390-mark basis, Computer qualifying
        }
      } catch (_) {}
      if (mounted) {
        setState(() {
          _saving = false;
          _att = att;
        });
      }
      _loadCompare();
      _askRating();
    } catch (_) {
      if (mounted) {
        setState(() {
          _saving = false;
          _failed = true;
        });
      }
    }
  }

  String _n(double v) => v == v.roundToDouble() ? '${v.round()}' : v.toStringAsFixed(1);

  Widget _vsTopper(Exam exam) {
    final t = _cmp!.topperTotals();
    final lb = _cmp!.lbTop ?? const {};
    final tTime = (lb['timeUsed'] as num? ?? 0).toInt();
    final sm = lb['subjectMarks'] is Map ? lb['subjectMarks'] as Map : const {};
    final rows = <List<String>>[
      ['Marks', _n(r.marks), _n(t.$1)],
      ['✓ Correct', '${r.correct}', '${t.$2}'],
      ['✕ Wrong', '${r.wrong}', '${t.$3}'],
      ['– Skipped', '${r.skip}', '${t.$4}'],
      if (tTime > 0) ['⏱ Time', _time(r.timeUsed), _time(tTime)],
      for (final e in r.subjects.entries)
        if (sm[e.key] is num) [e.key, _n(e.value.marks), _n((sm[e.key] as num).toDouble())],
    ];
    final pct = r.rank != null && (r.candidates ?? 0) > 1 ? ((r.candidates! - r.rank!) * 100 / (r.candidates! - 1)).round() : null;
    TextStyle hs(Color c) => TextStyle(fontWeight: FontWeight.w800, color: fgc(c), fontSize: 14);
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(18)),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text('You vs Topper', style: TextStyle(fontSize: 17, fontWeight: FontWeight.w800, color: fgc(exam.ink))),
        if (pct != null) Text('You did better than $pct% of students', style: TextStyle(fontSize: 13.5, color: fgc(const Color(0xFF475569)))),
        const SizedBox(height: 8),
        Row(children: [
          const Expanded(child: SizedBox()),
          SizedBox(width: 76, child: Text('🙋 You', textAlign: TextAlign.center, style: hs(exam.c1))),
          SizedBox(width: 86, child: Text('👑 Topper', textAlign: TextAlign.center, style: hs(const Color(0xFFB45309)))),
        ]),
        const Divider(),
        for (final row in rows)
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 4),
            child: Row(children: [
              Expanded(child: Text(row[0], style: const TextStyle(fontSize: 14.5))),
              SizedBox(width: 76, child: Text(row[1], textAlign: TextAlign.center, style: const TextStyle(fontSize: 14.5, fontWeight: FontWeight.w700))),
              SizedBox(width: 86, child: Text(row[2], textAlign: TextAlign.center, style: TextStyle(fontSize: 14.5, fontWeight: FontWeight.w700, color: fgc(const Color(0xFFB45309))))),
            ]),
          ),
      ]),
    );
  }
  String _time(int s) => s >= 3600 ? '${s ~/ 3600}h ${(s % 3600) ~/ 60}m' : '${s ~/ 60}m ${s % 60}s';

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    final attempted = r.correct + r.wrong;
    final acc = attempted == 0 ? 0 : (r.correct * 100 / attempted).round();
    final att = _att;
    if (att != null) {
      return TestAnalysisPage(
        x: DashCtx(widget.user, exam, [att], scopeOf(att), 'GEN'),
        a: att,
        fresh: true,
        onSolutions: (q) => Navigator.of(context).push(MaterialPageRoute(builder: (_) => SolutionsScreen(exam: exam, paper: widget.paper, progress: widget.progress, openQ: q))),
      );
    }
    if (_saving && attempted > 0) {
      return examTheme(context, exam, Container(decoration: softBg, child: Scaffold(
        backgroundColor: Colors.transparent,
        body: Center(
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            Text('${_n(r.marks)} / ${_n(r.maxMarks)}', style: baloo(40, color: fgc(exam.c1))),
            const SizedBox(height: 14),
            const SizedBox(width: 26, height: 26, child: CircularProgressIndicator(strokeWidth: 3)),
            const SizedBox(height: 12),
            Text('Preparing your analysis…', style: TextStyle(fontSize: 15, color: fgc(softMuted), fontWeight: FontWeight.w700)),
          ]),
        ),
      )));
    }
    Widget stat(String v, String l, Color c) => Expanded(
          child: Container(
            padding: const EdgeInsets.symmetric(vertical: 10),
            decoration: softCard(radius: 16, glow: c),
            child: Column(children: [
              Text(v, style: baloo(22, color: fgc(c))),
              Text(l, style: TextStyle(fontSize: 12.5, color: fgc(softMuted), fontWeight: FontWeight.w700)),
            ]),
          ),
        );
    void board() => Navigator.of(context).push(MaterialPageRoute(
          builder: (_) => LeaderboardScreen(exam: exam, base: lbBase(widget.paper.rules.mockId), title: widget.title, uid: widget.user.uid),
        ));
    return examTheme(context, exam, Container(decoration: softBg, child: Scaffold(
      backgroundColor: Colors.transparent,
      appBar: AppBar(
        backgroundColor: Colors.transparent,
        surfaceTintColor: Colors.transparent,
        scrolledUnderElevation: 0,
        actions: const [HomeButton()],
        title: Text(widget.title, maxLines: 1, overflow: TextOverflow.ellipsis, style: baloo(20)),
      ),
      body: ListView(padding: EdgeInsets.fromLTRB(14, 8, 14, 16 + MediaQuery.of(context).padding.bottom), children: [
        Container(
          padding: const EdgeInsets.all(18),
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(22),
            gradient: LinearGradient(colors: [exam.c1, Color.lerp(exam.c1, exam.c2, .55)!], begin: Alignment.topLeft, end: Alignment.bottomRight),
            boxShadow: [BoxShadow(color: exam.c1.withValues(alpha: .3), blurRadius: 18, offset: const Offset(0, 8))],
          ),
          child: Row(children: [
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                const Text('Your score', style: TextStyle(color: Color(0xEEFFFFFF), fontSize: 14, fontWeight: FontWeight.w700)),
                Text('${_n(r.marks)} / ${_n(r.maxMarks)}', style: baloo(34, color: Colors.white)),
                Text('${r.pct}% · ${_time(r.timeUsed)} used', style: const TextStyle(color: Color(0xEEFFFFFF), fontSize: 13.5, fontWeight: FontWeight.w600)),
                if (r.merit)
                  Padding(
                    padding: const EdgeInsets.only(top: 4),
                    child: Text(
                      'Computer (qualifying): ${_n(r.computerMarks!)} / ${_n(r.computerMax!)} · ${r.computerMarks! >= r.computerMax! * 0.3 ? 'Qualified' : 'Not qualified'} · not counted in the score or rank',
                      style: const TextStyle(color: Color(0xEEFFFFFF), fontSize: 12, fontWeight: FontWeight.w600),
                    ),
                  ),
              ]),
            ),
            if (r.rank != null)
              GestureDetector(onTap: board, child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(16)),
                child: Column(children: [
                  Text('#${r.rank}', style: baloo(26, color: fgc(exam.c1))),
                  Text(r.candidates == null ? 'Rank' : 'of ${r.candidates}', style: TextStyle(fontSize: 12, color: fgc(const Color(0xFF64748B)))),
                ]),
              )),
          ]),
        ),
        const SizedBox(height: 10),
        Row(children: [
          stat('${r.correct}', 'Correct', const Color(0xFF16A34A)),
          const SizedBox(width: 8),
          stat('${r.wrong}', 'Wrong', const Color(0xFFDC2626)),
          const SizedBox(width: 8),
          stat('${r.skip}', 'Skipped', const Color(0xFF64748B)),
          const SizedBox(width: 8),
          stat('$acc%', 'Accuracy', exam.c1),
        ]),
        const SizedBox(height: 10),
        Container(
          padding: const EdgeInsets.all(16),
          decoration: softCard(radius: 20),
          child: Column(children: [
            Row(children: [
              Expanded(child: Text('Subject-wise', style: baloo(17))),
              SizedBox(width: 40, child: Text('✓', textAlign: TextAlign.center, style: TextStyle(fontWeight: FontWeight.w800, color: fgc(const Color(0xFF16A34A))))),
              const SizedBox(width: 40, child: Text('✕', textAlign: TextAlign.center, style: TextStyle(fontWeight: FontWeight.w800, color: Color(0xFFDC2626)))),
              const SizedBox(width: 56, child: Text('Marks', textAlign: TextAlign.right, style: TextStyle(fontWeight: FontWeight.w800))),
            ]),
            const Divider(),
            for (final e in r.subjects.entries)
              Padding(
                padding: const EdgeInsets.symmetric(vertical: 4),
                child: Row(children: [
                  Expanded(child: Text(e.key, style: TextStyle(fontWeight: FontWeight.w700, color: fgc(softInk)))),
                  SizedBox(width: 40, child: Text('${e.value.correct}', textAlign: TextAlign.center)),
                  SizedBox(width: 40, child: Text('${e.value.wrong}', textAlign: TextAlign.center)),
                  SizedBox(width: 56, child: Text(_n(e.value.marks), textAlign: TextAlign.right, style: const TextStyle(fontWeight: FontWeight.w700))),
                ]),
              ),
          ]),
        ),
        if (_cmp != null)
          Padding(
            padding: const EdgeInsets.only(top: 10),
            child: Material(
              color: bgc(const Color(0xFFFEF3C7)),
              borderRadius: BorderRadius.circular(14),
              child: InkWell(
                borderRadius: BorderRadius.circular(14),
                onTap: () => showModalBottomSheet(
                  context: context,
                  isScrollControlled: true,
                  backgroundColor: Colors.transparent,
                  builder: (c) => SafeArea(
                    child: Padding(
                      padding: const EdgeInsets.all(10),
                      child: SingleChildScrollView(child: examTheme(c, exam, _vsTopper(exam))),
                    ),
                  ),
                ),
                child: Padding(
                  padding: EdgeInsets.symmetric(horizontal: 14, vertical: 12),
                  child: Row(children: [
                    Text('👑', style: TextStyle(fontSize: 20)),
                    SizedBox(width: 10),
                    Expanded(child: Text('You vs Topper', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF92400E))))),
                    Icon(Icons.chevron_right, color: fgc(const Color(0xFF92400E))),
                  ]),
                ),
              ),
            ),
          ),
        const SizedBox(height: 10),
        if (_saving)
          const Row(mainAxisAlignment: MainAxisAlignment.center, children: [
            SizedBox(width: 16, height: 16, child: CircularProgressIndicator(strokeWidth: 2)),
            SizedBox(width: 8),
            Text('Saving your result…'),
          ])
        else if (_failed)
          Row(mainAxisAlignment: MainAxisAlignment.center, children: [
            const Text('Result not saved.', style: TextStyle(color: Color(0xFFDC2626), fontWeight: FontWeight.w700)),
            TextButton(onPressed: _save, child: const Text('Try again')),
          ])
        else
          Text(attempted == 0 ? 'No question was answered, so this result is not saved.' : '✓ Result saved to your dashboard',
              textAlign: TextAlign.center, style: TextStyle(color: fgc(attempted == 0 ? const Color(0xFF64748B) : const Color(0xFF16A34A)), fontWeight: FontWeight.w700)),
        const SizedBox(height: 12),
        FilledButton.icon(
          onPressed: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => SolutionsScreen(exam: exam, paper: widget.paper, progress: widget.progress))),
          style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(52), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
          icon: const Icon(Icons.menu_book),
          label: const Text('View solutions', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
        ),
        const SizedBox(height: 8),
        Row(children: [
          Expanded(
            child: FilledButton.tonalIcon(
              onPressed: _saving || _failed ? null : board,
              style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(50), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
              icon: const Icon(Icons.emoji_events_outlined),
              label: const Text('Leaderboard', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800)),
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: FilledButton.tonalIcon(
              onPressed: _saving
                  ? null
                  : () => Navigator.of(context).push(MaterialPageRoute(
                        builder: (c) => examTheme(
                          c,
                          exam,
                          Container(
                            decoration: softBg,
                            child: Scaffold(
                              backgroundColor: Colors.transparent,
                              appBar: AppBar(backgroundColor: Colors.transparent, surfaceTintColor: Colors.transparent, actions: const [HomeButton()], title: Text('My dashboard', style: baloo(21))),
                              body: DashboardTab(user: widget.user, exam: exam, version: 0, onMocks: () => Navigator.of(c).pop()),
                            ),
                          ),
                        ),
                      )),
              style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(50), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
              icon: const Icon(Icons.insights),
              label: const Text('Dashboard', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800)),
            ),
          ),
        ]),
        const SizedBox(height: 8),
        OutlinedButton(
          onPressed: _saving ? null : () => Navigator.of(context).pop(true),
          style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(50), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
          child: const Text('Back to mocks', style: TextStyle(fontWeight: FontWeight.w800)),
        ),
      ]),
    )));
  }
}

// ======================================================================= solutions

class SolutionsScreen extends StatefulWidget {
  final Exam exam;
  final Paper paper;
  final Progress progress;
  final int? openQ; // question number to open first (from the test analysis page)
  /// TSSC-SOLNAV-V2: the stored question numbers in the order a saved attempt was taken (null = as the paper is loaded)
  final List<int>? takenOrder;
  const SolutionsScreen({super.key, required this.exam, required this.paper, required this.progress, this.openQ, this.takenOrder});

  @override
  State<SolutionsScreen> createState() => _SolutionsScreenState();
}

class _SolutionsScreenState extends State<SolutionsScreen> {
  int _i = 0;
  String _filter = 'all';
  bool _scrollMode = true;
  // TSSC-SOLVEAGAIN-V1: Read solutions (always the default) | Solve again
  bool _solve = false;
  late final SolveRound _round = SolveRound(widget.paper, widget.progress);
  // TSSC-SOLNAV-V1 (2026-12-27): one menu under the title holds the subject, All / Wrong / Skipped / Correct and the
  // question numbers; the question and its solution get the rest of the screen
  String _sub = ''; // subject filter, '' = all
  bool _open = false; // the menu is open
  final _pos = ItemPositionsListener.create();
  late final ValueNotifier<int> _top = ValueNotifier<int>(_i); // list view: the question at the top of the screen
  List<int> _shown = const [];
  Compare? _cmp;
  double _zoom = ExamUi.zoom; // TSSC-COMPACT-V1: A− / A+ (the same saved choice as the test screen)

  @override
  void initState() {
    super.initState();
    final q = widget.openQ;
    if (q != null) {
      for (var i = 0; i < p.questions.length; i++) {
        if (p.questions[i].qNumOr(i + 1) == q) {
          _i = i;
          _scrollMode = false;
          break;
        }
      }
    }
    _pos.itemPositions.addListener(_onPos);
    Future.wait([TopicNotes.load(), loadAllChapterNames()]).then<void>((_) {
      if (!mounted) return;
      _noteMemo.clear();
      setState(() {});
    }, onError: (_) {});
    ExamUi.load().then<void>((_) {
      if (mounted && _zoom != ExamUi.zoom) setState(() => _zoom = ExamUi.zoom);
    }).catchError((_) {});
    if (widget.paper.rev == null) {
      Compare.load(widget.paper, widget.progress).then((c) {
        if (mounted && c != null) setState(() => _cmp = c);
      });
    }
    // TSSC-REVISION-V1: which questions are saved already
    final u = FirebaseAuth.instance.currentUser;
    if (u != null && _canSave) {
      RevStore.load(u.uid).then<void>((_) {
        if (mounted) setState(() {});
      }).catchError((_) {});
    }
  }

  @override
  void dispose() {
    _pos.itemPositions.removeListener(_onPos);
    _top.dispose();
    super.dispose();
  }

  /// List view: remembers the question at the top of the screen, for the menu button and for One-question view.
  void _onPos() {
    if (!_scrollMode || _open || _solve) return;
    var k = -1;
    for (final e in _pos.itemPositions.value) {
      if (e.itemTrailingEdge > 0.02 && (k < 0 || e.index < k)) k = e.index;
    }
    if (k < 0 || k >= _shown.length) return;
    _i = _shown[k];
    if (_top.value != _i) _top.value = _i;
  }

  // ---- TSSC-REVISION-V1: Save button (mocks and previous-year papers; chapter tests are not on the revision lists)
  // TSSC-QSAVE-V1 (2026-12-12): chapter tests too (key "d~<question id>" + meta, the same as Save during practice)
  bool get _canSave => true;
  String? _savingKey;
  String _revKeyOf(int i) {
    final q = p.questions[i];
    if (widget.paper.chapter != null) return chapterSaveKey('${q.raw['id'] ?? ''}');
    final own = '${q.raw['_rk'] ?? ''}';
    return own.isNotEmpty ? own : revKey(p.rules.mockId, q.qNumOr(i + 1));
  }

  Future<void> _toggleSave(int i) async {
    final u = FirebaseAuth.instance.currentUser;
    if (u == null || _savingKey != null) return;
    final key = _revKeyOf(i);
    final on = !RevStore.isSaved(key);
    setState(() => _savingKey = key);
    final ch = widget.paper.chapter;
    final ok = await RevStore.setSaved(u.uid, key, on, meta: ch == null ? null : chapterSaveMeta(p.questions[i], ch, i + 1));
    if (!mounted) return;
    setState(() => _savingKey = null);
    final m = ScaffoldMessenger.of(context)..hideCurrentSnackBar();
    m.showSnackBar(SnackBar(
      duration: const Duration(seconds: 2),
      content: Text(!ok ? 'Could not save just now. Check your internet and try again.' : (on ? 'Saved to My Revision (Dashboard › My Revision)' : 'Removed from Saved')),
    ));
  }

  Widget _saveBtn(int i) {
    final key = _revKeyOf(i);
    final on = RevStore.isSaved(key);
    final c = widget.exam.c1;
    return Padding(
      padding: const EdgeInsets.only(left: 6),
      child: Material(
        color: bgc(on ? c : Colors.white),
        shape: StadiumBorder(side: BorderSide(color: lnc(c), width: 1.4)),
        child: InkWell(
          customBorder: const StadiumBorder(),
          onTap: _savingKey == null ? () => _toggleSave(i) : null,
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 11, vertical: 7),
            child: Row(mainAxisSize: MainAxisSize.min, children: [
              Icon(on ? Icons.bookmark : Icons.bookmark_border, size: 17, color: fgc(on ? Colors.white : c)),
              const SizedBox(width: 4),
              Text(on ? 'Saved' : 'Save', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: fgc(on ? Colors.white : c))),
            ]),
          ),
        ),
      ),
    );
  }
  /// The card's Save: the bookmark alone.
  Widget _saveIcon(int i) {
    final on = RevStore.isSaved(_revKeyOf(i));
    return InkResponse(
      radius: 20,
      onTap: _savingKey == null ? () => _toggleSave(i) : null,
      child: Padding(
        padding: const EdgeInsets.only(left: 8, top: 2, bottom: 2),
        child: Icon(on ? Icons.bookmark : Icons.bookmark_border, size: 22, color: fgc(widget.exam.c1), semanticLabel: on ? 'Saved' : 'Save'),
      ),
    );
  }

  Paper get p => widget.paper;
  Progress get pr => widget.progress;

  List<int> get _list => [
        for (final i in _ord)
          if ((_filter == 'all' || _status(i) == _filter) && (_sub.isEmpty || _subj[i] == _sub)) i
      ];

  String _status(int i) {
    final a = pr.answers[i];
    if (a == null) return 'skip';
    return a == p.questions[i].correct ? 'right' : 'wrong';
  }

  /// How many questions of the chosen subject are Wrong / Skipped / Correct.
  int _count(String f) => [for (final i in _ord) if ((_sub.isEmpty || _subj[i] == _sub) && (f == 'all' || _status(i) == f)) i].length;

  static const _col = {'right': Color(0xFF16A34A), 'wrong': Color(0xFFDC2626), 'skip': Color(0xFF94A3B8)};
  static const _label = {'right': 'Correct', 'wrong': 'Wrong', 'skip': 'Not answered'};

  // TSSC-DIFFTAG-V1: visible Easy / Moderate / Hard tag on each solution. A bare 'medium' is the uploaders'
  // filler default, not a real tag, so it shows only when the difficulty page marked it.
  static (String, Color)? _diffTag(Question q) {
    final d = q.difficulty;
    if (d.isEmpty || (d == 'medium' && '${q.raw['difficultySrc'] ?? ''}'.isEmpty)) return null;
    if (d.startsWith('eas')) return ('Easy', const Color(0xFF16A34A));
    if (d.startsWith('mod') || d.startsWith('med')) return ('Moderate', const Color(0xFFD97706));
    if (d.startsWith('hard') || d.startsWith('diff') || d.startsWith('tough')) return ('Hard', const Color(0xFFDC2626));
    return null;
  }

  Widget _diffChip((String, Color) t) => Container(
        padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 1.5),
        decoration: BoxDecoration(
          color: bgc(Color.lerp(Colors.white, t.$2, 0.10)),
          borderRadius: BorderRadius.circular(20),
          border: Border.all(color: lnc(t.$2.withValues(alpha: .45))),
        ),
        child: Text(t.$1, style: TextStyle(fontSize: 11, fontWeight: FontWeight.w800, color: fgc(t.$2))),
      );

  // TSSC-COMPACT-V1: a question keeps the number it has in the paper (and on the analysis page) when the paper's
  // own numbers are 1..n in some order (a previous-year paper shown subject by subject); otherwise its place in the list.
  late final bool _ownNums = () {
    final n = p.questions.length;
    final seen = <int>{for (var i = 0; i < n; i++) p.questions[i].qNumOr(i + 1)};
    return seen.length == n && seen.every((x) => x >= 1 && x <= n);
  }();
  /// TSSC-SOLNAV-V2: an RRB NTPC paper (Mixed or Section-wise) is numbered 1 to n in the order it was taken, the
  /// numbers the student saw in the test and sees on the analysis page: stored question number -> that number.
  late final Map<int, int>? _taken = () {
    if (!QOrder.isPaper(p.rules.mockId)) return null;
    final n = p.questions.length, t = widget.takenOrder, out = <int, int>{};
    if (t != null && t.length == n) {
      for (var k = 0; k < n; k++) {
        out[t[k]] = k + 1;
      }
    } else {
      for (var i = 0; i < n; i++) {
        out[p.questions[i].qNumOr(i + 1)] = i + 1;
      }
    }
    return out.length == n ? out : null;
  }();

  int _no(int i) => _taken != null ? (_taken![p.questions[i].qNumOr(i + 1)] ?? i + 1) : (_ownNums ? p.questions[i].qNumOr(i + 1) : i + 1);

  // ---- TSSC-TOPICNOTES-V1: the free 1-page notes of a question's chapter
  final Map<int, List<TopicNote>> _noteMemo = {};
  List<TopicNote> _notesOf(int i) {
    if (!TopicNotes.loaded) return const [];
    return _noteMemo.putIfAbsent(i, () {
      final q = p.questions[i];
      final own = '${q.raw['chapterId'] ?? ''}'.trim();
      final raw = own.isNotEmpty ? own : q.chapter.replaceAll(RegExp(r'<[^>]*>'), ' ').replaceAll('&nbsp;', ' ').replaceAll('&amp;', '&').replaceAll(RegExp(r'\s+'), ' ').trim();
      return TopicNotes.of(chapterIdFor({'paperId': p.rules.mockId}, {'q': q.qNumOr(i + 1), 's': p.rules.statKey(q)}, raw));
    });
  }

  /// TSSC-SOLNAV-V1: the questions in the paper's own order, 1 to n, whatever order the test was taken in
  /// (an RRB NTPC paper taken Mixed came out as 60, 28, 98…).
  late final List<int> _ord = List<int>.generate(p.questions.length, (i) => i)..sort((a, b) => _no(a) != _no(b) ? _no(a).compareTo(_no(b)) : a.compareTo(b));

  /// Subject of each question: its section, or (a paper shown as one mixed section) its own subject.
  late final List<String> _subj = [
    for (var i = 0; i < p.questions.length; i++)
      p.sections.length > 1 ? _section(i) : canonSubject(p.questions[i].subjectRaw),
  ];
  late final List<String> _subNames = () {
    final out = <String>[];
    for (final i in _ord) {
      if (_subj[i].isNotEmpty && !out.contains(_subj[i])) out.add(_subj[i]);
    }
    return out.length > 1 ? out : const <String>[];
  }();

  /// Easy / Moderate / Hard as on the question-by-question analysis: from how many students got it right; the
  /// question's own tag when there are no statistics.
  (String, Color)? _levelTag(int i) {
    final c = _cmp;
    if (c == null || i >= c.items.length) return _diffTag(p.questions[i]);
    final own = c.answeredOf(c.items[i]) == 0 ? _diffTag(p.questions[i]) : null; // nobody has answered it yet: its own tag
    if (own != null) return own;
    final pc = c.pcOf(c.items[i]);
    return pc >= 70 ? ('Easy', const Color(0xFF16A34A)) : (pc >= 40 ? ('Moderate', const Color(0xFFD97706)) : ('Hard', const Color(0xFFDC2626)));
  }

  void _setZoom(int d) {
    const steps = [0.85, 1.0, 1.15, 1.3, 1.5];
    var k = steps.indexOf(_zoom);
    if (k < 0) k = 1;
    k = (k + d).clamp(0, steps.length - 1).toInt();
    setState(() => _zoom = steps[k]);
    ExamUi.setZoom(_zoom);
  }

  void _textSize() {
    showModalBottomSheet<void>(
      context: context,
      backgroundColor: bgc(Colors.white),
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
      builder: (c) => StatefulBuilder(
        builder: (c, setS) => SafeArea(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(18, 16, 18, 14),
            child: Row(children: [
              Expanded(child: Text('Text size · ${(_zoom * 100).round()}%', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF1E293B))))),
              OutlinedButton(
                onPressed: () {
                  _setZoom(-1);
                  setS(() {});
                },
                child: const Text('A−', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800)),
              ),
              const SizedBox(width: 10),
              OutlinedButton(
                onPressed: () {
                  _setZoom(1);
                  setS(() {});
                },
                child: const Text('A+', style: TextStyle(fontSize: 19, fontWeight: FontWeight.w800)),
              ),
            ]),
          ),
        ),
      ),
    );
  }

  String _section(int i) {
    for (final s in p.sections) {
      if (i >= s.from && i <= s.to) return s.label;
    }
    return '';
  }

  static const _fName = {'all': 'All', 'wrong': 'Wrong', 'skip': 'Skipped', 'right': 'Correct'};

  /// The menu button under the title bar: "Q60 of 100".
  Widget _navButton(Exam exam, List<int> list) => ValueListenableBuilder<int>(
        valueListenable: _top,
        builder: (_, t, __) {
          final cur = list.isEmpty ? -1 : (_scrollMode ? (list.contains(t) ? t : list.first) : _i);
          final f = [if (_sub.isNotEmpty) _sub, if (_filter != 'all') _fName[_filter]!];
          final label = cur < 0 ? 'Questions' : (f.isEmpty ? 'Q${_no(cur)} of ${p.questions.length}' : 'Q${_no(cur)} · ${f.join(', ')}');
          final fg = _open ? Colors.white : exam.c1;
          return Align(
            alignment: Alignment.centerLeft,
            child: Material(
              color: bgc(_open ? exam.c1 : Colors.white),
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10), side: BorderSide(color: lnc(exam.c1), width: 1.4)),
              clipBehavior: Clip.antiAlias,
              child: InkWell(
                onTap: () => setState(() => _open = !_open),
                child: Padding(
                  padding: const EdgeInsets.fromLTRB(12, 6, 5, 6),
                  child: Row(mainAxisSize: MainAxisSize.min, children: [
                    Flexible(child: Text(label, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: fgc(fg)))),
                    Icon(_open ? Icons.keyboard_arrow_up_rounded : Icons.keyboard_arrow_down_rounded, size: 22, color: fgc(fg)),
                  ]),
                ),
              ),
            ),
          );
        },
      );

  /// The open menu: subject, Wrong / Skipped / Correct, and every question number in the paper's order.
  Widget _navPanel(Exam exam, List<int> list, MediaQueryData mq, double side) {
    Widget head(String t) => Padding(
          padding: const EdgeInsets.only(bottom: 6),
          child: Text(t, style: TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF64748B)))),
        );
    Widget pick(String label, bool on, VoidCallback tap) => ChoiceChip(
          label: Text(label),
          selected: on,
          onSelected: (_) => setState(tap),
          visualDensity: VisualDensity.compact,
          labelStyle: const TextStyle(fontSize: 13.5, fontWeight: FontWeight.w700),
        );
    final cur = list.isEmpty ? -1 : (list.contains(_i) ? _i : list.first);
    return ListView(padding: EdgeInsets.fromLTRB(side, 4, side, 16 + mq.padding.bottom), children: [
      Container(
        padding: const EdgeInsets.fromLTRB(14, 12, 14, 14),
        decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(16), boxShadow: const [BoxShadow(color: Color(0x14000000), blurRadius: 12, offset: Offset(0, 4))]),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          if (_subNames.isNotEmpty) ...[
            head('Subject'),
            Wrap(spacing: 6, runSpacing: 2, children: [
              pick('All', _sub.isEmpty, () => _sub = ''),
              for (final n in _subNames) pick(n, _sub == n, () => _sub = n),
            ]),
            const SizedBox(height: 10),
          ],
          head('Show'),
          Wrap(spacing: 6, runSpacing: 2, children: [
            for (final k in const ['all', 'wrong', 'skip', 'right']) pick('${_fName[k]} ${_count(k)}', _filter == k, () => _filter = k),
          ]),
          const SizedBox(height: 10),
          head(_taken != null ? 'Questions, numbered as in your test' : (_ownNums ? 'Questions, in the paper\'s own order' : 'Questions')),
          if (list.isEmpty)
            Padding(padding: const EdgeInsets.all(16), child: Text('No questions here.', style: TextStyle(color: fgc(const Color(0xFF64748B)), fontWeight: FontWeight.w600)))
          else
            GridView.builder(
              shrinkWrap: true,
              physics: const NeverScrollableScrollPhysics(),
              padding: EdgeInsets.zero,
              gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(maxCrossAxisExtent: 46, mainAxisSpacing: 5, crossAxisSpacing: 5, childAspectRatio: 1.08),
              itemCount: list.length,
              itemBuilder: (_, k) {
                final i = list[k];
                return InkWell(
                  borderRadius: BorderRadius.circular(8),
                  onTap: () {
                    setState(() {
                      _i = i;
                      _open = false;
                    });
                    _top.value = i;
                  },
                  child: Container(
                    alignment: Alignment.center,
                    decoration: BoxDecoration(color: bgc(_col[_status(i)]), borderRadius: BorderRadius.circular(8), border: i == cur ? Border.all(color: fgc(const Color(0xFF0F172A)), width: 2.5) : null),
                    child: Text('${_no(i)}', style: const TextStyle(color: Colors.white, fontSize: 13.5, fontWeight: FontWeight.w800)),
                  ),
                );
              },
            ),
        ]),
      ),
    ]);
  }

  Widget _panel(String title, IconData icon, Color c, String html, [String img = '', Widget? action]) => Container(
        margin: const EdgeInsets.only(top: 8),
        padding: const EdgeInsets.fromLTRB(10, 8, 10, 8),
        decoration: BoxDecoration(
          color: bgc(Color.lerp(Colors.white, c, 0.06)),
          borderRadius: BorderRadius.circular(10),
          border: Border(left: BorderSide(color: lnc(c), width: 3)),
        ),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(children: [Icon(icon, size: 16, color: fgc(c)), const SizedBox(width: 5), Text(title, style: TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: fgc(c)))]),
          const SizedBox(height: 4),
          if (html.isNotEmpty) SolutionBody(html, size: 14.5),
          if (img.isNotEmpty) Figure(img),
          if (action != null) Align(alignment: Alignment.centerRight, child: action),
        ]),
      );

  Widget _notesButton(List<TopicNote> notes) => Padding(
        padding: const EdgeInsets.only(top: 4),
        child: FilledButton.icon(
          onPressed: () => TopicNotes.open(context, widget.exam, notes),
          style: FilledButton.styleFrom(backgroundColor: bgc(const Color(0xFF7C3AED)), foregroundColor: Colors.white, minimumSize: const Size(0, 34), padding: const EdgeInsets.symmetric(horizontal: 12), tapTargetSize: MaterialTapTargetSize.shrinkWrap, visualDensity: VisualDensity.compact, shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10))),
          icon: const Icon(Icons.menu_book_outlined, size: 16),
          label: const Text('1-page notes ›', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w800)),
        ),
      );

  Color _optBg(String k, Question q, String? a) => k == q.correct ? const Color(0xFFDCFCE7) : (k == a ? const Color(0xFFFEE2E2) : Colors.white);
  Color _optBorder(String k, Question q, String? a) => k == q.correct ? const Color(0xFF16A34A) : (k == a ? const Color(0xFFDC2626) : const Color(0xFFE2E8F0));

  Widget _mark(String k, Question q, String? a) => k == q.correct
      ? Icon(Icons.check_circle, color: fgc(const Color(0xFF16A34A)), size: 18)
      : (k == a ? const Icon(Icons.cancel, color: Color(0xFFDC2626), size: 18) : const SizedBox(width: 18));

  Widget _options(Question q, String? a) {
    final imageOnly = q.keys.every((k) => stripFigRef(q.option(k)).isEmpty && q.optionImage(k).isNotEmpty);
    if (imageOnly) {
      Widget tile(String k) => Expanded(
            child: Container(
              padding: const EdgeInsets.fromLTRB(6, 6, 6, 4),
              decoration: BoxDecoration(color: bgc(_optBg(k, q, a)), borderRadius: BorderRadius.circular(10), border: Border.all(color: lnc(_optBorder(k, q, a)), width: k == q.correct || k == a ? 1.6 : 1)),
              child: Column(children: [
                Row(children: [Text(k, style: const TextStyle(fontWeight: FontWeight.w800)), const Spacer(), _mark(k, q, a)]),
                SizedBox(height: 104, child: Center(child: Figure(q.optionImage(k), maxHeight: 96))),
              ]),
            ),
          );
      return Column(children: [
        for (var i = 0; i < q.keys.length; i += 2)
          Padding(
            padding: const EdgeInsets.only(bottom: 6),
            child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              tile(q.keys[i]),
              const SizedBox(width: 6),
              if (i + 1 < q.keys.length) tile(q.keys[i + 1]) else const Expanded(child: SizedBox()),
            ]),
          ),
      ]);
    }
    return Column(children: [
      for (final k in q.keys)
        Container(
          margin: const EdgeInsets.only(bottom: 6),
          padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 7),
          decoration: BoxDecoration(color: bgc(_optBg(k, q, a)), borderRadius: BorderRadius.circular(10), border: Border.all(color: lnc(_optBorder(k, q, a)), width: k == q.correct || k == a ? 1.6 : 1)),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            SizedBox(width: 22, child: Text(k, style: const TextStyle(fontWeight: FontWeight.w800))),
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                if (stripFigRef(q.option(k)).isNotEmpty) Rich(contentHtml(stripFigRef(q.option(k))), size: 14.5),
                if (q.optionImage(k).isNotEmpty) Figure(q.optionImage(k), maxHeight: 100),
              ]),
            ),
            _mark(k, q, a),
          ]),
        ),
    ]);
  }

  /// Solution, quick trick, concept and the report link of a question.
  List<Widget> _solution(int i) {
    final q = p.questions[i];
    return [
      if (q.explanation.isNotEmpty || q.solutionImage.isNotEmpty) _panel('Solution', Icons.lightbulb_outline, const Color(0xFF2563EB), q.explanation, q.solutionImage),
      if (q.trick.isNotEmpty) _panel('Quick trick', Icons.bolt, const Color(0xFFD97706), q.trick),
      if (q.concept.isNotEmpty || _notesOf(i).isNotEmpty)
        _panel('Concept', Icons.psychology_outlined, const Color(0xFF7C3AED), q.concept, '', _notesOf(i).isEmpty ? null : _notesButton(_notesOf(i))),
      ReportLink('Report a problem in the solution', () => showReport(context, exam: widget.exam, paper: p, index: i, target: 'solution')),
    ];
  }

  /// "From …", "Asked in …" lines of a question, for Solve again.
  List<Widget> _origin(int i) {
    final raw = p.questions[i].raw;
    return [
      for (final t in [
        if ('${raw['_from'] ?? ''}'.isNotEmpty) '📌 From ${raw['_from']} · Q${raw['_fromQ']}',
        if ('${raw['_month'] ?? ''}'.isNotEmpty) '🗓 ${raw['_month']}',
        if ('${raw['_src'] ?? ''}'.isNotEmpty) '📌 Asked in ${raw['_src']}${raw['_srcQ'] != null ? ' · Q${raw['_srcQ']}' : ''}',
      ])
        Padding(
          padding: const EdgeInsets.only(top: 6),
          child: Text(t, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(widget.exam.c1))),
        ),
    ];
  }

  Widget _card(int i) {
    final q = p.questions[i];
    final a = pr.answers[i];
    final st = _status(i);
    final secs = (pr.qMs[i] ?? 0) ~/ 1000;
    return Container(
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.fromLTRB(12, 7, 12, 12),
      decoration: BoxDecoration(
        color: bgc(Colors.white),
        borderRadius: BorderRadius.circular(14),
        border: Border(left: BorderSide(color: lnc(_col[st]!), width: 4)),
        boxShadow: const [BoxShadow(color: Color(0x0F000000), blurRadius: 6, offset: Offset(0, 2))],
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Text('Q${_no(i)}', style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w900)),
          const SizedBox(width: 6),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 2),
            decoration: BoxDecoration(color: bgc(_col[st]), borderRadius: BorderRadius.circular(6)),
            child: Text(_label[st]!, style: const TextStyle(color: Colors.white, fontSize: 11, fontWeight: FontWeight.w800)),
          ),
          // TSSC-SOLNAV-V2: level and subject sit on the right, by Save
          const Spacer(),
          if (_levelTag(i) != null) ...[_diffChip(_levelTag(i)!), const SizedBox(width: 6)],
          Flexible(flex: 0, child: ConstrainedBox(constraints: const BoxConstraints(maxWidth: 130), child: Text(_subj[i].isNotEmpty ? _subj[i] : _section(i), maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 12, color: fgc(const Color(0xFF64748B)))))),
          if (secs > 0 && _cmp == null) const SizedBox(width: 8),
          // the time taken is in the You vs Topper box; the clock shows only when there is no such box
          if (secs > 0 && _cmp == null) Text('⏱ ${secs ~/ 60}:${(secs % 60).toString().padLeft(2, '0')}', style: TextStyle(fontSize: 12, color: fgc(const Color(0xFF64748B)))),
          if (_canSave && _revKeyOf(i) != 'd~') _saveIcon(i),
        ]),
        if ('${q.raw['_from'] ?? ''}'.isNotEmpty)
          Padding(
            padding: const EdgeInsets.only(top: 6),
            child: Text('📌 From ${q.raw['_from']} · Q${q.raw['_fromQ']}', style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(widget.exam.c1))),
          ),
        // TSSC-CMP-INLINE-V1: You vs Topper is shown in full for every question (compact), no tap needed
        if (_cmp != null) CompareStrip(_cmp!.row(i), compact: true),
        if ('${q.raw['_month'] ?? ''}'.isNotEmpty)
          Padding(
            padding: const EdgeInsets.only(top: 6),
            child: Text('🗓 ${q.raw['_month']}', style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(widget.exam.c1))),
          ),
        if ('${q.raw['_src'] ?? ''}'.isNotEmpty)
          Padding(
            padding: const EdgeInsets.only(top: 6),
            child: Text('📌 Asked in ${q.raw['_src']}${q.raw['_srcQ'] != null ? ' · Q${q.raw['_srcQ']}' : ''}',
                style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(widget.exam.c1))),
          ),
        const SizedBox(height: 6),
        Rich(questionHtml(q.text), size: 15.5),
        if (q.imageUrl.isNotEmpty) Figure(q.imageUrl),
        const SizedBox(height: 6),
        _options(q, a),
        ..._solution(i),
      ]),
    );
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    final list = _list;
    if (list.isNotEmpty && !list.contains(_i)) _i = list.first;
    final pos = list.indexOf(_i);
    final mq = MediaQuery.of(context);
    // a tablet or an unfolded phone: the questions keep a readable width in the middle
    final side = mq.size.width > 860 ? (mq.size.width - 820) / 2 : 10.0;
    _shown = list;
    final at = pos < 0 ? 0 : pos;
    return examTheme(context, exam, PopScope(
      canPop: !_open,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop && _open) setState(() => _open = false);
      },
      child: Scaffold(
      backgroundColor: bgc(const Color(0xFFEEF2FF)),
      appBar: AppBar(
        titleSpacing: 0,
        toolbarHeight: 48,
        title: _solve ? Text('Solve again', style: TextStyle(fontWeight: FontWeight.w800, color: fgc(exam.ink))) : _navButton(exam, list),
        // TSSC-COMPACT-V1: Solve again, Scroll / One and the text size are small buttons here, so the question
        // and its solution get the screen
        actions: [
          if (_round.all.isNotEmpty)
            IconButton(
              tooltip: _solve ? 'Read solutions' : 'Solve again',
              visualDensity: VisualDensity.compact,
              onPressed: () => setState(() {
                _solve = !_solve;
                _open = false;
              }),
              icon: Icon(_solve ? Icons.menu_book_rounded : Icons.edit_note_rounded),
            ),
          if (!_solve)
            IconButton(
              tooltip: _scrollMode ? 'One question at a time' : 'All questions in a list',
              visualDensity: VisualDensity.compact,
              onPressed: () => setState(() {
                _scrollMode = !_scrollMode;
                _open = false;
                _top.value = _i;
              }),
              icon: Icon(_scrollMode ? Icons.crop_square_rounded : Icons.view_agenda_outlined),
            ),
          IconButton(tooltip: 'Text size', visualDensity: VisualDensity.compact, onPressed: _textSize, icon: const Icon(Icons.text_fields_rounded)),
          const HomeButton(),
        ],
      ),
      body: _open && !_solve
          ? _navPanel(exam, list, mq, side)
          : MediaQuery(
        data: mq.copyWith(textScaler: TextScaler.linear(mq.textScaler.scale(16) / 16 * _zoom)),
        child: Column(children: [
        if (_solve)
          Expanded(
            child: SolveAgainView(
              exam: exam,
              round: _round,
              tag: (i) => _levelTag(i) == null ? null : _diffChip(_levelTag(i)!),
              origin: _origin,
              solution: _solution,
              saveButton: (i) => _canSave && _revKeyOf(i) != 'd~' ? _saveBtn(i) : null,
              onRead: () => setState(() => _solve = false),
            ),
          )
        else ...[
          Expanded(
            child: list.isEmpty
                ? Center(child: Padding(padding: const EdgeInsets.all(30), child: Text('No questions here. Open the menu on top to change the filter.', textAlign: TextAlign.center, style: TextStyle(color: fgc(const Color(0xFF64748B)), fontWeight: FontWeight.w600))))
                : _scrollMode
                    ? ScrollablePositionedList.builder(
                        key: ValueKey('scroll_${_filter}_$_sub'),
                        itemPositionsListener: _pos,
                        initialScrollIndex: at,
                        padding: EdgeInsets.fromLTRB(side, 2, side, 16 + mq.padding.bottom),
                        itemCount: list.length,
                        minCacheExtent: 600,
                        itemBuilder: (_, k) => _card(list[k]),
                      )
                    : ListView(key: ValueKey('one_$_i'), padding: EdgeInsets.fromLTRB(side, 2, side, 10), children: [_card(_i)]),
          ),
          // TSSC-SOLNAV-V2: Previous / Next keep their small size, in the bottom-left and bottom-right corners
          if (!_scrollMode && list.isNotEmpty)
            SafeArea(
              top: false,
              child: Padding(
                padding: const EdgeInsets.fromLTRB(10, 3, 10, 5),
                child: Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
                  OutlinedButton(
                    onPressed: pos > 0 ? () => setState(() => _i = list[pos - 1]) : null,
                    style: OutlinedButton.styleFrom(minimumSize: const Size(104, 34), padding: const EdgeInsets.symmetric(horizontal: 12), tapTargetSize: MaterialTapTargetSize.shrinkWrap, visualDensity: VisualDensity.compact, shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10))),
                    child: const Text('‹ Previous', style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w800)),
                  ),
                  Padding(padding: const EdgeInsets.symmetric(horizontal: 14), child: Text('${pos + 1}/${list.length}', style: const TextStyle(fontSize: 13.5, fontWeight: FontWeight.w800))),
                  FilledButton(
                    onPressed: pos >= 0 && pos < list.length - 1 ? () => setState(() => _i = list[pos + 1]) : null,
                    style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size(104, 34), padding: const EdgeInsets.symmetric(horizontal: 12), tapTargetSize: MaterialTapTargetSize.shrinkWrap, visualDensity: VisualDensity.compact, shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10))),
                    child: const Text('Next ›', style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w800)),
                  ),
                ]),
              ),
            ),
        ],
      ]),
      ),
    )));
  }
}


/// Open the solutions of a saved attempt (from the dashboard).
/// TSSC-CWSOL-APP-V1 (2026-12-12): a chapter test / chapter-wise PYQ / Top Questions attempt can be reopened with its
/// solutions, like a mock. Needs the test number (and the level for a chapter test) — older attempts without them stay closed.
bool canOpenChapterSolutions(Map<String, dynamic> a) {
  final t = a['type'];
  if (t != 'chapterwise' && t != 'pyq-chapter') return false;
  if (a['answers'] is! List || (a['answers'] as List).isEmpty) return false;
  if (s0(a['chapterId'] ?? a['chapter']).isEmpty) return false;
  int n(Object? v) => int.tryParse(s0(v)) ?? 0;
  if (n(a['testNum']) < 1) return false;
  return t == 'pyq-chapter' || n(a['level']) >= 1;
}

Future<Paper> _loadChapterAttemptPaper(Map<String, dynamic> a) async {
  final cid = s0(a['chapterId'] ?? a['chapter']);
  final tn = int.tryParse(s0(a['testNum'])) ?? 1;
  final lang = a['language'] == 'hi' ? 'hi' : 'en';
  final subject = s0(a['subject']);
  var name = s0(a['chapterName']).isNotEmpty ? s0(a['chapterName']) : s0(a['examName']);
  name = name.replaceAll(RegExp(r'\s*\((PYQ|Top Questions)\)\s*$'), '').trim();
  if (a['type'] != 'pyq-chapter') {
    final lv = int.tryParse(s0(a['level'])) ?? 1;
    return loadChapterTest(chapterId: cid, chapterName: name.isEmpty ? 'Chapter test' : name, subject: subject, level: lv, testNum: tn, lang: lang, up: upOfAttempt(a));
  }
  final top = a['tier'] == 'top' || a['src'] == 'top';
  // TSSC-UPCH-APP-V1: a course's own chapter-wise PYQs (tier "upp" / "upsi") live in pyq-chapters/<tier>/
  final t0 = s0(a['tier']);
  final folder = !top && t0.isNotEmpty && t0 != 'all' && RegExp(r'^[a-z0-9]+$').hasMatch(t0) ? t0 : '';
  final base = top ? 'https://trickyssc.com/top-questions/' : 'https://trickyssc.com/pyq-chapters/';
  final r = await http.get(Uri.parse('$base${folder.isEmpty ? 'all' : folder}/${Uri.encodeComponent(cid)}.json?t=${DateTime.now().millisecondsSinceEpoch ~/ 600000}'));
  if (r.statusCode != 200) throw 'http';
  final j = jsonDecode(utf8.decode(r.bodyBytes)) as Map;
  List<PyqRef>? refs;
  for (final x in (j['sets'] as List? ?? const [])) {
    if (x is Map && (x['n'] as num?)?.toInt() == tn) {
      refs = [for (final q in (x['qs'] as List? ?? const [])) PyqRef('${q['en'] ?? ''}', '${q['hi'] ?? ''}', '${q['p'] ?? ''}', (q['q'] as num? ?? 0).toInt())];
      break;
    }
  }
  if (refs == null || refs.isEmpty) throw 'This test is not available just now.';
  return loadChapterPyqTest(chapterId: cid, chapterName: name.isEmpty ? 'Chapter PYQ' : name, subject: subject, testNum: tn, refs: refs, lang: lang, top: top, folder: folder);
}

Future<void> openAttemptSolutions(BuildContext context, Exam exam, Map<String, dynamic> a, {int? openQ}) async {
  final chapter = a['type'] == 'chapterwise' || a['type'] == 'pyq-chapter';
  final full = '${a['mockId'] ?? ''}'.isNotEmpty ? '${a['mockId']}' : '${a['paperId'] ?? ''}';
  // one subject section of a paper / mock is saved as <id>__<subject>
  final cut = full.indexOf('__');
  final mockId = cut > 0 ? full.substring(0, cut) : full;
  final subject = cut > 0 ? full.substring(cut + 2) : (s0(a['subjectKey']).isNotEmpty && s0(a['testKind']).isNotEmpty ? s0(a['subjectKey']) : '');
  final lang = mockId.endsWith('_hi') ? 'hi' : 'en';
  final pd = '${a['partD'] ?? ''}';
  final nav = Navigator.of(context);
  final msg = ScaffoldMessenger.of(context);
  showDialog(context: context, barrierDismissible: false, builder: (_) => const Center(child: CircularProgressIndicator()));
  try {
    final p = chapter
        ? await _loadChapterAttemptPaper(a)
        : await loadPaper(mockId, lang, partD: pd.isEmpty || subject.isNotEmpty ? null : pd, title: subject.isEmpty ? '${a['examName'] ?? ''}' : '', subject: subject.isEmpty ? null : subject,
            mixed: subject.isEmpty && QOrder.isPaper(mockId) ? await QOrder.last(mockId) : null); // TSSC-QORDER-V1
    useOldVersions(p.questions, a); // TSSC-QVERSIONS-V1: questions as they were in this attempt
    final pr = Progress();
    final byQ = <String, Map>{};
    for (final x in (a['answers'] as List? ?? const [])) {
      if (x is Map) byQ['${x['q']}'] = x;
    }
    for (var i = 0; i < p.questions.length; i++) {
      final x = byQ['${p.questions[i].qNumOr(i + 1)}'];
      if (x == null) continue;
      final ans = '${x['a'] ?? ''}';
      if (ans.isNotEmpty) pr.answers[i] = ans;
      final t = (x['t'] as num? ?? 0).toInt();
      if (t > 0) pr.qMs[i] = t * 1000;
    }
    nav.pop();
    final taken = <int>[
      for (final x in (a['answers'] as List? ?? const []))
        if (x is Map && x['q'] is num) (x['q'] as num).toInt()
    ];
    nav.push(MaterialPageRoute(builder: (_) => SolutionsScreen(exam: exam, paper: p, progress: pr, openQ: openQ, takenOrder: taken)));
  } catch (_) {
    nav.pop();
    msg.showSnackBar(const SnackBar(content: Text('Could not open the solutions. Check your internet and try again.')));
  }
}

String s0(Object? v) => v == null ? '' : '$v';

/// TSSC-QVERSIONS-V1 (2026-12-01): when a live mock is reworked, the uploader keeps each replaced question in its
/// `versions` list (text, options, key, solution, replacedMs). Reopening an older attempt puts back the version that
/// was live when it was submitted, so the student's saved answer sits on the question he actually saw.
const _qvFields = ['text', 'options', 'option_A', 'option_B', 'option_C', 'option_D', 'correct', 'explanation', 'trick', 'concept', 'imageUrl', 'optionImages', 'solutionImage', 'shortTrick', 'difficulty', 'chapter'];
const _qvClear = {'imageUrl': '', 'solutionImage': '', 'shortTrick': ''};

int useOldVersions(List<Question> qs, Map<String, dynamic> a) {
  final ms = attemptMs(a);
  if (ms <= 0) return 0;
  var n = 0;
  for (final q in qs) {
    final vs = q.raw['versions'];
    if (vs is! List) continue;
    Map? best;
    for (final v in vs) {
      if (v is! Map) continue;
      final r = (v['replacedMs'] as num? ?? 0).toInt();
      if (r > ms && (best == null || r < (best['replacedMs'] as num? ?? 0).toInt())) best = v;
    }
    if (best == null) continue;
    for (final k in _qvFields) {
      final x = best[k];
      if (x != null) {
        q.raw[k] = x is Map ? Map<String, dynamic>.from(x) : x;
      } else if (_qvClear.containsKey(k)) {
        q.raw[k] = _qvClear[k];
      } else if (k == 'optionImages') {
        q.raw[k] = <String, dynamic>{};
      }
    }
    n++;
  }
  return n;
}
