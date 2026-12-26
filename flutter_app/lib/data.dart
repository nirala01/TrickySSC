import 'dart:convert';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:flutter/material.dart';
import 'ui/dark.dart';
import 'package:flutter/services.dart' show rootBundle;
import 'package:http/http.dart' as http;

import 'aic.dart';
import 'aic_io.dart';
import 'package:shared_preferences/shared_preferences.dart';

const String otpApi = 'https://trickyssc-otp.nirala01.workers.dev';
const Color saffron = Color(0xFFFF6B00);

class Exam {
  final String k; // short key kept on the phone
  final String id; // "exam" value in the mock_tests collection
  final String name;
  final String sub;
  final String icon;
  final String pass; // entitlement key
  final String mocks;
  final int free; // mocks 1..free are free
  final Color c1;
  final Color c2;
  final String meta; // questions and time of a Tier 1 paper
  final bool tier2;
  // ---- how this exam's papers work (all of it can come from catalog.json, so a new course needs no app update)
  final String icon3dName;
  final String tierTag; // middle part of the mock id; '' = tier1 / tier2, NTPC = cbt1
  final double pos; // marks for a correct answer (Tier 1)
  final double neg; // marks cut for a wrong answer (Tier 1)
  final String timing; // sections (one clock per subject) | sessions (two halves) | single (one clock)
  final int unitMin; // minutes of one section / session / the whole paper
  final int fullMin; // TSSC-GD60-V1: sections only: a full mock or previous-year paper runs on one clock of this many minutes, tabs stay (0 = a clock per section)
  final int split; // sessions: Session II starts after this question number
  final bool negS2; // sessions: negative marking in Session II only
  final String timingNote; // extra words after the timing line
  final bool maths; // the Quant section is called Maths
  final bool partD; // Part D (Q61-80) can be taken in English or Hindi
  final bool canonStats; // subject stats by canonical subject name
  final List<String> subjects; // subject mocks offered
  final List<SecTest> secTests; // own section tests instead of the four subjects (RRB Station Master); catalog key "secTests"
  final Map<String, List<int>> bands; // subject -> question range in the full mock (fallback)
  final Map<String, int> subjMin; // subject mock minutes (default 15)
  final List<String> pyqPages; // app PYQ list pages on trickyssc.com
  final bool pyqFs; // PYQ list comes from Firestore
  /// TSSC-UPP-APP-V1: true (catalog "pyqSec") = the subject-wise PYQ tiles are the exam's [secTests] (UP Police),
  /// picked by the questions' own subject names, instead of the four SSC subjects.
  final bool pyqSec;
  /// TSSC-UPP-APP-V1: marks cut for a wrong answer in a previous-year paper of a given year (catalog "pyqNeg",
  /// e.g. {"2024": 0.5}); a year left out uses [neg]. The UP Police Constable 2024 re-exam cut 0.5, June 2026 none.
  final Map<String, double> pyqNeg;
  /// TSSC-SECTNOTE-V5: false (catalog "sectNote": false) = the exam's newest series has section papers of its own, so
  /// the exam-wide places (Home band, View details, Plans, checkout) drop the "not new mocks" note. The lists inside
  /// follow their own year: mockLevels "sect": "same" keeps the notes for that year, "separate" shows none.
  final bool sectNote;
  final List<String> chExtra; // extra chapter-test subjects: computer, finance, statistics
  final String passName; // name of the pass in My orders
  final String play; // Play product id of the pass ('' = made from the pass key)
  /// TSSC-UGHOLD-V1: until this time (ISO, catalog key "holdUntil") the paid mocks open only with Full Access.
  final String holdUntil;
  /// TSSC-PASSSOON-V1 (catalog key "passSoon"): no pass is on sale for this course yet, so a locked mock says
  /// "Pass available soon" in English and Hindi instead of "This mock is locked".
  final bool passSoon;
  /// TSSC-LIVECOUNT-V1 (catalog key "liveCount": [full, sectional]): mocks planned in a series still being uploaded;
  /// the pass screens then say how many are live now, counted in the database. Empty = nothing is said.
  final List<int> liveTotal;
  /// TSSC-COMING-V1 (catalog key "coming"): what each mock list still has to come. Empty = read from the
  /// other keys ([comingOf]).
  final List<ComingPlan> coming;
  /// TSSC-MOCKYEARS-V1: the mock series by year (catalog key "mockYears"), oldest first. Empty = no year tabs.
  final List<MockYear> mockYears;
  /// TSSC-LEVELS-V1: Selection Level / Topper Level inside a year's series (catalog key "mockLevels"). Empty = no levels.
  final List<MockLevel> mockLevels;
  /// TSSC-OPENCAT-V1: the exam's own papers (catalog key "papers"), for a pattern this app has no built-in rule
  /// for: each paper has its own mock list, marking and clock. Empty = Tier 1 / Tier 2 as before.
  final List<PaperDef> papers;
  /// TSSC-EXTRAPAPERS-V1: true = the course keeps its built-in list (Tier 1 / CBT 1) and [papers] only adds to it
  /// (catalog key "extraPapers", e.g. NTPC CBT 2); false = the course is made only of catalog "papers".
  final bool base;
  /// TSSC-OPENCAT-V1: courses with the same group (catalog key "group") sit behind one card on the course list.
  final String group;
  /// TSSC-OPENCAT-V1: Home cards this course does not have (catalog key "hide"): pyq, chapters, chapterPyq, subjects, ca.
  final List<String> hide;
  bool shows(String tile) => !hide.contains(tile);
  /// TSSC-CARDS-V1: extra Home cards from catalog.json (catalog key "cards"). A card's own list is one of [papers]
  /// (marked card), so tests, marking, analysis and the dashboard work as for any paper.
  final List<CardDef> cards;
  /// TSSC-OPEN-V2: qualifying marks in percent (catalog "qual": {"each": 35, "all": 50}): every section and the
  /// whole paper. 0 = none. The result of a full paper then shows a qualifying check.
  final double qualEach, qualAll;
  /// TSSC-OPEN-V2: a course the app has no screens for (catalog "web": a page on trickyssc.com): choosing it
  /// opens that page inside the app instead of a Home screen.
  final String web;
  /// TSSC-OPEN-V2: true (catalog "adminOnly") = only the admin accounts see the course (a course being tried out).
  final bool adminOnly;
  /// True for the tier number of a card's list.
  bool isCardTier(int tier) => paper(tier)?.card ?? false;
  /// The papers that are tabs on the Mocks screen (a card's list is not one).
  bool get hasTabPapers => papers.any((p) => !p.card);
  /// The paper a mock tier number stands for (tiers above 10 are the exam's own papers); null for Tier 1 / 2 / Paper II / III.
  /// Tab name of the built-in first list: "CBT 1" for a course whose mock ids carry cbt1, else "Tier 1".
  String get tier1Name => tierTag.startsWith('cbt') ? 'CBT 1' : 'Tier 1';
  PaperDef? paper(int tier) => tier > 10 && tier - 11 < papers.length ? papers[tier - 11] : null;
  /// The paper a mock / previous-year paper id belongs to: its tag is one part of the id (nda_maths_mock3_en).
  PaperDef? paperOfId(String id) {
    for (final p in papers) {
      if (id.contains('_${p.tag}_')) return p;
    }
    return null;
  }
  int tierOfTag(String tag) {
    for (var i = 0; i < papers.length; i++) {
      if (papers[i].tag == tag) return 11 + i;
    }
    return 0;
  }
  bool get held {
    final t = DateTime.tryParse(holdUntil);
    return t != null && DateTime.now().isBefore(t);
  }
  /// The day the hold ends, as "10 December" (from holdUntil). TSSC-AUDIT-V1: was written into the app as text.
  String get holdDay {
    final t = DateTime.tryParse(holdUntil)?.toLocal();
    if (t == null) return '';
    const mo = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
    return '${t.day} ${mo[t.month - 1]}';
  }
  /// TSSC-SM-SECTEST-V1: the exam has subject / section mocks (the Subject mocks tile).
  bool get hasSubjectMocks => subjects.isNotEmpty || secTests.isNotEmpty;
  SecTest? secTest(String key) {
    for (final t in secTests) {
      if (t.key == key) return t;
    }
    return null;
  }
  String get icon3d => icon3dName.isNotEmpty ? icon3dName : (const {'cgl': 'target', 'chsl': 'clip', 'mts': 'pencil', 'gd': 'shield', 'ntpc': 'train'}[k] ?? 'book');
  /// Short name: CGL, CHSL, NTPC.
  String get short => name.replaceFirst('SSC ', '').replaceFirst('RRB ', '');
  /// Deep text colour for this exam (headings, labels).
  Color get ink => Color.lerp(c1, const Color(0xFF0F172A), 0.45)!;
  const Exam(this.k, this.id, this.name, this.sub, this.icon, this.pass, this.mocks, this.free, this.c1, this.c2, this.meta, this.tier2,
      {this.icon3dName = '',
      this.tierTag = '',
      this.pos = 2,
      this.neg = 0.5,
      this.timing = 'sections',
      this.unitMin = 15,
      this.fullMin = 0,
      this.split = 0,
      this.negS2 = false,
      this.timingNote = '',
      this.maths = false,
      this.partD = false,
      this.canonStats = false,
      this.subjects = const ['quant', 'reasoning', 'gk', 'english'],
      this.secTests = const [],
      this.bands = const {},
      this.subjMin = const {},
      this.pyqPages = const [],
      this.pyqFs = false,
      this.pyqSec = false,
      this.pyqNeg = const {},
      this.sectNote = true,
      this.chExtra = const [],
      this.passName = '',
      this.play = '',
      this.holdUntil = '',
      this.passSoon = false,
      this.liveTotal = const [],
      this.coming = const [],
      this.mockYears = const [],
      this.mockLevels = const [],
      this.papers = const [],
      this.base = true,
      this.group = '',
      this.hide = const [],
      this.cards = const [],
      this.qualEach = 0,
      this.qualAll = 0,
      this.web = '',
      this.adminOnly = false});

  /// One exam of catalog.json. Anything the file leaves out comes from [base] (the same exam built into this app) or the usual default.
  static Exam? fromJson(Map j, Exam? base) {
    String str(String key, String d) => j[key] == null ? d : '${j[key]}';
    bool flag(String key, bool d) => j[key] is bool ? j[key] as bool : d;
    int whole(String key, int d) => j[key] is num ? (j[key] as num).toInt() : d;
    double dec(String key, double d) => j[key] is num ? (j[key] as num).toDouble() : d;
    Color col(String key, Color d) {
      final v = int.tryParse('${j[key] ?? ''}'.replaceFirst('#', ''), radix: 16);
      return v == null ? d : Color(0xFF000000 | v);
    }

    List<String> strs(String key, List<String> d) => j[key] is List ? [for (final x in j[key] as List) '$x'] : d;
    final k = str('k', ''), id = str('id', ''), pass = str('pass', '');
    if (k.isEmpty || id.isEmpty || pass.isEmpty) return null;
    final b = base;
    var bands = b?.bands ?? const <String, List<int>>{};
    if (j['bands'] is Map) {
      bands = {
        for (final e in (j['bands'] as Map).entries)
          if (e.value is List && (e.value as List).length == 2) '${e.key}': [for (final x in e.value as List) x is num ? x.toInt() : 0]
      };
    }
    // TSSC-CARDS-V1: Home cards; a card's list is added after the course's papers, so their tier numbers stay as they were
    final cards = j['cards'] is List ? [for (final x in j['cards'] as List) if (x is Map && CardDef.fromJson(x) != null) CardDef.fromJson(x)!] : (b?.cards ?? const <CardDef>[]);
    var subjMin = b?.subjMin ?? const <String, int>{};
    if (j['subjMin'] is Map) subjMin = {for (final e in (j['subjMin'] as Map).entries) if (e.value is num) '${e.key}': (e.value as num).toInt()};
    return Exam(
      k,
      id,
      str('name', b?.name ?? id.toUpperCase().replaceAll('-', ' ')),
      str('sub', b?.sub ?? ''),
      str('icon', b?.icon ?? '📘'),
      pass,
      str('mocks', b?.mocks ?? 'Mocks'),
      whole('free', b?.free ?? 2),
      col('c1', b?.c1 ?? const Color(0xFF4F46E5)),
      col('c2', b?.c2 ?? const Color(0xFFA5B4FC)),
      str('meta', b?.meta ?? ''),
      flag('tier2', b?.tier2 ?? false),
      icon3dName: str('icon3d', b?.icon3dName ?? ''),
      tierTag: str('tierTag', b?.tierTag ?? ''),
      pos: dec('pos', b?.pos ?? 2),
      neg: dec('neg', b?.neg ?? 0.5),
      timing: str('timing', b?.timing ?? 'sections'),
      unitMin: whole('unitMin', b?.unitMin ?? 15),
      fullMin: whole('fullMin', b?.fullMin ?? 0),
      split: whole('split', b?.split ?? 0),
      negS2: flag('negS2', b?.negS2 ?? false),
      timingNote: str('timingNote', b?.timingNote ?? ''),
      maths: flag('maths', b?.maths ?? false),
      partD: flag('partD', b?.partD ?? false),
      canonStats: flag('canonStats', b?.canonStats ?? true),
      subjects: strs('subjects', b?.subjects ?? const ['quant', 'reasoning', 'gk', 'english']),
      secTests: j['secTests'] is List ? [for (final x in j['secTests'] as List) if (x is Map && SecTest.fromJson(x) != null) SecTest.fromJson(x)!] : (b?.secTests ?? const []),
      bands: bands,
      subjMin: subjMin,
      pyqPages: strs('pyqPages', b?.pyqPages ?? const []),
      pyqFs: flag('pyqFs', b?.pyqFs ?? false),
      pyqSec: flag('pyqSec', b?.pyqSec ?? false),
      pyqNeg: j['pyqNeg'] is Map ? {for (final e in (j['pyqNeg'] as Map).entries) if (e.value is num) '${e.key}': (e.value as num).toDouble()} : (b?.pyqNeg ?? const {}),
      sectNote: flag('sectNote', b?.sectNote ?? true),
      chExtra: strs('chExtra', b?.chExtra ?? const []),
      passName: str('passName', b?.passName ?? ''),
      play: str('play', b?.play ?? ''),
      holdUntil: str('holdUntil', b?.holdUntil ?? ''),
      passSoon: flag('passSoon', b?.passSoon ?? false),
      liveTotal: j['liveCount'] is List ? [for (final x in j['liveCount'] as List) if (x is num) x.toInt()] : const [],
      coming: j['coming'] is List ? [for (final x in j['coming'] as List) if (x is Map && ComingPlan.fromJson(x) != null) ComingPlan.fromJson(x)!] : const [],
      mockLevels: j['mockLevels'] is List ? [for (final x in j['mockLevels'] as List) if (x is Map && MockLevel.fromJson(x) != null) MockLevel.fromJson(x)!] : (b?.mockLevels ?? const []),
      mockYears: j['mockYears'] is List ? [for (final x in j['mockYears'] as List) if (x is Map && MockYear.fromJson(x) != null) MockYear.fromJson(x)!] : (b?.mockYears ?? const []),
      // "papers" = the course's only lists (apps from 2.0.162); "extraPapers" = lists added beside the built-in one
      // (apps from 2.0.204; older apps do not read the key, so they simply do not show these lists)
      papers: [
        ...(j['papers'] is List ? [for (final x in j['papers'] as List) if (x is Map && PaperDef.fromJson(x) != null) PaperDef.fromJson(x)!] : (b?.papers ?? const <PaperDef>[])),
        if (j['extraPapers'] is List) for (final x in j['extraPapers'] as List) if (x is Map && PaperDef.fromJson(x) != null) PaperDef.fromJson(x)!,
        if (j['cards'] is List) for (final c in cards) if (c.list != null) c.list!,
      ],
      base: j['papers'] is List ? (j['papers'] as List).isEmpty : (b == null ? true : (b.base || b.papers.isEmpty)),
      group: str('group', b?.group ?? (id.startsWith('rrb-') ? 'rrb' : '')),
      hide: strs('hide', b?.hide ?? const []),
      cards: cards,
      qualEach: j['qual'] is Map && (j['qual'] as Map)['each'] is num ? ((j['qual'] as Map)['each'] as num).toDouble() : (b?.qualEach ?? 0),
      qualAll: j['qual'] is Map && (j['qual'] as Map)['all'] is num ? ((j['qual'] as Map)['all'] as num).toDouble() : (b?.qualAll ?? 0),
      web: str('web', b?.web ?? '').startsWith('https://') ? str('web', b?.web ?? '') : '',
      adminOnly: flag('adminOnly', b?.adminOnly ?? false),
    );
  }
}

/// TSSC-OPENCAT-V1: one timed / separately marked part of a paper. catalog.json:
/// {"name": "English", "match": ["English"], "min": 40, "pos": 1, "neg": 0.33}. A question belongs to the part
/// whose "match" has its subject name, or whose "from".."to" question numbers hold it. "pos" / "neg" / "min"
/// left out = the paper's own.
class PartDef {
  final String name;
  final List<String> match; // subject names, lower case, '&' written as 'and'
  final int from, to; // question numbers (0 = not used)
  final int min; // minutes when the paper is timed part by part (0 = the paper's "min")
  final double? pos, neg;
  const PartDef(this.name, this.match, this.from, this.to, this.min, this.pos, this.neg);
  bool has(String subjectRaw, int qNum) => (from > 0 && qNum >= from && qNum <= to) || (match.isNotEmpty && match.contains(SecTest.norm(subjectRaw)));
  static PartDef? fromJson(Map j) {
    final name = '${j['name'] ?? ''}';
    if (name.isEmpty) return null;
    int whole(String k) => j[k] is num ? (j[k] as num).toInt() : 0;
    double? dec(String k) => j[k] is num ? (j[k] as num).toDouble() : null;
    final match = j['match'] is List ? [for (final x in j['match'] as List) SecTest.norm('$x')] : [SecTest.norm(name)];
    return PartDef(name, match, whole('from'), whole('to'), whole('min'), dec('pos'), dec('neg'));
  }
}

/// TSSC-OPENCAT-V1: one paper of an exam whose pattern is written in catalog.json instead of in the app.
/// {"tag": "maths", "name": "Maths", "sub": "Paper I · Mathematics", "qs": 120, "min": 150, "pos": 2.5,
///  "neg": 0.83, "free": 2, "timing": "single", "parts": [...]}
/// tag    = the part of the mock id that names the paper: <exam id>_<tag>_mock<N>_<en|hi>, and the mock's "tier" field.
/// timing = single (one clock of "min" minutes for the whole paper) | parts (each part on its own clock, in order,
///          no going back) | sections (every subject on its own clock of "min" minutes).
class PaperDef {
  final String tag, name, sub, timing;
  final int qs, min, free;
  final double pos, neg;
  final List<PartDef> parts;
  /// TSSC-EXTRAPAPERS-V1: "soon" = the line shown while the list has no mock yet; "levels" = a label for runs of
  /// mocks, [{"to": 10, "name": "Exam level"}, {"to": 30, "name": "One notch above"}, {"to": 40, "name": "Topper level"}].
  final String soon;
  final List<(int, String)> levels;
  /// TSSC-CARDS-V1: card = the list of a Home card (catalog "cards"): never a tab on the Mocks screen and never in
  /// a year's series. item = what one test of the list is called ("Mock", or "Set" for a card list).
  final bool card;
  final String item;
  /// TSSC-CARDS-V2 (a card's list only): tabs = the list shown in parts, like the website page (Quant, Reasoning,
  /// English, GK): [{"name": "Quant", "from": 1, "to": 100}, ...] by stored test number; every tab counts from 1.
  /// read = a folder on trickyssc.com with the notes of the items ("Read here"): <read>/index.json =
  /// {"items": [{"n": 1, "title": "Percentage shortcuts", "sub": "..."}]} and <read>/<n>.json = {"parts": [{"title", "html"}]}.
  final List<(String, int, int)> tabs;
  /// TSSC-TABMIN-V1 (app builds from 20 Dec 2026): a tab may carry its own question count and minutes, by tab order:
  /// {"name": "GK", "from": 1, "to": 50, "qs": 38, "min": 30}. Left out = the list's own qs / min.
  final List<(int, int)> tabQsMin;
  final String read;
  const PaperDef(this.tag, this.name, this.sub, this.timing, this.qs, this.min, this.free, this.pos, this.neg, this.parts,
      {this.soon = '', this.levels = const [], this.card = false, this.item = 'Mock', this.tabs = const [], this.tabQsMin = const [], this.read = ''});
  (String, int, int)? tabOf(int n) {
    for (final t in tabs) {
      if (n >= t.$2 && n <= t.$3) return t;
    }
    return null;
  }
  /// Minutes / questions of stored test [n]: its tab's own number, else the list's.
  int minOf(int n) => _own(n)?.$2 ?? min;
  int qsOf(int n) => _own(n)?.$1 ?? qs;
  (int, int)? _own(int n) {
    for (var i = 0; i < tabs.length && i < tabQsMin.length; i++) {
      if (n >= tabs[i].$2 && n <= tabs[i].$3) return (tabQsMin[i].$1 > 0 ? tabQsMin[i].$1 : qs, tabQsMin[i].$2 > 0 ? tabQsMin[i].$2 : min);
    }
    return null;
  }

  /// "38 Qs · 30 min" of stored test [n].
  String metaOf(int n) => _own(n) == null ? meta : [if (qsOf(n) > 0) '${qsOf(n)} Qs', if (minOf(n) > 0) '${minOf(n)} min'].join(' · ');

  /// First stored number of the tab a test is in (1 without tabs).
  int tabStart(int n) => tabOf(n)?.$2 ?? 1;
  /// "Quant " in a test name when the list has tabs.
  String tabWord(int n) => tabs.length > 1 && tabOf(n) != null ? '${tabOf(n)!.$1} ' : '';
  /// The level label of mock [n] of this list ('' = none).
  String levelOf(int n) {
    for (final l in levels) {
      if (n <= l.$1) return l.$2;
    }
    return '';
  }
  /// "Maths " in a test name.
  String get word => '$name ';
  String get meta => [if (qs > 0) '$qs Qs', if (totalMin > 0) '$totalMin min'].join(' · ');
  int get totalMin => timing == 'parts' && parts.isNotEmpty ? parts.fold(0, (a, p) => a + (p.min > 0 ? p.min : min)) : (timing == 'sections' ? 0 : min);
  PartDef? partOf(String subjectRaw, int qNum) {
    for (final p in parts) {
      if (p.has(subjectRaw, qNum)) return p;
    }
    return null;
  }
  static PaperDef? fromJson(Map j, {bool card = false}) {
    final tag = '${j['tag'] ?? ''}'.trim();
    if (tag.isEmpty || !RegExp(r'^[a-z0-9]+$').hasMatch(tag)) return null;
    int whole(String k, int d) => j[k] is num ? (j[k] as num).toInt() : d;
    double dec(String k, double d) => j[k] is num ? (j[k] as num).toDouble() : d;
    final t = '${j['timing'] ?? 'single'}';
    return PaperDef(tag, '${j['name'] ?? tag}', '${j['sub'] ?? ''}', const ['single', 'parts', 'sections'].contains(t) ? t : 'single', whole('qs', 0), whole('min', 60),
        whole('free', -1), dec('pos', 1), dec('neg', 0), j['parts'] is List ? [for (final x in j['parts'] as List) if (x is Map && PartDef.fromJson(x) != null) PartDef.fromJson(x)!] : const [],
        soon: '${j['soon'] ?? ''}',
        card: card,
        tabs: card && j['tabs'] is List
            ? [for (final x in j['tabs'] as List) if (x is Map && '${x['name'] ?? ''}'.trim().isNotEmpty && x['from'] is num) ('${x['name']}'.trim(), (x['from'] as num).toInt(), x['to'] is num ? (x['to'] as num).toInt() : 1 << 30)]
            : const [],
        tabQsMin: card && j['tabs'] is List
            ? [for (final x in j['tabs'] as List) if (x is Map && '${x['name'] ?? ''}'.trim().isNotEmpty && x['from'] is num) (x['qs'] is num ? (x['qs'] as num).toInt() : 0, x['min'] is num ? (x['min'] as num).toInt() : 0)]
            : const [],
        read: card && RegExp(r'^[a-z0-9][a-z0-9/_-]*$').hasMatch('${j['read'] ?? ''}') ? '${j['read']}' : '',
        item: '${j['item'] ?? ''}'.trim().isEmpty ? (card ? 'Set' : 'Mock') : '${j['item']}'.trim(),
        levels: j['levels'] is List
            ? ([for (final x in j['levels'] as List) if (x is Map && x['to'] is num && '${x['name'] ?? ''}'.isNotEmpty) ((x['to'] as num).toInt(), '${x['name']}')]..sort((a, b) => a.$1.compareTo(b.$1)))
            : const []);
  }
}

/// TSSC-CARDS-V1: a Home card written in catalog.json (an exam's "cards"), so a new card needs no app update:
/// {"key": "topq", "title": "Top Questions", "sub": "Most asked in the exam", "icon": "star", "c1": "F59E0B",
///  "c2": "B45309", "tag": "FREE", "details": ["...", "..."],
///  "list": {"tag": "topq", "name": "Top Questions", "item": "Set", "sub": "25 questions", "qs": 25, "min": 20,
///           "pos": 2, "neg": 0.5, "free": 9999, "timing": "single", "soon": "The first sets are on the way."}}
/// "list" = a list of tests of its own, written like a paper: test ids <exam id>_<tag>_mock<N>_<en|hi>, the
/// test's "tier" field = the tag. Without "list" the card opens "url" (a page on trickyssc.com) instead.
class CardDef {
  final String key, title, sub, icon, tag, url;
  final Color c1, c2;
  final List<String> details;
  final PaperDef? list;
  /// TSSC-TOPQ-V1 (app 2.0.217+): one of the app's own screens to open — "topq" = Top Questions.
  /// An older app does not know it and opens [url] instead, so such a card also gives a url.
  /// TSSC-STUDYNOTES-V1 (app builds from 18 Dec 2026): "notes" = Study Notes, every subject and chapter; needs a
  /// "list" with "read" (an older app shows that list). "pyqsec" = the PYQs tab with its first section picked.
  final String open;
  /// TSSC-UPP-APP-V1: "mocks" (catalog "place") = the card sits under "Mock tests" (a paid part of the course),
  /// otherwise under "Free practice". A tag with "SOON" in it shows the card as coming soon.
  final String place;
  /// TSSC-UPCH-APP-V1 (app builds from 19 Dec 2026): with "open": "chpyq" — the folder under trickyssc.com/pyq-chapters/
  /// that holds this course's own chapter-wise PYQs ("upp", "upsi"). An older app opens [url] instead.
  final String dir;
  bool get soon => tag.toUpperCase().contains('SOON');
  const CardDef(this.key, this.title, this.sub, this.icon, this.tag, this.url, this.c1, this.c2, this.details, this.list, [this.open = '', this.place = '', this.dir = '']);
  static const knownScreens = {'topq', 'notes', 'pyqsec', 'chpyq', 'chmock'};
  static CardDef? fromJson(Map j) {
    final title = '${j['title'] ?? ''}'.trim();
    final list = j['list'] is Map ? PaperDef.fromJson(j['list'] as Map, card: true) : null;
    final url = '${j['url'] ?? ''}'.trim();
    final open = knownScreens.contains('${j['open'] ?? ''}'.trim()) ? '${j['open']}'.trim() : '';
    if (title.isEmpty || (list == null && open.isEmpty && !url.startsWith('https://'))) return null;
    Color col(String k, Color d) {
      final v = int.tryParse('${j[k] ?? ''}'.replaceFirst('#', ''), radix: 16);
      return v == null ? d : Color(0xFF000000 | v);
    }

    return CardDef('${j['key'] ?? list?.tag ?? title}', title, '${j['sub'] ?? ''}', '${j['icon'] ?? 'star'}', '${j['tag'] ?? ''}'.trim(), url, col('c1', const Color(0xFFF59E0B)), col('c2', const Color(0xFFB45309)),
        j['details'] is List ? [for (final x in j['details'] as List) '$x'] : const [], list, open, '${j['place'] ?? ''}'.trim(), RegExp(r'^[a-z0-9-]+$').hasMatch('${j['dir'] ?? ''}') ? '${j['dir']}' : '');
  }
}

/// TSSC-MOCKYEARS-V1: one year's mock series. catalog.json: {"y": "2027", "from": 1} = the series of 2027 starts at
/// stored mock number 1 in every list; "tier1" / "tier2" / "paper2" / "paper3" give a different first number for
/// that list. A mock belongs to the year whose first number is the highest one not above its own number, so next
/// year's series is one more line in catalog.json (no app update) and the earlier series stays under its own year.
/// TSSC-MOCKYEARS-V2: every year's series is shown from Mock 1 ([mockNo]). The stored number (seriesNum, the id
/// ssc-gd_tier1_mock61) only keeps the papers apart: with {"y": "2028", "from": 61} stored mock 61 is "Mock 1" of 2028.
class MockYear {
  final String y;
  final Map<String, int> from;
  const MockYear(this.y, this.from);
  /// First mock number of this year in a tier's list; null when the year has no series there.
  int? start(int tier, [Exam? e]) => from[e?.paper(tier)?.tag ?? tierName(tier)] ?? from['from'];
  static MockYear? fromJson(Map j) {
    final y = '${j['y'] ?? ''}';
    if (y.isEmpty) return null;
    return MockYear(y, {for (final e in j.entries) if (e.value is num) '${e.key}': (e.value as num).toInt()});
  }
}

/// The year tab a mock sits under ('' when the exam has no years set).
String mockYearOf(Exam e, MockItem m) {
  if (e.isCardTier(m.tier)) return ''; // TSSC-CARDS-V1
  var best = '', bestFrom = -1;
  for (final y in e.mockYears) {
    final f = y.start(m.tier, e);
    if (f != null && f <= m.n && f > bestFrom) {
      best = y.y;
      bestFrom = f;
    }
  }
  if (best.isEmpty && e.mockYears.isNotEmpty) return e.mockYears.first.y;
  return best;
}

/// First stored number of the series a mock is in (1 when the exam has no years set).
int mockYearStart(Exam e, int tier, int n) {
  if (e.isCardTier(tier)) return e.paper(tier)!.tabStart(n); // TSSC-CARDS-V1/V2: a card list counts from 1 in every tab
  var best = 1, found = false;
  for (final y in e.mockYears) {
    final f = y.start(tier, e);
    if (f != null && f <= n && (!found || f > best)) {
      best = f;
      found = true;
    }
  }
  // TSSC-LEVELS-V1: Topper Level is numbered from its own Mock 1
  final l = mockLevelAt(e, tier, n);
  if (l != null && l.topper > best && n >= l.topper) return l.topper;
  return best;
}

/// TSSC-LEVELS-V1: the two levels of a year's series in one list. catalog.json, inside the exam:
/// "mockLevels": [{"y": "2026", "list": "tier2", "topper": 61, "sel": 60, "top": 40, "topFree": 2, "sect": "same",
///   "show": false, "nextTop": [{"n": 9, "on": "15 Dec"}], "nextSel": []}]
/// y = the year tab ('' = the exam has no year tabs); list = tier1 / tier2 / paper2 / paper3 or a paper's tag;
/// topper = first STORED mock number of Topper Level (stored 61 is shown as Topper Level Mock 1; 0 = none yet);
/// sel / top = mocks planned in each level ("x of y live"; 0 = not shown); topFree = free Topper mocks;
/// sect: "same" = section tests are the Selection Level full mocks split into sections (notes shown, Topper Level
/// has no section tests), "separate" = section tests are papers of their own (no notes, both levels listed);
/// show = show the two level tabs before the first Topper mock is live; nextSel / nextTop = the mocks coming next,
/// n = the number shown in that level, on = the day as it should read. Older apps do not read the key.
class MockLevel {
  final String y, list;
  final int topper, sel, top, topFree;
  final bool sectSame, show;
  final bool topNew; // TSSC-LEVELS-V3: blinking "NEW" star on the Topper Level tab (catalog "topNew": false hides it)
  final List<(int, String)> nextSel, nextTop;
  const MockLevel(this.y, this.list, this.topper, this.sel, this.top, this.topFree, this.sectSame, this.show, this.nextSel, this.nextTop, {this.topNew = true});
  static MockLevel? fromJson(Map j) {
    final list = '${j['list'] ?? ''}';
    if (list.isEmpty) return null;
    int n(String k, int d) => j[k] is num ? (j[k] as num).toInt() : d;
    List<(int, String)> nx(String k) => [
          if (j[k] is List)
            for (final x in j[k] as List)
              if (x is Map && x['n'] is num && '${x['on'] ?? ''}'.isNotEmpty) ((x['n'] as num).toInt(), '${x['on']}'),
        ];
    return MockLevel('${j['y'] ?? ''}', list, n('topper', 0), n('sel', 0), n('top', 0), n('topFree', 2), '${j['sect'] ?? 'same'}' != 'separate', j['show'] == true, nx('nextSel'), nx('nextTop'), topNew: j['topNew'] != false);
  }
}

/// TSSC-COMING-V1 (app builds from 26 Dec 2026): how many mocks of a list are planned and when the rest come,
/// shown as "42 live · 18 coming" on the Home cards (Full Mock Tests, Subject Mocks, Sectional Mocks) and as a
/// box at the end of those lists. catalog.json, inside the exam:
/// "coming": [{"list": "tier1", "total": 100, "next": [{"to": 70, "by": "20 Jan"}, {"to": 100, "by": "15 Feb"}]},
///            {"list": "sec", "total": 200, "next": [{"to": 200, "by": "31 Jan", "what": "All sections"}]}]
/// list = tier1 / tier2 / paper2 / paper3, a paper's tag, or a card list's tag ("sec"); total = mocks planned;
/// next = the batches still to come: to = last mock number of the batch as shown in the list, by = the day as it
/// should read ('' or left out = no date), what = own words for the batch. Optional: y = the year tab it is for,
/// level = "sel" / "top" for one level of a list with the two level tabs. Live is always counted from the
/// database, so coming = total - live with nothing to type after an upload. A list without an entry falls back to
/// "mockLevels" (sel / top / nextSel / nextTop), then "liveCount", then the tabs of a "sec" card list.
class ComingPlan {
  final String list, y, level;
  final int total;
  final List<(int, String, String)> next; // to, by, what
  const ComingPlan(this.list, this.y, this.level, this.total, this.next);
  static ComingPlan? fromJson(Map j) {
    final list = '${j['list'] ?? ''}'.trim();
    final total = j['total'] is num ? (j['total'] as num).toInt() : 0;
    if (list.isEmpty || total <= 0) return null;
    final lvl = '${j['level'] ?? ''}'.trim();
    return ComingPlan(list, '${j['y'] ?? ''}'.trim(), lvl == 'sel' || lvl == 'top' ? lvl : '', total, [
      if (j['next'] is List)
        for (final x in j['next'] as List)
          if (x is Map && x['to'] is num) ((x['to'] as num).toInt(), '${x['by'] ?? ''}'.trim(), '${x['what'] ?? ''}'.trim()),
    ]);
  }
}

/// What one list has live and what is still to come. total 0 = no plan is known (only the live count is said).
class Coming {
  final int live, total;
  final List<(String, String)> batches; // what ("Mock 51 to 70"), by ("20 Jan" or '')
  const Coming(this.live, this.total, [this.batches = const []]);
  bool get known => total > 0;
  int get left => total > live ? total - live : 0;
  /// The first day named for what is coming ('' = none).
  String get nextBy {
    for (final b in batches) {
      if (b.$2.isNotEmpty) return b.$2;
    }
    return '';
  }
}

/// "20 Jan" from the day as written in the catalog ("or before 20 Jan\nMocks 51-70", "by 20 Jan"). A day that
/// has already passed is not shown ('' = "Coming soon"), so a date nobody updated never looks like a missed promise.
String _comingDay(String on) {
  final d = on.split('\n').first.trim().replaceFirst(RegExp(r'^(or before|before|by|on)\s+', caseSensitive: false), '');
  final m = RegExp(r'^(\d{1,2})\s+([A-Za-z]{3})').firstMatch(d);
  if (m == null) return d;
  final mo = const ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'].indexOf(m.group(2)!.toLowerCase()) + 1;
  if (mo == 0) return d;
  final now = DateTime.now();
  final today = DateTime(now.year, now.month, now.day);
  final yr = RegExp(r'\b(20\d\d)\b').firstMatch(d);
  var day = DateTime(yr != null ? int.parse(yr.group(1)!) : now.year, mo, int.parse(m.group(1)!));
  // no year written: a day more than six months back means next year (15 Feb read in December)
  if (yr == null && today.difference(day).inDays > 183) day = DateTime(now.year + 1, mo, day.day);
  return day.isBefore(today) ? '' : d;
}

/// The batches after the [live] mocks: entries (last number, day, own words), grouped while the day stays the same.
List<(String, String)> _comingBatches(List<(int, String, String)> next, int live, int total, String word, {bool card = false}) {
  final xs = [for (final x in next) if (x.$1 > live) x]..sort((a, b) => a.$1.compareTo(b.$1));
  final out = <(String, String)>[];
  var from = live + 1;
  for (var i = 0; i < xs.length; i++) {
    final day = _comingDay(xs[i].$2);
    if (i + 1 < xs.length && _comingDay(xs[i + 1].$2) == day && xs[i + 1].$3 == xs[i].$3) continue;
    final to = xs[i].$1;
    final many = '${word.toLowerCase()}s';
    final what = xs[i].$3.isNotEmpty
        ? xs[i].$3
        : card
            ? (to >= total ? 'All remaining $many' : 'Next ${to - from + 1} $many')
            : (from == to ? '$word $from' : '$word $from to $to');
    out.add((what, day));
    from = to + 1;
  }
  return out;
}

/// TSSC-COMING-V1: live and coming of one list. [all] = the exam's mocks (any tiers); [year] = the year tab shown
/// (null = the newest); [topper] = one level of a list with the two level tabs (null = the whole list).
Coming comingOf(Exam e, int tier, Iterable<MockItem> all, {String? year, bool? topper}) {
  final p = e.paper(tier);
  final tag = p?.tag ?? tierName(tier);
  final mine = [for (final m in all) if (m.tier == tier) m];
  ComingPlan? plan(String y, String level) {
    for (final c in e.coming) {
      if (c.list == tag && c.level == level && (c.y.isEmpty || c.y == y)) return c;
    }
    return null;
  }

  if (p != null && p.card) {
    final ex = plan('', '');
    var total = ex?.total ?? 0;
    if (total == 0 && tag == 'sec') {
      if (e.liveTotal.length == 2) {
        total = e.liveTotal[1];
      } else if (p.tabs.isNotEmpty && p.tabs.every((t) => t.$3 < (1 << 30))) {
        total = p.tabs.fold(0, (a, t) => t.$3 > a ? t.$3 : a);
      }
    }
    return Coming(mine.length, total, total > mine.length ? _comingBatches(ex?.next ?? const [], mine.length, total, p.item, card: true) : const []);
  }
  final years = mockYearsIn(e, mine);
  final yr = year ?? (years.isNotEmpty ? years.first : (e.mockYears.isNotEmpty ? e.mockYears.last.y : ''));
  final inYear = yr.isEmpty ? mine : [for (final m in mine) if (mockYearOf(e, m) == yr) m];
  final lv = mockLevelDef(e, tier, yr);
  final word = itemWord(e, tier);
  List<(int, String, String)> lvNext(List<(int, String)> l) => [for (final x in l) (x.$1, x.$2, '')];
  if (topper != null && lv != null && lv.topper > 0) {
    final live = inYear.where((m) => (m.n >= lv.topper) == topper).length;
    final ex = plan(yr, topper ? 'top' : 'sel');
    final total = ex?.total ?? (topper ? lv.top : lv.sel);
    return Coming(live, total, total > live ? _comingBatches(ex?.next ?? lvNext(topper ? lv.nextTop : lv.nextSel), live, total, word) : const []);
  }
  final ex = plan(yr, '');
  if (ex != null) return Coming(inYear.length, ex.total, ex.total > inYear.length ? _comingBatches(ex.next, inYear.length, ex.total, word) : const []);
  if (lv != null && lv.topper > 0 && (lv.sel > 0 || lv.top > 0)) {
    final selLive = inYear.where((m) => m.n < lv.topper).length, topLive = inYear.length - selLive;
    final total = (lv.sel > selLive ? lv.sel : selLive) + (lv.top > topLive ? lv.top : topLive);
    return Coming(inYear.length, total, [
      if (lv.sel > selLive) ..._comingBatches(lvNext(lv.nextSel), selLive, lv.sel, 'Selection Level $word'),
      if (lv.top > topLive) ..._comingBatches(lvNext(lv.nextTop), topLive, lv.top, 'Topper Level $word'),
    ]);
  }
  if (lv != null && lv.topper == 0) {
    var total = lv.sel;
    for (final x in lv.nextSel) {
      if (x.$1 > total) total = x.$1;
    }
    if (total > 0) return Coming(inYear.length, total, total > inYear.length ? _comingBatches(lvNext(lv.nextSel), inYear.length, total, word) : const []);
  }
  if (tier == 1 && e.liveTotal.length == 2 && e.liveTotal[0] > 0) return Coming(inYear.length, e.liveTotal[0]);
  return Coming(inYear.length, 0);
}

/// TSSC-COMING-V1: the full mock lists of an exam together (the Full Mock Tests card): live, coming, first day.
/// coming < 0 = no list has a plan.
(int, int, String) comingFull(Exam e, List<MockItem> mocks) {
  final tiers = <int>{
    if (e.base) 1,
    if (e.tier2) 2,
    for (final m in mocks) if (!e.isCardTier(m.tier)) m.tier,
    for (var i = 0; i < e.papers.length; i++) if (!e.papers[i].card) 11 + i,
  }.toList()
    ..sort();
  var left = 0, known = false, by = '';
  for (final t in tiers) {
    final c = comingOf(e, t, mocks);
    if (!c.known) continue;
    known = true;
    left += c.left;
    if (by.isEmpty && c.left > 0) by = c.nextBy;
  }
  return (mocks.where((m) => !e.isCardTier(m.tier)).length, known ? left : -1, by);
}

/// TSSC-COMING-V1: the Subject Mocks card (section tests cut from the full mocks of Tier 1 / Tier 2): the mocks
/// that have section tests, and the ones still to come. coming < 0 = no plan.
(int, int, String) comingSubjects(Exam e, List<MockItem> mocks) {
  var live = 0, left = 0, known = false, by = '';
  for (final t in [1, if (e.tier2) 2]) {
    final years = mockYearsIn(e, mocks.where((m) => m.tier == t));
    final lv = mockLevelDef(e, t, years.isNotEmpty ? years.first : (e.mockYears.isNotEmpty ? e.mockYears.last.y : ''));
    // a year whose section tests are the Selection Level mocks cut into sections: Topper Level has none
    final c = comingOf(e, t, mocks, topper: lv != null && lv.topper > 0 && lv.sectSame ? false : null);
    live += c.live;
    if (!c.known) continue;
    known = true;
    left += c.left;
    if (by.isEmpty && c.left > 0) by = c.nextBy;
  }
  return (live, known ? left : -1, by);
}

/// The levels entry of one list in one year (null = that list has no levels set).
MockLevel? mockLevelDef(Exam e, int tier, String year) {
  if (e.mockLevels.isEmpty || e.isCardTier(tier)) return null;
  final tag = e.paper(tier)?.tag ?? tierName(tier);
  for (final l in e.mockLevels) {
    if (l.list == tag && l.y == year) return l;
  }
  return null;
}

MockLevel? mockLevelAt(Exam e, int tier, int n) => e.mockLevels.isEmpty ? null : mockLevelDef(e, tier, mockYearOf(e, MockItem(n, tier)));

/// True for a Topper Level mock.
bool isTopperAt(Exam e, int tier, int n) {
  final l = mockLevelAt(e, tier, n);
  return l != null && l.topper > 0 && n >= l.topper;
}

bool isTopper(Exam e, MockItem m) => isTopperAt(e, m.tier, m.n);

/// "Topper " in the name of a Topper Level mock ("SSC CGL Tier 2 Topper Mock 1"); '' for every other mock.
String levelWordAt(Exam e, int tier, int n) => isTopperAt(e, tier, n) ? 'Topper ' : '';

/// The two level tabs are shown for a list once it has a Topper mock live (or the catalog says "show").
bool hasLevelTabs(Exam e, int tier, String year, Iterable<MockItem> list) {
  final l = mockLevelDef(e, tier, year);
  return l != null && l.topper > 0 && (l.show || list.any((m) => m.tier == tier && m.n >= l.topper && mockYearOf(e, m) == year));
}

/// The number a mock is shown with: every year's series counts from Mock 1.
int mockNoAt(Exam e, int tier, int n) => n - mockYearStart(e, tier, n) + 1;
int mockNo(Exam e, MockItem m) => mockNoAt(e, m.tier, m.n);

/// "2028 " in a full test name once the exam has more than one year's series (Mock 1 exists in each); else ''.
String mockYearTagAt(Exam e, int tier, int n) => e.mockYears.length > 1 && !e.isCardTier(tier) ? '${mockYearOf(e, MockItem(n, tier))} ' : '';
String mockYearTag(Exam e, MockItem m) => mockYearTagAt(e, m.tier, m.n);

/// The first mocks of every year's series are free.
bool isFreeMock(Exam e, MockItem m) => mockNo(e, m) <= freeMocks(e, m);

/// The year tabs of a list of mocks, newest series first.
List<String> mockYearsIn(Exam e, Iterable<MockItem> list) {
  final first = <String, int>{};
  for (final m in list) {
    final y = mockYearOf(e, m);
    if (y.isEmpty) continue;
    if (!first.containsKey(y) || m.n < first[y]!) first[y] = m.n;
  }
  return first.keys.toList()..sort((a, b) => first[b]!.compareTo(first[a]!));
}

/// The year shown: the one picked if this list has it, else the newest. '' = no year tabs.
String mockYearPick(List<String> years, String picked) => years.isEmpty ? '' : (years.contains(picked) ? picked : years.first);

/// TSSC-SM-SECTEST-V1: one section test of a mock, picked by the questions' own subject names
/// (website mock-test-subject.html SM_SUBJ_SETS). catalog.json: {"key", "name", "min", "match": [subjects]}.
class SecTest {
  final String key, name;
  final int min;
  final List<String> match; // lower case, '&' written as 'and'
  const SecTest(this.key, this.name, this.min, this.match);
  static String norm(String s) => s.toLowerCase().replaceAll('&', 'and').replaceAll(RegExp(r'\s+'), ' ').trim();
  static SecTest? fromJson(Map j) {
    final key = '${j['key'] ?? ''}', name = '${j['name'] ?? ''}';
    if (key.isEmpty || name.isEmpty || j['match'] is! List) return null;
    return SecTest(key, name, j['min'] is num ? (j['min'] as num).toInt() : 15, [for (final x in j['match'] as List) norm('$x')]);
  }
}

/// The exams built into this build. [exams] starts as this list and is replaced by catalog.json (see [Catalog]).
const List<Exam> _builtIn = [
  Exam('cgl', 'ssc-cgl', 'SSC CGL', 'Graduate level', '🎯', 'ssc-cgl-mocks', '110 mocks', 4, Color(0xFFEA580C), Color(0xFFFDA047), '100 Qs · 60 min', true,
      bands: {'reasoning': [1, 25], 'gk': [26, 50], 'quant': [51, 75], 'english': [76, 100]},
      pyqPages: ['app-ssc-cgl-pyq.html', 'app-ssc-cgl-tier-2-pyq.html'],
      chExtra: ['computer', 'finance', 'statistics'],
      passName: 'SSC CGL Mock Test Series'),
  Exam('chsl', 'ssc-chsl', 'SSC CHSL', '10+2 level', '📋', 'ssc-chsl-mocks', '90 mocks', 2, Color(0xFF0369A1), Color(0xFF38BDF8), '100 Qs · 60 min', true,
      bands: {'english': [1, 25], 'reasoning': [26, 50], 'quant': [51, 75], 'gk': [76, 100]},
      pyqPages: ['app-ssc-chsl-pyq.html'],
      chExtra: ['computer'],
      passName: 'SSC CHSL Mock Test Series'),
  Exam('mts', 'ssc-mts', 'SSC MTS', '10th level', '📝', 'ssc-mts-mocks', '60 mocks', 2, Color(0xFF047857), Color(0xFF34D399), '90 Qs · 90 min', false,
      pos: 3,
      neg: 1,
      timing: 'sessions',
      unitMin: 45,
      split: 40,
      negS2: true,
      timingNote: 'Session I (Maths, Reasoning), then Session II (GA, English).',
      maths: true,
      canonStats: true,
      bands: {'quant': [1, 20], 'reasoning': [21, 40], 'gk': [41, 65], 'english': [66, 90]},
      subjMin: {'quant': 25, 'reasoning': 20, 'gk': 20, 'english': 25},
      pyqPages: ['ssc-mts.html'], // the list is baked into the page by build_mts_pyq_page.py
      passName: 'SSC MTS Mock Test Series'),
  Exam('gd', 'ssc-gd', 'SSC GD', 'Constable', '🛡️', 'ssc-gd-mocks', '60 mocks', 2, Color(0xFF0F766E), Color(0xFF2DD4BF), '80 Qs · 60 min', false,
      neg: 0.25,
      fullMin: 60,
      maths: true,
      partD: true,
      bands: {'reasoning': [1, 20], 'gk': [21, 40], 'quant': [41, 60], 'english': [61, 80]},
      pyqPages: ['app-ssc-gd-pyq.html'],
      passName: 'SSC GD Constable Mock Test Series'),
  Exam('ntpc', 'rrb-ntpc', 'RRB NTPC', 'Railway · Graduate', '🚆', 'rrb-ntpc-mocks', '60 mocks', 3, Color(0xFF1E3FAE), Color(0xFF60A5FA), '100 Qs · 90 min', false,
      tierTag: 'cbt1',
      pos: 1,
      neg: 1 / 3,
      timing: 'single',
      unitMin: 90,
      maths: true,
      canonStats: true,
      subjects: ['quant', 'reasoning', 'gk'],
      subjMin: {'quant': 27, 'reasoning': 27, 'gk': 36},
      pyqPages: ['app-rrb-ntpc-pyq.html'],
      passName: 'RRB NTPC Mock Test Series'),
];

/// Every course the app offers, in display order. Read from catalog.json at start, so a course added
/// on the website shows up without an app update.
List<Exam> exams = List.of(_builtIn);

/// TSSC-OPENCAT-V1: group key -> its card's words (name, sub, title), from catalog.json "groups".
Map<String, Map<String, String>> examGroups = const {};

/// TSSC-UCB-V1: catalog.json "payments" ({"ucb": true} = Razorpay next to Google Play in the app; "ucbTesters": [emails]).
Map<String, dynamic> payments = const {};

/// TSSC-WEBONLY-V1 (2026-12-05): catalog.json "purchaseMode". "play" = passes are sold inside the app (Plans tab,
/// offers, prices, Google Play billing). Anything else ("web", or the key missing) = nothing is sold or priced in
/// the app: no Plans tab, no offers, no prices, no buy buttons, and no word about where to buy; a locked mock shows
/// a plain "locked" note. Changed from catalog.json, so no app update is needed to switch.
bool sellInApp = false;

/// TSSC-MUSTUPDATE-V1: catalog.json "minVersion" ("2.0.210"; "" = off). True when this build is older: the app then
/// shows a full-screen "Update to continue" page (main.dart), but only when Google Play has a newer version to give.
bool mustUpdate = false;

/// TSSC-OPEN-V2: a subject the app has no built-in rule for, written in catalog.json (top level "subjects"), so a
/// new course's subjects need no app update:
/// {"key": "H", "name": "Hindi", "short": "Hindi", "match": ["hindi", "हिंदी", "हिन्दी"], "ch": ["hindi"],
///  "exams": ["up-police-si"]}
/// key   = the subject's code on the dashboard (Q R E G C S are the built-in ones; a new subject takes a new code)
/// name  = its name on the dashboard, in chapter analysis and in My Revision
/// short = its name on the test screen and in the result (left out = name)
/// match = words; a question whose subject name has one of them belongs to this subject (checked before the
///         built-in rules, so "Banking Awareness" is not read as General Awareness)
/// ch    = chapter id prefixes of the subject ("law" for law.bns)
/// exams = exam ids it applies to (left out = every course)
class SubjDef {
  final String key, name, short;
  final List<String> match, ch, exams;
  const SubjDef(this.key, this.name, this.short, this.match, this.ch, this.exams);
  bool get inScope => exams.isEmpty || exams.contains(subjExam);
  static SubjDef? fromJson(Map j) {
    final key = '${j['key'] ?? ''}'.trim(), name = '${j['name'] ?? ''}'.trim();
    if (key.isEmpty || name.isEmpty) return null;
    List<String> strs(String k) => j[k] is List ? [for (final x in j[k] as List) if ('$x'.trim().isNotEmpty) '$x'.trim().toLowerCase()] : const [];
    final short = '${j['short'] ?? ''}'.trim();
    return SubjDef(key, name, short.isEmpty ? name : short, strs('match'), strs('ch'), strs('exams'));
  }
}

List<SubjDef> subjDefs = const [];

/// The exam id of the course that is open (set when a course is chosen): decides which [subjDefs] apply.
String subjExam = '';

/// The catalog subject a question's subject name (or a saved subject key) belongs to, or null.
SubjDef? subjDefOf(String? raw) {
  if (subjDefs.isEmpty) return null;
  final low = (raw ?? '').toLowerCase().trim();
  if (low.isEmpty) return null;
  for (final d in subjDefs) {
    if (!d.inScope) continue;
    if (low == d.key.toLowerCase() || low == d.name.toLowerCase() || low == d.short.toLowerCase()) return d;
    for (final m in d.match) {
      if (low.contains(m)) return d;
    }
  }
  return null;
}

/// The catalog subject with this dashboard code, or null.
SubjDef? subjDefByKey(String? key) {
  for (final d in subjDefs) {
    if (d.key == key && d.inScope) return d;
  }
  return null;
}

/// The catalog subject a chapter id prefix belongs to ("law" of law.bns), or null.
SubjDef? subjDefOfCh(String? prefix) {
  if (prefix == null || prefix.isEmpty) return null;
  for (final d in subjDefs) {
    if (d.inScope && d.ch.contains(prefix)) return d;
  }
  return null;
}

/// TSSC-OPEN-V2: how many live courses of catalog.json this build is too old to show ("minApp"). The course list
/// then says so in one line; nobody is made to update.
int newerCourses = 0;

/// TSSC-OPEN-V2: courses being tried out (catalog.json "trial"). Kept out of [exams], so passes, plans and offers
/// never count them; the course list shows them to the admin accounts only.
List<Exam> trialExams = const [];

/// Goes up each time [exams] is replaced, so open screens can rebuild.
final ValueNotifier<int> catalogVersion = ValueNotifier(0);

/// catalog.json (flutter_app/catalog.json in the repo) is the list of courses. The app reads the copy bundled
/// into the build, then the copy saved on the phone, then the live one; the newest ("v") wins.
class Catalog {
  static const _urls = [
    'https://trickyssc.com/flutter_app/catalog.json',
    'https://raw.githubusercontent.com/nirala01/TrickySSC/main/flutter_app/catalog.json',
  ];
  static const _key = 'tssc_catalog';
  static const _app = String.fromEnvironment('APP_VERSION');
  static int _v = -1;

  /// True when this build is older than [min] ("2.0.50"); an unknown build number is never too old.
  static bool _tooOld(String min) {
    List<int> parts(String s) => [for (final x in s.split('.')) int.tryParse(x.replaceAll(RegExp(r'[^0-9]'), '')) ?? 0];
    if (min.isEmpty || _app.isEmpty) return false;
    final a = parts(_app), b = parts(min);
    for (var i = 0; i < b.length; i++) {
      final x = i < a.length ? a[i] : 0;
      if (x != b[i]) return x < b[i];
    }
    return false;
  }

  static bool _apply(String body) {
    try {
      final j = jsonDecode(body);
      if (j is! Map || j['exams'] is! List) return false;
      final v = j['v'] is num ? (j['v'] as num).toInt() : 0;
      if (v < _v) return false;
      final list = <Exam>[];
      var newer = 0;
      for (final x in j['exams'] as List) {
        if (x is! Map || x['live'] == false || x['adminOnly'] == true) continue; // a course on trial goes under "trial"
        if (_tooOld('${x['minApp'] ?? ''}')) {
          newer++; // TSSC-OPEN-V2
          continue;
        }
        Exam? base;
        for (final b in _builtIn) {
          if (b.k == x['k']) base = b;
        }
        final e = Exam.fromJson(x, base);
        if (e != null && !list.any((o) => o.k == e.k || o.pass == e.pass)) list.add(e);
      }
      if (list.isEmpty) return false;
      // TSSC-OPEN-V2: "trial" = courses being tried out. Only this app reads the key (not older apps, the payment
      // Worker or the website), and only the admin accounts are shown them.
      final trial = <Exam>[];
      if (j['trial'] is List) {
        for (final x in j['trial'] as List) {
          if (x is! Map || x['live'] == false) continue;
          final e = Exam.fromJson(Map<String, dynamic>.from(x)..['adminOnly'] = true, null);
          if (e != null && !list.any((o) => o.k == e.k || o.pass == e.pass || o.id == e.id) && !trial.any((o) => o.k == e.k || o.id == e.id)) trial.add(e);
        }
      }
      trialExams = trial;
      // TSSC-OPENCAT-V1: the cards that hold a group of courses ("groups": {"defence": {"name", "sub", "title"}})
      final g = <String, Map<String, String>>{};
      if (j['groups'] is Map) {
        for (final e in (j['groups'] as Map).entries) {
          if (e.value is Map) g['${e.key}'] = {for (final x in (e.value as Map).entries) '${x.key}': '${x.value}'};
        }
      }
      examGroups = g;
      // TSSC-OPEN-V2: subjects written in the catalog
      subjDefs = j['subjects'] is List ? [for (final x in j['subjects'] as List) if (x is Map && SubjDef.fromJson(x) != null) SubjDef.fromJson(x)!] : const [];
      newerCourses = newer;
      payments = j['payments'] is Map ? Map<String, dynamic>.from(j['payments'] as Map) : const {};
      sellInApp = j['purchaseMode'] == 'play'; // TSSC-WEBONLY-V1
      mustUpdate = _tooOld('${j['minVersion'] ?? ''}'); // TSSC-MUSTUPDATE-V1
      aicApplyCatalog(j); // All India Challenge series ("aic", "aicChsl"): on / off, first day, last round
      _v = v;
      exams = list;
      catalogVersion.value++;
      return true;
    } catch (_) {
      return false;
    }
  }

  /// Before the first screen: the bundled copy and the copy saved on the phone (no network). The live copy follows.
  static Future<void> init() async {
    try {
      _apply(await rootBundle.loadString('catalog.json'));
    } catch (_) {}
    try {
      final saved = (await SharedPreferences.getInstance()).getString(_key);
      if (saved != null) _apply(saved);
    } catch (_) {}
    refresh();
  }

  static Future<void> refresh() async {
    for (final u in _urls) {
      try {
        final r = await http.get(Uri.parse('$u?t=${DateTime.now().millisecondsSinceEpoch ~/ 300000}')).timeout(const Duration(seconds: 8));
        if (r.statusCode != 200) continue;
        final body = utf8.decode(r.bodyBytes);
        if (!_apply(body)) continue;
        (await SharedPreferences.getInstance()).setString(_key, body);
        return;
      } catch (_) {}
    }
  }
}

/// The exam a mock / paper id belongs to (ssc-cgl_tier1_mock5_en -> SSC CGL).
Exam? examOfPaper(String id) {
  for (final e in [...exams, ...trialExams]) {
    if (id.startsWith('${e.id}_')) return e;
  }
  return null;
}

Exam? examById(String id) {
  for (final e in [...exams, ...trialExams]) {
    if (e.id == id) return e;
  }
  return null;
}

Exam? examByKey(String? k) {
  for (final e in [...exams, ...trialExams]) {
    if (e.k == k) return e;
  }
  return null;
}

class Prefs {
  static const _examKey = 'tssc_app_exam';
  static Future<String?> exam() async => (await SharedPreferences.getInstance()).getString(_examKey);
  static Future<void> setExam(String k) async => (await SharedPreferences.getInstance()).setString(_examKey, k);
}

bool _active(dynamic g) {
  if (g is! Map) return false;
  if (g['active'] != true) return false;
  final ms = expiryMs(g['expiresAt']);
  return ms == null || ms > DateTime.now().millisecondsSinceEpoch;
}

/// expiresAt as milliseconds: a Timestamp (passes bought in the app) or an ISO text (passes bought on the
/// website). Null when the pass has no expiry date. (2026-11-18)
int? expiryMs(dynamic e) {
  if (e is Timestamp) return e.millisecondsSinceEpoch;
  if (e is num) return e.toInt();
  if (e is String && e.isNotEmpty) return DateTime.tryParse(e)?.millisecondsSinceEpoch;
  return null;
}

/// TSSC-UGHOLD-V1: passes this account holds for a course that is still on hold (see [Exam.held]).
final Set<String> heldOwned = <String>{};

/// The mock series this account owns (entitlement keys). Empty when nothing is owned or it cannot be read.
/// Null when the entitlements could not be read (offline), so nothing is assumed about the student.
Future<Set<String>?> loadOwnedOrNull(String uid) async {
  try {
    final snap = await FirebaseFirestore.instance.collection('entitlements').doc(uid).get();
    return ownedOf(snap.data());
  } catch (_) {
    return null;
  }
}

/// TSSC-LIVEPASS-V2 (2026-12-08): the passes this student holds right now, shared by every open screen. A screen
/// opened before the purchase (chapter tests, chapter PYQs, current affairs, PYQs, subject mocks) was given
/// "paid: false" when it opened and kept it, so a pass bought on the website while such a screen was open stayed
/// locked until the student signed out and in again. Those screens now also look here, and are redrawn when it
/// changes.
final livePasses = ValueNotifier<Set<String>>(<String>{});
bool get hasLivePass => livePasses.value.isNotEmpty;

/// TSSC-LIVEPASS-V1: the passes as they change, read live from the same record (entitlements/{uid}). A pass bought
/// on the website, opened from the admin page or taken back shows in the app within a second or two.
Stream<Set<String>> ownedLive(String uid) =>
    FirebaseFirestore.instance
        .collection('entitlements')
        .doc(uid)
        .snapshots()
        .where((s) => s.exists || !s.metadata.isFromCache) // "no record" read from the phone's own copy says nothing
        .map((s) => ownedOf(s.data()) ?? <String>{});

/// The owned passes written in one entitlements record (null: it could not be understood).
Set<String>? ownedOf(Map<String, dynamic>? data) {
  final out = <String>{};
  try {
    final d = data ?? <String, dynamic>{};
    final mods = d['modules'];
    final m = mods is Map ? mods : const {};
    final all = _active(d['allAccess']) || _active(m['all-mocks']);
    heldOwned.clear();
    for (final e in exams) {
      if (all) {
        out.add(e.pass);
      } else if (_active(m[e.pass])) {
        // TSSC-UGHOLD-V1: a course on hold opens only with Full Access until its date
        if (e.held) {
          heldOwned.add(e.pass);
        } else {
          out.add(e.pass);
        }
      }
    }
  } catch (_) {
    return null;
  }
  return out;
}

Future<Set<String>> loadOwned(String uid) async => (await loadOwnedOrNull(uid)) ?? <String>{};

Future<String> loadName(String uid, String? fallback) async {
  try {
    final snap = await FirebaseFirestore.instance.collection('users').doc(uid).get();
    final n = (snap.data() ?? const {})['name'];
    if (n is String && n.trim().isNotEmpty && n != 'Student') return n.trim();
  } catch (_) {}
  if (fallback != null && fallback.trim().isNotEmpty) return fallback.trim();
  return 'Student';
}

class MockItem {
  final int n;
  final int tier;
  bool en = false;
  bool hi = false;
  MockItem(this.n, this.tier);
}

/// Every published mock of the exam: Tier 1, Tier 2, then Paper II and Paper III, in mock order.
Future<List<MockItem>> loadMocks(Exam exam) async {
  final snap = await FirebaseFirestore.instance.collection('mock_tests').where('exam', isEqualTo: exam.id).get();
  final map = <int, MockItem>{};
  for (final doc in snap.docs) {
    final m = doc.data();
    if (m['isPublished'] != true) continue;
    if ('${m['tier'] ?? ''}' == 'aic' || doc.id.contains('_aic_')) continue; // All India Challenge papers are never in a mock list
    // CGL Tier II Paper II (Statistics, JSO) and Paper III (Finance & Economics, AAO): ssc-cgl_paper2_mock1_en …
    final t = '${m['tier'] ?? ''}';
    // TSSC-OPENCAT-V1: a paper written in catalog.json ("papers"): its tag is the mock's tier, or a part of its id
    final own = exam.tierOfTag(t) > 0 ? exam.tierOfTag(t) : exam.tierOfTag(exam.paperOfId(doc.id)?.tag ?? '');
    final tier = own > 0
        ? own
        : (t == 'paper2' || doc.id.contains('_paper2_'))
        ? 3
        : (t == 'paper3' || doc.id.contains('_paper3_'))
            ? 4
            : t == 'tier2'
                ? 2
                : 1;
    if (tier == 2 && !exam.tier2) continue;
    if (tier == 3 && !exam.chExtra.contains('statistics')) continue;
    if (tier == 4 && !exam.chExtra.contains('finance')) continue;
    final raw = m['seriesNum'] ?? m['mockNum'];
    final n = raw is num ? raw.toInt() : int.tryParse('$raw');
    if (n == null) continue;
    final item = map.putIfAbsent(tier * 10000 + n, () => MockItem(n, tier));
    if ((m['lang'] ?? m['language']) == 'hi') {
      item.hi = true;
    } else {
      item.en = true;
    }
  }
  final keys = map.keys.toList()..sort();
  return [for (final k in keys) map[k]!];
}

/// TSSC-ATTLINE-V1 (2026-12-23): the latest attempt of each chapter / current affairs test by its lbKey, for the
/// "date · marks" line on the lists. Filled whenever the attempts are read.
final Map<String, Map<String, dynamic>> lastChapterAttempt = {};
void _noteChapter(Map<String, dynamic> a) {
  final k = a['lbKey'];
  if (k is! String || k.isEmpty || (a['type'] != 'chapterwise' && a['type'] != 'pyq-chapter')) return;
  final old = lastChapterAttempt[k];
  if (old == null || attemptMs(a) >= attemptMs(old)) lastChapterAttempt[k] = a;
}

/// The category picked on the dashboard (GEN until one is picked), for the cut-off shown on the lists.
String cutCat = 'GEN';
Future<void> _loadCutCat() async {
  try {
    cutCat = (await SharedPreferences.getInstance()).getString('tssc_cat') ?? 'GEN';
  } catch (_) {}
}

/// Ids of the tests this account has attempted (same ids the website uses).
Future<Set<String>> loadAttempted(String uid) async {
  final out = <String>{};
  try {
    final snap = await FirebaseFirestore.instance.collection('attempts').where('uid', isEqualTo: uid).get();
    lastChapterAttempt.clear();
    for (final doc in snap.docs) {
      final a = {...doc.data(), 'id': doc.id};
      _noteChapter(a);
      for (final key in const ['paperId', 'mockId', 'lbKey']) {
        final v = a[key];
        if (v is String && v.isNotEmpty) out.add(v);
      }
    }
  } catch (_) {}
  return out;
}

/// Attempted ids (as [loadAttempted]) plus the latest attempt of each mock / PYQ, keyed by its id without the language.
Future<(Set<String>, Map<String, Map<String, dynamic>>)> loadAttemptInfo(String uid) async {
  final ids = <String>{};
  final last = <String, Map<String, dynamic>>{};
  try {
    await _loadCutCat();
    final list = await loadAttempts(uid);
    lastChapterAttempt.clear();
    for (final a in list) {
      _noteChapter(a);
      for (final key in const ['paperId', 'mockId', 'lbKey']) {
        final v = a[key];
        if (v is String && v.isNotEmpty) ids.add(v);
      }
      final id = '${a['mockId'] ?? ''}'.isNotEmpty ? '${a['mockId']}' : '${a['paperId'] ?? ''}';
      if (id.isEmpty || id.contains('__')) continue;
      last.putIfAbsent(id.replaceAll(RegExp(r'_(en|hi)$'), ''), () => a);
    }
  } catch (_) {}
  return (ids, last);
}

/// TSSC-T2OLD-V1 (2026-12-22): SSC CGL Tier 2 papers of CGL 2019-2021 were one 2-hour paper per subject, 200 marks each:
/// 'quant' (100 Qs, +2 / −0.50) or 'english' (200 Qs, +1 / −0.25); '' for every other test. The subject stands where
/// other paper ids carry the shift: ssc-cgl_2019_tier2_quant_2020-11-16_en (website: T2OLD in test-tier2.html).
String oldT2Of(String id) => RegExp(r'^ssc-cgl_\d{4}_tier2_(quant|english)_').firstMatch(id.toLowerCase())?.group(1) ?? '';

/// The mock id the website uses: ssc-cgl_tier1_mock5_en, rrb-ntpc_cbt1_mock5_hi …
String mockBase(Exam exam, MockItem m) => '${exam.id}_${exam.paper(m.tier)?.tag ?? (exam.tierTag.isNotEmpty ? exam.tierTag : tierName(m.tier))}_mock${m.n}';

/// Mock tiers: 1 = Tier 1, 2 = Tier 2, 3 = Tier II Paper II (Statistics), 4 = Tier II Paper III (Finance & Economics).
String tierName(int t) => const {2: 'tier2', 3: 'paper2', 4: 'paper3'}[t] ?? 'tier1';
/// TSSC-CARDS-V1: what one test of a list is called: "Mock", or a card list's own word ("Set").
String itemWord(Exam e, int tier) => e.paper(tier)?.item ?? 'Mock';
/// TSSC-CARDS-V2: "Quant " for a test of a card list that has tabs, else ''.
String cardWord(Exam e, int tier, int n) => e.isCardTier(tier) ? e.paper(tier)!.tabWord(n) : levelWordAt(e, tier, n); // TSSC-LEVELS-V1: "Topper "
String tierWord(int t, [Exam? e]) => e?.paper(t)?.word ?? const {2: 'Tier 2 ', 3: 'Statistics ', 4: 'AAO '}[t] ?? '';

/// Mocks 1..n of a list are free: the exam's number, and Mock 1 only for Paper II / Paper III (as on the website).
int freeMocks(Exam e, MockItem m) {
  final l = mockLevelAt(e, m.tier, m.n); // TSSC-LEVELS-V1: Topper Level has its own free mocks
  if (l != null && l.topper > 0 && m.n >= l.topper) return l.topFree;
  final p = e.paper(m.tier);
  if (p != null) return p.free >= 0 ? p.free : e.free;
  return m.tier >= 3 ? 1 : e.free;
}

bool isAttempted(Set<String> ids, Exam exam, MockItem m) {
  final base = mockBase(exam, m);
  for (final id in ids) {
    if (id.contains('__')) continue; // subject mocks never mark the full mock as done
    if (id == base || id.startsWith('${base}_')) return true;
  }
  return false;
}

/// Products from admin-pricing (config/pricing). If Firestore cannot be read, the copy bundled
/// into this build (assets/pricing.json, refreshed by every GitHub build) is used.
Future<List<dynamic>> pricingProducts() async {
  try {
    final snap = await FirebaseFirestore.instance.collection('config').doc('pricing').get().timeout(const Duration(seconds: 8));
    final p = (snap.data() ?? const {})['products'];
    if (p is List && p.isNotEmpty) return p;
  } catch (_) {}
  try {
    final j = jsonDecode(await rootBundle.loadString('assets/pricing.json'));
    final p = j is Map ? j['products'] : null;
    if (p is List) return p;
  } catch (_) {}
  return const [];
}

/// Lowest live price of a pass for this exam, from config/pricing. Null when it cannot be read.
Future<int?> loadPrice(Exam exam) async {
  try {
    final products = await pricingProducts();
    if (products.isEmpty) return null;
    int? best;
    for (final p in products) {
      if (p is! Map) continue;
      if (p['live'] == false) continue;
      final id = '${p['id'] ?? ''}';
      if (id.startsWith('p-upgrade-')) continue;
      final grants = p['grants'];
      if (grants is! List || !grants.contains(exam.pass)) continue;
      final raw = p['price'];
      final price = raw is num ? raw.toInt() : int.tryParse('$raw');
      if (price == null || price <= 0) continue;
      if (best == null || price < best) best = price;
    }
    return best;
  } catch (_) {
    return null;
  }
}


/// Text in this exam's deep colour instead of plain black.
Widget examTheme(BuildContext context, Exam exam, Widget child) {
  final t = Theme.of(context);
  final ink = fgc(exam.ink); // TSSC-DARK-V1
  return Theme(data: t.copyWith(textTheme: t.textTheme.apply(bodyColor: ink, displayColor: ink)), child: child);
}

/// Every attempt of this user (website and app), newest first; each map has 'id'.
Future<List<Map<String, dynamic>>> loadAttempts(String uid) async {
  if (aicAnyOn) await AicClock.sync(); // the hold-back below runs on the server's time, not the phone's
  final snap = await FirebaseFirestore.instance.collection('attempts').where('uid', isEqualTo: uid).get();
  final out = [for (final d in snap.docs) meritNorm({...d.data(), 'id': d.id})];
  out.sort((a, b) => attemptMs(b).compareTo(attemptMs(a)));
  // a live All India Challenge attempt stays hidden until its result time (website attempts too)
  return aicFilterAttempts(out);
}

final RegExp _meritComputerRe = RegExp('comput|\u0915\u0902\u092a\u094d\u092f\u0942\u091f\u0930', caseSensitive: false);

/// SSC CGL Tier II Paper I is ranked on Maths + Reasoning + English + General Awareness (390 marks); the Computer
/// module is qualifying only. Puts a full-paper attempt on that basis (same as the website): marks, maxMarks,
/// percentage and the correct / wrong / skipped counts leave Computer out, whose score is kept in computerMarks.
/// Attempts saved before the change are converted from their saved subject data.
Map<String, dynamic> meritNorm(Map<String, dynamic> a) {
  try {
    if ((a['exam'] != 'ssc-cgl' && a['exam'] != 'ssc-chsl') || a['_meritDone'] == true) return a; // TSSC-CHSLT2-V1: CHSL Tier II too (360 marks)
    final ids = '${a['paperId'] ?? ''}${a['mockId'] ?? ''}';
    if (!(a['tier'] == 'tier2' || RegExp(r'tier2|tier-2|tier_2', caseSensitive: false).hasMatch(ids))) return a;
    if (a['testKind'] == 'mock-subject' || a['testKind'] == 'pyq-subject' || a['type'] == 'chapterwise' || a['type'] == 'pyq-chapter') return a;
    final st = a['subjectStats'] is Map ? a['subjectStats'] as Map : const {};
    final sm = a['subjectMarks'] is Map ? a['subjectMarks'] as Map : const {};
    final ks = [for (final k in (st.isNotEmpty ? st.keys : sm.keys)) '$k'];
    if (ks.length < 2) return a;
    String? ck;
    for (final k in ks) {
      if (_meritComputerRe.hasMatch(k)) {
        ck = k;
        break;
      }
    }
    if (ck == null) return a;
    final m0 = a['marks'];
    if (m0 == null || '$m0'.isEmpty) return a;
    double d(dynamic v) => v is num ? v.toDouble() : double.tryParse('$v') ?? 0;
    int n(dynamic v) => v is num ? v.toInt() : int.tryParse('$v') ?? 0;
    double r1(double v) => double.parse(v.toStringAsFixed(1));
    final s = st[ck] is Map ? st[ck] as Map : const {};
    final cc = n(s['correct']), cw = n(s['wrong']), cs = n(s['skip']);
    final cq = cc + cw + cs;
    final cm = sm[ck] != null ? d(sm[ck]) : (cc * 3 - cw).toDouble();
    final cmax = cq > 0 ? cq * 3.0 : (d(a['computerMax']) > 0 ? d(a['computerMax']) : (a['exam'] == 'ssc-chsl' ? 45.0 : 60.0));
    if (a['meritV'] == null) {
      final max0 = d(a['maxMarks']) > 0 ? d(a['maxMarks']) : n(a['total']) * 3.0;
      if (max0 - cmax <= 0) return a;
      final marks = r1(d(m0) - cm);
      a['marks'] = marks;
      a['maxMarks'] = max0 - cmax;
      a['percentage'] = r1(marks / (max0 - cmax) * 100);
      a['computerMarks'] = cm;
      a['computerMax'] = cmax;
      a['meritV'] = 1;
    }
    final total = n(a['total']);
    if (cq > 0 && total > cq) {
      a['totalAll'] = total;
      a['total'] = total - cq;
      a['correct'] = (n(a['correct']) - cc).clamp(0, total);
      a['wrong'] = (n(a['wrong']) - cw).clamp(0, total);
      a['skip'] = (n(a['skip']) - cs).clamp(0, total);
    }
    a['_meritDone'] = true;
  } catch (_) {}
  return a;
}

int attemptMs(Map<String, dynamic> a) {
  final t = a['timestamp'];
  if (t is Timestamp) return t.millisecondsSinceEpoch;
  final c = DateTime.tryParse('${a['clientSubmittedAt'] ?? ''}');
  if (c != null) return c.millisecondsSinceEpoch;
  final m = RegExp(r'_(\d{12,})$').firstMatch('${a['id'] ?? ''}');
  return m == null ? 0 : int.parse(m.group(1)!);
}
