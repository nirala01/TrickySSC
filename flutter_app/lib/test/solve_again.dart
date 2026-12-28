// TSSC-SOLVEAGAIN-V1 (2026-12-22): "Read solutions | Solve again" on the Solutions screen (website: tssc-solve-again.js).
//
// A student asked for it: reading a solution straight away does not make you think. "Solve again" shows the question
// clean, as in the test, and opens the answer and the solution only after the student has tried it (or taps View
// solution). It starts with the wrong and skipped questions of the attempt; "All" takes the whole paper.
// Read solutions stays the default. Nothing is written to Firebase: marks, rank, analysis and My Revision do not
// change. The progress is kept on this phone only (last 12 attempts).
// V2 (2026-12-28, a student's report: it worked only once, the answers of the last round came back): every time
// Solve again is opened all questions are clean. A half-done round comes back only with "Continue your last round",
// which goes away with the first answer of the new round. "Try this question again" cleans one question.
import 'dart:async';
import 'dart:convert';

import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:wakelock_plus/wakelock_plus.dart';

import '../data.dart';
import '../ui/dark.dart';
import 'engine.dart';
import 'render.dart';

/// What the student did with one question this time: r = ok (right) | no (wrong) | seen (opened the solution).
class SolveMark {
  final String pick, r;
  final int secs;
  const SolveMark(this.pick, this.r, this.secs);
}

/// The solve-again round of one attempt. Kept by the Solutions screen; [load] starts it clean every time the
/// student opens Solve again.
class SolveRound {
  static const _store = 'tsscSolveAgain';
  final Paper paper;
  final Progress progress;
  final Map<int, SolveMark> marks = {};
  final Map<int, String> picks = {};
  final Map<int, int> secs = {};
  late final List<int> all; // questions with an answer key
  late final List<int> todo; // the wrong and skipped ones
  bool wholePaper = false;
  bool summary = false;
  int current = -1;
  bool ready = false;
  Map<int, SolveMark>? last; // the round left half-done, offered as "Continue your last round"
  bool lastWhole = false;

  SolveRound(this.paper, this.progress) {
    final qs = paper.questions;
    all = [for (var i = 0; i < qs.length; i++) if (qs[i].keys.contains(qs[i].correct)) i];
    todo = [for (final i in all) if (progress.answers[i] != qs[i].correct) i];
    wholePaper = todo.isEmpty;
  }

  List<int> get list => wholePaper ? all : todo;
  int count(String r) => list.where((i) => marks[i]?.r == r).length;
  int get left => list.where((i) => !marks.containsKey(i)).length;

  /// This attempt: the paper, its questions and the answers given in the test.
  String _makeId() {
    var h = 2166136261;
    final s = [
      for (var i = 0; i < paper.questions.length; i++) '${paper.questions[i].raw['id'] ?? paper.questions[i].qNumOr(i + 1)}${progress.answers[i] ?? ''}',
    ].join(',');
    for (final c in s.codeUnits) {
      h = ((h ^ c) * 16777619) & 0xFFFFFFFF;
    }
    return '${paper.chapter?.lbKey ?? paper.rules.mockId}|${h.toRadixString(36)}';
  }

  late final String _id = _makeId();

  static Map<String, dynamic> _read(SharedPreferences sp) {
    try {
      final o = jsonDecode(sp.getString(_store) ?? '{}');
      return o is Map<String, dynamic> ? o : {};
    } catch (_) {
      return {};
    }
  }

  /// A clean start, every time Solve again is opened.
  Future<void> load() async {
    ready = false;
    marks.clear();
    picks.clear();
    secs.clear();
    last = null;
    summary = false;
    current = -1;
    wholePaper = todo.isEmpty;
    try {
      final o = _read(await SharedPreferences.getInstance())[_id];
      final r = o is Map ? o['r'] : null;
      if (r is Map) {
        final keep = <int, SolveMark>{};
        r.forEach((k, v) {
          final i = int.tryParse('$k');
          if (i != null && v is Map && all.contains(i) && const ['ok', 'no', 'seen'].contains(v['r'])) {
            keep[i] = SolveMark('${v['p'] ?? ''}', '${v['r']}', v['s'] is num ? (v['s'] as num).toInt() : 0);
          }
        });
        lastWhole = todo.isEmpty || (o is Map && o['set'] == 'all');
        final l = lastWhole ? all : todo;
        final done = l.where(keep.containsKey).length;
        if (done > 0 && done < l.length) last = keep;
      }
    } catch (_) {}
    ready = true;
  }

  int get lastTotal => (lastWhole ? all : todo).length;
  int get lastDone => (lastWhole ? all : todo).where((i) => last?.containsKey(i) ?? false).length;

  void continueLast() {
    final k = last;
    if (k == null) return;
    marks
      ..clear()
      ..addAll(k);
    picks.clear();
    secs.clear();
    wholePaper = lastWhole;
    last = null;
    openNext();
  }

  Future<void> save() async {
    try {
      final sp = await SharedPreferences.getInstance();
      final o = _read(sp);
      if (marks.isEmpty) {
        o.remove(_id);
      } else {
        o[_id] = {
          'at': DateTime.now().millisecondsSinceEpoch,
          'set': wholePaper ? 'all' : 'todo',
          'r': {
            for (final e in marks.entries) '${e.key}': {'p': e.value.pick, 'r': e.value.r, 's': e.value.secs},
          },
        };
      }
      int at(String k) {
        final v = o[k];
        final t = v is Map ? v['at'] : null;
        return t is num ? t.toInt() : 0;
      }

      final ks = o.keys.toList()..sort((a, b) => at(b).compareTo(at(a)));
      for (final k in ks.skip(12)) {
        o.remove(k);
      }
      await sp.setString(_store, jsonEncode(o));
    } catch (_) {}
  }

  /// Opens the first question that is not done yet, or the summary when all are.
  void openNext() {
    final l = list.where((i) => !marks.containsKey(i)).toList();
    summary = l.isEmpty;
    if (l.isNotEmpty) current = l.first;
  }

  void forget(List<int> which) {
    for (final i in which) {
      marks.remove(i);
      picks.remove(i);
      secs.remove(i);
    }
    save();
    openNext();
  }
}

/// The two-way switch on top of the Solutions screen.
class SolveSwitch extends StatelessWidget {
  final Exam exam;
  final bool solve;
  final ValueChanged<bool> onChanged;
  const SolveSwitch({super.key, required this.exam, required this.solve, required this.onChanged});

  @override
  Widget build(BuildContext context) {
    Widget half(String label, bool v) {
      final on = solve == v;
      return Expanded(
        child: Semantics(
          button: true,
          selected: on,
          child: Material(
            color: on ? bgc(exam.c1) : Colors.transparent,
            borderRadius: BorderRadius.circular(10),
            child: InkWell(
              borderRadius: BorderRadius.circular(10),
              onTap: on ? null : () => onChanged(v),
              child: SizedBox(
                height: 42,
                child: Center(child: Text(label, style: TextStyle(fontSize: 14.5, fontWeight: FontWeight.w800, color: on ? Colors.white : fgc(const Color(0xFF475569))))),
              ),
            ),
          ),
        ),
      );
    }

    return Container(
      margin: const EdgeInsets.fromLTRB(10, 6, 10, 4),
      padding: const EdgeInsets.all(4),
      decoration: BoxDecoration(color: bgc(const Color(0xFFE2E8F5)), borderRadius: BorderRadius.circular(13)),
      child: Row(children: [half('Read solutions', false), const SizedBox(width: 4), half('Solve again', true)]),
    );
  }
}

class SolveAgainView extends StatefulWidget {
  final Exam exam;
  final SolveRound round;
  final Widget? Function(int i) tag; // Easy / Moderate / Hard
  final List<Widget> Function(int i) origin; // "Asked in …" lines
  final List<Widget> Function(int i) solution; // solution, trick, concept, report link
  final Widget? Function(int i) saveButton;
  final VoidCallback onRead;
  const SolveAgainView({
    super.key,
    required this.exam,
    required this.round,
    required this.tag,
    required this.origin,
    required this.solution,
    required this.saveButton,
    required this.onRead,
  });

  @override
  State<SolveAgainView> createState() => _SolveAgainViewState();
}

class _SolveAgainViewState extends State<SolveAgainView> {
  static const _green = Color(0xFF15803D), _red = Color(0xFFDC2626), _grey = Color(0xFF64748B), _blue = Color(0xFF2563EB);
  static const _firstNote = 'Your first answer';
  Timer? _tick;
  final _clock = ValueNotifier<int>(0);
  int _emptySec = -1; // a section with nothing to solve was tapped

  SolveRound get r => widget.round;
  Paper get p => r.paper;

  @override
  void initState() {
    super.initState();
    WakelockPlus.enable().catchError((_) {}); // TSSC-AWAKE-V1: screen stays on while solving again
    r.load().then((_) {
      if (!mounted) return;
      setState(r.openNext);
      _start();
    });
    _tick = Timer.periodic(const Duration(seconds: 1), (_) {
      if (!mounted || !r.ready || r.summary || _emptySec >= 0 || r.current < 0 || r.marks.containsKey(r.current)) return;
      final life = WidgetsBinding.instance.lifecycleState;
      if (life != null && life != AppLifecycleState.resumed) return;
      if (ModalRoute.of(context)?.isCurrent == false) return; // a figure or a dialog is open on top
      final s = (r.secs[r.current] ?? 0) + 1;
      r.secs[r.current] = s;
      _clock.value = s;
    });
  }

  void _start() => _clock.value = r.secs[r.current] ?? 0;

  @override
  void dispose() {
    _tick?.cancel();
    WakelockPlus.disable().catchError((_) {}); // TSSC-AWAKE-V1
    _clock.dispose();
    super.dispose();
  }

  void _show(int i) {
    setState(() {
      r.summary = false;
      r.current = i;
      _emptySec = -1;
    });
    _start();
  }

  void _showSummary() => setState(() {
        r.summary = true;
        _emptySec = -1;
      });

  void _step(int d) {
    final l = r.list;
    if (_emptySec >= 0) {
      final s = p.sections[_emptySec];
      final n = l.where((i) => d > 0 ? i > s.to : i < s.from).toList();
      if (n.isEmpty) {
        _showSummary();
      } else {
        _show(d > 0 ? n.first : n.last);
      }
      return;
    }
    final k = l.indexOf(r.current) + d;
    if (k >= l.length) {
      _showSummary();
    } else if (k >= 0) {
      _show(l[k]);
    }
  }

  void _setAll(bool all) {
    r.wholePaper = all;
    final l = r.list;
    if (l.isEmpty) return;
    _show(l.firstWhere((i) => !r.marks.containsKey(i), orElse: () => l.first));
  }

  void _openSection(int s) {
    final sec = p.sections[s];
    final l = r.list.where((i) => i >= sec.from && i <= sec.to).toList();
    if (l.isEmpty) {
      setState(() => _emptySec = s);
      return;
    }
    _show(l.firstWhere((i) => !r.marks.containsKey(i), orElse: () => l.first));
  }

  void _pick(String k) {
    final i = r.current;
    if (r.marks.containsKey(i)) return;
    setState(() {
      if (r.picks[i] == k) {
        r.picks.remove(i);
      } else {
        r.picks[i] = k;
      }
    });
  }

  void _finish(bool check) {
    final i = r.current;
    final pick = r.picks[i] ?? '';
    if (r.marks.containsKey(i) || (check && pick.isEmpty)) return;
    final s = r.secs[i] ?? 0;
    setState(() {
      r.last = null;
      r.marks[i] = check ? SolveMark(pick, pick == p.questions[i].correct ? 'ok' : 'no', s) : SolveMark('', 'seen', s);
    });
    r.save();
  }

  void _tryAgain(int i) {
    r.marks.remove(i);
    r.picks.remove(i);
    r.secs.remove(i);
    r.save();
    _show(i);
  }

  int _secOf(int i) {
    for (var s = 0; s < p.sections.length; s++) {
      if (i >= p.sections[s].from && i <= p.sections[s].to) return s;
    }
    return 0;
  }

  static String _t(int s) => s < 60 ? '$s s' : '${s ~/ 60} m ${s % 60} s';

  Widget _pill(String text, Color c) => Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
        decoration: BoxDecoration(color: bgc(Color.lerp(Colors.white, c, .12)), borderRadius: BorderRadius.circular(20)),
        child: Text(text, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w800, color: fgc(c))),
      );

  Widget _big(String label, VoidCallback? onTap, {bool line = false}) {
    final c1 = widget.exam.c1;
    final shape = RoundedRectangleBorder(borderRadius: BorderRadius.circular(12));
    final text = Text(label, style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w800));
    return Padding(
      padding: const EdgeInsets.only(top: 10),
      child: line
          ? OutlinedButton(
              onPressed: onTap,
              style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(48), foregroundColor: fgc(c1), side: BorderSide(color: lnc(c1), width: 1.5), shape: shape),
              child: text,
            )
          : FilledButton(
              onPressed: onTap,
              style: FilledButton.styleFrom(
                backgroundColor: bgc(c1),
                foregroundColor: Colors.white,
                disabledBackgroundColor: bgc(const Color(0xFFE2E8F0)),
                disabledForegroundColor: fgc(_grey),
                minimumSize: const Size.fromHeight(48),
                shape: shape,
              ),
              child: text,
            ),
    );
  }

  // ---- options: plain until checked. Colour (null = plain) and the small note under the option.
  (Color?, String) _state(String k, Question q, SolveMark? m, String? old) {
    if (m == null) return (r.picks[r.current] == k ? _blue : null, '');
    if (k == q.correct) return (_green, m.r == 'ok' ? '✓ You, now' : '✓ Correct');
    if (m.r == 'no' && k == m.pick) return (_red, k == old ? '✕ You, both times' : '✕ You, now');
    if (k == old) return (null, _firstNote);
    return (null, '');
  }

  Widget _box(String k, Question q, SolveMark? m, String? old, Widget child) {
    final (c, note) = _state(k, q, m, old);
    final plainLine = note == _firstNote ? const Color(0xFFF87171) : const Color(0xFFE2E8F0);
    return Semantics(
      button: m == null,
      selected: m == null && c != null,
      child: Material(
        color: bgc(c != null ? Color.lerp(Colors.white, c, .09) : const Color(0xFFF9FAFB)),
        borderRadius: BorderRadius.circular(11),
        child: InkWell(
          borderRadius: BorderRadius.circular(11),
          onTap: m == null ? () => _pick(k) : null,
          child: Container(
            constraints: const BoxConstraints(minHeight: 46),
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 9),
            decoration: BoxDecoration(borderRadius: BorderRadius.circular(11), border: Border.all(color: lnc(c ?? plainLine), width: c != null ? 1.7 : 1.2)),
            child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Container(
                  width: 25,
                  height: 25,
                  alignment: Alignment.center,
                  decoration: BoxDecoration(color: c ?? bgc(Colors.white), borderRadius: BorderRadius.circular(7), border: Border.all(color: c ?? lnc(const Color(0xFFE2E8F0)))),
                  child: Text(k, style: TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: c != null ? Colors.white : fgc(const Color(0xFF475569)))),
                ),
                const SizedBox(width: 10),
                Expanded(child: child),
              ]),
              if (note.isNotEmpty)
                Text(note, textAlign: TextAlign.right, style: TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: fgc(k == q.correct ? _green : _red))),
            ]),
          ),
        ),
      ),
    );
  }

  Widget _options(Question q, SolveMark? m, String? old) {
    final keys = q.keys;
    final imageOnly = keys.every((k) => stripFigRef(q.option(k)).isEmpty && q.optionImage(k).isNotEmpty);
    if (imageOnly) {
      Widget tile(String k) => Expanded(
            child: _box(k, q, m, old, SizedBox(height: 104, child: Center(child: Figure(q.optionImage(k), maxHeight: 96, tapZoom: false)))),
          );
      return Column(children: [
        for (var i = 0; i < keys.length; i += 2)
          Padding(
            padding: const EdgeInsets.only(bottom: 8),
            child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              tile(keys[i]),
              const SizedBox(width: 8),
              if (i + 1 < keys.length) tile(keys[i + 1]) else const Expanded(child: SizedBox()),
            ]),
          ),
      ]);
    }
    return Column(children: [
      for (final k in keys)
        Padding(
          padding: const EdgeInsets.only(bottom: 8),
          child: _box(
            k,
            q,
            m,
            old,
            Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              if (stripFigRef(q.option(k)).isNotEmpty) Rich(contentHtml(stripFigRef(q.option(k))), size: 15),
              if (q.optionImage(k).isNotEmpty) Figure(q.optionImage(k), maxHeight: 100, tapZoom: false),
            ]),
          ),
        ),
    ]);
  }

  Widget _verdict(int i, Question q, SolveMark m, String? old) {
    final c = m.r == 'ok' ? _green : (m.r == 'no' ? _red : _grey);
    final String msg;
    if (m.r == 'ok') {
      msg = old == q.correct ? 'Correct again!' : 'Correct this time!';
    } else if (m.r == 'no') {
      msg = 'Not yet. The correct answer is ${q.correct}. Go through the solution below.';
    } else {
      msg = 'The correct answer is ${q.correct}.';
    }
    final t0 = (r.progress.qMs[i] ?? 0) ~/ 1000;
    final sub = [
      if (m.r != 'seen' && m.secs > 0) 'Now ${_t(m.secs)}',
      if (old == null) 'You had skipped it in the test' else if (t0 > 0) 'In the test ${_t(t0)}',
    ].join(' · ');
    return Container(
      margin: const EdgeInsets.only(top: 2),
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
      decoration: BoxDecoration(
        color: bgc(Color.lerp(Colors.white, c, .08)),
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: lnc(Color.lerp(Colors.white, c, .35)!)),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(msg, style: TextStyle(fontSize: 14.5, fontWeight: FontWeight.w800, height: 1.4, color: fgc(m.r == 'seen' ? const Color(0xFF334155) : c))),
        if (sub.isNotEmpty) Text(sub, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w600, height: 1.5, color: fgc(const Color(0xFF475569)))),
      ]),
    );
  }

  Widget _resultPill(SolveMark m, Question q, String? old) {
    if (m.r == 'ok') return _pill(old == q.correct ? '✓ Correct' : '✓ Fixed', _green);
    if (m.r == 'no') return _pill(old != null && old != q.correct ? '✕ Still wrong' : '✕ Wrong', _red);
    return _pill('Solution viewed', _grey);
  }

  Widget _card(int i) {
    final q = p.questions[i];
    final m = r.marks[i];
    final old = r.progress.answers[i];
    final bar = m == null || m.r == 'seen' ? const Color(0xFFCBD5E1) : (m.r == 'ok' ? const Color(0xFF22C55E) : const Color(0xFFEF4444));
    final tag = widget.tag(i);
    final save = m == null ? null : widget.saveButton(i);
    return Container(
      padding: const EdgeInsets.fromLTRB(12, 10, 12, 12),
      decoration: BoxDecoration(
        color: bgc(Colors.white),
        borderRadius: BorderRadius.circular(14),
        border: Border(left: BorderSide(color: lnc(bar), width: 4)),
        boxShadow: const [BoxShadow(color: Color(0x0F000000), blurRadius: 6, offset: Offset(0, 2))],
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(children: [
          Expanded(
            child: Wrap(spacing: 8, runSpacing: 4, crossAxisAlignment: WrapCrossAlignment.center, children: [
              Text('Q${i + 1}', style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w900)),
              if (tag != null) tag,
              if (m != null) _resultPill(m, q, old),
            ]),
          ),
          if (m == null)
            ValueListenableBuilder<int>(
              valueListenable: _clock,
              builder: (_, s, __) => _pill('⏱ ${s ~/ 60}:${(s % 60).toString().padLeft(2, '0')}', const Color(0xFF334155)),
            ),
          if (save != null) save,
        ]),
        ...widget.origin(i),
        const SizedBox(height: 8),
        Rich(questionHtml(q.text), size: 16),
        if (q.imageUrl.isNotEmpty) Figure(q.imageUrl),
        const SizedBox(height: 10),
        _options(q, m, old),
        if (m == null) ...[
          _big('Check answer', (r.picks[i] ?? '').isEmpty ? null : () => _finish(true)),
          TextButton(
            onPressed: () => _finish(false),
            style: TextButton.styleFrom(minimumSize: const Size.fromHeight(46), foregroundColor: fgc(_blue)),
            child: const Text('Can’t solve it? View solution', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w700)),
          ),
        ] else ...[
          _verdict(i, q, m, old),
          TextButton(
            onPressed: () => _tryAgain(i),
            style: TextButton.styleFrom(minimumSize: const Size.fromHeight(46), foregroundColor: fgc(_blue)),
            child: const Text('↻ Try this question again', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w700)),
          ),
          ...widget.solution(i),
        ],
      ]),
    );
  }

  Widget _chip(String label, bool on, VoidCallback? onTap) => Padding(
        padding: const EdgeInsets.only(right: 6),
        child: ChoiceChip(
          label: Text(label),
          selected: on,
          onSelected: onTap == null ? null : (_) => onTap(),
          visualDensity: VisualDensity.compact,
          labelStyle: const TextStyle(fontSize: 13, fontWeight: FontWeight.w700),
        ),
      );

  Widget _head() {
    final l = r.list, k = l.indexOf(r.current), done = l.length - r.left;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Wrap(children: [
        _chip('Wrong + Skipped ${r.todo.length}', !r.wholePaper, r.todo.isEmpty ? null : () => _setAll(false)),
        _chip('All ${r.all.length}', r.wholePaper, () => _setAll(true)),
      ]),
      const SizedBox(height: 4),
      Row(children: [
        Expanded(
          child: Text(_emptySec >= 0 ? '' : 'Question ${k + 1} of ${l.length}', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: fgc(const Color(0xFF475569)))),
        ),
        Text('✓ ${r.count('ok')} ${r.wholePaper ? 'correct' : 'fixed'}', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: fgc(_green))),
      ]),
      const SizedBox(height: 5),
      ClipRRect(
        borderRadius: BorderRadius.circular(99),
        child: LinearProgressIndicator(value: l.isEmpty ? 0 : done / l.length, minHeight: 7, backgroundColor: bgc(const Color(0xFFDDE4ED)), color: const Color(0xFF22C55E)),
      ),
      if (r.last != null)
        TextButton(
          onPressed: () {
            setState(() {
              r.continueLast();
              _emptySec = -1;
            });
            _start();
          },
          style: TextButton.styleFrom(minimumSize: const Size.fromHeight(44), foregroundColor: fgc(_blue)),
          child: Text('Continue your last round (${r.lastDone} of ${r.lastTotal} done)', style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w700)),
        ),
      const SizedBox(height: 10),
    ]);
  }

  // ---- summary
  BoxDecoration get _cardBox => BoxDecoration(
        color: bgc(Colors.white),
        borderRadius: BorderRadius.circular(16),
        boxShadow: const [BoxShadow(color: Color(0x0F000000), blurRadius: 6, offset: Offset(0, 2))],
      );

  Widget _line(String name, int n, Color? c) => Container(
        padding: const EdgeInsets.symmetric(vertical: 11),
        decoration: BoxDecoration(border: Border(top: BorderSide(color: lnc(const Color(0xFFEDF1F6))))),
        child: Row(children: [
          Container(
            width: 13,
            height: 13,
            decoration: BoxDecoration(color: c, borderRadius: BorderRadius.circular(4), border: Border.all(color: c ?? const Color(0xFF94A3B8), width: 1.5)),
          ),
          const SizedBox(width: 10),
          Expanded(child: Text(name, style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600, color: fgc(const Color(0xFF334155))))),
          Text('$n', style: TextStyle(fontSize: 17, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF334155)))),
        ]),
      );

  Widget _number(int i) {
    final m = r.marks[i]?.r;
    final Color? c = m == 'ok' ? _green : (m == 'no' ? _red : (m == 'seen' ? _grey : null));
    return Semantics(
      button: true,
      label: 'Question ${i + 1}',
      child: InkWell(
        onTap: () => _show(i),
        borderRadius: BorderRadius.circular(9),
        child: Container(
          width: 42,
          height: 42,
          alignment: Alignment.center,
          decoration: BoxDecoration(color: c ?? bgc(Colors.white), borderRadius: BorderRadius.circular(9), border: Border.all(color: c ?? lnc(const Color(0xFFCBD5E1)), width: 1.5)),
          child: Text('${i + 1}', style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w800, color: c != null ? Colors.white : fgc(const Color(0xFF334155)))),
        ),
      ),
    );
  }

  void _retry(List<int> which) {
    r.forget(which);
    _show(r.current);
  }

  List<Widget> _summary() {
    final l = r.list, ok = r.count('ok'), no = r.count('no'), seen = r.count('seen'), left = r.left, all = r.wholePaper;
    return [
      Container(
        padding: const EdgeInsets.fromLTRB(16, 16, 16, 6),
        decoration: _cardBox,
        child: Column(children: [
          Text('$ok / ${l.length}', style: TextStyle(fontSize: 46, fontWeight: FontWeight.w900, height: 1.1, color: fgc(const Color(0xFF16A34A)))),
          const SizedBox(height: 4),
          Text(
            all ? 'questions right this time' : 'questions fixed this time',
            textAlign: TextAlign.center,
            style: TextStyle(fontSize: 14.5, fontWeight: FontWeight.w700, color: fgc(const Color(0xFF334155))),
          ),
          const SizedBox(height: 14),
          _line(all ? 'Correct now' : 'Fixed now', ok, _green),
          _line(all ? 'Wrong' : 'Still wrong', no, _red),
          _line('Viewed solution', seen, _grey),
          if (left > 0) _line('Not tried yet', left, null),
        ]),
      ),
      if (left > 0)
        _big(left == l.length ? 'Start' : 'Continue: $left left', () => _show(l.firstWhere((x) => !r.marks.containsKey(x))))
      else if (no + seen > 0)
        _big('Solve the remaining ${no + seen} again', () => _retry(l.where((i) => r.marks[i]?.r != 'ok').toList()))
      else if (l.isNotEmpty)
        _big('Start over', () => _retry(l.toList())),
      const SizedBox(height: 12),
      Container(
        padding: const EdgeInsets.fromLTRB(14, 12, 14, 14),
        decoration: _cardBox,
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          for (var s = 0; s < p.sections.length; s++)
            if (l.any((i) => _secOf(i) == s)) ...[
              Padding(
                padding: const EdgeInsets.only(top: 4, bottom: 8),
                child: Text(
                  p.sections.length > 1 ? p.sections[s].label : 'Tap a number to open it',
                  style: TextStyle(fontSize: 14, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF0F172A))),
                ),
              ),
              Wrap(spacing: 8, runSpacing: 8, children: [
                for (final i in l)
                  if (_secOf(i) == s) _number(i),
              ]),
              const SizedBox(height: 6),
            ],
        ]),
      ),
      _big('Read solutions', widget.onRead, line: true),
      Padding(
        padding: const EdgeInsets.only(top: 12),
        child: Text('Your test marks and rank do not change.', textAlign: TextAlign.center, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w600, color: fgc(_grey))),
      ),
    ];
  }

  @override
  Widget build(BuildContext context) {
    if (!r.ready) return const Center(child: CircularProgressIndicator());
    if (r.summary) {
      return ListView(key: const ValueKey('solve_sum'), padding: EdgeInsets.fromLTRB(10, 8, 10, 16 + MediaQuery.of(context).padding.bottom), children: _summary());
    }
    if (r.current < 0) return const Center(child: Text('No questions here.'));
    final l = r.list, k = l.indexOf(r.current), empty = _emptySec >= 0;
    final sec = empty ? _emptySec : _secOf(r.current);
    final shape = RoundedRectangleBorder(borderRadius: BorderRadius.circular(12));
    return Column(children: [
      if (p.sections.length > 1)
        SizedBox(
          height: 42,
          child: ListView(scrollDirection: Axis.horizontal, padding: const EdgeInsets.fromLTRB(10, 2, 10, 2), children: [
            for (var s = 0; s < p.sections.length; s++) _chip(p.sections[s].label, s == sec, () => _openSection(s)),
          ]),
        ),
      Expanded(
        child: ListView(
          key: ValueKey(empty ? 'solve_none_$_emptySec' : 'solve_${r.current}'),
          padding: const EdgeInsets.fromLTRB(10, 4, 10, 12),
          children: [
            _head(),
            if (empty)
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 24),
                decoration: _cardBox,
                child: const Text('No wrong or skipped questions in this section.', textAlign: TextAlign.center, style: TextStyle(fontSize: 14, fontWeight: FontWeight.w600)),
              )
            else
              _card(r.current),
          ],
        ),
      ),
      SafeArea(
        top: false,
        child: Padding(
          padding: const EdgeInsets.fromLTRB(10, 4, 10, 8),
          child: Row(children: [
            Expanded(
              child: OutlinedButton(
                onPressed: k > 0 || empty ? () => _step(-1) : null,
                style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(46), padding: const EdgeInsets.symmetric(horizontal: 6), shape: shape),
                child: const FittedBox(fit: BoxFit.scaleDown, child: Text('‹ Previous', style: TextStyle(fontWeight: FontWeight.w800))),
              ),
            ),
            const SizedBox(width: 8),
            Expanded(
              child: TextButton(
                onPressed: _showSummary,
                style: TextButton.styleFrom(minimumSize: const Size.fromHeight(46), padding: EdgeInsets.zero, shape: shape),
                child: FittedBox(
                  fit: BoxFit.scaleDown,
                  child: Column(mainAxisSize: MainAxisSize.min, children: [
                    Text(k < 0 || empty ? '– / ${l.length}' : '${k + 1} / ${l.length}', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF1E293B)))),
                    Text('See progress', style: TextStyle(fontSize: 11.5, fontWeight: FontWeight.w700, color: fgc(const Color(0xFF475569)))),
                  ]),
                ),
              ),
            ),
            const SizedBox(width: 8),
            Expanded(
              child: FilledButton(
                onPressed: () => _step(1),
                style: FilledButton.styleFrom(
                  backgroundColor: bgc(widget.exam.c1),
                  foregroundColor: Colors.white,
                  minimumSize: const Size.fromHeight(46),
                  padding: const EdgeInsets.symmetric(horizontal: 6),
                  shape: shape,
                ),
                child: FittedBox(fit: BoxFit.scaleDown, child: Text(!empty && k == l.length - 1 ? 'Finish' : 'Next ›', style: const TextStyle(fontWeight: FontWeight.w800))),
              ),
            ),
          ]),
        ),
      ),
    ]);
  }
}
