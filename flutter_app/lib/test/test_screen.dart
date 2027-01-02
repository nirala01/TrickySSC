import 'dart:async';

import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:wakelock_plus/wakelock_plus.dart';
import '../ui/dark.dart';
import '../ui/nav.dart';

import '../aic.dart';
import '../app_update.dart';
import '../aic_io.dart';
import '../data.dart';
import '../revision.dart';
import '../screens/aic_screens.dart';
import 'engine.dart';
import 'exam_ui.dart';
import 'render.dart';
import 'report.dart';
import '../ui/soft.dart';
import 'result_screen.dart';
import '../screens/revision.dart';

/// Loads a mock, shows the instructions, runs the test, then opens the result.
class TestFlow extends StatefulWidget {
  final User user;
  final Exam exam;
  final String mockId;
  final String lang;
  final String? partD;
  final bool paid;
  final String title;
  final Future<Paper> Function()? loader; // chapter tests load their own paper
  final AicRun? aic; // All India Challenge: the live Sunday attempt or the free mock
  const TestFlow({super.key, required this.user, required this.exam, required this.mockId, required this.lang, this.partD, required this.paid, required this.title, this.loader, this.aic});

  @override
  State<TestFlow> createState() => _TestFlowState();
}

class _TestFlowState extends State<TestFlow> {
  Paper? _paper;
  Progress? _saved;
  String? _error;
  bool _starting = false;
  bool _timed = true;
  bool _stale = false; // a paper paused under the old timing: it starts fresh
  bool _edq = true; // TSSC-EDQ-V1: New SSC (Eduquity) exam screen

  @override
  void initState() {
    super.initState();
    _load();
  }

  // TSSC-QORDER-V1: [mixed] is set when the student taps an order on the instructions; otherwise the
  // remembered choice is used, and a test left half-way opens in the order it was started in
  Future<void> _load({bool? mixed}) async {
    setState(() => _error = null);
    try {
      Future<Paper> fetchPaper(bool? m) => loadPaper(widget.mockId, widget.lang, partD: widget.partD, title: isPyqId(widget.mockId) ? widget.title : '', mixed: m);
      var p = widget.loader != null ? await widget.loader!() : await fetchPaper(mixed ?? (QOrder.isPaper(widget.mockId) ? await QOrder.mixed() : null));
      p.aic = widget.aic;
      final s = await loadProgress(widget.user.uid, widget.mockId, p.partD);
      if (widget.loader == null && s != null && p.canMix) {
        final was = s.mixed ?? p.storedMixed; // a save from before the choice sits on the stored order
        if (mixed == null && was != p.mixed) {
          p = await fetchPaper(was);
          p.aic = widget.aic;
        }
        if (s.mixed == null) {
          if (was == p.mixed) s.moveTo(p.movedTo);
          s.mixed = was;
        }
      }
      await ExamUi.load(); // TSSC-EDQ-V1
      // TSSC-GD60-V1: a mock paused on the old 15-minute section clocks goes on with the time left in its unfinished sections
      if (s != null && p.rules.oneClock && p.units.length == 1 && s.remaining.length > 1) {
        s.remaining = [[for (var i = 0; i < s.remaining.length; i++) if (i >= s.unit) s.remaining[i]].fold(0, (a, b) => a + b)];
        s.unit = 0;
      }
      // TSSC-T2TIMING-V1: a CGL or CHSL Tier 2 mock paused under the old three-section timing cannot be resumed
      // on the five timed parts: the saved state is dropped and the paper starts fresh
      final stale = s != null && s.remaining.length != p.units.length;
      if (stale) {
        try {
          await clearProgress(widget.user.uid, widget.mockId, p.partD);
        } catch (_) {}
      }
      if (!mounted) return;
      setState(() {
        _paper = p;
        _saved = (s != null && !stale && (!p.canMix || s.mixed == p.mixed)) ? s : null;
        _stale = stale && p.rules.aicParts;
        _edq = ExamUi.edqFor(widget.mockId);
      });
    } catch (e) {
      if (mounted) setState(() => _error = e is String ? e : 'Could not load this test. Check your internet and try again.');
    }
  }

  /// TSSC-SUBJPRAC-V1: this test runs (or was left) without the timer
  bool _free(Paper p) => p.canUntime && (_saved != null ? _saved!.untimed : !_timed);

  /// Start again: a test that can be taken without the timer asks which way
  Future<void> _startAgain(Paper p) async {
    if (p.canUntime) {
      final t = await showDialog<bool>(
        context: context,
        builder: (c) => AlertDialog(
          title: const Text('Start again'),
          content: const Text('Your saved answers for this test will be cleared.'),
          actions: [
            TextButton(onPressed: () => Navigator.pop(c, false), child: const Text('Without timer')),
            FilledButton(onPressed: () => Navigator.pop(c, true), child: const Text('With timer')),
          ],
        ),
      );
      if (t == null || !mounted) return;
      _timed = t;
    }
    await _begin(false);
  }

  Future<void> _begin(bool resume) async {
    final p = _paper!;
    setState(() => _starting = true);
    final live = p.aic?.live == true;
    if (live) {
      // the live challenge runs on the server's clock: entry until 9:45 pm, one attempt, hard stop
      final why = await _liveGate(p, resume);
      if (!mounted) return;
      if (why == 'submit') {
        // past the hard stop: what was answered is submitted as it is
        await Navigator.of(context).push(MaterialPageRoute(
          builder: (_) => AicSubmitScreen(user: widget.user, exam: widget.exam, paper: p, progress: _saved!, result: scorePaper(p, _saved!)),
        ));
        if (mounted && (ModalRoute.of(context)?.isCurrent ?? false)) Navigator.of(context).pop(); // not after Home: goHome already closed this screen, a second pop removed the home screen (black screen)
        return;
      }
      if (why != null) {
        setState(() => _starting = false);
        await showDialog<void>(
          context: context,
          builder: (c) => AlertDialog(
            title: const Text('All India Challenge'),
            content: Text(why),
            actions: [TextButton(onPressed: () => Navigator.pop(c), child: const Text('OK'))],
          ),
        );
        return;
      }
    }
    if (!resume && p.aic == null) {
      final limit = await dailyLimitReached(widget.user, widget.paid);
      if (!mounted) return;
      if (limit != null) {
        setState(() => _starting = false);
        await showDialog<void>(
          context: context,
          builder: (c) => AlertDialog(
            title: const Text('Daily test limit reached'),
            content: Text('${widget.paid ? 'Premium' : 'Free'} accounts can take up to $limit tests a day. Your limit resets at midnight.'),
            actions: [TextButton(onPressed: () => Navigator.pop(c), child: const Text('OK'))],
          ),
        );
        return;
      }
    }
    final pr = resume
        ? _saved!
        : (Progress()
          ..remaining = [for (var i = 0; i < p.units.length; i++) p.unitSecs(i)]
          ..untimed = p.canUntime && !_timed
          ..mixed = p.canMix ? p.mixed : null
          ..startedAt = live ? AicClock.now : 0);
    if (!resume) await clearProgress(widget.user.uid, widget.mockId, p.partD);
    if (p.canMix) await QOrder.remember(widget.mockId, p.mixed); // TSSC-QORDER-V1: its solutions open in the same order
    if (live && !resume) await saveProgress(widget.user.uid, widget.mockId, p.partD, pr); // the first start is on record at once
    if (!mounted) return;
    final edq = _edq && p.chapter == null && !pr.untimed; // TSSC-EDQ-V1 (without the timer: always the Classic screen)
    if (edq && !resume) {
      // like the real SSC exam: a camera prompt before the paper (nothing is turned on or recorded)
      await showDialog<void>(
        context: context,
        barrierDismissible: false,
        builder: (c) => AlertDialog(
          icon: const Text('📷', style: TextStyle(fontSize: 40)),
          title: const Text('Camera access', textAlign: TextAlign.center),
          content: const Text('In the real SSC exam, the screen asks for camera access before the paper starts. This is a practice screen only. TrickySSC does not turn on or record your camera.',
              textAlign: TextAlign.center, style: TextStyle(height: 1.45)),
          actions: [
            FilledButton(
              onPressed: () => Navigator.pop(c),
              style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(48), backgroundColor: const Color(0xFF2563EB)),
              child: const Text('Continue to the test', style: TextStyle(fontWeight: FontWeight.w800)),
            ),
          ],
        ),
      );
      if (!mounted) return;
    }
    await Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => TestScreen(user: widget.user, exam: widget.exam, paper: p, progress: pr, lang: widget.lang, title: widget.title, edq: edq),
    ));
    if (mounted && (ModalRoute.of(context)?.isCurrent ?? false)) Navigator.of(context).pop(); // not after Home: goHome already closed this screen, a second pop removed the home screen (black screen)
  }

  /// Live challenge: null = may start / resume, 'submit' = past the hard stop, otherwise the reason it cannot start.
  Future<String?> _liveGate(Paper p, bool resume) async {
    final n = p.aic!.round;
    final se = p.aic!.series;
    if (!await AicClock.sync(force: true) || !AicClock.synced) return 'Could not read the server time. Check your internet and try again.';
    final now = AicClock.now;
    if (resume) {
      try {
        if (await aicHasRow(se, widget.user.uid, n)) {
          // already submitted (on another device): nothing left to resume
          await clearProgress(widget.user.uid, widget.mockId, p.partD);
          return 'You have already submitted Challenge Mock $n. Result on ${aicWhen(se.resultAt(n))}.';
        }
      } catch (_) {}
      return now >= se.hardStop(n, _saved!.startedAt > 0 ? _saved!.startedAt : se.start(n)) ? 'submit' : null;
    }
    if (now < se.start(n)) return 'Challenge Mock $n starts on ${aicWhen(se.start(n))}.';
    if (now > se.lastEntry(n)) return 'Entry for Challenge Mock $n closed at ${aicClockText(se.lastEntry(n))}.';
    try {
      final me = await aicLoadMe(se, widget.user.uid, [n]);
      if (!se.inRound(n, me.regAt)) return 'You were not registered for Challenge Mock $n before registration closed.';
      if (me.submitted.contains(n) || await aicHasRow(se, widget.user.uid, n)) return 'You have already submitted Challenge Mock $n. Result on ${aicWhen(se.resultAt(n))}.';
    } catch (_) {
      return 'Could not check your registration. Check your internet and try again.';
    }
    return null;
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    final p = _paper;
    return Scaffold(
      backgroundColor: bgc(const Color(0xFFEEF2FF)),
      appBar: AppBar(actions: const [HomeButton()], title: Text(widget.title, style: const TextStyle(fontWeight: FontWeight.w800))),
      body: _error != null
          ? Center(
              child: Padding(
                padding: const EdgeInsets.all(24),
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  const Icon(Icons.wifi_off, size: 44, color: Color(0xFF94A3B8)),
                  const SizedBox(height: 10),
                  Text(_error!, textAlign: TextAlign.center),
                  const SizedBox(height: 12),
                  FilledButton(onPressed: _load, child: const Text('Retry')),
                ]),
              ),
            )
          : p == null
              ? const Center(child: Column(mainAxisSize: MainAxisSize.min, children: [CircularProgressIndicator(), SizedBox(height: 12), Text('Loading the test…')]))
              : _instructions(p),
    );
  }

  Widget _instructions(Paper p) {
    final exam = widget.exam;
    final mins = p.totalSecs ~/ 60;
    Widget fact(String v, String l) => Expanded(
          child: Container(
            padding: const EdgeInsets.symmetric(vertical: 10),
            decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(12)),
            child: Column(children: [
              Text(v, style: TextStyle(fontSize: 20, fontWeight: FontWeight.w800, color: fgc(exam.c1))),
              Text(l, style: TextStyle(fontSize: 12, color: fgc(const Color(0xFF64748B)))),
            ]),
          ),
        );
    Widget line(IconData i, String t) => Padding(
          padding: const EdgeInsets.only(bottom: 10),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Icon(i, size: 20, color: fgc(exam.c1)),
            const SizedBox(width: 10),
            Expanded(child: Text(t, style: const TextStyle(fontSize: 14.5, height: 1.4))),
          ]),
        );
    return Column(children: [
      Expanded(
        child: ListView(padding: const EdgeInsets.all(14), children: [
          if (p.rules.aicParts) ...[const TimingNote(box: true), const SizedBox(height: 12)],
          if (_stale) ...[
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(color: bgc(const Color(0xFFDBEAFE)), borderRadius: BorderRadius.circular(14)),
              child: Text('You had paused this mock under the old timing. It now starts fresh on the new 2026 timing.', style: TextStyle(fontSize: 14, height: 1.35, color: fgc(const Color(0xFF1E3A8A)), fontWeight: FontWeight.w700)),
            ),
            const SizedBox(height: 12),
          ],
          Row(children: [
            fact('${p.questions.length}', 'Questions'),
            const SizedBox(width: 8),
            _free(p) ? fact('No', 'Timer') : fact('$mins', 'Minutes'),
            const SizedBox(width: 8),
            fact('${p.rules.def == null ? (p.questions.length * p.rules.pos).round() : [for (var i = 0; i < p.questions.length; i++) p.rules.posOf(p.questions[i], i)].fold<double>(0, (x, y) => x + y).round()}', 'Marks'),
          ]),
          if (p.canMix) ...[const SizedBox(height: 12), _orderPick(p)], // TSSC-QORDER-V1
          if (p.chapter == null && !_free(p)) ...[const SizedBox(height: 12), _screenPick(p.aic?.live == true)], // TSSC-EDQ-V1
          const SizedBox(height: 12),
          Container(
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(14)),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              const Text('Before you start', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
              const SizedBox(height: 10),
              line(Icons.timer_outlined, p.rules.timingLine(p.units.length)),
              line(Icons.calculate_outlined, p.rules.markingLine()),
              line(Icons.grid_view, 'Use the question palette to jump between questions of the open ${p.units.length > 1 ? (p.rules.aicParts ? 'part' : (p.rules.mts ? 'session' : 'section')) : 'paper'}.'),
              line(Icons.bookmark_outline, 'Mark a question for review to come back to it. A marked question that has an answer is counted.'),
              if (p.aic?.live == true) ...[
                line(Icons.block, 'One attempt only. There is no pause: the test ends ${p.aic!.series.hardStopMin} minutes after you start, and never later than 12:30 am.'),
                line(Icons.event_available, 'Result, All India rank and solutions on ${aicWhen(p.aic!.resultAt)}.'),
              ],
              line(Icons.save_outlined, 'Your answers are saved on the phone as you go. If the app closes, you can resume.'),
              if (p.rules.gd && p.partD.isNotEmpty) line(Icons.translate, 'Part D (Q61–80) is in ${p.partD == 'hi' ? 'Hindi' : 'English'}.'),
            ]),
          ),
          if (p.canUntime && _saved == null) ...[
            const SizedBox(height: 12),
            Container(
              padding: const EdgeInsets.all(6),
              decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(14)),
              child: Row(children: [
                for (final t in [(true, 'Timed · ${p.totalSecs ~/ 60} min'), (false, p.subjectPyq ? 'Without timer' : 'Untimed practice')])
                  Expanded(
                    child: Material(
                      color: bgc(_timed == t.$1 ? exam.c1 : Colors.transparent),
                      borderRadius: BorderRadius.circular(10),
                      child: InkWell(
                        borderRadius: BorderRadius.circular(10),
                        onTap: () => setState(() => _timed = t.$1),
                        child: Container(
                          height: 44,
                          alignment: Alignment.center,
                          child: Text(t.$2, style: TextStyle(fontWeight: FontWeight.w800, color: fgc(_timed == t.$1 ? Colors.white : const Color(0xFF334155)))),
                        ),
                      ),
                    ),
                  ),
              ]),
            ),
          ],
          const SizedBox(height: 12),
          Container(
            padding: const EdgeInsets.all(14),
            decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(14)),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(p.units.length > 1 ? (p.rules.aicParts ? 'Parts' : (p.rules.mts ? 'Sessions' : 'Sections')) : 'Paper', style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
              const SizedBox(height: 8),
              for (final u in p.units)
                Padding(
                  padding: const EdgeInsets.only(bottom: 6),
                  child: Row(children: [
                    Expanded(child: Text(u.label, style: const TextStyle(fontWeight: FontWeight.w600))),
                    Text('Q${u.from + 1}–${u.to + 1} · ${(u.seconds > 0 ? u.seconds : p.rules.unitSeconds) ~/ 60} min', style: TextStyle(color: fgc(const Color(0xFF64748B)))),
                  ]),
                ),
            ]),
          ),
        ]),
      ),
      SafeArea(
        top: false,
        child: Padding(
          padding: const EdgeInsets.fromLTRB(14, 6, 14, 12),
          child: Row(children: [
            if (_saved != null && p.aic?.live != true) ...[
              Expanded(
                child: OutlinedButton(
                  onPressed: _starting ? null : () => _startAgain(p),
                  style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(52), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
                  child: const Text('Start again', style: TextStyle(fontWeight: FontWeight.w800)),
                ),
              ),
              const SizedBox(width: 10),
            ],
            Expanded(
              child: FilledButton(
                onPressed: _starting ? null : () => _begin(_saved != null),
                style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(52), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
                child: _starting
                    ? const SizedBox(width: 22, height: 22, child: CircularProgressIndicator(strokeWidth: 2.5, color: Colors.white))
                    : Text(_saved != null ? 'Resume test' : 'I am ready to begin', style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
              ),
            ),
          ]),
        ),
      ),
    ]);
  }

  /// TSSC-QORDER-V1: RRB NTPC and NTPC UG papers, Mixed (one section, default) or Section-wise (three tabs).
  Widget _orderPick(Paper p) {
    const orange = Color(0xFFFF6B00);
    // the official NTPC UG CBT 2 paper comes subject by subject, so Mixed is not called the real pattern there
    final real = !(widget.mockId.startsWith('rrb-ntpc-ug_') && widget.mockId.contains('_cbt2_'));
    Widget opt(bool v, String t, String d) {
      final on = p.mixed == v;
      return Padding(
        padding: const EdgeInsets.only(top: 8),
        child: Material(
          color: bgc(on ? const Color(0xFFFFF1E6) : Colors.white),
          borderRadius: BorderRadius.circular(12),
          child: InkWell(
            borderRadius: BorderRadius.circular(12),
            onTap: on || _starting
                ? null
                : () {
                    QOrder.set(v);
                    setState(() => _paper = null);
                    _load(mixed: v);
                  },
            child: Container(
              padding: const EdgeInsets.fromLTRB(10, 10, 12, 10),
              decoration: BoxDecoration(borderRadius: BorderRadius.circular(12), border: Border.all(color: lnc(on ? orange : const Color(0xFFE2E8F0)), width: 1.5)),
              child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Icon(on ? Icons.radio_button_checked : Icons.radio_button_off, color: fgc(on ? orange : const Color(0xFF94A3B8)), size: 22),
                const SizedBox(width: 10),
                Expanded(
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Text(t, style: const TextStyle(fontSize: 14.5, fontWeight: FontWeight.w800)),
                    const SizedBox(height: 2),
                    Text(d, style: TextStyle(fontSize: 12.5, height: 1.4, color: fgc(const Color(0xFF64748B)))),
                  ]),
                ),
              ]),
            ),
          ),
        ),
      );
    }

    return Container(
      padding: const EdgeInsets.fromLTRB(14, 12, 14, 14),
      decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(14)),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        const Text('🔀 Choose the question order', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
        const SizedBox(height: 2),
        Text('Same ${p.questions.length} questions, same clock and same marking in both. Your choice is remembered.', style: TextStyle(fontSize: 12.5, height: 1.4, color: fgc(const Color(0xFF64748B)))),
        opt(true, 'Mixed${real ? ' · real exam pattern' : ''}', 'All the questions in one mixed section${real ? ', as they come in the real RRB NTPC exam' : ''}. Best for practising time management.'),
        opt(false, 'Section-wise', 'Three section tabs: General Awareness, Mathematics and Reasoning. Move between them at any time.'),
      ]),
    );
  }

  // TSSC-EDQ-V1: choose the exam screen (remembered for every test)
  Widget _screenPick(bool live) {
    const blue = Color(0xFF2563EB);
    Widget opt(bool v, String t, String d) {
      final on = _edq == v;
      return Padding(
        padding: const EdgeInsets.only(top: 8),
        child: Material(
          color: bgc(on ? const Color(0xFFEFF6FF) : Colors.white),
          borderRadius: BorderRadius.circular(12),
          child: InkWell(
            borderRadius: BorderRadius.circular(12),
            onTap: () {
              setState(() => _edq = v);
              ExamUi.set(v);
            },
            child: Container(
              padding: const EdgeInsets.fromLTRB(10, 10, 12, 10),
              decoration: BoxDecoration(borderRadius: BorderRadius.circular(12), border: Border.all(color: lnc(on ? blue : const Color(0xFFE2E8F0)), width: 1.5)),
              child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Icon(on ? Icons.radio_button_checked : Icons.radio_button_off, color: fgc(on ? blue : const Color(0xFF94A3B8)), size: 22),
                const SizedBox(width: 10),
                Expanded(
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Text(t, style: const TextStyle(fontSize: 14.5, fontWeight: FontWeight.w800)),
                    const SizedBox(height: 2),
                    Text(d, style: TextStyle(fontSize: 12.5, height: 1.4, color: fgc(const Color(0xFF64748B)))),
                  ]),
                ),
              ]),
            ),
          ),
        ),
      );
    }

    return Container(
      padding: const EdgeInsets.fromLTRB(14, 12, 14, 14),
      decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(14)),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        const Text('🖥️ Choose your exam screen', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
        opt(true, 'New SSC exam screen (Eduquity)',
            'Same as the real SSC exam: Save & Next and Mark for Review above the options, question palette from the left, Zoom, answered count at the top, select by tapping the circle.${live ? '' : ' Pause is available.'}'),
        opt(false, 'Classic TrickySSC screen', live ? 'The usual TrickySSC layout with tap-anywhere options.' : 'The usual TrickySSC layout with Pause and tap-anywhere options.'),
      ]),
    );
  }
}

// ======================================================================== test

class TestScreen extends StatefulWidget {
  final User user;
  final Exam exam;
  final Paper paper;
  final Progress progress;
  final String lang;
  final String title;
  final bool edq; // TSSC-EDQ-V1: New SSC (Eduquity) exam screen
  const TestScreen({super.key, required this.user, required this.exam, required this.paper, required this.progress, required this.lang, required this.title, this.edq = false});

  @override
  State<TestScreen> createState() => _TestScreenState();
}

class _TestScreenState extends State<TestScreen> with WidgetsBindingObserver {
  late Progress pr;
  Timer? _timer;
  bool _paused = false;
  bool _submitting = false;
  DateTime _qStart = DateTime.now();
  int _tick = 0;
  bool _showEn = false;
  Map<int, Question>? _en; // the other-language version by qNum: English for a Hindi test, Hindi for an English test
  bool _enLoading = false;
  bool _noTwin = false; // TSSC-EXAMUI-V1: this English test has no Hindi version — the button is hidden
  final _scroll = ScrollController();
  // TSSC-FITQ-V1: plain questions whose last 1–2 options fall below the screen are shrunk to fit.
  final _listKey = GlobalKey();
  final _optKeys = <String, GlobalKey>{};
  double _fit = 1;
  String _fitFor = '';
  double _zoom = ExamUi.zoom; // TSSC-EDQ-V1
  bool _radioHinted = false;

  Paper get p => widget.paper;
  Unit get unit => p.units[pr.unit];
  Question get q => p.questions[pr.current];

  @override
  void initState() {
    super.initState();
    pr = widget.progress;
    if (pr.current < unit.from || pr.current > unit.to) pr.current = unit.from;
    pr.visited.add(pr.current);
    WidgetsBinding.instance.addObserver(this);
    AppUpdater.hold++; // TSSC-INAPPUPDATE-V4: no app update is installed while a test is open
    WakelockPlus.enable().catchError((_) {}); // TSSC-AWAKE-V1: the phone screen stays on while a test is open
    _start();
    _loadSaved(); // TSSC-PRACSAVE-V1 (TSSC-QSAVE-V1: every test, so the Save icon shows its state)
  }

  @override
  void dispose() {
    _timer?.cancel();
    WidgetsBinding.instance.removeObserver(this);
    if (AppUpdater.hold > 0) AppUpdater.hold--;
    WakelockPlus.disable().catchError((_) {}); // TSSC-AWAKE-V1
    _scroll.dispose();
    super.dispose();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState s) {
    if (s == AppLifecycleState.paused || s == AppLifecycleState.inactive) {
      _logTime();
      _persist();
    }
    if (s == AppLifecycleState.resumed && _live) AicClock.sync(force: true); // back in the app: read the server time again
  }

  void _start() {
    _timer?.cancel();
    _qStart = DateTime.now();
    _timer = Timer.periodic(const Duration(seconds: 1), (_) {
      if (_paused || _submitting) return;
      if (_live) {
        // All India Challenge: the server clock ends the test (2 h 25 min after the first start, 12:30 am at the latest)
        if (_tick % 120 == 119) AicClock.sync(force: true);
        if (AicClock.now >= _hardStop) {
          Navigator.of(context).popUntil((r) => r is! PopupRoute);
          _submit();
          return;
        }
      }
      if (pr.untimed) {
        if (++_tick % 10 == 0) _persist();
        return;
      }
      setState(() => pr.remaining[pr.unit] = (pr.remaining[pr.unit] - 1).clamp(0, 1 << 30));
      if (++_tick % 10 == 0) _persist();
      if (pr.remaining[pr.unit] <= 0) _unitTimeUp();
    });
  }

  bool get _live => p.aic?.live == true;
  int get _hardStop => p.aic!.series.hardStop(p.aic!.round, pr.startedAt > 0 ? pr.startedAt : p.aic!.series.start(p.aic!.round));

  void _logTime() {
    final now = DateTime.now();
    if (!_paused) pr.qMs[pr.current] = (pr.qMs[pr.current] ?? 0) + now.difference(_qStart).inMilliseconds;
    _qStart = now;
  }

  void _persist() {
    if (_submitting) return;
    saveProgress(widget.user.uid, p.rules.mockId, p.partD, pr);
  }

  void _go(int i) {
    if (i < unit.from || i > unit.to) return;
    _logTime();
    setState(() {
      pr.current = i;
      pr.visited.add(i);
      _showEn = false;
    });
    if (_scroll.hasClients) _scroll.jumpTo(0);
    _persist();
  }

  // TSSC-PRACTICE-V1 (2026-11-29): untimed practice of a chapter test / chapter PYQ test. "View Solution" shows
  // right or wrong (correct option green) with the solution, and locks that question. Timed tests are untouched.
  // TSSC-SUBJPRAC-V1: also one subject of a previous-year paper
  bool get _practice => pr.untimed && p.canUntime;
  bool get _locked => _practice && pr.seen.contains(pr.current);
  bool get _edq => widget.edq && !_practice; // TSSC-EDQ-V1
  static const _okC = Color(0xFF16A34A), _badC = Color(0xFFDC2626);

  /// right / wrong / skip for a question whose solution was opened
  String _seenState(int i) {
    final a = pr.answers[i];
    return a == null ? 'skip' : (a == p.questions[i].correct ? 'right' : 'wrong');
  }

  int _seenCount(String s) => pr.seen.where((i) => i < p.questions.length && _seenState(i) == s).length;

  void _viewSolution() {
    setState(() => pr.seen.add(pr.current));
    if (p.subjectPyq) markPractised(widget.user.uid, p.rules.mockId);
    _persist();
  }

  // TSSC-PRACSAVE-V1 (2026-12-02): "Save for revision" under the solution in practice, when the answer is wrong or
  // not marked. The question goes to My Revision › Saved (same place as the website: users/{uid}.rev.s and rev.x).
  bool _saveBusy = false;

  void _loadSaved() {
    RevStore.load(widget.user.uid).then<void>((_) {
      if (mounted) setState(() {});
    }).catchError((_) {});
  }

  // TSSC-QSAVE-V1: the Save key of the question on screen — chapter tests by question id, mocks / PYQs by paper + number
  // (the same keys the Solutions screen uses, so a question saved in either place shows as saved in both)
  String _qSaveKey() {
    if (p.chapter != null) {
      final id = '${q.raw['id'] ?? ''}';
      return id.isEmpty ? '' : chapterSaveKey(id);
    }
    final own = '${q.raw['_rk'] ?? ''}';
    return own.isNotEmpty ? own : (p.rules.mockId.isEmpty ? '' : revKey(p.rules.mockId, q.qNumOr(pr.current + 1)));
  }

  Future<void> _toggleSave() async {
    final ch = p.chapter;
    final key = _qSaveKey();
    if (key.isEmpty || _saveBusy) return;
    final on = !RevStore.isSaved(key);
    setState(() => _saveBusy = true);
    final ok = await RevStore.setSaved(widget.user.uid, key, on, meta: ch == null ? null : chapterSaveMeta(q, ch, pr.current + 1));
    if (!mounted) return;
    setState(() => _saveBusy = false);
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(
        duration: const Duration(seconds: 2),
        content: Text(!ok ? 'Could not save just now. Check your internet and try again.' : (on ? 'Saved to My Revision (Dashboard › My Revision)' : 'Removed from Saved')),
      ));
  }

  Widget _saveRow() {
    final on = RevStore.isSaved(_qSaveKey());
    const c = Color(0xFFC2410C);
    return Align(
      alignment: Alignment.centerRight,
      child: Padding(
        padding: const EdgeInsets.only(top: 10),
        child: Material(
          color: bgc(on ? c : Colors.white),
          shape: StadiumBorder(side: BorderSide(color: lnc(c), width: 1.5)),
          child: InkWell(
            customBorder: const StadiumBorder(),
            onTap: _saveBusy ? null : _toggleSave,
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 9),
              child: Row(mainAxisSize: MainAxisSize.min, children: [
                Icon(on ? Icons.bookmark : Icons.bookmark_border, size: 18, color: fgc(on ? Colors.white : c)),
                const SizedBox(width: 5),
                Text(on ? 'Saved' : 'Save for revision', style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w800, color: fgc(on ? Colors.white : c))),
              ]),
            ),
          ),
        ),
      ),
    );
  }

  /// null = normal look; otherwise the green (correct) or red (chosen, wrong) of a locked question
  Color? _lockColor(String k) {
    if (!_locked) return null;
    if (k == q.correct) return _okC;
    if (k == pr.answers[pr.current]) return _badC;
    return null;
  }

  Widget _solPanel(String title, IconData icon, Color c, String html, [String img = '']) => Container(
        margin: const EdgeInsets.only(top: 8),
        padding: const EdgeInsets.fromLTRB(10, 8, 10, 8),
        decoration: BoxDecoration(color: bgc(Color.lerp(Colors.white, c, 0.06)), borderRadius: BorderRadius.circular(10), border: Border(left: BorderSide(color: lnc(c), width: 3))),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(children: [Icon(icon, size: 16, color: fgc(c)), const SizedBox(width: 5), Text(title, style: TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: fgc(c)))]),
          const SizedBox(height: 4),
          if (html.isNotEmpty) SolutionBody(html, size: 14.5),
          if (img.isNotEmpty) Figure(img),
        ]),
      );

  /// Under the options in practice: the View Solution button, or (once tapped) the verdict and the solution.
  List<Widget> _practiceBlock() {
    if (!_locked) {
      return [
        const SizedBox(height: 2),
        OutlinedButton.icon(
          onPressed: _viewSolution,
          style: OutlinedButton.styleFrom(
            minimumSize: const Size.fromHeight(48),
            foregroundColor: fgc(const Color(0xFF047857)),
            backgroundColor: bgc(const Color(0xFFECFDF5)),
            side: const BorderSide(color: Color(0xFF10B981), width: 1.5),
            shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14)),
          ),
          icon: const Icon(Icons.lightbulb_outline, size: 20),
          label: const Text('View Solution', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 15.5)),
        ),
        Padding(
          padding: EdgeInsets.only(top: 5, bottom: 2),
          child: Text('Check your answer and read the solution. After this the answer cannot be changed.',
              textAlign: TextAlign.center, style: TextStyle(fontSize: 12, color: fgc(softMuted), fontWeight: FontWeight.w600)),
        ),
      ];
    }
    final a = pr.answers[pr.current];
    final st = _seenState(pr.current);
    final c = st == 'right' ? _okC : (st == 'wrong' ? _badC : const Color(0xFFB45309));
    final msg = st == 'right'
        ? 'Correct! Well done.'
        : (st == 'wrong' ? 'Incorrect. You chose $a, the correct answer is ${q.correct}.' : 'Not answered. The correct answer is ${q.correct}.');
    return [
      Container(
        padding: const EdgeInsets.fromLTRB(12, 10, 12, 10),
        decoration: BoxDecoration(color: bgc(Color.lerp(Colors.white, c, 0.08)), borderRadius: BorderRadius.circular(12), border: Border.all(color: lnc(Color.lerp(Colors.white, c, 0.45)!))),
        child: Row(children: [
          Icon(st == 'right' ? Icons.check_circle : (st == 'wrong' ? Icons.cancel : Icons.info_outline), color: fgc(c), size: 20),
          const SizedBox(width: 8),
          Expanded(child: Text(msg, style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14, color: fgc(c)))),
        ]),
      ),
      if (q.explanation.isNotEmpty || q.solutionImage.isNotEmpty) _solPanel('Solution', Icons.lightbulb_outline, const Color(0xFF2563EB), q.explanation, q.solutionImage),
      if (q.trick.isNotEmpty) _solPanel('Quick trick', Icons.bolt, const Color(0xFFD97706), q.trick),
      if (q.concept.isNotEmpty) _solPanel('Concept', Icons.psychology_outlined, const Color(0xFF7C3AED), q.concept),
      if (q.explanation.isEmpty && q.solutionImage.isEmpty && q.trick.isEmpty && q.concept.isEmpty)
        Padding(padding: EdgeInsets.only(top: 8), child: Text('A written solution is not available for this question.', style: TextStyle(fontSize: 13, color: fgc(softMuted), fontWeight: FontWeight.w600))),
      if (_qSaveKey().isNotEmpty) _saveRow(), // TSSC-PRACSAVE-V1 (TSSC-QSAVE-V1: right answers too)
      const SizedBox(height: 4),
    ];
  }

  void _pick(String k) {
    if (_locked) return; // TSSC-PRACTICE-V1: locked after View Solution
    // TSSC-EXAMUI-V1: tapping the selected option again clears the answer
    setState(() {
      if (pr.answers[pr.current] == k) {
        if (!_edq) pr.answers.remove(pr.current); // TSSC-EDQ-V1: on the exam screen only Clear Response removes it
      } else {
        pr.answers[pr.current] = k;
      }
    });
    _persist();
  }

  void _clear() {
    if (_locked) return;
    setState(() => pr.answers.remove(pr.current));
    _persist();
  }

  void _next() {
    if (pr.current < unit.to) {
      _go(pr.current + 1);
    } else {
      _openPalette();
    }
  }

  void _markNext() {
    setState(() {
      if (pr.marked.contains(pr.current)) {
        pr.marked.remove(pr.current);
      } else {
        pr.marked.add(pr.current);
      }
    });
    if (pr.marked.contains(pr.current)) _next();
    _persist();
  }

  // TSSC-EDQ-V1: SSC rules — Save & Next saves and takes the review mark off; Mark for Review & Next marks and moves on
  void _saveNext() {
    setState(() => pr.marked.remove(pr.current));
    _persist();
    if (pr.current < unit.to) {
      _go(pr.current + 1);
    } else {
      _notice('Last question of this $_unitWord. Use the Question Palette or Submit.');
    }
  }

  void _markReviewNext() {
    setState(() => pr.marked.add(pr.current));
    _persist();
    if (pr.current < unit.to) {
      _go(pr.current + 1);
    } else {
      _notice('Marked. This is the last question of this $_unitWord.');
    }
  }

  // TSSC-COMPACT-V1: A− / A+ on the Classic screen (the choice is kept, and the Solutions screen uses it too)
  void _textSizeSheet() {
    showModalBottomSheet<void>(
      context: context,
      backgroundColor: bgc(Colors.white),
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
      builder: (c) => StatefulBuilder(
        builder: (c, setS) => SafeArea(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(18, 16, 18, 14),
            child: Row(children: [
              Expanded(child: Text('Text size · ${(_zoom * 100).round()}%', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: fgc(softInk)))),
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

  void _setZoom(int d) {
    const steps = [0.85, 1.0, 1.15, 1.3, 1.5];
    var k = steps.indexOf(_zoom);
    if (k < 0) k = 1;
    k = (k + d).clamp(0, steps.length - 1).toInt();
    setState(() => _zoom = steps[k]);
    ExamUi.setZoom(_zoom);
    _notice('Zoom ${(_zoom * 100).round()}%');
  }

  void _radioHint() {
    if (_radioHinted) return;
    _radioHinted = true;
    _notice('Tap the circle to choose an option');
  }

  void _togglePause() {
    _logTime();
    setState(() => _paused = !_paused);
    _qStart = DateTime.now();
  }

  String get _unitWord => p.rules.aicParts ? 'part' : (p.rules.ntpc || p.rules.oneClock ? 'test' : (p.rules.mts ? 'session' : 'section'));
  bool get _lastUnit => pr.unit >= p.units.length - 1;

  void _unitTimeUp() {
    if (_lastUnit) {
      // TSSC-AUDIT-V1: close the palette / a confirm box first, or it stayed open over the submitted test
      // and the test screen was left behind with its clock stopped
      if (mounted) Navigator.of(context).popUntil((r) => r is! PopupRoute);
      _submit();
    } else {
      // TSSC-EXAMUI-V1: silent section change — no dialog. Anything open (palette, a confirm box) is closed,
      // the next section opens at once and a small notice shows for 4 seconds.
      if (!mounted) return;
      final done = unit.label;
      Navigator.of(context).popUntil((r) => r is! PopupRoute);
      _advance();
      _notice('⏱ Time is up for $done. Moving to the next $_unitWord.');
    }
  }

  void _notice(String msg) {
    if (!mounted) return;
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(
        content: Text(msg, textAlign: TextAlign.center, style: const TextStyle(fontWeight: FontWeight.w600)),
        duration: const Duration(seconds: 4),
        behavior: SnackBarBehavior.floating,
        backgroundColor: const Color(0xFF0F172A),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(10)),
      ));
  }

  void _advance() {
    _logTime();
    setState(() {
      pr.remaining[pr.unit] = 0;
      pr.unit++;
      pr.current = unit.from;
      pr.visited.add(pr.current);
      _showEn = false;
    });
    _persist();
  }

  Future<void> _confirmSubmitUnit() async {
    final answered = [for (var i = unit.from; i <= unit.to; i++) if (pr.answers[i] != null) i].length;
    final total = unit.to - unit.from + 1;
    final ok = await showDialog<bool>(
      context: context,
      builder: (c) => AlertDialog(
        title: Text(_practice ? 'Finish practice?' : (_lastUnit ? 'Submit the test?' : 'Submit ${unit.label}?')),
        content: Text(_practice
            ? 'You answered $answered of $total questions. Your score will be saved.'
            : _lastUnit
            ? 'You answered $answered of $total questions here. This ends the test and you cannot change any answers.'
            : 'You answered $answered of $total questions. You cannot return to this $_unitWord, and its remaining time will be lost.'),
        actions: [
          TextButton(onPressed: () => Navigator.pop(c, false), child: const Text('Keep going')),
          FilledButton(onPressed: () => Navigator.pop(c, true), child: Text(_practice ? 'Finish' : (_lastUnit ? 'Submit test' : 'Submit $_unitWord'))),
        ],
      ),
    );
    if (ok == true) {
      if (_lastUnit) {
        _submit();
      } else {
        _advance();
      }
    }
  }

  Future<void> _submit() async {
    if (_submitting) return;
    _logTime();
    setState(() => _submitting = true);
    _timer?.cancel();
    final r = scorePaper(p, pr);
    if (!mounted) return;
    await Navigator.of(context).push(MaterialPageRoute(
      // a live challenge attempt shows no score: only "submitted, result on Tuesday"
      builder: (_) => _live
          ? AicSubmitScreen(user: widget.user, exam: widget.exam, paper: p, progress: pr, result: r)
          : p.rev != null
              ? RevResultScreen(user: widget.user, exam: widget.exam, paper: p, progress: pr, result: r) // TSSC-REVISION-V1: nothing is saved as an attempt
              : ResultScreen(user: widget.user, exam: widget.exam, paper: p, progress: pr, result: r, title: widget.title),
    ));
    if (mounted && (ModalRoute.of(context)?.isCurrent ?? false)) Navigator.of(context).pop(); // not after Home: goHome already closed this screen, a second pop removed the home screen (black screen)
  }

  Future<bool> _confirmLeave() async {
    final ok = await showDialog<bool>(
      context: context,
      builder: (c) => AlertDialog(
        title: const Text('Leave the test?'),
        content: Text(_live
            ? 'Your answers are saved, but the challenge does not wait: it ends at ${aicClockText(_hardStop)} whether you are here or not. Come back before that to finish.'
            : (p.rev != null ? 'This practice will end here. Its questions stay on your revision lists.' : 'Your answers and time are saved. You can resume this mock from the mock list.')),
        actions: [
          TextButton(onPressed: () => Navigator.pop(c, false), child: const Text('Stay')),
          FilledButton(onPressed: () => Navigator.pop(c, true), child: const Text('Leave')),
        ],
      ),
    );
    if (ok == true) {
      _logTime();
      _persist();
    }
    return ok == true;
  }

  // TSSC-EXAMUI-V1: a Hindi test offers "View in English" (the question is shown in English); an English test
  // offers "हिंदी में देखें" (the Hindi version is shown below the question).
  bool get _hiTest => (p.chapter?.lang ?? widget.lang) == 'hi';

  /// English / Hindi language sections have no other-language version to show.
  bool get _langSection =>
      p.chapter?.subject == 'english' || canonSubject(q.subjectRaw) == 'English' || RegExp(r'hindi|हिंदी|हिन्दी', caseSensitive: false).hasMatch(q.subjectRaw);

  // a General Hindi chapter test (hindi.*) is Hindi only: no language button
  bool get _langBtn => !(p.chapter?.chapterId.startsWith('hindi.') ?? false) && (_hiTest || (!_noTwin && !_langSection));

  Future<Map<int, Question>?> _loadHindi() async {
    final ch = p.chapter;
    if (ch == null) return loadHindiTwin(p.rules.mockId);
    if (ch.hi.isNotEmpty || ch.hiLoader == null) return ch.hi;
    try {
      return await ch.hiLoader!();
    } catch (_) {
      return null;
    }
  }

  Future<void> _toggleEnglish() async {
    if (_showEn) {
      setState(() => _showEn = false);
      return;
    }
    if (_en == null) {
      setState(() => _enLoading = true);
      final m = _hiTest ? (p.chapter != null ? p.chapter!.en : await loadEnglishTwin(p.rules.mockId)) : await _loadHindi();
      if (!mounted) return;
      setState(() => _enLoading = false);
      if (m == null) {
        _notice("Couldn't load the Hindi version. Check your connection and try again.");
        return;
      }
      _en = m;
    }
    if (!_hiTest && _en!.isEmpty) {
      setState(() => _noTwin = true);
      _notice('Hindi version is not available for this test');
      return;
    }
    if (_en![q.qNumOr(pr.current + 1)] == null) {
      _notice(_hiTest ? 'No English version of this question.' : 'Hindi version is not available for this question.');
      return;
    }
    setState(() => _showEn = true);
  }

  /// The Hindi version of the current question, shown below it on an English test.
  Widget _hindiPanel() {
    final h = _en![q.qNumOr(pr.current + 1)]!;
    return Container(
      margin: const EdgeInsets.only(top: 4, bottom: 8),
      padding: const EdgeInsets.fromLTRB(12, 10, 12, 10),
      decoration: BoxDecoration(color: bgc(const Color(0xFFEFF6FF)), borderRadius: BorderRadius.circular(14), border: Border.all(color: lnc(const Color(0xFFBFDBFE)))),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Text('हिंदी संस्करण', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF1D4ED8)))),
        const SizedBox(height: 6),
        Rich(questionHtml(h.text), size: 15.5, weight: FontWeight.w600),
        const SizedBox(height: 6),
        for (final k in q.keys)
          if (stripFigRef(h.option(k)).isNotEmpty)
            Padding(
              padding: const EdgeInsets.only(top: 4),
              child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text('$k)  ', style: TextStyle(fontWeight: FontWeight.w800, color: fgc(const Color(0xFF1D4ED8)))),
                Expanded(child: Rich(h.option(k), size: 15)),
              ]),
            ),
      ]),
    );
  }

  // colours of the palette states
  static const _answered = Color(0xFF16A34A);
  static const _notAnswered = Color(0xFFFEF9C3); // TSSC-EXAMUI-V1: visited but not answered = yellow
  static const _notAnsweredEdge = Color(0xFFEAB308);
  static const _markedC = Color(0xFF7C3AED);
  static const _naRed = Color(0xFFEF4444); // TSSC-EDQ-V1: Not Answered on the SSC screen

  Color _stateColor(int i) {
    if (_practice && pr.seen.contains(i)) {
      final s = _seenState(i);
      return s == 'right' ? _okC : (s == 'wrong' ? _badC : const Color(0xFF94A3B8));
    }
    final a = pr.answers[i] != null, m = pr.marked.contains(i);
    if (m) return _markedC;
    if (a) return _answered;
    if (pr.visited.contains(i)) return _edq ? _naRed : _notAnswered;
    return const Color(0xFFE2E8F0);
  }

  void _openPalette() {
    Widget sheet(BuildContext c) => StatefulBuilder(builder: (c, set) {
        final secs = p.sections.where((s) => s.from >= unit.from && s.to <= unit.to).toList();
        int count(bool Function(int) f) => [for (var i = unit.from; i <= unit.to; i++) if (f(i)) i].length;
        // TSSC-EXAMUI-V1: five statuses, each with a live count
        Widget legend(Color col, String t, int n, {Color? edge, bool dot = false}) => Row(mainAxisSize: MainAxisSize.min, children: [
              Stack(clipBehavior: Clip.none, children: [
                Container(width: 14, height: 14, decoration: BoxDecoration(color: bgc(col), borderRadius: BorderRadius.circular(4), border: edge == null ? null : Border.all(color: lnc(edge), width: 1.5))),
                if (dot) Positioned(right: -3, top: -3, child: CircleAvatar(radius: 3.5, backgroundColor: bgc(_answered))),
              ]),
              const SizedBox(width: 6),
              Text(t, style: const TextStyle(fontSize: 12.5, fontWeight: FontWeight.w600)),
              const SizedBox(width: 4),
              Text('$n', style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w900, color: fgc(const Color(0xFF0F172A)))),
            ]);
        Widget attRow(String l, int a, int t, {bool bold = false}) => Padding(
              padding: const EdgeInsets.symmetric(vertical: 2),
              child: Row(children: [
                Expanded(child: Text(l, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 12.5, fontWeight: bold ? FontWeight.w800 : FontWeight.w600, color: fgc(bold ? const Color(0xFF0F172A) : const Color(0xFF64748B))))),
                Text('$a / $t', style: TextStyle(fontSize: 12.5, fontWeight: bold ? FontWeight.w800 : FontWeight.w600, color: fgc(bold ? const Color(0xFF0F172A) : const Color(0xFF64748B)))),
              ]),
            );
        int att(int from, int to) => [for (var i = from; i <= to; i++) if (pr.answers[i] != null) i].length;
        return SafeArea(
          child: ConstrainedBox(
            constraints: BoxConstraints(maxHeight: MediaQuery.of(c).size.height * 0.8),
            child: Padding(
              padding: const EdgeInsets.fromLTRB(16, 12, 16, 12),
              child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                Center(child: Container(width: 40, height: 4, decoration: BoxDecoration(color: bgc(const Color(0xFFCBD5E1)), borderRadius: BorderRadius.circular(4)))),
                const SizedBox(height: 10),
                Text(unit.label, style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w800)),
                const SizedBox(height: 8),
                if (_practice)
                  Wrap(spacing: 12, runSpacing: 6, children: [
                    legend(_okC, 'Correct', _seenCount('right')),
                    legend(_badC, 'Wrong', _seenCount('wrong')),
                    legend(const Color(0xFF94A3B8), 'Solution seen, not answered', _seenCount('skip')),
                    legend(_answered, 'Chosen, not checked yet', count((i) => pr.answers[i] != null && !pr.seen.contains(i) && !pr.marked.contains(i))),
                    legend(_markedC, 'Marked for Review', count((i) => pr.marked.contains(i) && !pr.seen.contains(i))),
                  ])
                else
                Wrap(spacing: 12, runSpacing: 6, children: [
                  legend(_answered, 'Answered', count((i) => pr.answers[i] != null && !pr.marked.contains(i))),
                  legend(_edq ? _naRed : _notAnswered, 'Not Answered', count((i) => pr.answers[i] == null && pr.visited.contains(i) && !pr.marked.contains(i)), edge: _edq ? null : _notAnsweredEdge),
                  legend(const Color(0xFFE2E8F0), 'Not Visited', count((i) => pr.answers[i] == null && !pr.visited.contains(i) && !pr.marked.contains(i))),
                  legend(_markedC, 'Marked for Review', count((i) => pr.marked.contains(i) && pr.answers[i] == null)),
                  legend(_markedC, 'Answered & Marked', count((i) => pr.marked.contains(i) && pr.answers[i] != null), dot: true),
                ]),
                if (p.sections.length > 1)
                  Container(
                    margin: const EdgeInsets.only(top: 10),
                    padding: const EdgeInsets.fromLTRB(10, 7, 10, 7),
                    decoration: BoxDecoration(color: bgc(const Color(0xFFF8FAFC)), borderRadius: BorderRadius.circular(8), border: Border.all(color: lnc(const Color(0xFFE2E8F0)))),
                    child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                      Text('Attempted', style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF0F172A)))),
                      for (final s in p.sections) attRow(s.label, att(s.from, s.to), s.to - s.from + 1),
                      Divider(height: 8, color: lnc(const Color(0xFFE2E8F0))),
                      attRow('Total', att(0, p.questions.length - 1), p.questions.length, bold: true),
                    ]),
                  ),
                const SizedBox(height: 10),
                Flexible(
                  child: SingleChildScrollView(
                    child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      for (final s in secs) ...[
                        if (secs.length > 1) Padding(padding: const EdgeInsets.only(top: 6, bottom: 6), child: Text(s.label, style: TextStyle(fontWeight: FontWeight.w800, color: fgc(const Color(0xFF475569))))),
                        Wrap(spacing: 8, runSpacing: 8, children: [
                          for (var i = s.from; i <= s.to; i++)
                            InkWell(
                              borderRadius: BorderRadius.circular(10),
                              onTap: () {
                                Navigator.pop(c);
                                _go(i);
                              },
                              child: Container(
                                width: 44,
                                height: 44,
                                alignment: Alignment.center,
                                decoration: BoxDecoration(
                                  color: bgc(_stateColor(i)),
                                  borderRadius: BorderRadius.circular(10),
                                  border: i == pr.current
                                      ? Border.all(color: fgc(const Color(0xFF0F172A)), width: 2.5)
                                      : (_stateColor(i) == _notAnswered ? Border.all(color: lnc(_notAnsweredEdge), width: 1.5) : null),
                                ),
                                child: Stack(clipBehavior: Clip.none, children: [
                                  Text('${i + 1}', style: TextStyle(fontWeight: FontWeight.w800, color: fgc(_stateColor(i) == const Color(0xFFE2E8F0) || _stateColor(i) == _notAnswered ? const Color(0xFF334155) : Colors.white))),
                                  if (pr.marked.contains(i) && pr.answers[i] != null)
                                    Positioned(right: -10, top: -10, child: CircleAvatar(radius: 6, backgroundColor: bgc(_answered))),
                                ]),
                              ),
                            ),
                        ]),
                      ],
                    ]),
                  ),
                ),
                const SizedBox(height: 12),
                FilledButton(
                  onPressed: () {
                    Navigator.pop(c);
                    _confirmSubmitUnit();
                  },
                  style: FilledButton.styleFrom(backgroundColor: bgc(widget.exam.c1), minimumSize: const Size.fromHeight(50), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
                  child: Text(_practice ? 'Finish practice' : (_lastUnit ? 'Submit test' : 'Submit ${unit.label}'), style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
                ),
              ]),
            ),
          ),
        );
      });
    if (_edq) {
      // TSSC-EDQ-V1: the SSC screen has the question palette on the left
      showGeneralDialog<void>(
        context: context,
        barrierDismissible: true,
        barrierLabel: 'Close',
        barrierColor: Colors.black54,
        transitionDuration: const Duration(milliseconds: 220),
        pageBuilder: (c, a1, a2) => Align(
          alignment: Alignment.centerLeft,
          child: Material(
            color: bgc(Colors.white),
            clipBehavior: Clip.antiAlias,
            borderRadius: const BorderRadius.horizontal(right: Radius.circular(20)),
            child: SizedBox(
              width: (MediaQuery.sizeOf(c).width * .88).clamp(0.0, 380.0),
              height: double.infinity,
              child: SafeArea(right: false, child: Align(alignment: Alignment.topCenter, child: sheet(c))),
            ),
          ),
        ),
        transitionBuilder: (c, a, a2, child) => SlideTransition(
          position: Tween(begin: const Offset(-1, 0), end: Offset.zero).animate(CurvedAnimation(parent: a, curve: Curves.easeOutCubic)),
          child: child,
        ),
      );
    } else {
      showModalBottomSheet<void>(
        context: context,
        isScrollControlled: true,
        backgroundColor: bgc(Colors.white),
        shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
        builder: sheet,
      );
    }
  }

  String _clock(int s) => '${(s ~/ 60).toString().padLeft(2, '0')}:${(s % 60).toString().padLeft(2, '0')}';

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    final secs = p.sections.where((s) => s.from >= unit.from && s.to <= unit.to).toList();
    final shown = _showEn && _hiTest ? (_en?[q.qNumOr(pr.current + 1)] ?? q) : q;
    final left = pr.remaining[pr.unit];
    final neg = p.rules.neg(q, pr.current);
    final low = !pr.untimed && left <= 60;
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) async {
        if (didPop) return;
        if (await _confirmLeave() && context.mounted) Navigator.of(context).pop();
      },
      child: Container(
        decoration: softBg,
        child: Scaffold(
          backgroundColor: Colors.transparent,
          appBar: AppBar(
            backgroundColor: Colors.transparent,
            surfaceTintColor: Colors.transparent,
            scrolledUnderElevation: 0,
            automaticallyImplyLeading: false,
            toolbarHeight: _edq ? 66.0 : 58.0, // TSSC-COMPACT-V1: the Classic screen leaves more room for the question
            titleSpacing: 12,
            title: Row(children: [
              _sbtn(Icons.chevron_left_rounded, () => Navigator.of(context).maybePop(), 'Leave'),
              const SizedBox(width: 10),
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(widget.title, maxLines: 1, overflow: TextOverflow.ellipsis, style: baloo(17.5)),
                  Text(_subtitle, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 12.5, color: fgc(exam.c1), fontWeight: FontWeight.w800)),
                ]),
              ),
            ]),
            actions: [
              if (_practice)
                Container(
                  height: 40,
                  padding: const EdgeInsets.symmetric(horizontal: 10),
                  decoration: BoxDecoration(color: bgc(const Color(0xFFECFDF5)), borderRadius: BorderRadius.circular(14), border: Border.all(color: const Color(0xFF6EE7B7), width: 1.5)),
                  child: Row(children: [
                    Text('Practice', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 13, color: fgc(const Color(0xFF065F46)))),
                    const SizedBox(width: 7),
                    Icon(Icons.check, size: 15, color: fgc(_okC)),
                    Text('${_seenCount('right')}', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 14, color: fgc(_okC))),
                    const SizedBox(width: 6),
                    Icon(Icons.close, size: 15, color: fgc(_badC)),
                    Text('${_seenCount('wrong')}', style: TextStyle(fontWeight: FontWeight.w900, fontSize: 14, color: fgc(_badC))),
                  ]),
                )
              else
              Container(
                height: 40,
                padding: const EdgeInsets.symmetric(horizontal: 10),
                decoration: softCard(radius: 14).copyWith(color: bgc(low ? const Color(0xFFFEE2E2) : Colors.white)),
                child: Row(children: [
                  Icon(Icons.timer_outlined, size: 18, color: fgc(low ? const Color(0xFFDC2626) : exam.c1)),
                  const SizedBox(width: 4),
                  Text(pr.untimed ? 'Untimed' : _clock(left),
                      style: TextStyle(fontWeight: FontWeight.w900, fontSize: 15, fontFeatures: const [FontFeature.tabularFigures()], color: fgc(low ? const Color(0xFFDC2626) : softInk))),
                ]),
              ),
              const SizedBox(width: 6),
              if (_edq) ...[
                // TSSC-EDQ-V1: answered count at the top
                Tooltip(message: 'Answered', child: _pill('✓ ${pr.answers.length}/${p.questions.length}', const Color(0xFF166534), const Color(0xFFDCFCE7))),
                const SizedBox(width: 6),
              ],
              // TSSC-EDQ-PAUSE-V1 (2027-01-02): Pause on the SSC screen too, as on the website (never in a live challenge)
              if (!_live) ...[
                _sbtn(_paused ? Icons.play_arrow_rounded : Icons.pause_rounded, _togglePause, _paused ? 'Resume' : 'Pause'),
                const SizedBox(width: 6),
              ],
              _sbtn(AppTheme.dark ? Icons.light_mode_rounded : Icons.dark_mode_rounded, () => AppTheme.toggle(), AppTheme.dark ? 'Dark mode off' : 'Dark mode on'), // TSSC-DARK-V3
              // TSSC-COMPACT-V1: the Classic screen has a text size button here (Back still leaves the test);
              // the SSC screen has its Zoom buttons in the bar above the options; its Home button shows only where
              // there is room beside Pause (on phones the Leave arrow does the same job)
              if (_edq && (_live || MediaQuery.sizeOf(context).width >= 600)) ...[
                const SizedBox(width: 6),
                _sbtn(Icons.home_rounded, () async {
                  if (await _confirmLeave() && context.mounted) goHome(context);
                }, 'Home'),
              ] else if (!_edq) ...[
                const SizedBox(width: 6),
                _sbtn(Icons.text_fields_rounded, _textSizeSheet, 'Text size'),
              ],
              const SizedBox(width: 12),
            ],
          ),
          body: _paused
              ? Center(
                  child: Container(
                    margin: const EdgeInsets.all(24),
                    padding: const EdgeInsets.all(24),
                    decoration: softCard(radius: 24),
                    child: Column(mainAxisSize: MainAxisSize.min, children: [
                      Icon(Icons.pause_circle_filled_rounded, size: 64, color: fgc(exam.c1)),
                      const SizedBox(height: 10),
                      Text('Test paused', style: baloo(22)),
                      Text(pr.untimed ? 'Untimed practice' : '${_clock(left)} left in ${unit.label}', style: TextStyle(color: fgc(softMuted), fontWeight: FontWeight.w600)),
                      const SizedBox(height: 14),
                      FilledButton.icon(onPressed: _togglePause, style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size(160, 48)), icon: const Icon(Icons.play_arrow_rounded), label: const Text('Resume', style: TextStyle(fontWeight: FontWeight.w800))),
                    ]),
                  ),
                )
              : Column(children: [
                  if (p.sections.length > 1) _sectionStrip(),
                  Expanded(
                    child: _fitWrap(
                        shown,
                        Container(
                          padding: _edq ? const EdgeInsets.fromLTRB(16, 14, 16, 8) : const EdgeInsets.fromLTRB(13, 10, 13, 8),
                          decoration: softCard(radius: 24, glow: exam.c1),
                          child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                            Row(children: [
                              Text('Q ${pr.current + 1}', style: baloo(21)),
                              Text('  / ${p.questions.length}', style: const TextStyle(color: Color(0xFF8B8FB3), fontWeight: FontWeight.w800)),
                              // TSSC-QSAVE-V1 (2026-12-12): Save on every chapter-test question, any time (Testbook-style bookmark)
                              if (_qSaveKey().isNotEmpty)
                                IconButton(
                                  tooltip: 'Save for revision',
                                  visualDensity: VisualDensity.compact,
                                  onPressed: _saveBusy ? null : _toggleSave,
                                  icon: Icon(RevStore.isSaved(_qSaveKey()) ? Icons.bookmark : Icons.bookmark_border,
                                      color: fgc(const Color(0xFFC2410C)), size: 24),
                                ),
                              const Spacer(),
                              if (_langBtn)
                                Flexible(
                                  child: TextButton(
                                    onPressed: _enLoading ? null : _toggleEnglish,
                                    style: TextButton.styleFrom(visualDensity: VisualDensity.compact, foregroundColor: fgc(exam.c1), padding: const EdgeInsets.symmetric(horizontal: 8)),
                                    child: _enLoading
                                        ? const SizedBox(width: 16, height: 16, child: CircularProgressIndicator(strokeWidth: 2))
                                        : FittedBox(
                                            fit: BoxFit.scaleDown,
                                            child: Text(_hiTest ? (_showEn ? 'हिंदी' : 'View in English') : (_showEn ? 'हिंदी छिपाएँ' : 'हिंदी में देखें'),
                                                maxLines: 1, style: const TextStyle(fontWeight: FontWeight.w800)),
                                          ),
                                  ),
                                ),
                              _pill('+${_n(p.rules.posOf(q, pr.current))}', const Color(0xFF047857), const Color(0xFFD1FAE5)),
                              const SizedBox(width: 5),
                              _pill(neg == 0 ? '0' : '−${neg == 1 / 3 ? '1/3' : _n(neg)}', const Color(0xFFB91C1C), const Color(0xFFFEE2E2)),
                            ]),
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
                            const SizedBox(height: 8),
                            Rich(questionHtml(shown.text), size: _edq ? 16.5 : 15.5, weight: FontWeight.w600, height: _edq ? 1.45 : 1.36),
                            // TSSC-COMPACT-V1: on the Classic screen a figure takes at most about a third of the
                            // screen, so the options stay in view (tap the figure for its full size)
                            if (shown.imageUrl.isNotEmpty) Figure(shown.imageUrl, maxHeight: _edq ? 320.0 : (MediaQuery.sizeOf(context).height * .30).clamp(150.0, 320.0).toDouble()),
                            const SizedBox(height: 12),
                            if (_edq) ...[_edqBar(), const SizedBox(height: 10)], // TSSC-EDQ-V1
                            if (_imageOnly(shown))
                              _optionGrid(shown)
                            else
                              for (final k in q.keys) _option(k, shown),
                            if (_showEn && !_hiTest && _en?[q.qNumOr(pr.current + 1)] != null) _hindiPanel(),
                            if (_practice) ..._practiceBlock(),
                            Row(children: [
                              if (!_edq && pr.answers[pr.current] != null && !_locked)
                                TextButton.icon(
                                  onPressed: _clear,
                                  style: TextButton.styleFrom(foregroundColor: fgc(softMuted), visualDensity: VisualDensity.compact),
                                  icon: const Icon(Icons.backspace_outlined, size: 16),
                                  label: const Text('Clear', style: TextStyle(fontWeight: FontWeight.w700)),
                                ),
                              Expanded(child: ReportLink('Report a problem', () => showReport(context, exam: widget.exam, paper: p, index: pr.current, target: 'question'))),
                            ]),
                          ]),
                        )),
                  ),
                  Container(
                    decoration: BoxDecoration(
                      color: bgc(Colors.white),
                      borderRadius: const BorderRadius.vertical(top: Radius.circular(24)),
                      boxShadow: [BoxShadow(color: const Color(0xFF6366F1).withValues(alpha: .10), blurRadius: 24, offset: const Offset(0, -8))],
                    ),
                    child: SafeArea(
                      top: false,
                      child: Padding(
                        padding: const EdgeInsets.fromLTRB(12, 12, 12, 10),
                        child: _edq ? _edqBottom() : Row(children: [
                          _square(Icons.chevron_left_rounded, pr.current > unit.from ? () => _go(pr.current - 1) : null, 'Previous'),
                          const SizedBox(width: 8),
                          Expanded(
                            flex: 5,
                            child: OutlinedButton(
                              onPressed: _markNext,
                              style: OutlinedButton.styleFrom(
                                minimumSize: const Size.fromHeight(48),
                                padding: const EdgeInsets.symmetric(horizontal: 6),
                                foregroundColor: fgc(_markedC),
                                side: BorderSide(color: lnc(const Color(0xFFA78BFA)), width: 2),
                                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(15)),
                              ),
                              child: FittedBox(fit: BoxFit.scaleDown, child: Text(pr.marked.contains(pr.current) ? 'Unmark' : 'Mark & next', maxLines: 1, style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 14.5))),
                            ),
                          ),
                          const SizedBox(width: 8),
                          _square(Icons.grid_view_rounded, _openPalette, 'Question palette'),
                          const SizedBox(width: 8),
                          Expanded(
                            flex: 6,
                            child: Material(
                              color: Colors.transparent,
                              child: Ink(
                                height: 48,
                                decoration: BoxDecoration(
                                  borderRadius: BorderRadius.circular(15),
                                  gradient: LinearGradient(colors: [Color.lerp(exam.c1, Colors.white, .25)!, exam.c1], begin: Alignment.topCenter, end: Alignment.bottomCenter),
                                  boxShadow: [BoxShadow(color: exam.c1.withValues(alpha: .30), blurRadius: 14, offset: const Offset(0, 6))],
                                ),
                                child: InkWell(
                                  borderRadius: BorderRadius.circular(15),
                                  onTap: _next,
                                  child: Center(
                                    child: FittedBox(fit: BoxFit.scaleDown, child: Text(pr.current < unit.to ? (_practice ? 'Next' : 'Save & Next') : (_practice ? 'Finish' : (_lastUnit ? 'Submit' : 'Review')),
                                        maxLines: 1, style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w900, fontSize: 15))),
                                  ),
                                ),
                              ),
                            ),
                          ),
                        ]),
                      ),
                    ),
                  ),
                ]),
        ),
      ),
    );
  }

  String get _subtitle {
    String sec = unit.label;
    for (final s in p.sections) {
      if (pr.current >= s.from && pr.current <= s.to) sec = s.label;
    }
    if (p.units.length > 1) {
      final w = _unitWord;
      sec += ' · ${w[0].toUpperCase()}${w.substring(1)} ${pr.unit + 1} of ${p.units.length}';
    }
    return sec;
  }

  Widget _sbtn(IconData icon, VoidCallback? onTap, String tip) => Tooltip(
        message: tip,
        child: Material(
          color: Colors.transparent,
          child: Ink(
            decoration: softCard(radius: 14),
            child: InkWell(
              borderRadius: BorderRadius.circular(14),
              onTap: onTap,
              child: SizedBox(width: 40, height: 40, child: Icon(icon, color: fgc(widget.exam.c1), size: 24)),
            ),
          ),
        ),
      );

  Widget _square(IconData icon, VoidCallback? onTap, String tip) => Tooltip(
        message: tip,
        child: Material(
          color: bgc(Color.lerp(Colors.white, widget.exam.c1, onTap == null ? .05 : .12)),
          borderRadius: BorderRadius.circular(15),
          child: InkWell(
            borderRadius: BorderRadius.circular(15),
            onTap: onTap,
            child: SizedBox(width: 48, height: 48, child: Icon(icon, color: fgc(onTap == null ? const Color(0xFFCBD5E1) : widget.exam.c1), size: 24)),
          ),
        ),
      );

  Widget _pill(String t, Color fg, Color bg) => Container(
        padding: const EdgeInsets.symmetric(horizontal: 9, vertical: 3),
        decoration: BoxDecoration(color: bgc(bg), borderRadius: BorderRadius.circular(999)),
        child: Text(t, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w900, color: fgc(fg))),
      );

  Widget _sectionStrip() {
    final c1 = widget.exam.c1;
    return Padding(
      padding: const EdgeInsets.fromLTRB(14, 2, 14, 0),
      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        for (var i = 0; i < p.sections.length; i++)
          Builder(builder: (_) {
            final s = p.sections[i];
            final on = pr.current >= s.from && pr.current <= s.to;
            final inUnit = s.from >= unit.from && s.to <= unit.to;
            final done = s.to < unit.from;
            final bar = on ? null : (done ? Color.lerp(Colors.white, c1, .45) : (inUnit ? Color.lerp(Colors.white, c1, .28) : Color.lerp(Colors.white, c1, .10)));
            return Expanded(
              child: GestureDetector(
                onTap: inUnit && !on ? () => _go(s.from) : null,
                child: Padding(
                  padding: EdgeInsets.only(right: i == p.sections.length - 1 ? 0 : 6),
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Container(
                      height: 6,
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(6),
                        color: bgc(bar),
                        gradient: on ? LinearGradient(colors: [Color.lerp(c1, Colors.white, .3)!, c1]) : null,
                      ),
                    ),
                    const SizedBox(height: 4),
                    Text(s.label, maxLines: 1, overflow: TextOverflow.ellipsis,
                        style: TextStyle(fontSize: 11.5, fontWeight: FontWeight.w800, color: fgc(on ? c1 : (inUnit ? softMuted : const Color(0xFFA5A8C8))))),
                  ]),
                ),
              ),
            );
          }),
      ]),
    );
  }

  String _n(double v) => v == v.roundToDouble() ? '${v.round()}' : v.toStringAsFixed(2).replaceFirst(RegExp(r'0+$'), '');

  String _img(String k, Question shown) => shown.optionImage(k).isNotEmpty ? shown.optionImage(k) : q.optionImage(k);

  bool _imageOnly(Question shown) => q.keys.every((k) => stripFigRef(shown.option(k)).isEmpty && _img(k, shown).isNotEmpty);

  Widget _optionGrid(Question shown) {
    final exam = widget.exam;
    final keys = q.keys;
    Widget tile(String k) {
      final lc = _lockColor(k);
      final sel = !_locked && pr.answers[pr.current] == k;
      return Expanded(
        child: Material(
          color: bgc(lc != null ? Color.lerp(Colors.white, lc, 0.12) : (sel ? Color.lerp(Colors.white, exam.c1, 0.10) : const Color(0xFFF8FAFF))),
          borderRadius: BorderRadius.circular(18),
          child: InkWell(
            borderRadius: BorderRadius.circular(18),
            onTap: _edq ? _radioHint : () => _pick(k),
            child: Container(
              padding: const EdgeInsets.fromLTRB(8, 8, 8, 4),
              decoration: BoxDecoration(borderRadius: BorderRadius.circular(18), border: Border.all(color: lnc(lc ?? (sel ? exam.c1 : Colors.transparent)), width: 2)),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                _edq ? _radioLetter(k, sel) : _letter(k, sel, lc),
                SizedBox(height: 124, child: Center(child: Figure(_img(k, shown), maxHeight: 112, tapZoom: false))),
              ]),
            ),
          ),
        ),
      );
    }

    final rows = <Widget>[];
    for (var i = 0; i < keys.length; i += 2) {
      rows.add(Padding(
        padding: const EdgeInsets.only(bottom: 8),
        child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          tile(keys[i]),
          const SizedBox(width: 8),
          if (i + 1 < keys.length) tile(keys[i + 1]) else const Expanded(child: SizedBox()),
        ]),
      ));
    }
    return Column(children: rows);
  }

  Widget _option(String k, Question shown) {
    final lc = _lockColor(k);
    final sel = !_locked && pr.answers[pr.current] == k;
    final c1 = widget.exam.c1;
    final txt = stripFigRef(shown.option(k));
    final img = _img(k, shown);
    return Padding(
      key: _optKeys.putIfAbsent(k, () => GlobalKey()),
      padding: const EdgeInsets.only(bottom: 10),
      child: Material(
        color: Colors.transparent,
        child: Ink(
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(18),
            color: bgc(lc != null ? Color.lerp(Colors.white, lc, 0.10) : (sel ? null : const Color(0xFFF8FAFF))),
            gradient: sel ? LinearGradient(colors: [bgc(Color.lerp(Colors.white, c1, .06)!), bgc(Color.lerp(Colors.white, c1, .14)!)], begin: Alignment.topCenter, end: Alignment.bottomCenter) : null,
            border: Border.all(color: lnc(lc ?? (sel ? c1 : Colors.transparent)), width: 2),
          ),
          child: InkWell(
            borderRadius: BorderRadius.circular(18),
            onTap: _edq ? _radioHint : () => _pick(k),
            child: Padding(
              padding: EdgeInsets.all(_edq ? 11.0 : 8.0),
              child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                _edq ? _radioLetter(k, sel) : _letter(k, sel, lc),
                const SizedBox(width: 12),
                Expanded(
                  child: Padding(
                    padding: const EdgeInsets.only(top: 5),
                    child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      if (txt.isNotEmpty) Rich(contentHtml(txt), size: _edq ? 16.0 : 15.0, weight: FontWeight.w600, height: _edq ? 1.45 : 1.36),
                      if (img.isNotEmpty) Figure(img, maxHeight: txt.isEmpty ? 130 : 100, tapZoom: false),
                    ]),
                  ),
                ),
              ]),
            ),
          ),
        ),
      ),
    );
  }

  // TSSC-FITQ-V1 ─ fit plain questions to the screen
  static final _longRx = RegExp(r'passage|cloze|comprehension|blank\s*(?:no\.?|number)?\s*\(?\d|गद्यांश|पद्यांश|अनुच्छेद', caseSensitive: false);

  bool _plainQ(Question shown) {
    if (shown.imageUrl.isNotEmpty || q.imageUrl.isNotEmpty) return false;
    if (q.keys.any((k) => _img(k, shown).isNotEmpty)) return false;
    final t = shown.text;
    if (t.contains('<img') || t.contains('<table')) return false;
    final plain = t.replaceAll(RegExp(r'<[^>]*>'), ' ').replaceAll(RegExp(r'\s+'), ' ').trim();
    if (plain.length > 700 || _longRx.hasMatch(plain)) return false;
    return true;
  }

  Widget _fitWrap(Question shown, Widget card) {
    final size = MediaQuery.sizeOf(context);
    final zoomed = _zoom != 1; // TSSC-EDQ-V1: Zoom In / Zoom Out; TSSC-COMPACT-V1: the Classic screen's text size too
    if (zoomed) {
      final mq = MediaQuery.of(context);
      card = MediaQuery(data: mq.copyWith(textScaler: TextScaler.linear(mq.textScaler.scale(16) / 16 * _zoom)), child: card);
    }
    final key = '${pr.current}|$_showEn|$_locked|${size.width.round()}x${size.height.round()}|${_en != null}|$_zoom';
    final plain = !zoomed && _plainQ(shown);
    if (key != _fitFor) {
      _fit = 1;
      _fitFor = key;
      if (plain) WidgetsBinding.instance.addPostFrameCallback((_) => _measureFit(key));
    }
    // TSSC-COMPACT-V1: less empty edge on the Classic screen; on a tablet the card keeps a readable width in the middle
    final edge = size.width > 860 ? (size.width - 820) / 2 : (_edq ? 14.0 : 8.0);
    final pad = EdgeInsets.fromLTRB(edge, _edq ? 10.0 : 6.0, edge, _edq ? 16.0 : 12.0);
    if (plain && _fit < 1) {
      return LayoutBuilder(builder: (context, bc) {
        final w = bc.maxWidth;
        return SizedBox.expand(
          child: FittedBox(
            fit: BoxFit.scaleDown,
            alignment: Alignment.topCenter,
            child: SizedBox(width: w / _fit, child: Padding(padding: pad, child: card)),
          ),
        );
      });
    }
    return ListView(key: _listKey, controller: _scroll, padding: pad, children: [card]);
  }

  void _measureFit(String key) {
    if (!mounted || key != _fitFor || _fit != 1 || !_scroll.hasClients) return;
    final pos = _scroll.position;
    final view = pos.viewportDimension;
    final extra = pos.maxScrollExtent;
    if (extra <= 0.5 || view <= 0) return;
    final ks = q.keys;
    if (ks.length >= 3) {
      // Fit only when everything up to the third-last option is already on screen,
      // i.e. just the last one or two options are partly or fully hidden.
      final listBox = _listKey.currentContext?.findRenderObject() as RenderBox?;
      final optBox = _optKeys[ks[ks.length - 3]]?.currentContext?.findRenderObject() as RenderBox?;
      if (listBox == null || optBox == null || !listBox.hasSize || !optBox.hasSize) return;
      final bottom = optBox.localToGlobal(Offset(0, optBox.size.height)).dy - listBox.localToGlobal(Offset.zero).dy + pos.pixels;
      if (bottom > view + 1) return;
    }
    final f = view / (view + extra);
    if (f < 0.68) return; // too much to shrink — keep normal scrolling
    setState(() => _fit = f);
  }

  // TSSC-EDQ-V1: the action bar above the options on the SSC screen
  Widget _edqBar() {
    final hasAns = pr.answers[pr.current] != null;
    final shape = RoundedRectangleBorder(borderRadius: BorderRadius.circular(12));
    return Container(
      padding: const EdgeInsets.all(8),
      decoration: BoxDecoration(color: bgc(const Color(0xFFF8FAFC)), borderRadius: BorderRadius.circular(14), border: Border.all(color: lnc(const Color(0xFFE2E8F0)))),
      child: Column(children: [
        Row(children: [
          _square(Icons.zoom_out_rounded, () => _setZoom(-1), 'Zoom out'),
          const SizedBox(width: 6),
          _square(Icons.zoom_in_rounded, () => _setZoom(1), 'Zoom in'),
          const Spacer(),
          OutlinedButton(
            onPressed: hasAns ? _clear : null,
            style: OutlinedButton.styleFrom(minimumSize: const Size(0, 44), foregroundColor: fgc(const Color(0xFF475569)), shape: shape),
            child: const Text('Clear Response', style: TextStyle(fontWeight: FontWeight.w800)),
          ),
        ]),
        const SizedBox(height: 8),
        Row(children: [
          Expanded(
            child: OutlinedButton(
              onPressed: _markReviewNext,
              style: OutlinedButton.styleFrom(
                minimumSize: const Size.fromHeight(46),
                padding: const EdgeInsets.symmetric(horizontal: 6),
                foregroundColor: fgc(_markedC),
                side: BorderSide(color: lnc(const Color(0xFFA78BFA)), width: 2),
                shape: shape,
              ),
              child: const FittedBox(fit: BoxFit.scaleDown, child: Text('Mark for Review & Next', maxLines: 1, style: TextStyle(fontWeight: FontWeight.w800))),
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: FilledButton(
              onPressed: _saveNext,
              style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(46), backgroundColor: bgc(const Color(0xFF16A34A)), shape: shape),
              child: const FittedBox(fit: BoxFit.scaleDown, child: Text('Save & Next', maxLines: 1, style: TextStyle(fontWeight: FontWeight.w900, color: Colors.white))),
            ),
          ),
        ]),
      ]),
    );
  }

  // TSSC-EDQ-V1: bottom bar on the SSC screen — Previous, Question Palette, Submit
  Widget _edqBottom() {
    final c1 = widget.exam.c1;
    final shape = RoundedRectangleBorder(borderRadius: BorderRadius.circular(15));
    return Row(children: [
      _square(Icons.chevron_left_rounded, pr.current > unit.from ? () => _go(pr.current - 1) : null, 'Previous'),
      const SizedBox(width: 8),
      Expanded(
        child: OutlinedButton.icon(
          onPressed: _openPalette,
          style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(48), padding: const EdgeInsets.symmetric(horizontal: 6), foregroundColor: fgc(c1), side: BorderSide(color: lnc(c1), width: 1.5), shape: shape),
          icon: const Icon(Icons.grid_view_rounded, size: 20),
          label: const FittedBox(fit: BoxFit.scaleDown, child: Text('Question Palette', maxLines: 1, style: TextStyle(fontWeight: FontWeight.w800))),
        ),
      ),
      const SizedBox(width: 8),
      Expanded(
        child: FilledButton(
          onPressed: _confirmSubmitUnit,
          style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(48), padding: const EdgeInsets.symmetric(horizontal: 6), backgroundColor: bgc(const Color(0xFF1E293B)), shape: shape),
          child: FittedBox(fit: BoxFit.scaleDown, child: Text(_lastUnit ? 'Submit Test' : 'Submit ${unit.label}', maxLines: 1, style: const TextStyle(fontWeight: FontWeight.w900))),
        ),
      ),
    ]);
  }

  // TSSC-EDQ-V1: a radio circle (the only part that selects) next to the option letter
  Widget _radioLetter(String k, bool sel) {
    const blue = Color(0xFF2563EB);
    return Row(mainAxisSize: MainAxisSize.min, children: [
      Semantics(
        button: true,
        selected: sel,
        label: 'Choose option $k',
        child: InkResponse(
          onTap: () => _pick(k),
          radius: 24,
          child: SizedBox(
            width: 40,
            height: 40,
            child: Center(
              child: Container(
                width: 22,
                height: 22,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  color: bgc(Colors.white),
                  border: Border.all(color: lnc(sel ? blue : const Color(0xFF64748B)), width: sel ? 7 : 2),
                ),
              ),
            ),
          ),
        ),
      ),
      const SizedBox(width: 4),
      _letter(k, sel),
    ]);
  }

  Widget _letter(String k, bool sel, [Color? lock]) {
    if (lock != null) {
      return Container(
        width: 34,
        height: 34,
        alignment: Alignment.center,
        decoration: BoxDecoration(borderRadius: BorderRadius.circular(12), color: bgc(lock)),
        child: Text(k, style: const TextStyle(fontWeight: FontWeight.w900, fontSize: 15, color: Colors.white)),
      );
    }
    final c1 = widget.exam.c1;
    return Container(
      width: 34,
      height: 34,
      alignment: Alignment.center,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(12),
        color: bgc(sel ? null : Colors.white),
        gradient: sel ? LinearGradient(colors: [Color.lerp(c1, Colors.white, .25)!, c1], begin: Alignment.topCenter, end: Alignment.bottomCenter) : null,
        boxShadow: [BoxShadow(color: (sel ? c1 : const Color(0xFF6366F1)).withValues(alpha: sel ? .35 : .12), blurRadius: sel ? 10 : 6, offset: const Offset(0, 3))],
      ),
      child: Text(k, style: TextStyle(fontWeight: FontWeight.w900, fontSize: 15, color: fgc(sel ? Colors.white : c1))),
    );
  }
}
