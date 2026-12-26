import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../ui/dark.dart';
import '../ui/nav.dart';

import '../billing.dart';
import '../data.dart';
import '../test/engine.dart';
import '../test/test_screen.dart';
import '../ui/sect_note.dart';
import '../ui/soft.dart';
import '../ui/soft_list.dart';
import '../ui/levels.dart';
import 'dash/logic.dart' show attDate, n1, marksOf, maxOf;
import 'dash/pages.dart' show showDoneSheet;

/// The subject (or section) choices of an exam's mocks: key, label, icon, colour.
List<(String, String, IconData, Color)> subjectChoices(Exam e) {
  // TSSC-SM-SECTEST-V1: an exam with its own section tests (RRB Station Master) lists those
  if (e.secTests.isNotEmpty) {
    const look = [(Icons.calculate, Color(0xFFEA580C)), (Icons.bar_chart, Color(0xFF0369A1)), (Icons.psychology, Color(0xFF7C3AED)), (Icons.extension, Color(0xFF047857))];
    return [for (var i = 0; i < e.secTests.length; i++) (e.secTests[i].key, e.secTests[i].name, look[i % look.length].$1, look[i % look.length].$2)];
  }
  final all = [
    ('quant', e.maths ? 'Maths' : 'Quant', Icons.calculate, const Color(0xFFEA580C)),
    ('reasoning', 'Reasoning', Icons.psychology, const Color(0xFF7C3AED)),
    ('gk', 'Gen. Awareness', Icons.public, const Color(0xFF047857)),
    ('english', e.partD ? 'English / Hindi' : 'English', Icons.menu_book, const Color(0xFF0369A1)),
  ];
  return [for (final s in all) if (e.subjects.contains(s.$1)) s];
}

/// TSSC-T2-SUBJ-V1: the sections of a Tier 2 mock (SSC CGL / CHSL), in paper order.
const tier2Choices = [
  ('quant', 'Quant', Icons.calculate, Color(0xFFEA580C)),
  ('reasoning', 'Reasoning', Icons.psychology, Color(0xFF7C3AED)),
  ('english', 'English', Icons.menu_book, Color(0xFF0369A1)),
  ('gk', 'Gen. Awareness', Icons.public, Color(0xFF047857)),
  ('computer', 'Computer', Icons.computer, Color(0xFF0E7490)),
];

/// Section choices for one tier: Tier 2 has its own five; Paper II / III (Statistics, AAO) have none.
List<(String, String, IconData, Color)> subjectChoicesFor(Exam e, int tier) => tier == 2 && e.tier2 ? tier2Choices : (tier == 1 ? subjectChoices(e) : const []);

/// TSSC-MOCKYEARS-V1: the year tabs of a mock list, each with its number of mocks (as on the PYQ list, without "All years").
class MockYearChips extends StatelessWidget {
  final Exam exam;
  final List<MockItem> mocks;
  final List<String> years;
  final String picked;
  final void Function(String) onPick;
  const MockYearChips({super.key, required this.exam, required this.mocks, required this.years, required this.picked, required this.onPick});

  @override
  Widget build(BuildContext context) {
    // TSSC-LEVELS-V1: the year is a band with a "Change year" list; each year says what is live in it
    String line(String y) {
      final inYear = mocks.where((m) => mockYearOf(exam, m) == y).toList();
      if (inYear.isEmpty) return '';
      final lv = mockLevelDef(exam, inYear.first.tier, y);
      if (lv == null || !hasLevelTabs(exam, inYear.first.tier, y, mocks)) return '${inYear.length} mocks live';
      final t = inYear.where((m) => m.n >= lv.topper).length, sl = inYear.length - t;
      return 'Selection $sl${lv.sel > 0 ? ' of ${lv.sel}' : ''} live · Topper $t${lv.top > 0 ? ' of ${lv.top}' : ''} live';
    }

    return YearBand(year: picked, years: [for (final y in years) (y, line(y))], onPick: onPick);
  }
}

/// Subject-wise mocks: one subject section of each Tier 1 mock (website: mock-test-subject.html).
class SubjectMocksScreen extends StatefulWidget {
  final User user;
  final Exam exam;
  final List<MockItem> mocks;
  final bool hasPass;
  final bool paid;
  final Set<String> attempted;
  final VoidCallback onReturn;
  final VoidCallback onBuy;
  /// Shown inside the Mocks tab (no page of its own): [onFull] is the "Full mock" chip.
  final bool embedded;
  final String initialSubject;
  final VoidCallback? onFull;
  final int tier; // 1 or 2 (SSC CGL / CHSL Tier 2)
  final void Function(int)? onTier; // tier changed with the tabs on this screen
  final String year; // TSSC-MOCKYEARS-V1: the year tab picked ('' = newest)
  final void Function(String)? onYear;
  const SubjectMocksScreen({super.key, this.embedded = false, this.initialSubject = '', this.onFull, this.tier = 1, this.onTier, this.year = '', this.onYear, required this.user, required this.exam, required this.mocks, required this.hasPass, required this.paid, required this.attempted, required this.onReturn, required this.onBuy});

  @override
  State<SubjectMocksScreen> createState() => _SubjectMocksScreenState();
}

class _SubjectMocksScreenState extends State<SubjectMocksScreen> {
  late int _tier = widget.exam.tier2 && widget.tier == 2 ? 2 : 1;
  late String _year = widget.year;
  bool _topper = false; // TSSC-LEVELS-V1: Topper Level picked (a year whose section tests are papers of their own)
  late String _subject = _subjects.any((s) => s.$1 == widget.initialSubject) ? widget.initialSubject : (_subjects.isEmpty ? '' : _subjects.first.$1); // TSSC-SM-APP-V1: no subjects, no crash
  late Set<String> _attempted = widget.attempted;
  Map<String, Map<String, dynamic>> _last = {};

  @override
  void initState() {
    super.initState();
    _loadPaused();
    _loadLast();
  }

  Future<void> _loadLast() async {
    try {
      final list = await loadAttempts(widget.user.uid);
      final m = <String, Map<String, dynamic>>{};
      for (final a in list) {
        final id = '${a['mockId'] ?? ''}';
        if (id.contains('__')) m.putIfAbsent(id.replaceAll(RegExp(r'_(en|hi)__'), '__'), () => a);
      }
      if (mounted) setState(() => _last = m);
    } catch (_) {}
  }

  List<(String, String, IconData, Color)> get _subjects => subjectChoicesFor(widget.exam, _tier);

  Map<String, List<String>> _paused = {}; // sections left half-way: "<base>__<subject>" -> [lang, partD]
  void _loadPaused() => loadInProgress(widget.user.uid).then((r) {
        if (mounted) setState(() => _paused = r);
      });
  bool _isPaused(MockItem m) => _paused.containsKey('${mockBase(widget.exam, m)}__$_subject');

  bool _open(MockItem m) => widget.hasPass || livePasses.value.contains(widget.exam.pass) || isFreeMock(widget.exam, m); // TSSC-LIVEPASS-V2

  bool _done(MockItem m) {
    final base = mockBase(widget.exam, m);
    return _attempted.contains('${base}_en__$_subject') || _attempted.contains('${base}_hi__$_subject');
  }

  Future<void> _start(MockItem m) async {
    final exam = widget.exam;
    if (!_open(m)) {
      Billing.I.lockedWhat = '${mockBase(exam, m)} ($_subject)'; // TSSC-LOCKTAP-V1
      widget.onBuy();
      return;
    }
    var lang = m.en ? 'en' : 'hi';
    final saved = _paused['${mockBase(exam, m)}__$_subject'];
    if (saved != null) {
      lang = saved[0];
    } else if (m.en && m.hi) {
      final picked = await showModalBottomSheet<String>(
        context: context,
        backgroundColor: bgc(Colors.white),
        shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
        builder: (c) => SafeArea(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(16, 16, 16, 12),
            child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Text('${tierWord(m.tier, exam)}${levelWordAt(exam, m.tier, m.n)}Mock ${mockNo(exam, m)} · ${_label()}', style: TextStyle(fontSize: 17, fontWeight: FontWeight.w800, color: fgc(exam.ink))),
              const SizedBox(height: 12),
              Row(children: [
                for (final l in const [('en', 'English'), ('hi', 'हिंदी')]) ...[
                  Expanded(
                    child: FilledButton(
                      onPressed: () => Navigator.pop(c, l.$1),
                      style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(50)),
                      child: Text(l.$2, style: const TextStyle(fontWeight: FontWeight.w800, fontSize: 16)),
                    ),
                  ),
                  if (l.$1 == 'en') const SizedBox(width: 10),
                ],
              ]),
            ]),
          ),
        ),
      );
      if (picked == null || !mounted) return;
      lang = picked;
    }
    final full = '${mockBase(exam, m)}_$lang';
    await Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => TestFlow(
        user: widget.user,
        exam: exam,
        mockId: '${full}__$_subject',
        lang: lang,
        paid: widget.paid || hasLivePass,
        title: '${exam.name} ${mockYearTag(exam, m)}${tierWord(m.tier, exam)}${levelWordAt(exam, m.tier, m.n)}Mock ${mockNo(exam, m)} · ${_label()}',
        loader: () => loadPaper(full, lang, subject: _subject, title: '${exam.name} ${mockYearTag(exam, m)}${tierWord(m.tier, exam)}${levelWordAt(exam, m.tier, m.n)}Mock ${mockNo(exam, m)}'),
      ),
    ));
    widget.onReturn();
    final a = await loadAttempted(widget.user.uid);
    if (mounted) setState(() => _attempted = a);
    _loadLast();
    _loadPaused();
  }

  String _label() => _subjects.firstWhere((s) => s.$1 == _subject).$2;

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    final tierMocks = widget.mocks.where((m) => m.tier == _tier).toList();
    // TSSC-MOCKYEARS-V1: one year's series at a time, the newest first
    final years = mockYearsIn(exam, tierMocks);
    final yr = mockYearPick(years, _year);
    final yearMocks = yr.isEmpty ? tierMocks : tierMocks.where((m) => mockYearOf(exam, m) == yr).toList();
    // TSSC-LEVELS-V1: section tests come from the Selection Level mocks; Topper Level joins only in a year whose
    // section tests are papers of their own ("sect": "separate")
    const noLevels = MockLevel('', '', 0, 0, 0, 0, true, false, [], []);
    final lv = mockLevelDef(exam, _tier, yr) ?? noLevels;
    final lvTabs = hasLevelTabs(exam, _tier, yr, tierMocks);
    final top = lvTabs && !lv.sectSame && _topper;
    final mocks = lv.topper > 0 ? yearMocks.where((m) => (m.n >= lv.topper) == top).toList() : yearMocks;
    final lvNext = [for (final x in top ? lv.nextTop : lv.nextSel) if (x.$1 > mocks.length) x];
    final cm = comingOf(exam, _tier, widget.mocks, year: yr, topper: lv.topper > 0 ? top : null); // TSSC-COMING-V1
    final notes = lv.sectSame; // TSSC-SECTNOTE-V5: the list follows its own year (2026 keeps the notes, a "separate" year has none); a year with separate section papers shows no "same as the full mock" notes
    final subj = _subjects.firstWhere((s) => s.$1 == _subject);
    final mins = mocks.isEmpty ? 15 : subjectMockMinutes(_minKey, _subject);
    final done = mocks.where(_done).length;
    final list = ListView(padding: widget.embedded ? const EdgeInsets.fromLTRB(16, 8, 16, 14) : EdgeInsets.fromLTRB(12, 10, 12, 16 + MediaQuery.of(context).padding.bottom), children: [
          // TSSC-SECTNOTE-V2: first thing on the list, blinking
          if (notes) SectNote(text: lvTabs ? SectNote.listLevels : SectNote.list, margin: const EdgeInsets.only(bottom: 12)),
          SoftSummary(
            icon: 'puzzle',
            title: '${subj.$2} · $done of ${mocks.length} done',
            progress: mocks.isEmpty ? 0 : done / mocks.length,
            sub: 'The ${subj.$2} section of each mock · $mins min',
            accent: exam.c1,
            pct: true,
          ),
          const SizedBox(height: 12),
          // TSSC-T2-SUBJ-V1: Tier 1 / Tier 2 on the section tests too
          if (exam.tier2) ...[
            SoftTabs(
              items: [('Tier 1 (${widget.mocks.where((m) => m.tier == 1).length})', Icons.emoji_events_outlined), ('Tier 2 (${widget.mocks.where((m) => m.tier == 2).length})', Icons.layers_outlined)],
              index: _tier - 1,
              accent: exam.c1,
              onTap: (i) {
                setState(() {
                  _tier = i + 1;
                  if (!_subjects.any((x) => x.$1 == _subject)) _subject = _subjects.first.$1;
                });
                widget.onTier?.call(_tier);
              },
            ),
            const SizedBox(height: 12),
          ],
          if (years.isNotEmpty)
            MockYearChips(
              exam: exam,
              mocks: tierMocks,
              years: years,
              picked: yr,
              onPick: (y) {
                setState(() => _year = y);
                widget.onYear?.call(y);
              },
            ),
          if (lvTabs)
            LevelTabs(
              topper: top,
              selSub: lv.sectSame ? '${lv.sel > 0 ? lv.sel : mocks.length} mocks, section-wise' : 'Section tests',
              topSub: lv.sectSame ? 'Full mocks only' : 'Section tests',
              topLocked: lv.sectSame,
              topNew: lv.topNew,
              onPick: (t) => setState(() => _topper = t),
              onLocked: () => ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Topper Level mocks are full papers only. Section tests come from the Selection Level mocks.'))),
            ),
          SubjectTiles(
            items: [if (widget.embedded) ('', 'Full Mock'), for (final s in _subjects) (s.$1, s.$2)],
            selected: _subject,
            accent: exam.c1,
            onTap: (k) => k.isEmpty ? widget.onFull?.call() : setState(() => _subject = k),
          ),
          // TSSC-COMING-V2: "33 of 50 live" on top of every list that has a plan
          if (cm.known)
            LiveStatus(
              live: cm.live,
              total: cm.total,
              right: cm.left == 0 ? 'All section tests are live' : (cm.nextBy.isNotEmpty ? '${cm.left} more · next by ${cm.nextBy}' : '${cm.left} more coming'),
              accent: lvTabs ? (top ? topColor : selColor) : exam.c1,
            ),
          if (mocks.isNotEmpty && notes) const SectMini(), // TSSC-SECTNOTE-V3: short reminder right above the cards
          if (mocks.isEmpty) const Padding(padding: EdgeInsets.all(30), child: Center(child: Text('Mocks are loading or not released yet.'))),
          for (var i = 0; i < mocks.length; i++) _row(mocks[i], i, lvTabs, notes),
          for (final x in cm.batches.isNotEmpty ? const <(int, String)>[] : lvNext.take(3)) SoonRow(title: '${tierWord(_tier, exam)}${top ? 'Topper ' : ''}Mock ${x.$1.toString().padLeft(2, '0')} · ${subj.$2}', sub: 'Section test · $mins min', on: x.$2),
          // TSSC-COMING-V1: the section tests still to come (one from every mock of this list)
          if (cm.known) ComingBox(live: cm.live, total: cm.total, batches: cm.batches, noun: '${subj.$2} section tests'),
        ]);
    if (widget.embedded) return list;
    return examTheme(
      context,
      exam,
      Scaffold(
        backgroundColor: bgc(softBgTop),
        appBar: softAppBar('Subject Mocks'),
        body: list,
      ),
    );
  }

  String get _minKey => _tier == 2 ? '${widget.exam.id}_tier2_' : '${widget.exam.id}_';

  Widget _row(MockItem m, int i, bool levels, bool notes) {
    final exam = widget.exam;
    final open = _open(m), done = _done(m), free = isFreeMock(exam, m);
    final a = _last['${mockBase(exam, m)}__$_subject'];
    final state = !open ? RowState.locked : (_isPaused(m) ? RowState.progress : (done ? RowState.done : RowState.todo));
    final mins = subjectMockMinutes(_minKey, _subject);
    final langs = [if (m.en) 'EN', if (m.hi) 'हिंदी'].join(', ');
    final title = '${tierWord(m.tier, exam)}${levelWordAt(exam, m.tier, m.n)}Mock ${mockNo(exam, m).toString().padLeft(2, '0')} · ${_label()}';
    return TestRow(
      tags: [if (free) const SoftTag.free() else const SoftTag.premium()],
      title: title,
      sub: '${!notes ? 'Section test' : (levels ? 'From Selection Level Mock ${mockNo(exam, m)}' : 'From full Mock ${mockNo(exam, m)}')}${langs.isNotEmpty ? ' · $langs' : ''}',
      meta: [
        if (state == RowState.done && a != null) (Icons.calendar_today_outlined, attDate(attemptMs(a))) else (Icons.help_outline_rounded, 'Sectional'),
        (Icons.schedule_rounded, '$mins min'),
      ],
      state: state,
      score: state == RowState.done && a != null ? '${n1(marksOf(a))} / ${n1(maxOf(a))}' : null,
      accent: exam.c1,
      bar: rowBar(i),
      onTap: () => state == RowState.done ? showDoneSheet(context, user: widget.user, exam: exam, a: a, title: '${exam.name} $title', onRetake: () => _start(m)) : _start(m),
      onAction: state == RowState.done ? () => _start(m) : null,
    );
  }

}
