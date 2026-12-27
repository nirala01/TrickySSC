// The test engine: the same rules as the website's mock-test.html (Tier 1 mocks of
// SSC CGL, CHSL, GD, MTS and RRB NTPC). Marks, sections, timers, the saved attempt,
// the leaderboard row and the daily limit all follow that page, so a result saved
// from the app looks exactly like one saved from the website.
import 'dart:convert';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../aic.dart';
import '../data.dart';

const Map<String, String> subjectShort = {
  'General Intelligence & Reasoning': 'Reasoning',
  'General Intelligence and Reasoning': 'Reasoning',
  'Quantitative Aptitude': 'Quant',
  'General Awareness': 'Gen. Awareness',
  'English Language': 'English',
  'Hindi Language': 'Hindi',
  'Numerical and Mathematical Ability': 'Quant',
  'Reasoning Ability and Problem Solving': 'Reasoning',
  'English Language and Comprehension': 'English',
  'हिंदी भाषा': 'Hindi',
  'English': 'English',
  'reasoning': 'Reasoning',
  'quant': 'Quant',
  'gk': 'Gen. Awareness',
  'english': 'English',
  'सामान्य बुद्धि एवं तर्कशक्ति': 'Reasoning',
  'सामान्य जागरूकता': 'Gen. Awareness',
  'मात्रात्मक योग्यता': 'Quant',
  'अंग्रेजी भाषा': 'English',
  'सामान्य बुद्धि और तर्क शक्ति': 'Reasoning',
  'सामान्य बुद्धि': 'Reasoning',
  'Computer Knowledge': 'Computer',
  'Computer Knowledge Test': 'Computer',
  'Computer': 'Computer',
  'computer': 'Computer',
  'कंप्यूटर ज्ञान': 'Computer',
  'कंप्यूटर': 'Computer',
};

String canonSubject(String? raw) {
  final s = (raw ?? '').replaceAll(RegExp(r'\s+'), ' ').trim();
  if (s.isEmpty) return '';
  final cat = subjDefOf(s); // TSSC-OPEN-V2: a subject written in catalog.json comes before the built-in rules
  if (cat != null) return cat.short;
  final known = subjectShort[s];
  if (known != null) return known;
  final low = s.toLowerCase();
  if (RegExp(r'\benglish\b|comprehension').hasMatch(low)) return 'English';
  if (low.contains('reason')) return 'Reasoning'; // TSSC-UPP-APP-V1: "Mental Aptitude, IQ & Reasoning" is reasoning
  if (RegExp(r'quant|aptitude|numerical|\bmath').hasMatch(low)) return 'Quant';
  if (RegExp(r'aware|general studies|\bg\.?k\.?\b|current affairs').hasMatch(low)) return 'Gen. Awareness';
  if (RegExp(r'reason|intelligence|mental ability').hasMatch(low)) return 'Reasoning';
  if (low.contains('comput') || s.contains('कंप्यूटर')) return 'Computer';
  if (s.contains('अंग्रे')) return 'English';
  if (RegExp(r'मात्रात्मक|संख्यात्मक|गणित|अंकगण').hasMatch(s)) return 'Quant';
  if (RegExp(r'जागरूक|अध्ययन|सामान्य ज्ञान|करंट|समसामयिक').hasMatch(s)) return 'Gen. Awareness';
  if (RegExp(r'बुद्धि|तर्क|रीजनिंग').hasMatch(s)) return 'Reasoning';
  return s;
}

String _str(dynamic v) => v == null ? '' : '$v';

class Question {
  final Map<String, dynamic> raw;
  Question(this.raw);

  int qNumOr(int fallback) => int.tryParse(_str(raw['qNum']).trim()) ?? fallback;
  int get qNum => int.tryParse(_str(raw['qNum']).trim()) ?? 0;
  String get text => _str(raw['text']).isNotEmpty ? _str(raw['text']) : _str(raw['question']);
  String get correct => _str(raw['correct']).trim().toUpperCase();
  String get subjectRaw => _str(raw['subject']).isNotEmpty ? _str(raw['subject']) : _str(raw['section']);
  String get imageUrl => _str(raw['imageUrl']);
  String get explanation => _str(raw['explanation']);
  String get trick => _str(raw['trick']);
  String get concept => _str(raw['concept']);
  String get solutionImage => _str(raw['solutionImage']);
  String get difficulty => _str(raw['difficulty']).trim().toLowerCase();
  String get chapter => _str(raw['chapter']).isNotEmpty ? _str(raw['chapter']) : _str(raw['concept']);

  List<String> get keys {
    final out = <String>[];
    for (final k in const ['A', 'B', 'C', 'D', 'E']) {
      if (k == 'E' && option(k).isEmpty && optionImage(k).isEmpty) continue;
      out.add(k);
    }
    return out;
  }

  String option(String k) {
    final o = raw['options'];
    if (o is Map) {
      final v = o[k] ?? o[k.toLowerCase()];
      if (v != null && '$v'.isNotEmpty) return '$v';
    }
    for (final f in ['option_$k', 'option$k']) {
      if (_str(raw[f]).isNotEmpty) return _str(raw[f]);
    }
    return '';
  }

  String optionImage(String k) {
    final o = raw['optionImages'];
    if (o is Map) return _str(o[k] ?? o[k.toLowerCase()]);
    return '';
  }
}

/// A timed unit: a section (CGL, CHSL: 15 min each), an MTS session (45 min) or
/// the whole paper (NTPC 90 min, SSC GD 60 min).
class Unit {
  final String label;
  final int from;
  final int to;
  final int seconds; // 0 = the exam's usual unit length
  Unit(this.label, this.from, this.to, [this.seconds = 0]);
}

class Section {
  final String label;
  final int from;
  int to;
  Section(this.label, this.from, this.to);
}

class Rules {
  final String mockId;
  final Exam? ex; // the exam of this paper (null: chapter tests)
  final bool mts; // two sessions (SSC MTS)
  final bool ntpc; // one clock for the whole paper (RRB NTPC)
  final bool gd; // Part D in English or Hindi (SSC GD)
  final bool tier2; // CGL / CHSL Tier 2 (mock-test-tier2.html, test-tier2.html)
  final bool paper; // CGL Tier II Paper II (Statistics) / Paper III (Finance & Economics): 100 Qs, +2 / −0.5, one 2-hour clock
  final bool aic; // an All India Challenge Mock (SSC CGL Tier 2 or SSC CHSL Tier 1)
  final bool aicParts; // Tier 2 marking, five separately timed parts: the CGL challenge, CGL and CHSL Tier 2 mocks (CHSL Tier 1 challenge: four 15-minute parts)
  /// TSSC-OPENCAT-V1: the paper's pattern when it is written in catalog.json ("papers"): marking and clock come from it.
  final PaperDef? def;
  /// TSSC-UPCW-V1: a bank chapter test taken inside a UP Police course carries that course's marks (no negative marking).
  double? chPos, chNeg;
  Rules(String mockId) : this._(mockId, examOfPaper(mockId));
  /// TSSC-REVISION-V1: a practice mock made from My Revision. [tier] is tier1 / tier2 / paper2 / paper3, so the
  /// marking is the one of that exam; nothing of it is saved as an attempt.
  Rules.revision(Exam ex, String tier) : this._('rev_${tier}_${ex.id}', ex);
  Rules._(this.mockId, this.ex)
      : mts = ex?.timing == 'sessions',
        ntpc = ex?.timing == 'single',
        gd = ex?.partD ?? false,
        tier2 = (mockId.contains('_tier2_') && oldT2Of(mockId).isEmpty) || mockId.startsWith('ssc-cgl_aic_'),
        aic = mockId.contains('_aic_'),
        aicParts = mockId.startsWith('ssc-cgl_aic_') || (RegExp(r'^ssc-(cgl|chsl)_tier2_mock\d').hasMatch(mockId) && !mockId.contains('__')),   // from 22 Nov 2026 the regular CGL Tier 2 mocks too; TSSC-CHSLT2-V1 (25 Dec 2026): the CHSL ones as well
        paper = mockId.contains('_paper2_') || mockId.contains('_paper3_') || oldT2Of(mockId).isNotEmpty,   // TSSC-T2OLD-V1: one 2-hour clock too
        def = ex?.paperOfId(mockId);

  /// TSSC-TABMIN-V1: minutes of this test on one clock: its tab's own number in a card list, else the paper's.
  int get defMin => def == null ? 0 : def!.minOf(int.tryParse(RegExp(r'_mock(\d+)').firstMatch(mockId)?.group(1) ?? '') ?? 0);

  static String _n(double v) => v == v.roundToDouble() ? '${v.round()}' : ((v * 3 - 1).abs() < 1e-9 ? '1/3' : v.toStringAsFixed(2));

  double get pos => oldT2Of(mockId) == 'english' ? 1 : chPos ?? def?.pos ?? (tier2 ? 3 : (ex?.pos ?? 2));
  double get negBase {
    if (oldT2Of(mockId) == 'english') return 0.25; // TSSC-T2OLD-V1 (the Quant paper is +2 / −0.5 like Tier 1)
    if (chNeg != null) return chNeg!;
    // TSSC-UPP-APP-V1: a previous-year paper of a year written in catalog "pyqNeg" keeps that year's marking
    final py = ex?.pyqNeg ?? const <String, double>{};
    if (def == null && py.isNotEmpty && isPyqId(mockId)) {
      final y = RegExp(r'^[a-z-]+_(\d{4})_').firstMatch(mockId)?.group(1) ?? '';
      if (py.containsKey(y)) return py[y]!;
    }
    return def?.neg ?? (tier2 ? 1 : (ex?.neg ?? 0.5));
  }
  /// Marks for a correct answer to this question (a catalog paper can mark its parts differently).
  double posOf(Question q, int i) => def == null ? pos : (def!.partOf(q.subjectRaw, q.qNumOr(i + 1))?.pos ?? def!.pos);
  double neg(Question q, int i) {
    if (def != null) return def!.partOf(q.subjectRaw, q.qNumOr(i + 1))?.neg ?? def!.neg;
    return !(ex?.negS2 ?? false) ? negBase : (q.qNumOr(i + 1) > ex!.split ? negBase : 0);
  }
  /// TSSC-GD60-V1: a full mock or previous-year paper with section tabs on one clock (catalog "fullMin"; SSC GD: 60 minutes).
  bool get oneClock => ex != null && ex!.fullMin > 0 && ex!.timing == 'sections' && def == null && !tier2 && !paper && !aic &&
      mockId.startsWith('${ex!.id}_') && !mockId.contains('__');
  int get unitSeconds => (ex?.unitMin ?? 15) * 60;

  /// True when the parts of a catalog paper do not all carry the paper's own marks.
  bool get mixedMarks => def != null && def!.parts.any((p) => (p.pos != null && p.pos != def!.pos) || (p.neg != null && p.neg != def!.neg));

  String markingLine() {
    if (def != null) {
      String one(double a, double b) => b > 0 ? '+${_n(a)} / −${_n(b)}' : '+${_n(a)}, no negative';
      if (mixedMarks) return 'Marks per question: ${[for (final p in def!.parts) '${p.name} ${one(p.pos ?? def!.pos, p.neg ?? def!.neg)}'].join(' · ')}';
      return negBase > 0 ? '+${_n(pos)} for a correct answer · −${_n(negBase)} for a wrong answer' : '+${_n(pos)} for a correct answer · no negative marking';
    }
    if (tier2) return '+3 for a correct answer · −1 for a wrong answer';
    if (ex?.negS2 ?? false) return '+${_n(pos)} for a correct answer · −${_n(negBase)} in Session II only (no negative in Session I)';
    if (negBase == 0) return '+${_n(pos)} for a correct answer · no negative marking';
    return '+${_n(pos)} for a correct answer · −${_n(negBase)} for a wrong answer';
  }

  String timingLine(int units) {
    if (mockId.contains('__') && isPyqId(mockId)) return 'One subject section of the paper on its own clock, or without the timer: choose below. Without the timer, View Solution shows the answer and solution under each question.';
    if (mockId.contains('__')) return 'One subject section of the mock on its own clock. Submit when you are done or when time runs out.';
    if (mockId.startsWith('cw_') || mockId.startsWith('cwp_')) return 'One chapter test of 25 questions. Choose a ${chNeg != null ? 20 : 15}-minute clock or untimed practice below. In untimed practice, View Solution shows the answer and solution at once.';
    if (def != null) {
      final d = def!;
      if (d.timing == 'parts' && d.parts.isNotEmpty) {
        return '${d.parts.length} separately timed parts, in order: ${[for (final p in d.parts) '${p.name} ${p.min > 0 ? p.min : d.min} min'].join(', ')}. You cannot go back to a finished part.';
      }
      if (d.timing == 'sections') return '$units sections of ${d.min} minutes each. When a section ends it is submitted and the next one opens.';
      return 'One paper on a single $defMin-minute clock. Move freely between the parts.';
    }
    if (oldT2Of(mockId).isNotEmpty) return 'Old-pattern Tier 2 paper: one subject on a single 2-hour clock, 200 marks. Move freely between the questions.';
    if (paper) return 'One paper on a single 2-hour clock. Move freely between the parts.';
    if (aic && !aicParts) return 'New SSC CHSL 2026 timing. Four separately timed parts of 15 minutes each, in order: English, Reasoning, Maths, General Awareness. You cannot go back to a finished part.';
    if (aicParts) return 'New SSC ${mockId.startsWith('ssc-chsl') ? 'CHSL' : 'CGL'} 2026 timing. Five separately timed parts, in order: Maths 30 min, Reasoning 30, English 40, General Awareness 20, Computer 15. You cannot go back to a finished part.';
    if (tier2) return 'Section I (Maths + Reasoning) 60 min, Section II (English + GA) 60 min, Section III (Computer) 15 min. Move freely inside the open section.';
    final note = (ex?.timingNote ?? '').isEmpty ? '' : ' ${ex!.timingNote}';
    final min = ex?.unitMin ?? 15;
    if (oneClock) return 'One paper on a single ${ex!.fullMin}-minute clock. Move freely between the sections.$note';
    if (ntpc) return 'One paper on a single $min-minute clock.$note';
    if (mts) return 'Two sessions of $min minutes each.$note';
    return '$units sections of $min minutes each. When a section ends it is submitted and the next one opens.$note';
  }

  /// The subject key used for subject-wise stats, as the website computes it.
  String statKey(Question q) {
    if (ex?.canonStats ?? false) {
      final c = canonSubject(q.subjectRaw);
      return c.isEmpty ? 'General' : c;
    }
    final t = q.subjectRaw.trim();
    return subjectShort[t] ?? (t.isEmpty ? 'General' : t);
  }
}

class Paper {
  final Rules rules;
  final List<Question> questions;
  final List<Section> sections;
  final List<Unit> units;
  final String title;
  final String partD; // GD only: 'en' / 'hi' / ''
  ChapterInfo? chapter; // set for chapter tests
  AicRun? aic; // set for an All India Challenge paper: the live Sunday attempt or the free mock
  RevRun? rev; // TSSC-REVISION-V1: set for a practice mock made from My Revision (never saved as an attempt)
  // TSSC-QORDER-V1: RRB NTPC / NTPC UG full mocks and previous-year papers, where the student can choose Mixed or Section-wise order
  bool canMix = false;
  bool mixed = false; // the questions are in the mixed order now
  bool storedMixed = false; // the paper is stored in mixed order (Graduate); false = in subject blocks (UG)
  List<int> movedTo = const []; // stored position -> position now (empty = nothing moved)
  Paper(this.rules, this.questions, this.sections, this.units, this.title, this.partD);

  // TSSC-SUBJPRAC-V1 (2026-12-27): one subject of a previous-year paper can be taken without the timer, like a chapter test
  bool get subjectPyq => chapter == null && aic == null && rev == null && units.length == 1 && rules.mockId.contains('__') && isPyqId(rules.mockId);
  bool get canUntime => chapter != null || subjectPyq;

  int unitSecs(int i) => units[i].seconds > 0 ? units[i].seconds : rules.unitSeconds;
  int get totalSecs => [for (var i = 0; i < units.length; i++) unitSecs(i)].fold(0, (a, b) => a + b);
}

/// TSSC-REVISION-V1: what a practice mock from My Revision was made of.
class RevRun {
  final String label; // "SSC CGL Tier 1 · Maths"
  final int pool; // questions that were on the chosen lists when it started
  RevRun(this.label, this.pool);
}

/// A chapter test (website: chapterwise-test.html): 25 questions, +2 / −0.5, 15 minutes or untimed.
class ChapterInfo {
  final String chapterId, chapterName, subject, lang;
  final int level, testNum;
  final Map<int, Question> en; // English questions by qNum, for "View in English"
  final bool pyq; // chapter-wise PYQ test (website: pyq-chapter-test.html)
  // TSSC-EXAMUI-V1: Hindi questions by qNum, for "हिंदी में देखें" on an English test. [hiLoader] fetches them
  // on the first tap when they were not loaded with the test (chapter-wise PYQ tests).
  final Map<int, Question> hi;
  final Future<Map<int, Question>> Function()? hiLoader;
  final bool top; // TSSC-TOPQ-V1: a Top Questions test (website: pyq-chapter-test.html?tier=top) — keys cwp_ssc_top_…
  /// TSSC-UPCH-APP-V1: a course's own chapter-wise PYQs (pyq-chapters/<folder>/, e.g. "upp", "upsi") — keys cwp_ssc_<folder>_…
  final String folder;
  /// TSSC-UPCW-V1: 'con' / 'si' when a bank chapter test is taken inside a UP Police course.
  final String up;
  ChapterInfo(this.chapterId, this.chapterName, this.subject, this.level, this.testNum, this.lang, this.en, {this.pyq = false, this.hi = const {}, this.hiLoader, this.top = false, this.folder = '', this.up = ''});
  String get _key => chapterId.replaceAll(RegExp(r'[^a-zA-Z0-9]'), '');
  String get pyqTier => folder.isNotEmpty ? folder : (top ? 'top' : 'all');
  String get lbKey => pyq ? 'cwp_ssc_${pyqTier}_${_key}_T$testNum' : cwLbKey(chapterId, level, testNum, up);
  String get lbName => pyq ? '$chapterName · ${top ? 'Top Questions' : (pyqLevelName(folder).isNotEmpty ? 'SSC PYQ · ${pyqLevelName(folder)}' : (folder.isNotEmpty ? 'PYQ' : 'SSC PYQ'))} · Test $testNum' : (up.isNotEmpty ? '$chapterName · ${upExamName(up)} · Test $testNum' : '$chapterName · Level $level · Test $testNum');
}

/// One question of a chapter-wise PYQ test: its EN / HI document ids and the paper it came from.
class PyqRef {
  final String en, hi, paper;
  final int q;
  PyqRef(this.en, this.hi, this.paper, this.q);
}

/// TSSC-PYQLEVEL-V1 (27 Dec 2026): the Easy / Moderate / Hard tests of a chapter's PYQs live in pyq-chapters/<easy|moderate|hard>/.
String pyqLevelName(String folder) => const {'easy': 'Easy', 'moderate': 'Moderate', 'hard': 'Hard'}[folder] ?? '';

Future<Paper> loadChapterPyqTest({required String chapterId, required String chapterName, required String subject, required int testNum, required List<PyqRef> refs, required String lang, bool top = false, String folder = ''}) async {
  final col = FirebaseFirestore.instance.collection('questions');
  Future<Map<String, dynamic>?> get(String id) async {
    if (id.isEmpty) return null;
    try {
      final d = await col.doc(id).get();
      return d.exists ? {'id': d.id, ...d.data()!} : null;
    } catch (_) {
      return null;
    }
  }

  final enDocs = await Future.wait([for (final r in refs) get(r.en)]);
  final hiDocs = lang == 'hi' ? await Future.wait([for (final r in refs) get(r.hi)]) : List<Map<String, dynamic>?>.filled(refs.length, null);
  Question make(Map<String, dynamic> d, int k) => Question({...d, 'qNum': k + 1, '_src': refs[k].paper, '_srcQ': refs[k].q});
  final en = <Question>[], hi = <Question>[];
  for (var k = 0; k < refs.length; k++) {
    if (enDocs[k] != null) en.add(make(enDocs[k]!, k));
    if (hiDocs[k] != null) hi.add(make(hiDocs[k]!, k));
  }
  final useLang = lang == 'hi' && hi.isNotEmpty ? 'hi' : 'en';
  final qs = useLang == 'hi' ? hi : en;
  if (qs.isEmpty) throw 'This test could not be loaded just now.';
  final info = ChapterInfo(chapterId, chapterName, subject, 1, testNum, useLang, {for (final q in en) q.qNumOr(0): q},
      pyq: true,
      top: top,
      folder: folder,
      hi: {for (final q in hi) q.qNumOr(0): q},
      hiLoader: () async {
        final docs = await Future.wait([for (final r in refs) get(r.hi)]);
        return {for (var k = 0; k < refs.length; k++) if (docs[k] != null) k + 1: make(docs[k]!, k)};
      });
  final rules = Rules('${info.lbKey}_$useLang');
  final p = Paper(rules, qs, [Section(chapterName, 0, qs.length - 1)], [Unit(chapterName, 0, qs.length - 1, 15 * 60)], '$chapterName · ${top ? 'Top Questions' : 'PYQ'} ${pyqLevelName(folder).isEmpty ? '' : '${pyqLevelName(folder)} '}Test $testNum', '');
  p.chapter = info;
  return p;
}

/// [up] ('con' / 'si', TSSC-UPCW-V1): the same test taken inside a UP Police course has its own key, attempts and leaderboard.
String cwLbKey(String chapterId, int level, int testNum, [String up = '']) => 'cw_${chapterId.replaceAll(RegExp(r'[^a-zA-Z0-9]'), '')}_L${level}_T$testNum${up.isEmpty ? '' : '_UP${up.toUpperCase()}'}';
/// TSSC-UPCW-V3 (24 Dec 2026): the exam ("bank") whose rows a chapter test uses is found from the rows themselves,
/// so a new chapter never needs an app update. [bank] = the one named by the chapter list, tried first; then a
/// UP Police course takes its own rows before the SSC bank; then whatever bank the chapter has.
String pickBank(Iterable<String> exams, String up, [String bank = '']) {
  final have = exams.where((e) => e.isNotEmpty).toSet();
  for (final e in [if (bank.isNotEmpty) bank, if (up.isNotEmpty) 'up-police', 'ssc-cgl']) {
    if (have.contains(e)) return e;
  }
  return have.isEmpty ? '' : (have.toList()..sort()).first;
}
String upExamId(String up) => up == 'si' ? 'up-police-si' : 'up-police-constable';
String upExamName(String up) => up == 'si' ? 'UP Police SI' : 'UP Police Constable';
/// 'con' / 'si' for an attempt saved from a UP Police course, else ''.
String upOfAttempt(Map a) {
  final u = '${a['up'] ?? ''}';
  if (u == 'con' || u == 'si') return u;
  final e = '${a['exam'] ?? ''}';
  return a['type'] == 'chapterwise' ? (e == 'up-police-si' ? 'si' : (e == 'up-police-constable' ? 'con' : '')) : '';
}

Future<Paper> loadChapterTest({required String chapterId, required String chapterName, required String subject, required int level, required int testNum, required String lang, String up = '', String bank = ''}) async {
  final col = FirebaseFirestore.instance.collection('questions');
  var snap = await col.where('chapterId', isEqualTo: chapterId).where('level', isEqualTo: level).where('testNum', isEqualTo: testNum).get();
  if (snap.docs.isEmpty) {
    snap = await col.where('chapterId', isEqualTo: chapterId).where('level', isEqualTo: '$level').where('testNum', isEqualTo: '$testNum').get();
  }
  final en = <Question>[], hi = <Question>[];
  final rows = [for (final d in snap.docs) if (d.data()['type'] == 'chapterwise') d];
  final use = pickBank([for (final d in rows) '${d.data()['exam'] ?? ''}'], up, bank);
  for (final d in rows) {
    final m = d.data();
    if ('${m['exam'] ?? ''}' != use) continue;
    ((m['language'] ?? m['lang']) == 'hi' ? hi : en).add(Question({'id': d.id, ...m}));
  }
  en.sort((a, b) => a.qNum.compareTo(b.qNum));
  hi.sort((a, b) => a.qNum.compareTo(b.qNum));
  final useLang = (lang == 'hi' && hi.isNotEmpty) || en.isEmpty ? 'hi' : 'en';
  final qs = useLang == 'hi' ? hi : en;
  if (qs.isEmpty) throw 'This test has no questions yet.';
  final id = '${cwLbKey(chapterId, level, testNum, up)}_$useLang';
  final rules = Rules(id);
  if (up.isNotEmpty) {
    rules.chPos = up == 'si' ? 2.5 : 2;
    rules.chNeg = 0;
  }
  final p = Paper(rules, qs, [Section(chapterName, 0, qs.length - 1)], [Unit(chapterName, 0, qs.length - 1, (up.isEmpty ? 15 : 20) * 60)], up.isEmpty ? '$chapterName · Level $level · Test $testNum' : '$chapterName · Test $testNum', '');
  p.chapter = ChapterInfo(chapterId, chapterName, subject, level, testNum, useLang, {for (final q in en) q.qNumOr(0): q}, hi: {for (final q in hi) q.qNumOr(0): q}, up: up);
  return p;
}

// ---- topic-wise current affairs tests (a rolling window of months)
//
// The questions are ordinary chapter-test rows (type chapterwise, exam ssc-cgl) with chapterId = the topic id
// and the month in the CSV's "year" column as YYYY-MM. The app keeps the months of the current window
// (ca-topics/index.json "months"), orders the questions newest month first and cuts them into tests of 25.
// So a month is dropped or added by changing the window: nothing is deleted from the database.

const caMonthNames = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

/// '2026-10', '2026-1', '202610' -> '2026-10'; anything else -> ''.
String caMonthKey(dynamic v) {
  final m = RegExp(r'^\s*(\d{4})\D?(\d{1,2})\s*$').firstMatch(_str(v));
  if (m == null) return '';
  final mo = int.parse(m[2]!);
  return mo < 1 || mo > 12 ? '' : '${m[1]}-${mo.toString().padLeft(2, '0')}';
}

/// '2026-10' -> 'October 2026' (short: 'Oct 2026').
String caMonthLabel(String key, {bool short = false}) {
  if (key.length != 7) return '';
  final n = caMonthNames[int.parse(key.substring(5)) - 1];
  return '${short ? n.substring(0, 3) : n} ${key.substring(0, 4)}';
}

class CaTest {
  final int num; // 1 = the newest questions
  final List<Question> en, hi; // hi is empty, or has the same questions in the same order
  final String newest, oldest; // month keys ('' = undated)
  CaTest(this.num, this.en, this.hi, this.newest, this.oldest);
  int get count => en.isNotEmpty ? en.length : hi.length;
}

class CaPool {
  final String keyId; // topic id + the months covered: results reset cleanly when the window moves
  final List<CaTest> tests;
  CaPool(this.keyId, this.tests);
}

Future<CaPool> loadCaPool(String topicId, List<String> window) async {
  final snap = await FirebaseFirestore.instance.collection('questions').where('chapterId', isEqualTo: topicId).get();
  final keep = {for (final w in window) caMonthKey(w)}..remove('');
  final en = <String, Question>{}, hi = <String, Question>{};
  for (final d in snap.docs) {
    final m = d.data();
    if (m['type'] != 'chapterwise' || m['exam'] != 'ssc-cgl') continue;
    final month = caMonthKey(m['year']);
    if (month.isNotEmpty && keep.isNotEmpty && !keep.contains(month)) continue;
    final q = Question({'id': d.id, ...m, '_mk': month});
    // newest month first; undated questions (Budget, Economic Survey) keep their upload order
    final inv = month.isEmpty ? '999999' : (999999 - int.parse(month.replaceAll('-', ''))).toString();
    final key = '$inv|${_str(m['level']).padLeft(3, '0')}|${_str(m['testNum']).padLeft(4, '0')}|${q.qNum.toString().padLeft(4, '0')}';
    ((m['language'] ?? m['lang']) == 'hi' ? hi : en)[key] = q;
  }
  final base = en.isNotEmpty ? en : hi;
  final keys = base.keys.toList()..sort();
  final tests = <CaTest>[];
  var chunks = <List<String>>[for (var i = 0; i < keys.length; i += 25) keys.sublist(i, i + 25 > keys.length ? keys.length : i + 25)];
  if (chunks.length > 1 && chunks.last.length < 8) {
    final tail = chunks.removeLast();
    chunks.last.addAll(tail);
  }
  for (var n = 0; n < chunks.length; n++) {
    final c = chunks[n];
    final e = en.isEmpty ? <Question>[] : [for (final k in c) en[k]!];
    final h = c.every(hi.containsKey) ? [for (final k in c) hi[k]!] : <Question>[];
    final months = [for (final k in c) '${base[k]!.raw['_mk']}'].where((x) => x.isNotEmpty).toList()..sort();
    tests.add(CaTest(n + 1, e, h, months.isEmpty ? '' : months.last, months.isEmpty ? '' : months.first));
  }
  final all = [for (final q in base.values) '${q.raw['_mk']}'].where((x) => x.isNotEmpty).toList()..sort();
  final tag = all.isEmpty ? '' : '.${all.first.replaceAll('-', '').substring(2)}${all.last.replaceAll('-', '').substring(2)}';
  return CaPool('$topicId$tag', tests);
}

Paper caTestPaper(CaPool pool, CaTest t, String topicName, String lang) {
  final useLang = (lang == 'hi' && t.hi.isNotEmpty) || t.en.isEmpty ? 'hi' : 'en';
  Question make(Question q, int k) => Question({...q.raw, 'qNum': k + 1, '_month': caMonthLabel('${q.raw['_mk']}')});
  final en = [for (var k = 0; k < t.en.length; k++) make(t.en[k], k)];
  final hi = [for (var k = 0; k < t.hi.length; k++) make(t.hi[k], k)];
  final qs = useLang == 'hi' ? hi : en;
  final rules = Rules('${cwLbKey(pool.keyId, 1, t.num)}_$useLang');
  final p = Paper(rules, qs, [Section(topicName, 0, qs.length - 1)], [Unit(topicName, 0, qs.length - 1, 15 * 60)], '$topicName · Test ${t.num}', '');
  p.chapter = ChapterInfo(pool.keyId, topicName, 'gk', 1, t.num, useLang, {for (final q in en) q.qNumOr(0): q}, hi: {for (final q in hi) q.qNumOr(0): q});
  return p;
}

/// Previous-year papers are keyed by paperId (ssc-cgl_2026_tier1_shift-1_2026-10-13_en), mocks by mockId.
bool isPyqId(String id) => !RegExp(r'_mock\d+_').hasMatch(id);

Future<List<Question>> _fetch(String mockId) async {
  final snap = await FirebaseFirestore.instance.collection('questions').where(isPyqId(mockId) ? 'paperId' : 'mockId', isEqualTo: mockId).get();
  final list = [for (final d in snap.docs) Question({'id': d.id, ...d.data()})];
  list.sort((a, b) => a.qNum.compareTo(b.qNum));
  return list;
}

/// TSSC-REVISION-V1: a few questions of one paper by their numbers, without reading the whole paper.
/// The number is stored as a number on some papers and as text on others, so both are asked for;
/// anything not found that way is taken from the whole paper.
Future<Map<int, Question>> fetchQuestionsByNum(String mockId, List<int> nums) async {
  final out = <int, Question>{};
  final col = FirebaseFirestore.instance.collection('questions');
  final field = isPyqId(mockId) ? 'paperId' : 'mockId';
  try {
    for (var i = 0; i < nums.length; i += 15) {
      final part = nums.sublist(i, i + 15 > nums.length ? nums.length : i + 15);
      final snap = await col.where(field, isEqualTo: mockId).where('qNum', whereIn: [...part, for (final n in part) '$n']).get();
      for (final d in snap.docs) {
        final q = Question({'id': d.id, ...d.data()});
        if (q.qNum > 0) out[q.qNum] = q;
      }
    }
  } catch (_) {}
  if (nums.any((n) => !out.containsKey(n))) {
    try {
      for (final q in await _fetch(mockId)) {
        if (nums.contains(q.qNum)) out.putIfAbsent(q.qNum, () => q);
      }
    } catch (_) {}
  }
  return out;
}

String twinId(String mockId, String lang) =>
    mockId.replaceFirstMapped(RegExp(r'([_-])(en|hi|english|hindi)$', caseSensitive: false), (m) {
      final long = m[2]!.length > 2;
      return '${m[1]}${lang == 'hi' ? (long ? 'hindi' : 'hi') : (long ? 'english' : 'en')}';
    });

/// Loads a mock and builds its sections and timed units.
/// [partD] (GD only): take Q61-80 from the other-language paper when it differs from [lang].
/// Subject mocks (website: mock-test-subject.html): one subject's band of a Tier 1 mock.
const subjectMockShort = {'quant': 'Quant', 'reasoning': 'Reasoning', 'gk': 'Gen. Awareness', 'english': 'English', 'computer': 'Computer'};

// TSSC-T2-SUBJ-V1: Tier 2 section tests, as on the website (mock-test-tier2-subject.html):
// each subject's share of the paper's time, its question range as the fallback, +3 / -1.
const _t2Min = {'quant': 30, 'reasoning': 30, 'english': 40, 'gk': 20, 'computer': 15};
const _t2BandCgl = {'quant': [1, 30], 'reasoning': [31, 60], 'english': [61, 105], 'gk': [106, 130], 'computer': [131, 150]};
const _t2BandChsl = {'quant': [1, 30], 'reasoning': [31, 60], 'english': [61, 100], 'gk': [101, 120], 'computer': [121, 135]};

List<int> _subjectBand(String mockId, String subject) {
  if (mockId.contains('_tier2_')) return (mockId.startsWith('ssc-chsl_') ? _t2BandChsl : _t2BandCgl)[subject] ?? const [0, 0];
  return examOfPaper(mockId)?.bands[subject] ?? const [0, 0];
}

int subjectMockMinutes(String mockId, String subject) {
  if (mockId.contains('_tier2_')) return _t2Min[subject] ?? 15;
  return examOfPaper(mockId)?.secTest(subject)?.min ?? examOfPaper(mockId)?.subjMin[subject] ?? 15;
}

// ---------------------------------------------------------------- TSSC-QORDER-V1
// RRB NTPC Graduate and NTPC UG, full mocks and previous-year papers, CBT 1 and CBT 2: the student chooses the
// question order before starting. "Mixed" (default) = one mixed section. "Section-wise" = three tabs (General
// Awareness, Mathematics, Reasoning) on the same single clock. Same rules as the website (/tssc-qorder.js):
// a paper stored mixed (Graduate) keeps its order in Mixed and is sorted by subject for Section-wise; a paper
// stored in subject blocks (UG) gets one fixed mixed order, seeded by the paper id. Answers are saved by question
// number, so marks, ranks and review do not depend on the order.
// Takes over from TSSC-NTPCUG-MIXED-V1 (UG mocks only, section-wise by default).

class QOrder {
  static const _key = 'tssc_ntpcug_order'; // the student's choice (same key as V1)
  static const _last = 'tssc_qord_'; // + paper id: the order of the last attempt on this phone, for its solutions

  static bool isPaper(String mockId) => (mockId.startsWith('rrb-ntpc_') || mockId.startsWith('rrb-ntpc-ug_')) && !mockId.contains('__');

  /// The remembered choice; Mixed until the student picks Section-wise.
  static Future<bool> mixed() async {
    try {
      return (await SharedPreferences.getInstance()).getString(_key) != 'section';
    } catch (_) {
      return true;
    }
  }

  static Future<void> set(bool mixed) async {
    try {
      await (await SharedPreferences.getInstance()).setString(_key, mixed ? 'mixed' : 'section');
    } catch (_) {}
  }

  static Future<void> remember(String mockId, bool mixed) async {
    try {
      await (await SharedPreferences.getInstance()).setString('$_last${qOrderSeed(mockId)}', mixed ? 'm' : 's');
    } catch (_) {}
  }

  /// Order of the last attempt of this paper on this phone (null = not known: the stored order).
  static Future<bool?> last(String mockId) async {
    try {
      final v = (await SharedPreferences.getInstance()).getString('$_last${qOrderSeed(mockId)}');
      return v == null ? null : v == 'm';
    } catch (_) {
      return null;
    }
  }
}

String qOrderSeed(String mockId) => mockId.toLowerCase().replaceFirst(RegExp(r'[_-](en|hi|english|hindi)$'), '');

int _ugMul(int a, int b) => (((a & 0xFFFF) * b) + ((((a >> 16) * b) & 0xFFFF) << 16)) & 0xFFFFFFFF;

int _ugHash(String s) {
  var h = 2166136261;
  for (final c in s.codeUnits) {
    h = _ugMul(h ^ (c & 255), 16777619);
  }
  h ^= h >> 16;
  h = _ugMul(h, 0x85ebca6b);
  h ^= h >> 13;
  h = _ugMul(h, 0xc2b2ae35);
  h ^= h >> 16;
  return h & 0xFFFFFFFF;
}

const _qSubjects = ['Gen. Awareness', 'Quant', 'Reasoning'];
const _qLabels = {'Gen. Awareness': 'General Awareness', 'Quant': 'Mathematics', 'Reasoning': 'Reasoning'};

/// How many times the subject changes in the stored paper (20 or more = stored mixed); 0 = no choice of order here.
int qOrderRuns(String mockId, List<Question> qs) {
  if (!QOrder.isPaper(mockId) || qs.length < 30) return 0;
  var runs = 0;
  String? prev;
  final seen = <String>{};
  for (final q in qs) {
    final s = canonSubject(q.subjectRaw);
    if (!_qSubjects.contains(s)) return 0;
    seen.add(s);
    if (s != prev) {
      runs++;
      prev = s;
    }
  }
  return seen.length < 2 ? 0 : runs;
}

List<Question> ntpcSectionOrder(List<Question> qs) => [
      for (final s in _qSubjects)
        for (final q in qs)
          if (canonSubject(q.subjectRaw) == s) q,
    ];

/// Questions that share one passage / data set / figure (same long opening text or same image) stay together.
List<Question> ntpcMixedOrder(String mockId, List<Question> qs) {
  final seed = qOrderSeed(mockId);
  String txt(Question q) => q.text.replaceAll(RegExp(r'<[^>]*>'), ' ').replaceAll(RegExp(r'\s+'), ' ').trim();
  final groups = <(int, int, List<Question>)>[];
  for (var i = 0; i < qs.length; i++) {
    final q = qs[i];
    var link = false;
    if (i > 0 && groups.isNotEmpty && groups.last.$3.length < 5 && canonSubject(qs[i - 1].subjectRaw) == canonSubject(q.subjectRaw)) {
      final a = txt(qs[i - 1]), b = txt(q);
      var n = 0;
      final m = [a.length, b.length, 90].reduce((x, y) => x < y ? x : y);
      while (n < m && a.codeUnitAt(n) == b.codeUnitAt(n)) {
        n++;
      }
      if (n >= 90) link = true;
      if (q.imageUrl.isNotEmpty && q.imageUrl == qs[i - 1].imageUrl) link = true;
    }
    if (link) {
      groups.last.$3.add(q);
    } else {
      final n = q.qNumOr(i + 1);
      groups.add((_ugHash('$seed|$n'), n, [q]));
    }
  }
  groups.sort((x, y) => x.$1 != y.$1 ? x.$1.compareTo(y.$1) : x.$2.compareTo(y.$2));
  return [for (final g in groups) ...g.$3];
}

Future<Paper> loadPaper(String mockId, String lang, {String? partD, String title = '', String? subject, bool? mixed}) async {
  final rules = Rules(subject == null ? mockId : '${mockId}__$subject');
  var qs = await _fetch(mockId);
  if (qs.isEmpty) throw 'This paper has no questions yet.';
  final sec = subject == null ? null : examOfPaper(mockId)?.secTest(subject);
  if (sec != null) {
    // TSSC-SM-SECTEST-V1: a section test picked by the questions' own subject names (website SM_SUBJ_SETS)
    final picked = qs.where((q) => sec.match.contains(SecTest.norm(q.subjectRaw))).toList();
    if (picked.isEmpty) throw 'This mock has no ${sec.name} questions yet.';
    if (title.isEmpty) {
      try {
        final meta = await FirebaseFirestore.instance.collection('mock_tests').doc(mockId).get();
        title = _str((meta.data() ?? const {})['title']);
      } catch (_) {}
    }
    return Paper(rules, picked, [Section(sec.name, 0, picked.length - 1)], [Unit('${sec.name} section', 0, picked.length - 1, sec.min * 60)],
        title.isEmpty ? '' : '$title · ${sec.name}', '');
  }
  if (subject != null) {
    final short = subjectMockShort[subject] ?? 'Quant';
    var picked = qs.where((q) => canonSubject(q.subjectRaw) == short || (rules.gd && subject == 'english' && RegExp(r'hindi|हिंदी|हिन्दी', caseSensitive: false).hasMatch(q.subjectRaw))).toList();
    if (picked.length < 5) {
      final band = _subjectBand(mockId, subject);
      picked = qs.where((q) => q.qNum >= band[0] && q.qNum <= band[1]).toList();
    }
    if (picked.isEmpty) throw 'This ${isPyqId(mockId) ? 'paper' : 'mock'} has no ${short == 'Quant' ? 'Maths' : short} questions yet.';
    if (title.isEmpty) {
      try {
        final meta = await FirebaseFirestore.instance.collection('mock_tests').doc(mockId).get();
        title = _str((meta.data() ?? const {})['title']);
      } catch (_) {}
    }
    final label = rules.mts && short == 'Quant' ? 'Maths' : short;
    return Paper(rules, picked, [Section(label, 0, picked.length - 1)], [Unit('$label section', 0, picked.length - 1, subjectMockMinutes(mockId, subject) * 60)],
        title.isEmpty ? '' : '$title · ${short == 'Gen. Awareness' ? 'Gen. Awareness' : short}', '');
  }
  var pd = '';
  if (rules.gd) {
    pd = lang;
    if (partD != null && partD != lang) {
      try {
        final twin = (await _fetch(twinId(mockId, partD))).where((q) => q.qNum >= 61 && q.qNum <= 80).toList();
        if (twin.length == 20) {
          qs = [...qs.where((q) => q.qNum < 61 || q.qNum > 80), ...twin]..sort((a, b) => a.qNum.compareTo(b.qNum));
          pd = partD;
        }
      } catch (_) {}
    }
  }
  if (title.isEmpty && !isPyqId(mockId)) {
    try {
      final meta = await FirebaseFirestore.instance.collection('mock_tests').doc(mockId).get();
      title = _str((meta.data() ?? const {})['title']);
    } catch (_) {}
  }

  if (title.isEmpty && rules.aic) title = (aicSeriesOf(mockId) ?? aicCgl).title(aicRoundOf(mockId));

  // TSSC-QORDER-V1: an RRB NTPC paper in the order the student chose ([mixed] null = as it is stored)
  final runs = qOrderRuns(mockId, qs);
  final canMix = runs > 0, storedMixed = runs >= 20;
  final isMixed = canMix && (mixed ?? storedMixed);
  var movedTo = const <int>[];
  if (canMix) {
    final stored = qs;
    qs = isMixed ? (storedMixed ? stored : ntpcMixedOrder(mockId, stored)) : ntpcSectionOrder(stored);
    final at = {for (var i = 0; i < qs.length; i++) qs[i]: i};
    final moved = [for (final q in stored) at[q]!];
    if (Iterable<int>.generate(moved.length).any((i) => moved[i] != i)) movedTo = moved;
  }

  // sections: consecutive questions of one subject
  final sections = <Section>[];
  String? prev;
  for (var i = 0; i < qs.length; i++) {
    final subj = canonSubject(qs[i].subjectRaw);
    if (subj != prev) {
      if (sections.isNotEmpty) sections.last.to = i - 1;
      sections.add(Section(subjectShort[subj] ?? (subj.isEmpty ? 'Part ${sections.length + 1}' : subj), i, qs.length - 1));
      prev = subj;
    }
  }
  if (sections.isEmpty) sections.add(Section('All Questions', 0, qs.length - 1));

  final units = <Unit>[];
  final def = rules.def;
  if (def != null) {
    // TSSC-OPENCAT-V1: a paper whose pattern is written in catalog.json
    if (def.parts.isNotEmpty) {
      // sections are the paper's own parts (consecutive questions of one part), named as the catalog names them
      sections.clear();
      PartDef? prevPart;
      var started = false;
      for (var i = 0; i < qs.length; i++) {
        final part = def.partOf(qs[i].subjectRaw, qs[i].qNumOr(i + 1));
        if (!started || part != prevPart) {
          if (sections.isNotEmpty) sections.last.to = i - 1;
          sections.add(Section(part?.name ?? 'Part ${sections.length + 1}', i, qs.length - 1));
          prevPart = part;
          started = true;
        }
      }
    }
    if (def.timing == 'parts' && def.parts.isNotEmpty) {
      for (var i = 0; i < sections.length; i++) {
        var min = def.min;
        for (final p in def.parts) {
          if (p.name == sections[i].label && p.min > 0) min = p.min;
        }
        units.add(Unit('Part ${i + 1} · ${sections[i].label}', sections[i].from, sections[i].to, min * 60));
      }
    } else if (def.timing == 'sections') {
      for (final s in sections) {
        units.add(Unit(s.label, s.from, s.to, def.min * 60));
      }
    } else {
      units.add(Unit('${def.name} paper', 0, qs.length - 1, rules.defMin * 60)); // TSSC-TABMIN-V1: a tab's own minutes
    }
  } else if (rules.aicParts) {
    // CGL Tier 2 All India Challenge, CGL and CHSL Tier 2 mocks: every part on its own clock, in paper order, no going back
    const mins = {'Quant': 30, 'Reasoning': 30, 'English': 40, 'Gen. Awareness': 20, 'Computer': 15};
    for (var i = 0; i < sections.length; i++) {
      final c = canonSubject(sections[i].label);
      if (c == 'Quant') sections[i] = Section('Maths', sections[i].from, sections[i].to);
      units.add(Unit('Part ${i + 1} · ${sections[i].label}', sections[i].from, sections[i].to, (mins[c] ?? 30) * 60));
    }
  } else if (rules.aic) {
    // CHSL Tier 1 All India Challenge: SSC CHSL 2026 timing, four parts of 15 minutes, in paper order, no going back
    for (var i = 0; i < sections.length; i++) {
      if (canonSubject(sections[i].label) == 'Quant') sections[i] = Section('Maths', sections[i].from, sections[i].to);
      units.add(Unit('Part ${i + 1} · ${sections[i].label}', sections[i].from, sections[i].to, 15 * 60));
    }
  } else if (rules.tier2) {
    const phaseOf = {'Quant': 0, 'Reasoning': 0, 'English': 1, 'Gen. Awareness': 1, 'Computer': 2};
    const meta = [('Section I', 60 * 60), ('Section II', 60 * 60), ('Section III', 15 * 60)];
    int? curPhase;
    for (final s in sections) {
      final ph = phaseOf[canonSubject(s.label)] ?? curPhase ?? units.length;
      if (curPhase != ph || units.isEmpty) {
        final m = ph < meta.length ? meta[ph] : ('Section ${units.length + 1}', 60 * 60);
        units.add(Unit(m.$1, s.from, s.to, m.$2));
        curPhase = ph;
      } else {
        final last = units.removeLast();
        units.add(Unit(last.label, last.from, s.to, last.seconds));
      }
    }
    if (units.isEmpty) units.add(Unit('Full Test', 0, qs.length - 1, 135 * 60));
    for (var k = 0; k < units.length; k++) {
      final u = units[k];
      final names = [for (final s in sections) if (s.from >= u.from && s.to <= u.to) s.label];
      units[k] = Unit('${u.label} · ${names.join(' + ')}', u.from, u.to, u.seconds);
    }
  } else if (rules.paper) {
    units.add(Unit('Full paper', 0, qs.length - 1, 120 * 60));
  } else if (rules.mts) {
    for (var i = 0; i < sections.length; i++) {
      if (sections[i].label == 'Quant') sections[i] = Section('Maths', sections[i].from, sections[i].to);
    }
    final split = rules.ex!.split > 0 ? rules.ex!.split : qs.length ~/ 2;
    var cut = -1;
    for (var i = 0; i < qs.length; i++) {
      if (qs[i].qNumOr(i + 1) > split) {
        cut = i;
        break;
      }
    }
    if (cut < 0) cut = qs.length < split ? qs.length : split;
    if (cut > 0) units.add(Unit('Session I', 0, cut - 1));
    if (cut < qs.length) units.add(Unit('Session II', cut, qs.length - 1));
  } else if (rules.ntpc) {
    sections
      ..clear()
      ..add(Section('All Questions', 0, qs.length - 1));
    units.add(Unit('${rules.ex!.name} Paper', 0, qs.length - 1));
  } else if (rules.oneClock) {
    units.add(Unit('${rules.ex!.name} Paper', 0, qs.length - 1, rules.ex!.fullMin * 60));
  } else {
    for (final s in sections) {
      units.add(Unit(s.label, s.from, s.to));
    }
  }
  if (canMix) {
    // TSSC-QORDER-V1: one mixed section, or three section tabs, on the paper's single clock (CBT 1 and CBT 2)
    sections.clear();
    if (isMixed) {
      sections.add(Section('All Questions', 0, qs.length - 1));
    } else {
      for (var i = 0; i < qs.length; i++) {
        final label = _qLabels[canonSubject(qs[i].subjectRaw)]!;
        if (sections.isNotEmpty && sections.last.label == label) continue;
        if (sections.isNotEmpty) sections.last.to = i - 1;
        sections.add(Section(label, i, qs.length - 1));
      }
    }
  }
  return Paper(rules, qs, sections, units, title, pd)
    ..canMix = canMix
    ..mixed = isMixed
    ..storedMixed = storedMixed
    ..movedTo = movedTo;
}

/// English version of each question of a Hindi paper, by question number (for "View in English").
Future<Map<int, Question>> loadEnglishTwin(String mockId) async {
  final out = <int, Question>{};
  try {
    for (final q in await _fetch(twinId(mockId.replaceFirst(RegExp(r'__[a-z]+$'), ''), 'en'))) {
      out[q.qNum] = q;
    }
  } catch (_) {}
  return out;
}

/// TSSC-EXAMUI-V1: Hindi version of each question of an English paper, by question number (for "हिंदी में देखें").
/// An empty map = this test has no Hindi version; null = it could not be loaded (network).
Future<Map<int, Question>?> loadHindiTwin(String mockId) async {
  final base = mockId.replaceFirst(RegExp(r'__[a-z]+$'), '');
  final id = twinId(base, 'hi');
  if (id == base) return {};
  try {
    final out = <int, Question>{};
    for (final q in await _fetch(id)) {
      final l = '${q.raw['language'] ?? q.raw['lang'] ?? ''}'.trim().toLowerCase();
      if (l == 'en' || l == 'eng' || l == 'english') continue;
      out[q.qNum] = q;
    }
    return out;
  } catch (_) {
    return null;
  }
}

// ---------------------------------------------------------------- saved progress

class Progress {
  Map<int, String> answers = {};
  Set<int> marked = {};
  Set<int> visited = {0};
  Map<int, int> qMs = {}; // time spent per question
  int unit = 0;
  int current = 0;
  List<int> remaining = [];
  bool untimed = false; // chapter tests can be taken without a clock
  Set<int> seen = {}; // TSSC-PRACTICE-V1: untimed practice, questions whose solution was opened (answer locked)
  int startedAt = 0; // All India Challenge, live: server time of the first start (the 2 h 25 min hard stop runs from it)
  bool? mixed; // TSSC-QORDER-V1: the order the answers belong to (null = saved before this choice: the stored order)

  Map<String, dynamic> toJson() => {
        'a': answers.map((k, v) => MapEntry('$k', v)),
        'm': marked.toList(),
        'v': visited.toList(),
        't': qMs.map((k, v) => MapEntry('$k', v)),
        'u': unit,
        'c': current,
        'r': remaining,
        'ut': untimed,
        if (seen.isNotEmpty) 'ps': seen.toList(),
        if (startedAt > 0) 'st': startedAt,
        if (mixed != null) 'o': mixed! ? 1 : 0,
        'at': DateTime.now().millisecondsSinceEpoch,
      };

  static Progress fromJson(Map<String, dynamic> j) {
    final p = Progress();
    (j['a'] as Map? ?? {}).forEach((k, v) => p.answers[int.parse('$k')] = '$v');
    p.marked = {for (final x in (j['m'] as List? ?? [])) (x as num).toInt()};
    p.visited = {for (final x in (j['v'] as List? ?? [0])) (x as num).toInt()};
    (j['t'] as Map? ?? {}).forEach((k, v) => p.qMs[int.parse('$k')] = (v as num).toInt());
    p.unit = (j['u'] as num? ?? 0).toInt();
    p.current = (j['c'] as num? ?? 0).toInt();
    p.remaining = [for (final x in (j['r'] as List? ?? [])) (x as num).toInt()];
    p.untimed = j['ut'] == true;
    p.seen = {for (final x in (j['ps'] as List? ?? [])) (x as num).toInt()};
    p.startedAt = (j['st'] as num? ?? 0).toInt();
    p.mixed = j['o'] == null ? null : j['o'] == 1;
    return p;
  }

  /// TSSC-QORDER-V1: moves everything saved by position from the stored order to the paper's present order.
  void moveTo(List<int> to) {
    if (to.isEmpty) return;
    int at(int i) => i >= 0 && i < to.length ? to[i] : i;
    answers = {for (final e in answers.entries) at(e.key): e.value};
    marked = {for (final i in marked) at(i)};
    visited = {for (final i in visited) at(i)};
    qMs = {for (final e in qMs.entries) at(e.key): e.value};
    seen = {for (final i in seen) at(i)};
    current = at(current);
  }
}

String _progressKey(String uid, String mockId, String partD) => 'tssc_prog_${uid}_${mockId}_$partD';

Future<Progress?> loadProgress(String uid, String mockId, String partD) async {
  try {
    final s = (await SharedPreferences.getInstance()).getString(_progressKey(uid, mockId, partD));
    if (s == null) return null;
    final j = jsonDecode(s) as Map<String, dynamic>;
    // a test left half-way stays resumable until it is submitted or restarted (no expiry, 2026-11-19)
    return Progress.fromJson(j);
  } catch (_) {
    return null;
  }
}

Future<void> saveProgress(String uid, String mockId, String partD, Progress p) async {
  try {
    await (await SharedPreferences.getInstance()).setString(_progressKey(uid, mockId, partD), jsonEncode(p.toJson()));
  } catch (_) {}
}

/// Unfinished tests on this phone: base id (no language) → [lang, partD].
Future<Map<String, List<String>>> loadInProgress(String uid) async {
  final out = <String, List<String>>{};
  try {
    final prefs = await SharedPreferences.getInstance();
    final pre = 'tssc_prog_${uid}_';
    for (final k in prefs.getKeys()) {
      if (!k.startsWith(pre)) continue;
      try {
        final j = jsonDecode(prefs.getString(k) ?? '') as Map<String, dynamic>;
        final rest = k.substring(pre.length);
        final cut = rest.lastIndexOf('_');
        var mockId = rest.substring(0, cut);
        final partD = rest.substring(cut + 1);
        // one subject section ("<base>_<lang>__<subject>") is listed as "<base>__<subject>"
        var tail = '';
        final ss = mockId.indexOf('__');
        if (ss > 0) {
          tail = mockId.substring(ss);
          mockId = mockId.substring(0, ss);
        }
        final lc = mockId.lastIndexOf('_');
        final lang = mockId.substring(lc + 1);
        if (lang != 'en' && lang != 'hi') continue;
        out[mockId.substring(0, lc) + tail] = [lang, partD];
      } catch (_) {}
    }
  } catch (_) {}
  return out;
}

Future<void> clearProgress(String uid, String mockId, String partD) async {
  try {
    await (await SharedPreferences.getInstance()).remove(_progressKey(uid, mockId, partD));
  } catch (_) {}
}

// ---------------------------------------------------------------- daily limit

const int freeLimit = 15;
const int paidLimit = 80;
const List<String> _admins = ['nirala01@gmail.com', 'ashish@trickyssc.com'];

String _todayIst() => DateTime.now().toUtc().add(const Duration(hours: 5, minutes: 30)).toIso8601String().substring(0, 10);

bool _isAdmin(User u) => isAdminEmail(u.email);

/// TSSC-OPEN-V2: the admin accounts (they also see the courses marked "adminOnly" in catalog.json).
bool isAdminEmail(String? email) {
  final e = (email ?? '').toLowerCase();
  return e.isNotEmpty && (_admins.contains(e) || e.endsWith('@trickyssc.com'));
}

Future<int> _usedToday(String uid) async {
  final s = await FirebaseFirestore.instance.collection('users').doc(uid).get();
  final t = (s.data() ?? const {})['dailyTests'];
  if (t is Map && t['d'] == _todayIst()) return int.tryParse('${t['n']}') ?? 0;
  return 0;
}

/// Null = may start. Otherwise the limit that was reached.
Future<int?> dailyLimitReached(User u, bool paid) async {
  if (_isAdmin(u)) return null;
  try {
    final used = await _usedToday(u.uid).timeout(const Duration(seconds: 4));
    final limit = paid ? paidLimit : freeLimit;
    return used >= limit ? limit : null;
  } catch (_) {
    return null;
  }
}

Future<void> countDailyTest(User u) async {
  if (_isAdmin(u)) return;
  try {
    final n = await _usedToday(u.uid) + 1;
    await FirebaseFirestore.instance.collection('users').doc(u.uid).set({
      'dailyTests': {'d': _todayIst(), 'n': n}
    }, SetOptions(merge: true));
  } catch (_) {}
}

// ---------------------------------------------------------------- result

class SubjectStat {
  int correct = 0, wrong = 0, skip = 0;
  double marks = 0;
}

class Result {
  final int correct, wrong, skip, total;
  final double marks, maxMarks, pct;
  final Map<String, SubjectStat> subjects;
  final int timeUsed;
  String? attemptId;
  bool saved = false;
  int? rank;
  int? candidates;
  bool lbSaved = true; // false: the leaderboard row could not be written (matters for a live challenge attempt)
  // SSC CGL Tier II Paper I: the Computer module is qualifying only. When set, marks / maxMarks / pct leave it out
  // (390-mark merit, as SSC ranks) and its own score is kept here.
  double? computerMarks, computerMax;
  bool get merit => computerMarks != null;
  Map<String, dynamic> get meritFields =>
      merit ? {'meritV': 1, 'computerMarks': computerMarks, 'computerMax': computerMax} : const <String, dynamic>{};
  Result(this.correct, this.wrong, this.skip, this.total, this.marks, this.maxMarks, this.pct, this.subjects, this.timeUsed);
}

double _r1(double v) => double.parse(v.toStringAsFixed(1));

Result scorePaper(Paper p, Progress pr) {
  final rules = p.rules;
  var correct = 0, wrong = 0, skip = 0;
  var mk = 0.0;
  final subj = <String, SubjectStat>{};
  for (var i = 0; i < p.questions.length; i++) {
    final q = p.questions[i];
    final key = rules.statKey(q);
    final s = subj.putIfAbsent(key, () => SubjectStat());
    final a = pr.answers[i];
    if (a == null || a.isEmpty) {
      skip++;
      s.skip++;
      continue;
    }
    final v = a == q.correct ? rules.posOf(q, i) : -rules.neg(q, i);
    if (a == q.correct) {
      correct++;
      s.correct++;
    } else {
      wrong++;
      s.wrong++;
    }
    mk += v;
    s.marks += v;
  }
  // TSSC-T2OLD-V1: the old English paper cuts 0.25, so its marks keep two decimals, as on the website
  var marks = oldT2Of(rules.mockId) == 'english' ? (mk * 100).round() / 100 : _r1(mk);
  var maxMarks = p.questions.length * rules.pos;
  if (rules.def != null) {
    maxMarks = 0;
    for (var i = 0; i < p.questions.length; i++) {
      maxMarks += rules.posOf(p.questions[i], i);
    }
  }
  // SSC CGL Tier II Paper I (regular mocks, previous-year papers, All India Challenge): merit is on 390 marks,
  // the Computer module is qualifying only. TSSC-CHSLT2-V1: SSC CHSL Tier II mocks and previous-year papers too (360 marks).
  // Not for Paper II / III or a single-subject section.
  double? compMarks, compMax;
  final ck = _computerKey(subj.keys);
  if (ck != null && rules.pos == 3 && RegExp(r'^ssc-(cgl|chsl)_').hasMatch(rules.mockId.toLowerCase()) && !rules.mockId.contains('__')) {
    final c = subj[ck]!;
    compMarks = _r1(c.marks);
    compMax = (c.correct + c.wrong + c.skip) * rules.pos;
    marks = _r1(mk - c.marks);
    maxMarks = maxMarks - compMax;
  }
  final pct = maxMarks > 0 ? _r1(marks / maxMarks * 100) : 0.0;
  final used = (pr.qMs.values.fold<int>(0, (a, b) => a + b) / 1000).round();
  return Result(correct, wrong, skip, p.questions.length, marks, maxMarks, pct, subj, used)
    ..computerMarks = compMarks
    ..computerMax = compMax;
}

final RegExp _computerRe = RegExp('comput|\u0915\u0902\u092a\u094d\u092f\u0942\u091f\u0930', caseSensitive: false);

/// The Computer subject among [keys] when there is at least one other subject beside it, else null.
String? _computerKey(Iterable<String> keys) {
  if (keys.length < 2) return null;
  for (final k in keys) {
    if (_computerRe.hasMatch(k)) return k;
  }
  return null;
}

String _examName(String id) => examById(id)?.name ?? id.toUpperCase().replaceAll('-', ' ');

/// Saves the attempt, the user's totals, the leaderboard row and the per-question tallies,
/// the same documents the website writes.
Future<void> saveResult(User u, Exam exam, Paper p, Progress pr, Result r) async {
  final db = FirebaseFirestore.instance;
  final rules = p.rules;
  final mockId = rules.mockId;
  final label = p.title.isNotEmpty ? p.title : _examName(exam.id);
  final log = <Map<String, dynamic>>[];
  for (var i = 0; i < p.questions.length; i++) {
    final q = p.questions[i];
    final a = pr.answers[i] ?? '';
    log.add({
      'q': q.qNumOr(i + 1),
      's': rules.statKey(q),
      'ch': (_str(q.raw['chapterId']).isNotEmpty ? _str(q.raw['chapterId']) : q.chapter).replaceAll(RegExp(r'<[^>]*>'), ' ').replaceAll('&nbsp;', ' ').replaceAll('&amp;', '&').replaceAll(RegExp(r'\s+'), ' ').trim().characters40(),
      'd': q.difficulty,
      'a': a,
      'c': q.correct,
      'r': a.isEmpty ? 'k' : (a == q.correct ? 'c' : 'w'),
      't': ((pr.qMs[i] ?? 0) / 1000).round(),
    });
  }
  final subjectStats = r.subjects.map((k, v) => MapEntry(k, {'correct': v.correct, 'wrong': v.wrong, 'skip': v.skip}));
  final subjectMarks = r.subjects.map((k, v) => MapEntry(k, _r1(v.marks)));
  final pyq = isPyqId(mockId);
  final year = pyq ? (RegExp(r'^[a-z-]+_(\d{4})_').firstMatch(mockId)?.group(1) ?? '') : '';
  final ch = p.chapter;
  // TSSC-SUBJPRAC-V1: a subject PYQ without the timer, and a timed attempt after it (the answers were seen), are saved
  // but stay out of the leaderboard and the question statistics
  final free = p.subjectPyq && pr.untimed;
  final noRank = free || (p.subjectPyq && await practisedBefore(u.uid, mockId));
  final attemptId = ch != null
      ? (ch.pyq
          ? 'cwp_${u.uid}_ssc_${ch.pyqTier}_${ch.chapterId.replaceAll(RegExp(r'[^a-zA-Z0-9]'), '')}_T${ch.testNum}_${ch.lang}'
          : 'cw_${u.uid}_${ch.chapterId.replaceAll(RegExp(r'[^a-zA-Z0-9]'), '')}_L${ch.level}_T${ch.testNum}_${ch.lang}${ch.up.isEmpty ? '' : '_up${ch.up}'}')
      : '${u.uid}_${exam.id}_${year.isEmpty ? 'na' : year}_${DateTime.now().millisecondsSinceEpoch}';
  final payload = ch != null
      ? <String, dynamic>{
          'uid': u.uid,
          'type': ch.pyq ? 'pyq-chapter' : 'chapterwise',
          if (ch.pyq) 'src': ch.top ? 'top' : 'pyq',
          if (ch.pyq) 'tier': ch.pyqTier,
          'exam': ch.pyq ? 'ssc' : (ch.up.isNotEmpty ? upExamId(ch.up) : 'ssc-cgl'),
          if (ch.up.isNotEmpty) 'up': ch.up,
          if (ch.up.isNotEmpty) 'course': upExamName(ch.up),
          if (ch.up.isNotEmpty) 'maxMarks': r.total * p.rules.pos,
          'examName': ch.pyq ? '${ch.chapterName} (${ch.top ? 'Top Questions' : 'PYQ'}${pyqLevelName(ch.folder).isEmpty ? '' : ' · ${pyqLevelName(ch.folder)}'})' : ch.chapterName,
          'subject': ch.subject,
          'chapter': ch.chapterId,
          'chapterId': ch.chapterId,
          'chapterName': ch.chapterName,
          'level': ch.level,
          'testNum': ch.testNum,
          'language': ch.lang,
          'correct': r.correct,
          'wrong': r.wrong,
          'skip': r.skip,
          'total': r.total,
          'marks': r.marks,
          'percentage': r.pct,
          'name': u.displayName ?? '',
          'email': u.email ?? '',
          'phone': u.phoneNumber ?? '',
          'answers': log,
          'timeUsed': r.timeUsed,
          'analyticsV': 1,
          'lbKey': ch.lbKey,
          'timestamp': FieldValue.serverTimestamp(),
          'clientSubmittedAt': DateTime.now().toUtc().toIso8601String(),
        }
      : <String, dynamic>{
    'uid': u.uid,
    'exam': exam.id,
    'year': year,
    'examName': label,
    'paperId': pyq ? mockId : '',
    'mockId': pyq ? '' : mockId,
    'total': r.total,
    'correct': r.correct,
    'wrong': r.wrong,
    'skip': r.skip,
    'marks': r.marks,
    'percentage': r.pct,
    if (r.merit || rules.def != null) 'maxMarks': r.maxMarks,
    ...r.meritFields,
    'subjectStats': subjectStats,
    'subjectMarks': subjectMarks,
    'answers': log,
    'timeUsed': r.timeUsed,
    'analyticsV': 1,
    if (free) 'untimed': true,
    if (noRank && !free) 'noRank': true,
    'partD': p.partD,
    if (rules.def != null) 'tier': rules.def!.tag, // TSSC-OPENCAT-V1: a catalog paper is filed under its own tag
    if (rules.def == null && (rules.tier2 || rules.paper)) 'tier': 'tier2', // the website files Paper II / III attempts under tier2 too
    if (rules.aic && !rules.tier2) 'tier': 'tier1', // CHSL Tier 1 All India Challenge
    if (p.aic != null) 'aic': p.aic!.toAttempt(), // All India Challenge: {round, live, resultAt}
    // one subject section on its own: a mock's, or a previous-year paper's (same fields as the website)
    if (mockId.contains('__')) (pyq ? 'basePaperId' : 'baseMockId'): mockId.substring(0, mockId.indexOf('__')),
    if (mockId.contains('__')) 'subjectKey': mockId.substring(mockId.indexOf('__') + 2),
    if (mockId.contains('__')) 'testKind': pyq ? 'pyq-subject' : 'mock-subject',
    'timestamp': FieldValue.serverTimestamp(),
    'clientSubmittedAt': DateTime.now().toUtc().toIso8601String(),
  };
  await db.collection('attempts').doc(attemptId).set(payload, SetOptions(merge: ch == null));
  r.attemptId = attemptId;
  r.saved = true;

  // app usage, for the testers page (admin-testers.html)
  db.collection('users').doc(u.uid).set({
    'appTests': FieldValue.increment(1),
    'lastAppTest': FieldValue.serverTimestamp(),
    'appDays': FieldValue.arrayUnion([_todayIst()]),
  }, SetOptions(merge: true)).catchError((_) {});

  // user totals (same arithmetic as the website; chapter tests do not count here)
  if (ch == null) try {
    final ref = db.collection('users').doc(u.uid);
    final snap = await ref.get();
    final d = snap.data() ?? const {};
    if (snap.exists) {
      final total = int.tryParse('${d['totalTests'] ?? 0}') ?? 0;
      final avg = double.tryParse('${d['avgScore'] ?? 0}') ?? 0;
      final best = double.tryParse('${d['bestScore'] ?? 0}') ?? 0;
      final nt = total + 1;
      await ref.set({
        'totalTests': nt,
        'avgScore': double.parse(((avg * total + r.pct) / nt).toStringAsFixed(1)),
        'bestScore': r.pct > best ? r.pct : best,
        'lastActive': FieldValue.serverTimestamp(),
      }, SetOptions(merge: true));
    } else {
      await ref.set({'uid': u.uid, 'totalTests': 1, 'avgScore': r.pct, 'bestScore': r.pct, 'lastActive': FieldValue.serverTimestamp()}, SetOptions(merge: true));
    }
  } catch (_) {}

  final base = lbBase(mockId);

  // leaderboard: FIRST attempt only (TSSC-FIRSTATTEMPT-V1, 9 Dec 2026) — a reattempt never replaces the row,
  // and only a first attempt feeds qstats (% right, average time, Topper row). All India Challenge: the board is live attempts only, so the free mock
  // taken after the result writes no row; a live attempt tries three times, because that row is the proof of "submitted".
  final aicFree = p.aic != null && !p.aic!.live;
  var firstTry = true;
  if (!aicFree && !noRank) {
    String name = 'Student';
    try {
      final us = await db.collection('users').doc(u.uid).get();
      final ud = us.data() ?? const {};
      name = '${ud['name'] ?? ud['displayName'] ?? u.displayName ?? ''}'.trim();
      if (name.isEmpty) name = 'Student';
    } catch (_) {}
    final ref = db.collection('leaderboards').doc(base).collection('scores').doc(u.uid);
    var ok = false;
    for (var tries = 0; tries < (p.aic != null ? 3 : 1) && !ok; tries++) {
      try {
        await db.runTransaction((tx) async {
          final cur = await tx.get(ref);
          if (tries == 0) firstTry = !cur.exists;
          var prev = cur.exists ? ((cur.data() ?? const {})['marks'] as num? ?? 0).toDouble() : double.negativeInfinity;
          // a best score saved before the 390-mark change still includes Computer: compare it on the merit basis
          Map<String, dynamic>? legacy;
          if (r.merit && cur.exists && (cur.data() ?? const {})['meritV'] == null) {
            final pd = cur.data() ?? const <String, dynamic>{};
            final sm = pd['subjectMarks'];
            final pk = sm is Map ? _computerKey(sm.keys.map((e) => '$e')) : null;
            if (pk != null) {
              final cm = ((sm as Map)[pk] as num? ?? 0).toDouble();
              prev = _r1(prev - cm);
              final mx = (pd['maxMarks'] as num? ?? 0).toDouble() - (r.computerMax ?? 0);
              legacy = {'marks': prev, 'meritV': 1, 'computerMarks': cm, 'computerMax': r.computerMax};
              if (mx > 0) {
                legacy['maxMarks'] = mx;
                legacy['accuracy'] = _r1(prev / mx * 100);
              }
            }
          }
          if (!cur.exists) {
            tx.set(ref, {
              'uid': u.uid,
              'name': name,
              'paperId': base,
              'paperName': ch != null ? ch.lbName : label,
              'marks': r.marks,
              'maxMarks': r.maxMarks,
              'accuracy': r.pct,
              'subjectMarks': ch != null ? <String, dynamic>{} : subjectMarks,
              'timeUsed': r.timeUsed,
              ...r.meritFields,
              'submittedAt': FieldValue.serverTimestamp(),
            });
          } else if (legacy != null) {
            tx.set(ref, legacy, SetOptions(merge: true));
          } else if ((cur.data() ?? const {})['name'] != name && name != 'Student') {
            tx.set(ref, {'name': name}, SetOptions(merge: true));
          }
        });
        ok = true;
      } catch (_) {}
    }
    r.lbSaved = ok;
  }

  // per-question tallies and the topper row — first attempts only
  if (firstTry && !noRank) try {
    final qs = <String, dynamic>{};
    for (final x in log) {
      final t = (x['t'] as int);
      qs['q${x['q']}'] = {
        'a': FieldValue.increment(x['r'] == 'k' ? 0 : 1),
        'c': FieldValue.increment(x['r'] == 'c' ? 1 : 0),
        'ts': FieldValue.increment(t),
        'tn': FieldValue.increment(t > 0 ? 1 : 0),
      };
    }
    await db.collection('qstats').doc(base).set({'n': FieldValue.increment(1), 'total': r.total, 'updatedAt': FieldValue.serverTimestamp(), 'q': qs}, SetOptions(merge: true));
    final sn = await db.collection('qstats').doc(base).get();
    final tp = (sn.data() ?? const {})['top'];
    final beat = !(tp is Map &&
        ((tp['m'] as num? ?? 0) > r.marks || ((tp['m'] as num? ?? 0) == r.marks && (tp['tu'] as num? ?? 0) > 0 && (tp['tu'] as num? ?? 0) <= r.timeUsed)));
    if (beat && !aicFree) {
      final tq = <String, String>{for (final x in log) 'q${x['q']}': '${x['r']}${x['t']}'};
      await db.collection('qstats').doc(base).set({
        'top': {'m': r.marks, 'tu': r.timeUsed, 'q': tq, 'at': FieldValue.serverTimestamp()}
      }, SetOptions(mergeFields: ['top']));
    }
  } catch (_) {}

  // rank among everyone who took this mock (a challenge paper shows its rank only from the result time)
  if (p.aic == null && !noRank) try {
    final col = db.collection('leaderboards').doc(base).collection('scores');
    final above = await col.where('marks', isGreaterThan: r.marks).count().get();
    final all = await col.count().get();
    r.rank = (above.count ?? 0) + 1;
    r.candidates = all.count;
  } catch (_) {}
}

/// TSSC-SUBJPRAC-V1: subject PYQs whose solutions were opened without the timer. Kept on the phone, and found from the
/// saved attempts when it was done on the website or another phone.
String _pracKey(String uid, String mockId) => 'tssc_prac_${uid}_${lbBase(mockId)}';

Future<void> markPractised(String uid, String mockId) async {
  try {
    await (await SharedPreferences.getInstance()).setBool(_pracKey(uid, mockId), true);
  } catch (_) {}
}

Future<bool> practisedBefore(String uid, String mockId) async {
  try {
    if ((await SharedPreferences.getInstance()).getBool(_pracKey(uid, mockId)) == true) return true;
    final cut = mockId.indexOf('__');
    final base = lbBase(mockId.substring(0, cut)), sub = mockId.substring(cut + 2);
    final sn = await FirebaseFirestore.instance
        .collection('attempts')
        .where('uid', isEqualTo: uid)
        .where('basePaperId', whereIn: ['${base}_en', '${base}_hi'])
        .get()
        .timeout(const Duration(seconds: 6));
    return sn.docs.any((d) => d.data()['untimed'] == true && d.data()['subjectKey'] == sub);
  } catch (_) {
    return false;
  }
}

String lbBase(String mockId) => mockId.replaceFirstMapped(RegExp(r'([_-])(hi|en|hindi|english)(__[a-z]+)?$', caseSensitive: false), (m) => m[3] ?? '');

extension on String {
  String characters40() => length <= 40 ? this : substring(0, 40);
}
