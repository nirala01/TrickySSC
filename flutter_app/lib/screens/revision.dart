// TSSC-REVISION-V1 — My Revision (Dashboard › My revision): Wrong, Skipped and Saved questions of one exam,
// "Practice as mock" and the result of that practice. The data rules are in lib/revision.dart.
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../ui/dark.dart';

import '../data.dart';
import '../revision.dart';
import '../test/engine.dart';
import '../test/result_screen.dart';
import '../test/test_screen.dart';
import '../ui/nav.dart';
import '../ui/soft.dart';
import '../ui/soft_list.dart';
import 'dash/logic.dart';

const _tabName = {'w': 'Wrong', 'k': 'Skipped', 's': 'Saved'};

String _mins(int secs) {
  final m = (secs / 60).ceil();
  return '$m min';
}

Future<T?> _busy<T>(BuildContext context, Future<T> Function() work) async {
  final nav = Navigator.of(context);
  showDialog(context: context, barrierDismissible: false, builder: (_) => const Center(child: CircularProgressIndicator()));
  try {
    return await work();
  } finally {
    nav.pop();
  }
}

/// Set by the practice result when the student taps "Retry the ones left": the setup page starts again with these.
List<String>? _retryKeys;

class RevisionPage extends StatefulWidget {
  final User user;
  final Exam exam;
  final List<Att> attempts; // every attempt of the chosen exam, newest first
  final String tier; // tier1 / tier2 / paper2 / paper3
  final String label; // "SSC CGL Tier 1"
  const RevisionPage({super.key, required this.user, required this.exam, required this.attempts, required this.tier, required this.label});

  @override
  State<RevisionPage> createState() => _RevisionPageState();
}

class _RevisionPageState extends State<RevisionPage> {
  RevState? _st;
  bool _failed = false;
  String _tab = 'w';
  String _subj = ''; // '' = all subjects
  String _chap = ''; // '' = all chapters
  int _show = 10;
  final _text = <String, Question>{}; // questions read so far, for the rows on screen
  final _asked = <String>{};

  @override
  void initState() {
    super.initState();
    RevStore.tick.addListener(_changed);
    loadPyqChapterMap().then((_) => _changed(), onError: (_) {});
    _load();
  }

  @override
  void dispose() {
    RevStore.tick.removeListener(_changed);
    super.dispose();
  }

  void _changed() {
    if (mounted) setState(() {});
  }

  Future<void> _load({bool fresh = false}) async {
    setState(() => _failed = false);
    try {
      final st = await RevStore.load(widget.user.uid, fresh: fresh);
      if (mounted) setState(() => _st = st);
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  RevData get _data => buildRev(widget.attempts, _st!, '${widget.exam.id}|${widget.tier}');

  List<RevItem> _filtered(List<RevItem> l) => [
        for (final i in l)
          if ((_subj.isEmpty || i.subject == _subj) && (_chap.isEmpty || i.chapter == _chap)) i
      ];

  /// Reads the questions of the rows that are on screen (ten at a time).
  void _need(List<RevItem> rows) {
    final miss = [for (final i in rows) if (!_text.containsKey(i.key) && !_asked.contains(i.key)) i];
    if (miss.isEmpty) return;
    _asked.addAll(miss.map((i) => i.key));
    loadRevQuestions(miss).then((got) {
      if (mounted) setState(() => _text.addAll(got));
    }, onError: (_) {});
  }

  Future<void> _openSolution(RevItem i) async {
    final nav = Navigator.of(context);
    final msg = ScaffoldMessenger.of(context);
    try {
      final p = await _busy(context, () => buildRevPaper(widget.exam, widget.tier, [i], 0, widget.label, 1));
      if (p == null) return;
      final pr = Progress();
      if (i.answer.isNotEmpty) pr.answers[0] = i.answer;
      nav.push(MaterialPageRoute(builder: (_) => SolutionsScreen(exam: widget.exam, paper: p, progress: pr)));
    } catch (e) {
      msg.showSnackBar(SnackBar(content: Text(e is String ? e : 'Could not open this question. Check your internet and try again.')));
    }
  }

  Future<void> _toggle(RevItem i) async {
    final on = !RevStore.isSaved(i.key);
    final ok = await RevStore.setSaved(widget.user.uid, i.key, on);
    if (!mounted) return;
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(duration: const Duration(seconds: 2), content: Text(!ok ? 'Could not save just now. Check your internet and try again.' : (on ? 'Saved' : 'Removed from Saved'))));
  }

  void _pickChapter(List<String> chapters, Map<String, int> count) {
    showModalBottomSheet(
      context: context,
      backgroundColor: bgc(Colors.white),
      isScrollControlled: true,
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
      builder: (c) => SafeArea(
        child: ConstrainedBox(
          constraints: BoxConstraints(maxHeight: MediaQuery.of(c).size.height * .7),
          child: ListView(shrinkWrap: true, padding: const EdgeInsets.fromLTRB(8, 14, 8, 8), children: [
            Padding(padding: const EdgeInsets.fromLTRB(12, 0, 12, 8), child: Text('Chapter', style: baloo(19))),
            for (final ch in ['', ...chapters])
              ListTile(
                dense: true,
                title: Text(ch.isEmpty ? 'All chapters' : ch, style: TextStyle(fontWeight: FontWeight.w800, color: fgc(ch == _chap ? widget.exam.c1 : softInk))),
                trailing: Text(ch.isEmpty ? '' : '${count[ch]}', style: TextStyle(fontWeight: FontWeight.w700, color: fgc(softMuted))),
                onTap: () {
                  Navigator.pop(c);
                  setState(() {
                    _chap = ch;
                    _show = 10;
                  });
                },
              ),
          ]),
        ),
      ),
    );
  }

  Future<void> _practice(RevData d) async {
    await Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => RevSetupPage(user: widget.user, exam: widget.exam, tier: widget.tier, label: widget.label, data: d, subject: _subj, chapter: _chap, tab: _tab),
    ));
    if (mounted) setState(() {});
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    Widget body;
    if (_failed) {
      body = Center(
        child: Column(mainAxisSize: MainAxisSize.min, children: [
          const Text('Could not load My Revision.'),
          TextButton(onPressed: () => _load(fresh: true), child: const Text('Try again')),
        ]),
      );
    } else if (_st == null) {
      body = const Center(child: CircularProgressIndicator());
    } else {
      final d = _data;
      final inTab = d.of(_tab);
      final subjects = [for (final sj in revSubjects) if (inTab.any((i) => i.subject == sj)) sj];
      if (_subj.isNotEmpty && !subjects.contains(_subj)) _subj = '';
      final bySubj = [for (final i in inTab) if (_subj.isEmpty || i.subject == _subj) i];
      final chCount = <String, int>{};
      for (final i in bySubj) {
        if (i.chapter.isNotEmpty) chCount[i.chapter] = (chCount[i.chapter] ?? 0) + 1;
      }
      final chapters = chCount.keys.toList()..sort((a, b) => chCount[b]!.compareTo(chCount[a]!));
      if (_chap.isNotEmpty && !chCount.containsKey(_chap)) _chap = '';
      final list = _filtered(inTab);
      final rows = list.take(_show).toList();
      _need(rows);
      final pool = {for (final i in [..._filtered(d.wrong), ..._filtered(d.skipped), ..._filtered(d.saved)]) i.key}.length;

      Widget tab(String k, int n) => Expanded(
            child: Material(
              color: bgc(_tab == k ? exam.c1 : Colors.transparent),
              borderRadius: BorderRadius.circular(12),
              child: InkWell(
                borderRadius: BorderRadius.circular(12),
                onTap: () => setState(() {
                  _tab = k;
                  _show = 10;
                }),
                child: Padding(
                  padding: const EdgeInsets.symmetric(vertical: 7),
                  child: Column(children: [
                    Text('$n', style: baloo(18, color: fgc(_tab == k ? Colors.white : softInk))),
                    Text(_tabName[k]!, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(_tab == k ? Colors.white : softMuted))),
                  ]),
                ),
              ),
            ),
          );

      Widget row(RevItem i) {
        final q = _text[i.key];
        final saved = RevStore.isSaved(i.key);
        var t = q == null ? (_asked.contains(i.key) ? 'Loading…' : '') : plainText(q.text);
        if (q != null && t.isEmpty) t = 'Figure-based question';
        return Padding(
          padding: const EdgeInsets.only(bottom: 8),
          child: Material(
            color: Colors.transparent,
            child: Ink(
              decoration: softCard(radius: 16),
              child: InkWell(
                borderRadius: BorderRadius.circular(16),
                onTap: () => _openSolution(i),
                child: Padding(
                  padding: const EdgeInsets.fromLTRB(12, 10, 2, 10),
                  child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Expanded(
                      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Text(t, maxLines: 3, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 14.5, height: 1.35, fontWeight: FontWeight.w600, color: fgc(softInk))),
                        const SizedBox(height: 4),
                        Text('${i.chapter.isEmpty ? i.subject : i.chapter} · ${i.test} · Q${i.q}', maxLines: 2, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 12, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                      ]),
                    ),
                    IconButton(
                      tooltip: saved ? 'Remove from Saved' : 'Save this question',
                      onPressed: () => _toggle(i),
                      icon: Icon(saved ? Icons.bookmark : Icons.bookmark_border, color: fgc(saved ? exam.c1 : softMuted)),
                    ),
                  ]),
                ),
              ),
            ),
          ),
        );
      }

      body = Column(children: [
        Padding(
          padding: const EdgeInsets.fromLTRB(14, 12, 14, 0),
          child: Column(children: [
            Container(
              padding: const EdgeInsets.all(5),
              decoration: softCard(radius: 16),
              child: Row(children: [tab('w', d.wrong.length), tab('k', d.skipped.length), tab('s', d.saved.length)]),
            ),
            if (subjects.length > 1) ...[
              const SizedBox(height: 10),
              SizedBox(
                height: 44,
                child: ListView(scrollDirection: Axis.horizontal, clipBehavior: Clip.none, children: [
                  SoftChip('All ${inTab.length}', _subj.isEmpty, exam.c1, () => setState(() {
                        _subj = '';
                        _chap = '';
                        _show = 10;
                      })),
                  for (final sj in subjects)
                    SoftChip('$sj ${inTab.where((i) => i.subject == sj).length}', _subj == sj, exam.c1, () => setState(() {
                          _subj = sj;
                          _chap = '';
                          _show = 10;
                        })),
                ]),
              ),
            ],
            if (chapters.length > 1) ...[
              const SizedBox(height: 10),
              Material(
                color: Colors.transparent,
                child: Ink(
                  decoration: softCard(radius: 14),
                  child: InkWell(
                    borderRadius: BorderRadius.circular(14),
                    onTap: () => _pickChapter(chapters, chCount),
                    child: Padding(
                      padding: const EdgeInsets.fromLTRB(14, 11, 10, 11),
                      child: Row(children: [
                        Expanded(child: Text(_chap.isEmpty ? 'All ${_subj.isEmpty ? '' : '$_subj '}chapters' : _chap, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 14.5, fontWeight: FontWeight.w800, color: fgc(softInk)))),
                        Icon(Icons.expand_more_rounded, color: fgc(exam.c1)),
                      ]),
                    ),
                  ),
                ),
              ),
            ],
          ]),
        ),
        Expanded(
          child: RefreshIndicator(
            onRefresh: () => _load(fresh: true),
            child: ListView(physics: const AlwaysScrollableScrollPhysics(), padding: const EdgeInsets.fromLTRB(14, 10, 14, 10), children: [
              if (list.isEmpty)
                Padding(
                  padding: const EdgeInsets.fromLTRB(10, 36, 10, 0),
                  child: Column(children: [
                    Icon(_tab == 's' ? Icons.bookmark_border : Icons.task_alt, size: 52, color: fgc(exam.c1)),
                    const SizedBox(height: 10),
                    Text(_tab == 's' ? 'No saved questions yet' : 'Nothing to revise here', textAlign: TextAlign.center, style: baloo(20)),
                    const SizedBox(height: 6),
                    Text(
                      _tab == 's'
                          ? 'Open the solutions of any mock or previous-year paper and tap Save on a question. It will be kept here.'
                          : 'Questions you get wrong or skip in mocks and previous-year papers are listed here by themselves.',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 14.5, color: fgc(softMuted), fontWeight: FontWeight.w600),
                    ),
                  ]),
                ),
              for (final i in rows) row(i),
              if (list.length > rows.length)
                Center(child: TextButton(onPressed: () => setState(() => _show += 10), child: Text('Show more (${list.length - rows.length} left)', style: TextStyle(fontWeight: FontWeight.w800, color: fgc(exam.c1))))),
              if (rows.isNotEmpty) Padding(padding: EdgeInsets.only(top: 4), child: Text('Tap a question to open its solution', textAlign: TextAlign.center, style: TextStyle(fontSize: 12.5, color: fgc(softMuted), fontWeight: FontWeight.w600))),
            ]),
          ),
        ),
        if (pool > 0)
          SafeArea(
            top: false,
            child: Padding(
              padding: const EdgeInsets.fromLTRB(14, 4, 14, 12),
              child: FilledButton.icon(
                onPressed: () => _practice(d),
                style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(54), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16))),
                icon: const Icon(Icons.timer_outlined),
                label: Text('Practice as a mock', style: baloo(17, color: Colors.white)),
              ),
            ),
          ),
      ]);
    }
    return examTheme(
      context,
      exam,
      Container(
        decoration: softBg,
        child: Scaffold(backgroundColor: Colors.transparent, appBar: softAppBar('My Revision', sub: widget.label), body: body),
      ),
    );
  }
}

// ---------------------------------------------------------------- practice as mock: what to take

class RevSetupPage extends StatefulWidget {
  final User user;
  final Exam exam;
  final String tier, label, subject, chapter, tab;
  final RevData data;
  const RevSetupPage({super.key, required this.user, required this.exam, required this.tier, required this.label, required this.data, required this.subject, required this.chapter, required this.tab});

  @override
  State<RevSetupPage> createState() => _RevSetupPageState();
}

class _RevSetupPageState extends State<RevSetupPage> {
  late final Set<String> _from; // lists ticked: w, k, s
  int _count = 25; // 0 = all
  String _timer = 'pace'; // pace / relaxed / none

  @override
  void initState() {
    super.initState();
    _from = {widget.tab};
    if (widget.tab != 's' && _of('w').isNotEmpty && _of('k').isNotEmpty) _from.addAll(['w', 'k']);
  }

  List<RevItem> _of(String tab) => [
        for (final i in widget.data.of(tab))
          if ((widget.subject.isEmpty || i.subject == widget.subject) && (widget.chapter.isEmpty || i.chapter == widget.chapter)) i
      ];

  /// The questions of the ticked lists, oldest mistakes first, each once.
  List<RevItem> get _pool {
    final seen = <String>{};
    final out = <RevItem>[
      for (final t in const ['w', 'k', 's'])
        if (_from.contains(t))
          for (final i in _of(t))
            if (seen.add(i.key)) i
    ];
    out.sort((a, b) => a.ts.compareTo(b.ts));
    return out;
  }

  int _secs(List<RevItem> items) {
    final pace = revPaceSeconds(widget.exam, widget.tier, items);
    return _timer == 'none' ? 0 : (_timer == 'relaxed' ? (pace * 5 / 3).round() : pace);
  }

  String get _scope => '${widget.label}${widget.subject.isEmpty ? '' : ' · ${widget.subject}'}${widget.chapter.isEmpty ? '' : ' · ${widget.chapter}'}';

  Future<void> _start(List<RevItem> items, int pool) async {
    final nav = Navigator.of(context);
    final msg = ScaffoldMessenger.of(context);
    var run = items;
    var runPool = pool;
    while (true) {
      Paper? p;
      try {
        final secs = _secs(run);
        p = await _busy(context, () => buildRevPaper(widget.exam, widget.tier, run, secs, _scope, runPool));
      } catch (e) {
        msg.showSnackBar(SnackBar(content: Text(e is String ? e : 'Could not start the practice. Check your internet and try again.')));
        return;
      }
      if (p == null || !mounted) return;
      final Paper paper = p;
      final pr = Progress()
        ..remaining = [paper.unitSecs(0)]
        ..untimed = _timer == 'none';
      await clearProgress(widget.user.uid, paper.rules.mockId, '');
      _retryKeys = null;
      await nav.push(MaterialPageRoute(builder: (_) => TestScreen(user: widget.user, exam: widget.exam, paper: paper, progress: pr, lang: 'en', title: paper.title)));
      await clearProgress(widget.user.uid, paper.rules.mockId, '');
      final again = _retryKeys;
      _retryKeys = null;
      if (again == null || again.isEmpty || !mounted) break;
      run = [for (final i in run) if (again.contains(i.key)) i];
      runPool = run.length;
      if (run.isEmpty) break;
    }
    if (mounted) nav.pop();
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    final pool = _pool;
    final n = _count == 0 || _count > pool.length ? pool.length : _count;
    final take = pool.take(n).toList();
    final rules = Rules.revision(exam, widget.tier);
    final pace = revPaceSeconds(exam, widget.tier, take);

    Widget card(String title, List<Widget> children) => Container(
          margin: const EdgeInsets.only(bottom: 12),
          padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
          decoration: softCard(radius: 18),
          child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [Text(title, style: baloo(16)), const SizedBox(height: 6), ...children]),
        );

    Widget pick(String text, String sub, bool on, VoidCallback tap) => Expanded(
          child: Padding(
            padding: const EdgeInsets.only(right: 8),
            child: Material(
              color: bgc(on ? exam.c1 : Colors.white),
              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12), side: BorderSide(color: lnc(on ? exam.c1 : const Color(0xFFC7D2FE)))),
              child: InkWell(
                borderRadius: BorderRadius.circular(12),
                onTap: tap,
                child: Padding(
                  padding: const EdgeInsets.symmetric(vertical: 9, horizontal: 4),
                  child: Column(mainAxisSize: MainAxisSize.min, children: [
                    Text(text, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 14, fontWeight: FontWeight.w800, color: fgc(on ? Colors.white : softInk))),
                    if (sub.isNotEmpty) Text(sub, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w600, color: fgc(on ? Colors.white : softMuted))),
                  ]),
                ),
              ),
            ),
          ),
        );

    return examTheme(
      context,
      exam,
      Container(
        decoration: softBg,
        child: Scaffold(
          backgroundColor: Colors.transparent,
          appBar: softAppBar('Practice as mock', sub: _scope),
          body: Column(children: [
            Expanded(
              child: ListView(padding: const EdgeInsets.fromLTRB(14, 12, 14, 8), children: [
                card('Take questions from', [
                  for (final t in const ['w', 'k', 's'])
                    CheckboxListTile(
                      dense: true,
                      contentPadding: EdgeInsets.zero,
                      controlAffinity: ListTileControlAffinity.leading,
                      activeColor: exam.c1,
                      value: _from.contains(t),
                      onChanged: _of(t).isEmpty ? null : (v) => setState(() => v == true ? _from.add(t) : _from.remove(t)),
                      title: Text(_tabName[t]!, style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: fgc(softInk))),
                      secondary: Text('${_of(t).length} question${_of(t).length == 1 ? '' : 's'}', style: TextStyle(fontSize: 13.5, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                    ),
                ]),
                card('Number of questions', [
                  Row(children: [
                    for (final c in const [10, 25, 40])
                      if (pool.length > c) pick('$c', '', _count == c, () => setState(() => _count = c)),
                    pick('All ${pool.length}', '', _count == 0 || _count >= pool.length, () => setState(() => _count = 0)),
                  ]),
                  const SizedBox(height: 6),
                  Text('Questions are mixed from the lists you ticked, oldest mistakes first.', style: TextStyle(fontSize: 12.5, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                ]),
                card('Timer', [
                  Row(children: [
                    pick('Exam pace', _mins(pace), _timer == 'pace', () => setState(() => _timer = 'pace')),
                    pick('Relaxed', _mins((pace * 5 / 3).round()), _timer == 'relaxed', () => setState(() => _timer = 'relaxed')),
                    pick('No timer', 'Open', _timer == 'none', () => setState(() => _timer = 'none')),
                  ]),
                  const SizedBox(height: 6),
                  Text('Exam pace gives each question the time it gets in the real exam.', style: TextStyle(fontSize: 12.5, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                ]),
                Container(
                  padding: const EdgeInsets.fromLTRB(12, 10, 12, 10),
                  decoration: BoxDecoration(color: bgc(const Color(0xFFFEF3C7)), borderRadius: BorderRadius.circular(14), border: Border.all(color: const Color(0xFFD97706))),
                  child: Text('Marking as in the exam: ${rules.markingLine()}. This practice does not change your rank or dashboard scores.',
                      style: TextStyle(fontSize: 13.5, height: 1.4, color: fgc(const Color(0xFF78350F)), fontWeight: FontWeight.w700)),
                ),
              ]),
            ),
            SafeArea(
              top: false,
              child: Padding(
                padding: const EdgeInsets.fromLTRB(14, 4, 14, 12),
                child: FilledButton(
                  onPressed: take.isEmpty ? null : () => _start(take, pool.length),
                  style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(54), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16))),
                  child: Text(take.isEmpty ? 'Tick at least one list' : 'Start · ${take.length} question${take.length == 1 ? '' : 's'}${_timer == 'none' ? '' : ' · ${_mins(_secs(take))}'}', style: baloo(17, color: Colors.white)),
                ),
              ),
            ),
          ]),
        ),
      ),
    );
  }
}

// ---------------------------------------------------------------- practice as mock: the result

class RevResultScreen extends StatefulWidget {
  final User user;
  final Exam exam;
  final Paper paper;
  final Progress progress;
  final Result result;
  const RevResultScreen({super.key, required this.user, required this.exam, required this.paper, required this.progress, required this.result});

  @override
  State<RevResultScreen> createState() => _RevResultScreenState();
}

class _RevResultScreenState extends State<RevResultScreen> {
  bool? _cleared; // null: being written · false: could not be written
  late final List<String> _right, _left;

  @override
  void initState() {
    super.initState();
    final p = widget.paper, pr = widget.progress;
    _right = [];
    _left = [];
    for (var i = 0; i < p.questions.length; i++) {
      final key = '${p.questions[i].raw['_rk'] ?? ''}';
      if (key.isEmpty) continue;
      (pr.answers[i] == p.questions[i].correct ? _right : _left).add(key);
    }
    _write();
  }

  Future<void> _write() async {
    if (_cleared != null) setState(() => _cleared = null);
    final ok = await RevStore.clear(widget.user.uid, _right);
    if (mounted) setState(() => _cleared = ok);
  }

  String _n(double v) => v == v.roundToDouble() ? '${v.round()}' : v.toStringAsFixed(v * 10 == (v * 10).roundToDouble() ? 1 : 2);

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam, r = widget.result, p = widget.paper, pr = widget.progress;
    final used = r.timeUsed;
    final total = pr.untimed ? 0 : p.unitSecs(0);
    String t(int s) => '${s ~/ 60} m ${s % 60} s';
    final pool = p.rev?.pool ?? p.questions.length;
    final leftAll = (pool - _right.length).clamp(0, pool);

    Widget box(String v, String l, Color bg, Color fg) => Expanded(
          child: Container(
            margin: const EdgeInsets.only(right: 8),
            padding: const EdgeInsets.fromLTRB(10, 8, 10, 8),
            decoration: BoxDecoration(color: bgc(bg), borderRadius: BorderRadius.circular(12)),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text(v, style: baloo(20, color: fgc(fg))), Text(l, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(fg)))]),
          ),
        );

    Widget line(IconData icon, Color c, String bold, String rest) => Padding(
          padding: const EdgeInsets.only(top: 10),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Icon(icon, size: 22, color: fgc(c)),
            const SizedBox(width: 10),
            Expanded(
              child: Text.rich(TextSpan(children: [TextSpan(text: '$bold ', style: const TextStyle(fontWeight: FontWeight.w800)), TextSpan(text: rest)]), style: TextStyle(fontSize: 14.5, height: 1.4, color: fgc(softInk))),
            ),
          ]),
        );

    return examTheme(
      context,
      exam,
      Container(
        decoration: softBg,
        child: Scaffold(
          backgroundColor: Colors.transparent,
          appBar: softAppBar('Practice result', sub: p.rev?.label),
          body: Column(children: [
            Expanded(
              child: ListView(padding: const EdgeInsets.fromLTRB(14, 12, 14, 8), children: [
                Container(
                  padding: const EdgeInsets.all(16),
                  decoration: softCard(radius: 20),
                  child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                    Row(crossAxisAlignment: CrossAxisAlignment.end, children: [
                      Text(_n(r.marks), style: baloo(44, color: fgc(exam.c1), height: 1)),
                      const SizedBox(width: 8),
                      Padding(padding: const EdgeInsets.only(bottom: 4), child: Text('out of ${_n(r.maxMarks)}', style: TextStyle(fontSize: 16, color: fgc(softMuted), fontWeight: FontWeight.w700))),
                      const Spacer(),
                      Padding(padding: const EdgeInsets.only(bottom: 4), child: Text(total > 0 ? '${t(used)} of ${total ~/ 60} m' : t(used), style: TextStyle(fontSize: 13.5, color: fgc(softMuted), fontWeight: FontWeight.w700))),
                    ]),
                    const SizedBox(height: 12),
                    Row(children: [
                      box('${r.correct}', 'Correct', const Color(0xFFD1FAE5), const Color(0xFF064E3B)),
                      box('${r.wrong}', 'Wrong', const Color(0xFFFEE2E2), const Color(0xFF7F1D1D)),
                      box('${r.skip}', 'Skipped', const Color(0xFFE0E7FF), softInk),
                    ]),
                  ]),
                ),
                const SizedBox(height: 12),
                Container(
                  padding: const EdgeInsets.fromLTRB(16, 14, 16, 16),
                  decoration: softCard(radius: 20),
                  child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                    Text('What changed in My Revision', style: baloo(16.5)),
                    if (_cleared == false)
                      Padding(
                        padding: const EdgeInsets.only(top: 10),
                        child: Row(children: [
                          Expanded(child: Text('Your lists could not be updated. Check your internet.', style: TextStyle(fontSize: 14, color: fgc(const Color(0xFFB91C1C)), fontWeight: FontWeight.w700))),
                          TextButton(onPressed: _write, child: const Text('Try again')),
                        ]),
                      )
                    else ...[
                      line(Icons.check_circle, const Color(0xFF047857), '${_right.length} question${_right.length == 1 ? '' : 's'} cleared.',
                          _right.isEmpty ? 'A question leaves your Wrong and Skipped lists when you get it right here.' : 'You got ${_right.length == 1 ? 'it' : 'them'} right this time, so ${_right.length == 1 ? 'it is' : 'they are'} removed from your Wrong and Skipped lists.'),
                      if (_left.isNotEmpty) line(Icons.replay, const Color(0xFFB45309), '${_left.length} question${_left.length == 1 ? '' : 's'} stay${_left.length == 1 ? 's' : ''}.', 'The ones you got wrong or skipped remain for your next revision.'),
                      line(Icons.bookmark, exam.c1, 'Saved questions never leave by themselves.', 'They go only when you un-save them.'),
                    ],
                  ]),
                ),
                const SizedBox(height: 12),
                Container(
                  padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
                  decoration: softCard(radius: 20),
                  child: Row(children: [
                    Expanded(
                      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Text('Left to revise', style: TextStyle(fontSize: 12.5, color: fgc(softMuted), fontWeight: FontWeight.w700)),
                        Text('$leftAll of $pool', style: baloo(20)),
                      ]),
                    ),
                    Expanded(
                      flex: 2,
                      child: ClipRRect(
                        borderRadius: BorderRadius.circular(999),
                        child: LinearProgressIndicator(value: pool == 0 ? 0 : (pool - leftAll) / pool, minHeight: 10, backgroundColor: bgc(const Color(0xFFE0E7FF)), color: exam.c1),
                      ),
                    ),
                  ]),
                ),
              ]),
            ),
            SafeArea(
              top: false,
              child: Padding(
                padding: const EdgeInsets.fromLTRB(14, 4, 14, 12),
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  FilledButton(
                    onPressed: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => SolutionsScreen(exam: exam, paper: p, progress: pr))),
                    style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(52), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16))),
                    child: Text('View solutions', style: baloo(17, color: Colors.white)),
                  ),
                  const SizedBox(height: 8),
                  Row(children: [
                    if (_left.isNotEmpty) ...[
                      Expanded(
                        child: OutlinedButton(
                          onPressed: () {
                            _retryKeys = List.of(_left);
                            Navigator.of(context).pop();
                          },
                          style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(48), side: BorderSide(color: lnc(exam.c1), width: 1.5), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
                          child: Text('Retry the ${_left.length} left', style: TextStyle(fontWeight: FontWeight.w800, color: fgc(exam.c1))),
                        ),
                      ),
                      const SizedBox(width: 8),
                    ],
                    Expanded(
                      child: OutlinedButton(
                        onPressed: () => Navigator.of(context).pop(),
                        style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(48), side: BorderSide(color: lnc(exam.c1), width: 1.5), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
                        child: Text('My Revision', style: TextStyle(fontWeight: FontWeight.w800, color: fgc(exam.c1))),
                      ),
                    ),
                  ]),
                ]),
              ),
            ),
          ]),
        ),
      ),
    );
  }
}
