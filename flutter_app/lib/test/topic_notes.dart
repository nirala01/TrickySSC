// TSSC-TOPICNOTES-V1 (2026-12-27): "1-page notes" under a question's Concept on the Solutions screen.
//
// The notes are the free Study Notes (flutter_app/notes/ssc, read live from trickyssc.com). Which chapter id
// opens which notes is written in notes/ssc/subjects.json, so new notes and new links need no app update:
//   an item with   "ch": ["quant.percentage"]        = the notes of that chapter
//   a subject with "ch": ["ga.polity"]               = the chapter belongs to this subject: its notes are listed to pick
import 'package:flutter/material.dart';

import '../data.dart';
import '../screens/cards.dart';
import '../ui/dark.dart';

class TopicNote {
  final String en, hi;
  final int enN, hiN;
  const TopicNote(this.en, this.hi, this.enN, this.hiN);
}

class TopicNotes {
  static const _read = 'flutter_app/notes/ssc';
  static Map<String, List<TopicNote>>? _byCh;
  static bool _enFirst = true;
  static Future<void>? _loading;

  static bool get loaded => _byCh != null;

  /// Reads the list once; a failed read is tried again the next time.
  static Future<void> load() => _loading ??= _load();

  static Future<void> _load() async {
    final j = await siteJson('$_read/subjects.json');
    if (j == null) {
      _loading = null;
      return;
    }
    final out = <String, List<TopicNote>>{};
    int whole(dynamic v) => v is num ? v.toInt() : 0;
    List<String> ids(dynamic v) => [if (v is List) for (final x in v) '$x'];
    for (final s in (j['subjects'] is List ? j['subjects'] as List : const [])) {
      if (s is! Map) continue;
      final all = <TopicNote>[];
      for (final it in (s['items'] is List ? s['items'] as List : const [])) {
        if (it is! Map) continue;
        final n = TopicNote('${it['en'] ?? ''}', '${it['hi'] ?? ''}', whole(it['enN']), whole(it['hiN']));
        if (n.enN <= 0 && n.hiN <= 0) continue;
        all.add(n);
        for (final id in ids(it['ch'])) {
          out[id] = [n];
        }
      }
      if (all.isEmpty) continue;
      for (final id in ids(s['ch'])) {
        out.putIfAbsent(id, () => all);
      }
    }
    _enFirst = j['enFirst'] != false;
    _byCh = out;
  }

  /// The notes for a chapter id: one = its own notes, several = the notes of its subject, none = no button.
  static List<TopicNote> of(String? chapterId) => chapterId == null ? const [] : (_byCh?[chapterId] ?? const []);

  static void _read1(BuildContext context, Exam exam, TopicNote n) {
    final first = n.hiN > 0 ? n.hiN : n.enN, both = n.hiN > 0 && n.enN > 0;
    Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => CardNotesScreen(
        exam: exam,
        title: n.hiN > 0 && n.hi.isNotEmpty ? n.hi : n.en,
        path: '$_read/$first.json',
        titleEn: both ? n.en : '',
        pathEn: both ? '$_read/${n.enN}.json' : '',
        enFirst: _enFirst,
      ),
    ));
  }

  /// Opens the notes; with several, a short list to pick the chapter from.
  static void open(BuildContext context, Exam exam, List<TopicNote> notes) {
    if (notes.isEmpty) return;
    if (notes.length == 1) {
      _read1(context, exam, notes.first);
      return;
    }
    showModalBottomSheet<void>(
      context: context,
      showDragHandle: true,
      backgroundColor: bgc(Colors.white),
      builder: (sheet) => SafeArea(
        child: ListView(shrinkWrap: true, padding: const EdgeInsets.fromLTRB(8, 0, 8, 12), children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(12, 0, 12, 6),
            child: Text('Pick the notes', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF0F172A)))),
          ),
          for (final n in notes)
            ListTile(
              dense: true,
              leading: Icon(Icons.menu_book_outlined, color: fgc(exam.c1)),
              title: Text(n.en.isNotEmpty ? n.en : n.hi, style: TextStyle(fontSize: 15, fontWeight: FontWeight.w700, color: fgc(const Color(0xFF0F172A)))),
              trailing: const Icon(Icons.chevron_right),
              onTap: () {
                Navigator.of(sheet).pop();
                _read1(context, exam, n);
              },
            ),
        ]),
      ),
    );
  }
}
