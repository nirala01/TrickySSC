// TSSC-CARDS-V2: the screen of a Home card written in catalog.json (an exam's "cards").
//
// One screen for every such card, so a new card needs no app update:
//   * its own list of tests ("Top Questions Set 01"), on the normal test screen
//   * optional tabs, like the website page: Quant, Reasoning, English, GK  (list "tabs")
//   * optional notes for each item: "Read here" beside "Attempt test"       (list "read")
//
// Notes live on trickyssc.com in the folder the list names in "read":
//   <read>/index.json   {"items": [{"n": 1, "title": "Percentage shortcuts", "sub": "10 tricks"}]}
//   <read>/<n>.json     {"parts": [{"title": "Trick 1", "html": "..."}]}     (the same shape as the current affairs notes)
// An item can have notes only, a test only, or both.
import 'dart:convert';

import 'package:flutter/material.dart';
import '../ui/dark.dart';
import '../ui/note_parts.dart';
import 'package:flutter_widget_from_html_core/flutter_widget_from_html_core.dart';
import 'package:http/http.dart' as http;

import '../billing.dart';
import '../data.dart';
import '../ui/nav.dart';
import '../ui/soft.dart';
import '../ui/soft_list.dart';
import '../ui/levels.dart';
import 'dash/logic.dart';
import 'dash/ui.dart' show cutNote;

const _site = 'https://trickyssc.com/';

Future<Map<String, dynamic>?> _json(String path) async {
  try {
    final r = await http.get(Uri.parse('$_site$path?t=${DateTime.now().millisecondsSinceEpoch ~/ 600000}')).timeout(const Duration(seconds: 12));
    if (r.statusCode != 200) return null;
    final j = jsonDecode(utf8.decode(r.bodyBytes));
    return j is Map<String, dynamic> ? j : null;
  } catch (_) {
    return null;
  }
}

/// A JSON file of trickyssc.com (null when it cannot be read).
Future<Map<String, dynamic>?> siteJson(String path) => _json(path);

class CardScreen extends StatefulWidget {
  final Exam exam;
  final CardDef card;
  final PaperDef list;
  final int tier;
  final Listenable rev; // the Home screen's data changed (a test was finished, the pass arrived)
  final List<MockItem>? Function() mocks; // this card's tests; null while loading
  final bool Function() failed;
  final bool Function() hasPass;
  final Set<String> Function() attempted;
  final Map<String, Map<String, dynamic>> Function() last;
  final bool Function(MockItem) isOpen;
  final bool Function(MockItem) resuming;
  final void Function(MockItem) onStart;
  final void Function(MockItem) onRetake;
  final VoidCallback onLocked;
  final VoidCallback onRetry;
  const CardScreen({
    super.key,
    required this.exam,
    required this.card,
    required this.list,
    required this.tier,
    required this.rev,
    required this.mocks,
    required this.failed,
    required this.hasPass,
    required this.attempted,
    required this.last,
    required this.isOpen,
    required this.resuming,
    required this.onStart,
    required this.onRetake,
    required this.onLocked,
    required this.onRetry,
  });

  @override
  State<CardScreen> createState() => _CardScreenState();
}

class _CardScreenState extends State<CardScreen> {
  int _tab = 0;
  Map<int, (String, String)> _notes = const {}; // stored number -> title, sub (items that have notes)
  bool _notesLoaded = false;

  @override
  void initState() {
    super.initState();
    _loadNotes();
  }

  Future<void> _loadNotes() async {
    final read = widget.list.read;
    if (read.isEmpty) {
      _notesLoaded = true;
      return;
    }
    final j = await _json('$read/index.json');
    final out = <int, (String, String)>{};
    for (final x in (j?['items'] as List? ?? const [])) {
      if (x is Map && x['n'] is num) out[(x['n'] as num).toInt()] = ('${x['title'] ?? ''}'.trim(), '${x['sub'] ?? ''}'.trim());
    }
    if (mounted) {
      setState(() {
        _notes = out;
        _notesLoaded = true;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return examTheme(
      context,
      widget.exam,
      Scaffold(
        backgroundColor: bgc(const Color(0xFFEEF2FF)),
        appBar: softAppBar(widget.card.title),
        body: SafeArea(child: ListenableBuilder(listenable: widget.rev, builder: (context, _) => _body(context))),
      ),
    );
  }

  Widget _message(IconData icon, String title, String text, {String? action, VoidCallback? onAction}) => Center(
        child: Padding(
          padding: const EdgeInsets.all(28),
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            Icon(icon, size: 46, color: fgc(widget.exam.c1)),
            const SizedBox(height: 12),
            Text(title, textAlign: TextAlign.center, style: TextStyle(fontSize: 19, fontWeight: FontWeight.w800, color: fgc(softInk))),
            const SizedBox(height: 6),
            Text(text, textAlign: TextAlign.center, style: TextStyle(fontSize: 15, height: 1.4, color: fgc(const Color(0xFF475569)))),
            if (action != null) ...[const SizedBox(height: 12), FilledButton(onPressed: onAction, child: Text(action))],
          ]),
        ),
      );

  Widget _body(BuildContext context) {
    final exam = widget.exam, list = widget.list, tier = widget.tier;
    if (widget.failed()) return _message(Icons.wifi_off, 'Could not load', 'Check your internet and try again.', action: 'Retry', onAction: widget.onRetry);
    final mocks = widget.mocks();
    if (mocks == null || !_notesLoaded) return const Center(child: CircularProgressIndicator());

    // every item: a stored number that has a test, notes, or both
    final byN = {for (final m in mocks) m.n: m};
    final numbers = <int>{...byN.keys, ..._notes.keys}.toList()..sort();
    final tabs = list.tabs;
    final tab = tabs.isEmpty ? null : tabs[_tab.clamp(0, tabs.length - 1)];
    final shown = tab == null ? numbers : numbers.where((n) => n >= tab.$2 && n <= tab.$3).toList();
    final attempted = widget.attempted(), last = widget.last(), hasPass = widget.hasPass();
    bool done(int n) => byN[n] != null && isAttempted(attempted, exam, byN[n]!);
    final tests = shown.where((n) => byN[n] != null).toList();
    final doneN = tests.where(done).length;
    final openN = shown.where((n) => widget.isOpen(MockItem(n, tier))).length;

    // TSSC-COMING-V1: what the list still has to come, at its end: this tab's own count, then the whole list
    final cm = comingOf(exam, tier, mocks);
    final tabSize = tab == null || tab.$3 >= (1 << 30) || tabs.length < 2 ? 0 : tab.$3 - tab.$2 + 1;
    final noun = '${list.item.toLowerCase()}s';
    final Widget? box = !cm.known
        ? null
        : (tabSize > 0
            ? ComingBox(live: tests.length, total: tabSize, batches: cm.batches, noun: '${tab?.$1 ?? ''} $noun', foot: '${tests.length} of $tabSize live in ${tab?.$1 ?? ''} · ${cm.live} of ${cm.total} in all')
            : ComingBox(live: cm.live, total: cm.total, batches: cm.batches, noun: noun));
    final head = <Widget>[
      SoftSummary(
        icon: exam.icon3d,
        title: tests.isEmpty ? '${shown.length} to read' : '$doneN of ${tests.length} done',
        progress: tests.isEmpty ? 0 : doneN / tests.length,
        sub: hasPass || openN == shown.length ? 'All ${shown.length} open · Hindi & English' : '$openN free · ${shown.length - openN} locked',
        accent: exam.c1,
        pct: tests.isNotEmpty,
      ),
      const SizedBox(height: 12),
      if (tabs.length > 1)
        Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: SoftTabs(
            items: [
              for (final t in tabs) ('${t.$1} (${numbers.where((n) => n >= t.$2 && n <= t.$3).length})', cardTabIcon(t.$1)),
            ],
            index: _tab.clamp(0, tabs.length - 1),
            accent: exam.c1,
            onTap: (i) => setState(() => _tab = i),
          ),
        ),
      // TSSC-COMING-V2: "33 of 50 live" on top of the list (this tab's own count when the list has tabs)
      if (cm.known)
        Builder(builder: (_) {
          final live = tabSize > 0 ? tests.length : cm.live, total = tabSize > 0 ? tabSize : cm.total;
          final left = total > live ? total - live : 0;
          return LiveStatus(live: live, total: total, right: left == 0 ? 'All $noun are live' : (cm.nextBy.isNotEmpty ? '$left more · next by ${cm.nextBy}' : '$left more coming'), accent: exam.c1);
        }),
    ];
    if (shown.isEmpty) {
      return ListView(padding: const EdgeInsets.fromLTRB(16, 8, 16, 14), children: [
        ...head,
        SizedBox(height: 260, child: _message(Icons.hourglass_empty, 'Releasing soon', list.soon.isNotEmpty ? list.soon : 'These are on the way.')),
        if (box != null) box,
      ]);
    }
    return ListView.builder(
      padding: const EdgeInsets.fromLTRB(16, 8, 16, 14),
      itemCount: head.length + shown.length + (box == null ? 0 : 1),
      itemBuilder: (context, i) {
        if (i < head.length) return head[i];
        if (i - head.length >= shown.length) return box ?? const SizedBox();
        final n = shown[i - head.length];
        return _row(context, n, byN[n], last);
      },
    );
  }

  Widget _row(BuildContext context, int n, MockItem? m, Map<String, Map<String, dynamic>> last) {
    final exam = widget.exam, list = widget.list, tier = widget.tier;
    final probe = m ?? MockItem(n, tier);
    final open = widget.isOpen(probe);
    final free = isFreeMock(exam, probe);
    final no = mockNoAt(exam, tier, n).toString().padLeft(2, '0');
    final note = _notes[n];
    final title = (note != null && note.$1.isNotEmpty) ? note.$1 : '${list.name} ${list.tabWord(n)}${list.item} $no';
    final langs = m == null ? '' : [if (m.en) 'EN', if (m.hi) 'हिंदी'].join(', ');
    final sub = [
      if (note != null && note.$2.isNotEmpty) note.$2 else if (list.sub.isNotEmpty) list.sub,
      if (langs.isNotEmpty) langs,
    ].join(' · ');
    final tags = <Widget>[if (free) const SoftTag.free() else const SoftTag.premium()];

    // a list without notes: the usual test row
    if (list.read.isEmpty && m != null) {
      final resume = widget.resuming(m);
      final isDone = isAttempted(widget.attempted(), exam, m);
      final state = !open ? RowState.locked : (resume ? RowState.progress : (isDone ? RowState.done : RowState.todo));
      final a = last[mockBase(exam, m)];
      final parts = list.metaOf(n).split(' · '); // TSSC-TABMIN-V1
      return TestRow(
        tags: tags,
        title: title,
        sub: sub,
        meta: [
          if (state == RowState.done && a != null) (Icons.calendar_today_outlined, attDate(attemptMs(a))) else if (parts.first.isNotEmpty) (Icons.help_outline_rounded, parts.first),
          if (parts.length > 1) (Icons.schedule_rounded, parts[1]),
        ],
        state: state,
        score: state == RowState.done && a != null ? '${n1(marksOf(a))} / ${n1(maxOf(a))}' : null,
        note: state == RowState.done && a != null ? cutNote(a) : null,
        accent: exam.c1,
        onTap: () => widget.onStart(m),
        onAction: state == RowState.done ? () => widget.onRetake(m) : null,
      );
    }

    // notes and / or a test: "Read here" beside "Attempt test"
    final isDone = m != null && isAttempted(widget.attempted(), exam, m);
    final resume = m != null && widget.resuming(m);
    final a = m == null ? null : last[mockBase(exam, m)];
    void read() {
      if (!open) {
        Billing.I.lockedWhat = m == null ? 'notes' : '${mockBase(exam, m)} (notes)'; // TSSC-LOCKTAP-V1
        widget.onLocked();
        return;
      }
      Navigator.of(context).push(MaterialPageRoute(builder: (_) => CardNotesScreen(exam: exam, title: title, path: '${list.read}/$n.json')));
    }

    return Container(
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
      decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(18), boxShadow: const [BoxShadow(color: Color(0x12000000), blurRadius: 10, offset: Offset(0, 3))]),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          ...tags,
          if (isDone) ...[const SizedBox(width: 6), const SoftTag.done()],
          const Spacer(),
          if (isDone && a != null) Text('${n1(marksOf(a))} / ${n1(maxOf(a))}', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w800, color: fgc(exam.ink))),
        ]),
        const SizedBox(height: 8),
        Text(title, style: TextStyle(fontSize: 17, fontWeight: FontWeight.w800, color: fgc(softInk), height: 1.25)),
        if (sub.isNotEmpty) Padding(padding: const EdgeInsets.only(top: 3), child: Text(sub, style: TextStyle(fontSize: 13.5, color: fgc(const Color(0xFF64748B)), fontWeight: FontWeight.w600))),
        const SizedBox(height: 10),
        Row(children: [
          if (note != null)
            Expanded(
              child: OutlinedButton.icon(
                onPressed: read,
                icon: Icon(open ? Icons.menu_book_rounded : Icons.lock_outline_rounded, size: 18),
                label: const Text('Read here', style: TextStyle(fontWeight: FontWeight.w800)),
                style: OutlinedButton.styleFrom(foregroundColor: fgc(exam.c1), side: BorderSide(color: lnc(exam.c1), width: 1.5), padding: const EdgeInsets.symmetric(vertical: 11), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12))),
              ),
            ),
          if (note != null && m != null) const SizedBox(width: 8),
          if (m != null)
            Expanded(
              child: FilledButton.icon(
                onPressed: () {
                  if (isDone && !resume && open) {
                    widget.onRetake(m);
                  } else {
                    widget.onStart(m);
                  }
                },
                icon: Icon(!open ? Icons.lock_outline_rounded : (isDone && !resume ? Icons.replay_rounded : Icons.play_arrow_rounded), size: 18),
                label: Text(!open ? 'Locked' : (resume ? 'Resume test' : (isDone ? 'Retake test' : 'Attempt test')), style: const TextStyle(fontWeight: FontWeight.w800)),
                style: FilledButton.styleFrom(backgroundColor: bgc(open ? exam.c1 : const Color(0xFF94A3B8)), padding: const EdgeInsets.symmetric(vertical: 11), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12))),
              ),
            ),
        ]),
      ]),
    );
  }
}

/// The icon of a tab, from its name.
IconData cardTabIcon(String name) {
  final s = name.toLowerCase();
  if (s.contains('quant') || s.contains('math') || s.contains('numerical')) return Icons.calculate_outlined;
  if (s.contains('reason')) return Icons.psychology_alt_outlined;
  if (s.contains('english') || s.contains('hindi')) return Icons.translate_rounded;
  if (s.contains('gk') || s.contains('general') || s.contains('aware') || s.contains('affairs')) return Icons.public_rounded;
  if (s.contains('computer')) return Icons.computer_rounded;
  if (s.contains('science')) return Icons.science_outlined;
  return Icons.description_outlined;
}

Map<String, String>? _noteStyles(dynamic e) {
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

/// The notes of one item of a card: trickyssc.com/<path>  {"parts": [{"title", "html"}]}.
class CardNotesScreen extends StatefulWidget {
  final Exam exam;
  final String title, path;
  /// TSSC-STUDYNOTES-V1: the same notes in English. With it a हिंदी / English switch stands at the top (Hindi first).
  final String titleEn, pathEn;
  /// TSSC-SSCNOTES-APP-V1: start on the English tab (SSC and Railway notes); Hindi stays one tap away.
  final bool enFirst;
  const CardNotesScreen({super.key, required this.exam, required this.title, required this.path, this.titleEn = '', this.pathEn = '', this.enFirst = false});

  @override
  State<CardNotesScreen> createState() => _CardNotesScreenState();
}

class _CardNotesScreenState extends State<CardNotesScreen> {
  List<NotePart>? _parts;
  bool _openLast = false; // TSSC-NOTEPARTS-V1
  bool _failed = false;
  int _lang = 0; // 0 = path, 1 = pathEn

  @override
  void initState() {
    super.initState();
    if (widget.enFirst && widget.pathEn.isNotEmpty) _lang = 1;
    _load();
  }

  Future<void> _load() async {
    setState(() {
      _failed = false;
      _parts = null;
    });
    final lang = _lang;
    final j = await _json(lang == 1 ? widget.pathEn : widget.path);
    if (!mounted || lang != _lang) return;
    if (j == null) {
      setState(() => _failed = true);
      return;
    }
    setState(() {
      _parts = noteParts(j);
      _openLast = notesOpenLast(j);
    });
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam, parts = _parts;
    return examTheme(
      context,
      exam,
      Scaffold(
        backgroundColor: bgc(const Color(0xFFEEF2FF)),
        appBar: softAppBar(_lang == 1 && widget.titleEn.isNotEmpty ? widget.titleEn : widget.title),
        body: widget.pathEn.isEmpty
            ? _content(context, exam, parts)
            : Column(children: [
                Padding(
                  padding: const EdgeInsets.fromLTRB(12, 10, 12, 2),
                  child: SoftTabs(
                    items: const [('हिंदी', Icons.translate_rounded), ('English', Icons.translate_rounded)],
                    index: _lang,
                    accent: exam.c1,
                    onTap: (i) {
                      if (i == _lang) return;
                      _lang = i;
                      _load();
                    },
                  ),
                ),
                Expanded(child: _content(context, exam, parts)),
              ]),
      ),
    );
  }

  Widget _content(BuildContext context, Exam exam, List<NotePart>? parts) => _failed
            ? Center(
                child: Column(mainAxisSize: MainAxisSize.min, children: [
                  const Text('Could not load these notes. Check your internet.'),
                  TextButton(onPressed: _load, child: const Text('Try again')),
                ]),
              )
            : parts == null
                ? const Center(child: CircularProgressIndicator())
                : ListView(padding: EdgeInsets.fromLTRB(12, 10, 12, 16 + MediaQuery.of(context).padding.bottom), children: [
                    if (parts.isEmpty)
                      Padding(
                        padding: EdgeInsets.all(36),
                        child: Center(child: Text('These notes are being added. Please check again soon.', textAlign: TextAlign.center, style: TextStyle(fontSize: 15, color: fgc(const Color(0xFF475569))))),
                      ),
                    if (parts.isNotEmpty) NotePartsView(key: ValueKey('notes-$_lang'), parts: parts, accent: exam.c1, ink: exam.ink, styles: _noteStyles, openLast: _openLast),
                  ]);
}
