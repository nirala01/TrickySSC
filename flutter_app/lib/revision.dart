// TSSC-REVISION-V1 — My Revision: the questions a student got wrong, skipped or saved, in one place,
// and a timed practice mock made from them. The website does the same in my-revision.html / tssc-revision.js.
//
// Nothing new is stored except one small field of the student's own user document:
//   users/{uid}.rev = { s: { "<paper>~<q>": seconds }, c: { "<paper>~<q>": seconds } }
//   s = saved by the student; c = cleared (answered correctly in a practice mock) at that time.
// Wrong and Skipped are read from the attempts that are saved anyway. A question is identified by its
// paper (mock / previous-year paper id without the language) and its question number.
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:flutter/foundation.dart';

import 'data.dart';
import 'screens/dash/logic.dart';
import 'test/engine.dart';

/// "<paper without language and subject>~<question number>".
String revKey(String paperId, int q) {
  var id = paperId.contains('__') ? paperId.substring(0, paperId.indexOf('__')) : paperId;
  id = id.replaceAll(RegExp(r'([_\-])(hi|en|hindi|english)$', caseSensitive: false), '').replaceAll(RegExp(r'[^A-Za-z0-9_\-]'), '-');
  return '$id~$q';
}

class RevState {
  final Map<String, int> saved = {};
  final Map<String, int> cleared = {};

  /// TSSC-PRACSAVE-V1: what a question saved inside a chapter test is (users/{uid}.rev.x[key] = {id, s, ch, n, q, g}).
  final Map<String, Map<String, dynamic>> extra = {};
}

/// TSSC-PRACSAVE-V1: key of a question saved from View Solution in a chapter test ("d~<question id>").
String chapterSaveKey(String docId) => 'd~${docId.replaceAll(RegExp(r'[^A-Za-z0-9_\-]'), '-')}';

/// What My Revision needs to show such a question: its document id, subject, chapter, test name, number and exam group.
Map<String, dynamic> chapterSaveMeta(Question q, ChapterInfo ch, int number) {
  final id = '${q.raw['id'] ?? ''}';
  final p = ch.chapterId.split('.').first;
  const subj = {'quant': 'Maths', 'reason': 'Reasoning', 'eng': 'English', 'ga': 'GK', 'computer': 'Computer', 'statistics': 'Statistics', 'hindi': 'Hindi'};
  var exam = 'ssc-cgl';
  var tier = p == 'statistics' ? 'paper2' : (p == 'fineco' ? 'paper3' : (p == 'computer' ? 'tier2' : 'tier1'));
  if (ch.pyq) {
    final m = RegExp(r'^((?:ssc|rrb)-[a-z\-]+)_').firstMatch(id);
    if (m != null) exam = m[1]!;
    if (p != 'statistics' && p != 'fineco') tier = RegExp(r'tier[-_]?2', caseSensitive: false).hasMatch(id) ? 'tier2' : 'tier1';
  }
  final src = '${q.raw['_src'] ?? ''}';
  final name = src.isNotEmpty ? src : '${ch.chapterName} · Level ${ch.level} · Test ${ch.testNum}';
  final srcQ = int.tryParse('${q.raw['_srcQ'] ?? ''}') ?? 0;
  String cut(String v, int n) => v.length > n ? v.substring(0, n) : v;
  return {'id': id, 's': subj[p] ?? 'Other', 'ch': cut(ch.chapterName, 80), 'n': cut(name, 90), 'q': srcQ > 0 ? srcQ : number, 'g': '$exam|$tier'};
}

/// The student's saved / cleared questions, read once and kept while the app is open.
class RevStore {
  static String _uid = '';
  static RevState? _st;
  static final Map<String, Map<String, dynamic>> _keep = {}; // chapter-test questions un-saved while the app is open

  /// Goes up whenever a question is saved, un-saved or cleared, so open screens can rebuild.
  static final ValueNotifier<int> tick = ValueNotifier<int>(0);

  static DocumentReference<Map<String, dynamic>> _doc(String uid) => FirebaseFirestore.instance.collection('users').doc(uid);

  static Future<RevState> load(String uid, {bool fresh = false}) async {
    if (!fresh && _uid == uid && _st != null) return _st!;
    final st = RevState();
    final d = (await _doc(uid).get()).data() ?? const {};
    final rev = d['rev'];
    if (rev is Map) {
      void fill(dynamic m, Map<String, int> into) {
        if (m is Map) m.forEach((k, v) => into['$k'] = v is num ? v.toInt() : int.tryParse('$v') ?? 0);
      }

      fill(rev['s'], st.saved);
      fill(rev['c'], st.cleared);
      final x = rev['x'];
      if (x is Map) {
        x.forEach((k, v) {
          if (v is Map) st.extra['$k'] = {for (final e in v.entries) '${e.key}': e.value};
        });
      }
    }
    _uid = uid;
    _st = st;
    tick.value++;
    return st;
  }

  static bool isSaved(String key) => _st?.saved.containsKey(key) ?? false;

  /// Saves or un-saves one question. Returns false (and changes nothing) when it could not be written.
  /// [meta] is given when the question is saved from a chapter test (see [chapterSaveMeta]).
  static Future<bool> setSaved(String uid, String key, bool on, {Map<String, dynamic>? meta}) async {
    try {
      final st = await load(uid);
      final now = DateTime.now().millisecondsSinceEpoch ~/ 1000;
      final m = meta ?? st.extra[key] ?? _keep[key];
      await _doc(uid).set({
        'rev': {
          's': {key: on ? now : FieldValue.delete()},
          if (m != null) 'x': {key: on ? m : FieldValue.delete()}
        }
      }, SetOptions(merge: true)).timeout(const Duration(seconds: 12));
      if (on) {
        st.saved[key] = now;
      } else {
        st.saved.remove(key);
      }
      if (m != null) {
        _keep[key] = m;
        if (on) {
          st.extra[key] = m;
        } else {
          st.extra.remove(key);
        }
      }
      tick.value++;
      return true;
    } catch (_) {
      return false;
    }
  }

  /// Marks questions as answered correctly in a practice mock: they leave Wrong and Skipped.
  static Future<bool> clear(String uid, Iterable<String> keys) async {
    final list = keys.toList();
    if (list.isEmpty) return true;
    try {
      final st = await load(uid);
      final now = DateTime.now().millisecondsSinceEpoch ~/ 1000 + 60; // a little ahead, in case the phone's clock is behind
      await _doc(uid).set({
        'rev': {
          'c': {for (final k in list) k: now}
        }
      }, SetOptions(merge: true)).timeout(const Duration(seconds: 12));
      for (final k in list) {
        st.cleared[k] = now;
      }
      tick.value++;
      return true;
    } catch (_) {
      return false;
    }
  }
}

/// One question on a revision list.
class RevItem {
  final String key;
  final String paperId; // the paper as it was attempted (with its language): where the question is read from
  final int q;
  final String r; // w wrong · k skipped · c correct · '' never attempted (saved only)
  final int ts; // seconds: when it was last attempted
  final String subject; // Maths, Reasoning, English, GK, Computer, Statistics, Hindi, Other
  final String chapter; // chapter name, '' when the question has no chapter tag
  final String test; // name of the test it came from
  final String answer; // what the student marked then ('' = skipped)
  final String docId; // TSSC-PRACSAVE-V1: set for a question saved in a chapter test — it is read by its own id
  RevItem(this.key, this.paperId, this.q, this.r, this.ts, this.subject, this.chapter, this.test, this.answer, [this.docId = '']);
}

class RevData {
  final List<RevItem> wrong, skipped, saved;
  RevData(this.wrong, this.skipped, this.saved);
  List<RevItem> of(String tab) => tab == 'w' ? wrong : (tab == 'k' ? skipped : saved);
}

const _revSubjectsBase = ['Maths', 'Reasoning', 'English', 'GK', 'Computer', 'Statistics', 'Hindi'];

/// The subjects My Revision sorts questions under: the built-in ones, the ones catalog.json adds (TSSC-OPEN-V2), then Other.
List<String> get revSubjects => [..._revSubjectsBase, for (final d in subjDefs) if (d.inScope && !_revSubjectsBase.contains(d.name) && !_letterName.containsKey(d.key)) d.name, 'Other'];
const _letterName = {'Q': 'Maths', 'R': 'Reasoning', 'E': 'English', 'G': 'GK', 'C': 'Computer', 'S': 'Statistics'};
final _hindi = RegExp(r'hindi|हिंदी|हिन्दी', caseSensitive: false);

String _subjectOf(Att a, Map<String, dynamic> x) {
  final raw = s(x['s']);
  if (_hindi.hasMatch(raw)) return 'Hindi';
  final k = skey(raw) ?? skey(s(a['subjectKey'])) ?? '';
  return _letterName[k] ?? subjDefByKey(k)?.name ?? 'Other';
}

/// The paper of an attempt, as its questions are stored (a subject section belongs to its full paper).
String attPaperId(Att a) {
  if (a['testKind'] == 'mock-subject' && s(a['baseMockId']).isNotEmpty) return s(a['baseMockId']);
  if (a['testKind'] == 'pyq-subject' && s(a['basePaperId']).isNotEmpty) return s(a['basePaperId']);
  final full = s(a['mockId']).isNotEmpty ? s(a['mockId']) : s(a['paperId']);
  return full.contains('__') ? full.substring(0, full.indexOf('__')) : full;
}

/// The three lists from the student's attempts (newest first) of one exam. The latest attempt of a question
/// decides where it is; a question answered correctly in a practice mock after that is cleared.
/// [group] is "<exam id>|<tier>": questions saved inside chapter tests are listed under their own group, and
/// those of Tier 1 chapters under every Tier 1 exam (as chapter tests are on the dashboard).
RevData buildRev(List<Att> attempts, RevState st, [String group = '']) {
  final seen = <String, RevItem>{};
  final official = chapterNames.isNotEmpty;
  for (final a in attempts) {
    if (isChapter(a)) continue; // chapter tests are not on the lists in this version
    final pid = attPaperId(a);
    if (pid.isEmpty) continue;
    final ts = attemptMs(a) ~/ 1000;
    final name = testName(a);
    final gdTwin = s(a['partD']).isNotEmpty && examOfPaper(pid)?.partD == true ? twinId(pid, s(a['partD'])) : pid;
    for (final x in answersOf(a)) {
      final q = inum(x['q']);
      if (q <= 0) continue;
      final key = revKey(pid, q);
      if (seen.containsKey(key)) continue;
      var r = s(x['r']);
      if (r != 'c' && r != 'w' && r != 'k') r = s(x['a']).isEmpty ? 'k' : (s(x['a']) == s(x['c']) ? 'c' : 'w');
      final raw = s(x['ch']).replaceAll(RegExp(r'<[^>]*>'), ' ').replaceAll(RegExp(r'\s+'), ' ').trim();
      final cid = official ? chapterIdFor(a, x, raw) : null;
      final ch = cid != null ? (chapterNames[cid] ?? chapterLabel(cid)) : (raw.isEmpty ? '' : cleanChapter(raw));
      seen[key] = RevItem(key, q >= 61 && q <= 80 ? gdTwin : pid, q, r, ts, _subjectOf(a, x), ch, name, s(x['a']));
    }
  }
  bool open(RevItem i) => (st.cleared[i.key] ?? 0) < i.ts;
  final wrong = [for (final i in seen.values) if (i.r == 'w' && open(i)) i];
  final skipped = [for (final i in seen.values) if (i.r == 'k' && open(i)) i];
  final savedKeys = st.saved.keys.toList()..sort((x, y) => (st.saved[y] ?? 0).compareTo(st.saved[x] ?? 0));
  RevItem? extra(String k) {
    final m = st.extra[k];
    if (m == null || group.isEmpty) return null;
    final id = '${m['id'] ?? ''}', g = '${m['g'] ?? ''}';
    if (id.isEmpty || !(g == group || (g.endsWith('|tier1') && group.endsWith('|tier1')))) return null;
    final sub = '${m['s'] ?? ''}';
    return RevItem(k, '', int.tryParse('${m['q'] ?? ''}') ?? 0, '', st.saved[k] ?? 0, revSubjects.contains(sub) ? sub : 'Other', '${m['ch'] ?? ''}', '${m['n'] ?? 'Chapter test'}', '', id);
  }

  final saved = <RevItem>[];
  for (final k in savedKeys) {
    final i = seen[k] ?? extra(k);
    if (i != null) saved.add(i);
  }
  return RevData(wrong, skipped, saved);
}

final _qMem = <String, Question>{};

/// The questions of [items], read a few at a time (not whole papers) and kept while the app is open.
Future<Map<String, Question>> loadRevQuestions(List<RevItem> items) async {
  final need = <String, List<RevItem>>{};
  final byId = <RevItem>[];
  for (final i in items) {
    if (_qMem.containsKey(i.key)) continue;
    if (i.docId.isNotEmpty) {
      byId.add(i);
    } else {
      (need[i.paperId] ??= []).add(i);
    }
  }
  await Future.wait([
    for (final i in byId)
      () async {
        try {
          final d = await FirebaseFirestore.instance.collection('questions').doc(i.docId).get();
          if (d.exists) _qMem[i.key] = Question({'id': d.id, ...d.data()!});
        } catch (_) {}
      }(),
    for (final e in need.entries)
      () async {
        final got = await fetchQuestionsByNum(e.key, [for (final i in e.value) i.q]);
        for (final i in e.value) {
          final q = got[i.q];
          if (q != null) _qMem[i.key] = q;
        }
      }()
  ]);
  return {for (final i in items) if (_qMem[i.key] != null) i.key: _qMem[i.key]!};
}

/// Seconds per question at the real exam's pace.
int revPaceSeconds(Exam ex, String tier, List<RevItem> items) {
  if (tier == 'tier2') {
    const per = {'Maths': 60, 'Reasoning': 60, 'English': 53, 'GK': 48, 'Computer': 45};
    return items.fold(0, (t, i) => t + (per[i.subject] ?? 54));
  }
  if (tier == 'tier2old') return items.fold(0, (t, i) => t + (i.subject == 'English' ? 36 : 72)); // TSSC-T2OLD-V1
  if (tier == 'paper2' || tier == 'paper3') return items.length * 72;
  final m = RegExp(r'(\d+)\s*Qs\D+(\d+)\s*min').firstMatch(ex.meta);
  final per = m == null ? 36.0 : int.parse(m[2]!) * 60 / int.parse(m[1]!);
  return (items.length * per).round();
}

/// A practice mock of [items]: one section, one clock ([seconds] 0 = no timer), the exam's own marking.
Future<Paper> buildRevPaper(Exam ex, String tier, List<RevItem> items, int seconds, String label, int pool) async {
  final got = await loadRevQuestions(items);
  final qs = <Question>[
    for (final i in items)
      if (got[i.key] != null) Question({...got[i.key]!.raw, '_rk': i.key, '_from': i.test, '_fromQ': i.q})
  ];
  if (qs.isEmpty) throw 'These questions could not be loaded just now. Check your internet and try again.';
  final rules = Rules.revision(ex, tier);
  final p = Paper(rules, qs, [Section('Revision', 0, qs.length - 1)], [Unit('Revision practice', 0, qs.length - 1, seconds > 0 ? seconds : 3 * 3600)], 'Revision practice · $label', '');
  p.rev = RevRun(label, pool);
  return p;
}
