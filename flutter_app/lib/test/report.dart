import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../ui/dark.dart';

import '../billing.dart';
import '../data.dart';
import 'engine.dart';
import '../profile.dart';

const _reasons = {
  'question': ['Wrong answer key', 'Question is incorrect', 'Options wrong or incomplete', 'Typo or formatting', 'Image not visible', 'Other'],
  'solution': ['Solution is wrong', 'Solution contradicts the answer key', 'Steps unclear or incomplete', 'Calculation mistake in solution', 'Typo or formatting', 'Solution image not visible', 'Other'],
};

/// Report a question (test screen) or a solution (solutions screen). Same question_reports doc as the website.
Future<void> showReport(BuildContext context, {required Exam exam, required Paper paper, required int index, required String target}) async {
  final q = paper.questions[index];
  final note = TextEditingController();
  String reason = '';
  bool busy = false, done = false;
  String? err;
  await showModalBottomSheet(
    context: context,
    isScrollControlled: true,
    backgroundColor: bgc(Colors.white),
    shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
    builder: (c) => StatefulBuilder(builder: (c, set) {
      Future<void> send() async {
        if (reason.isEmpty) {
          set(() => err = target == 'solution' ? 'Please choose what is wrong with this solution.' : 'Please choose what is wrong with this question.');
          return;
        }
        set(() {
          busy = true;
          err = null;
        });
        final u = FirebaseAuth.instance.currentUser;
        try {
          await addWithApp('question_reports', {
            if (paper.chapter != null) 'source': 'chapterwise' else if (isPyqId(_reportPaper(paper, q))) 'source': 'pyq',
            'mockId': _reportPaper(paper, q), // TSSC-REVISION-V1: a revision practice question is reported against its own paper
            'qNum': '${q.qNumOr(index + 1)}',
            'position': index + 1,
            'subject': q.subjectRaw,
            'target': target,
            'reason': reason,
            'note': note.text.length > 1000 ? note.text.substring(0, 1000) : note.text,
            'uid': u?.uid ?? '',
            'name': u?.displayName ?? '',
            'testName': paper.title.isNotEmpty ? paper.title : exam.name,
            'createdAt': FieldValue.serverTimestamp(),
          });
          set(() => done = true);
        } catch (_) {
          set(() {
            busy = false;
            err = 'Could not send the report. Please check your internet and try again.';
          });
        }
      }

      return Padding(
        padding: EdgeInsets.fromLTRB(16, 16, 16, 12 + MediaQuery.of(c).viewInsets.bottom),
        child: SafeArea(
          child: done
              ? Column(mainAxisSize: MainAxisSize.min, children: [
                  Icon(Icons.check_circle, color: fgc(const Color(0xFF16A34A)), size: 48),
                  const SizedBox(height: 8),
                  Text(target == 'solution' ? 'Thanks! This solution has been sent to our team for review.' : 'Thanks! This question has been sent to our team for review.',
                      textAlign: TextAlign.center, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w700)),
                  const SizedBox(height: 12),
                  FilledButton(onPressed: () => Navigator.pop(c), style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(46)), child: const Text('Close')),
                ])
              : Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  Text(target == 'solution' ? 'Report a problem in the solution' : 'Report a problem', style: TextStyle(fontSize: 19, fontWeight: FontWeight.w800, color: fgc(exam.ink))),
                  Text('${target == 'solution' ? 'Solution of ' : ''}Question ${index + 1}${q.subjectRaw.isNotEmpty ? ' · ${q.subjectRaw}' : ''}', style: TextStyle(color: fgc(const Color(0xFF64748B)))),
                  const SizedBox(height: 12),
                  Wrap(spacing: 8, runSpacing: 8, children: [
                    for (final r in _reasons[target]!)
                      ChoiceChip(
                        label: Text(r),
                        selected: reason == r,
                        onSelected: (_) => set(() {
                          reason = r;
                          err = null;
                        }),
                      ),
                  ]),
                  const SizedBox(height: 12),
                  TextField(
                    controller: note,
                    maxLines: 3,
                    maxLength: 1000,
                    decoration: InputDecoration(hintText: 'Add details (optional)…', border: OutlineInputBorder(borderRadius: BorderRadius.circular(12))),
                  ),
                  if (err != null) Padding(padding: const EdgeInsets.only(bottom: 8), child: Text(err!, style: const TextStyle(color: Color(0xFFDC2626), fontWeight: FontWeight.w600))),
                  Row(children: [
                    Expanded(child: OutlinedButton(onPressed: () => Navigator.pop(c), style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(46)), child: const Text('Cancel'))),
                    const SizedBox(width: 10),
                    Expanded(
                      child: FilledButton(
                        onPressed: busy ? null : send,
                        style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(46)),
                        child: Text(busy ? 'Sending…' : 'Submit report'),
                      ),
                    ),
                  ]),
                ]),
        ),
      );
    }),
  );

}

class ReportLink extends StatelessWidget {
  final String label;
  final VoidCallback onTap;
  const ReportLink(this.label, this.onTap, {super.key});
  @override
  Widget build(BuildContext context) => Align(
        alignment: Alignment.centerRight,
        child: TextButton.icon(
          onPressed: onTap,
          style: TextButton.styleFrom(foregroundColor: const Color(0xFF94A3B8), visualDensity: VisualDensity.compact),
          icon: const Icon(Icons.flag_outlined, size: 16),
          label: Text(label, style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w600)),
        ),
      );
}

/// Adds the doc with platform 'app' (shown on reports-admin.html); if the rules refuse the extra field, sends it without.
Future<void> addWithApp(String col, Map<String, dynamic> body, {String? id}) async {
  final c = FirebaseFirestore.instance.collection(col);
  Future<void> put(Map<String, dynamic> b) async {
    if (id == null) {
      await c.add(b);
    } else {
      await c.doc(id).set(b, SetOptions(merge: true));
    }
  }
  try {
    await put({...body, 'platform': 'app', 'appVersion': appVersion});
  } on FirebaseException catch (e) {
    if (e.code != 'permission-denied') rethrow;
    await put(body);
  }
}

/// Post-test rating, same mock_ratings doc as the website (one per student per test).
/// A small popup over the result, not a card on the page:
///   student with no pass  -> rating on top + the Full Access offer below (offer once per app opening)
///   pass holder           -> rating only
/// A test already rated is not asked again.
bool _offerShown = false;

Future<void> showRatePopup(BuildContext context, {required Exam exam, required Paper paper, required String title}) async {
  final u = FirebaseAuth.instance.currentUser;
  if (u == null) return;
  final id = '${paper.rules.mockId}_${u.uid}';
  bool rated = false;
  try {
    rated = (await FirebaseFirestore.instance.collection('mock_ratings').doc(id).get()).exists;
  } catch (_) {}
  String? price;
  if (!_offerShown && sellInApp) { // TSSC-WEBONLY-V1: no pass offer while nothing is sold in the app
    final owned = await loadOwnedOrNull(u.uid);
    if (owned != null && owned.isEmpty) {
      try {
        int? cat;
        for (final p in await pricingProducts()) {
          if (p is Map && p['id'] == 'p-all-mocks' && p['live'] != false && p['price'] is num) cat = (p['price'] as num).toInt();
        }
        final play = await Billing.I.playProducts();
        price = play[allMocksProduct]?.price ?? (cat == null ? null : '₹$cat');
      } catch (_) {}
    }
  }
  final offer = price != null;
  final String priceText = price ?? '';
  if (rated && !offer) return;
  if (!context.mounted) return;
  if (offer) _offerShown = true;

  // value saved (same set as the website, which reports-admin.html charts) -> label shown
  const diffs = {'Easy': 'Easy', 'Same as CGL': 'Same as real exam', 'Difficult': 'Difficult', 'Very Difficult': 'Very Difficult'};
  int stars = 0;
  String diff = '';
  bool busy = false, done = false;
  String err = '';

  Future<bool> send() async {
    if (rated || stars < 1) return true;
    try {
      await addWithApp('mock_ratings', {
        'mockId': paper.rules.mockId,
        'uid': u.uid,
        'name': u.displayName ?? '',
        'stars': stars,
        'difficulty': diff,
        'testName': paper.title.isNotEmpty ? paper.title : title,
        if (paper.chapter != null) 'source': 'chapterwise' else if (isPyqId(paper.rules.mockId)) 'source': 'pyq',
        'createdAt': FieldValue.serverTimestamp(),
      }, id: id);
      return true;
    } catch (_) {
      return false;
    }
  }

  await showDialog<void>(
    context: context,
    builder: (c) => StatefulBuilder(builder: (c, setS) {
      Future<void> closeWith(VoidCallback? then) async {
        setS(() {
          busy = true;
          err = '';
        });
        final ok = await send();
        if (!c.mounted) return;
        if (!ok && then == null && !offer) {
          setS(() {
            busy = false;
            err = 'Could not send. Please try again.';
          });
          return;
        }
        if (!offer && stars > 0) {
          setS(() => done = true);
          await Future.delayed(const Duration(milliseconds: 900));
          if (!c.mounted) return;
        }
        Navigator.pop(c);
        then?.call();
      }

      return Dialog(
        backgroundColor: bgc(Colors.white),
        insetPadding: const EdgeInsets.symmetric(horizontal: 36, vertical: 24),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(20)),
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 330),
          child: SingleChildScrollView(
            padding: const EdgeInsets.fromLTRB(16, 14, 16, 10),
            child: done
                ? Padding(
                    padding: EdgeInsets.symmetric(vertical: 14),
                    child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                      Icon(Icons.favorite, color: fgc(const Color(0xFFE11D48)), size: 18),
                      SizedBox(width: 6),
                      Text('Thanks for rating this test!', style: TextStyle(fontWeight: FontWeight.w800, color: fgc(const Color(0xFF16A34A)))),
                    ]),
                  )
                : Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                    if (!rated) ...[
                      const Text('How was this test?', textAlign: TextAlign.center, style: TextStyle(fontSize: 15.5, fontWeight: FontWeight.w900)),
                      const SizedBox(height: 4),
                      Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                        for (var i = 1; i <= 5; i++)
                          InkResponse(
                            onTap: busy ? null : () => setS(() => stars = i),
                            radius: 22,
                            child: Padding(
                              padding: const EdgeInsets.symmetric(horizontal: 4, vertical: 2),
                              child: Icon(i <= stars ? Icons.star_rounded : Icons.star_outline_rounded, size: 32, color: fgc(i <= stars ? const Color(0xFFF59E0B) : const Color(0xFF94A3B8))),
                            ),
                          ),
                      ]),
                      const SizedBox(height: 6),
                      Wrap(alignment: WrapAlignment.center, spacing: 6, runSpacing: 2, children: [
                        for (final d in diffs.keys)
                          ChoiceChip(
                            label: Text(diffs[d]!, style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w700)),
                            selected: diff == d,
                            visualDensity: VisualDensity.compact,
                            materialTapTargetSize: MaterialTapTargetSize.shrinkWrap,
                            selectedColor: exam.c1.withValues(alpha: .18),
                            onSelected: busy ? null : (_) => setS(() => diff = d),
                          ),
                      ]),
                      if (err.isNotEmpty) Padding(padding: const EdgeInsets.only(top: 6), child: Text(err, textAlign: TextAlign.center, style: const TextStyle(color: Color(0xFFDC2626), fontWeight: FontWeight.w700, fontSize: 12.5))),
                      const SizedBox(height: 10),
                    ],
                    if (offer) ...[
                      if (!rated) Divider(height: 1, color: lnc(const Color(0xFFE2E8F0))),
                      const SizedBox(height: 10),
                      Row(children: [
                        const Text('👑', style: TextStyle(fontSize: 22)),
                        const SizedBox(width: 8),
                        Expanded(
                          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                            Text('Full Access', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w900)),
                            Text('Every mock of all ${exams.length} courses · 1 year', style: TextStyle(fontSize: 12, color: fgc(const Color(0xFF64748B)), fontWeight: FontWeight.w700)),
                          ]),
                        ),
                        Text(priceText, style: TextStyle(fontSize: 20, fontWeight: FontWeight.w900, color: fgc(const Color(0xFFD97706)))),
                      ]),
                      const SizedBox(height: 10),
                      FilledButton(
                        onPressed: busy ? null : () => closeWith(() => Billing.I.buy(allMocksProduct, 'all-mocks', via: 'after-test popup')),
                        style: FilledButton.styleFrom(backgroundColor: const Color(0xFFD97706), minimumSize: const Size.fromHeight(44), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12))),
                        child: Text('Get Full Access for $priceText', style: const TextStyle(fontWeight: FontWeight.w900)),
                      ),
                      TextButton(
                        onPressed: busy ? null : () => closeWith(null),
                        child: const Text('Go to results →', style: TextStyle(fontSize: 14.5, fontWeight: FontWeight.w800)),
                      ),
                    ] else ...[
                      FilledButton(
                        onPressed: stars < 1 || busy ? null : () => closeWith(null),
                        style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(42), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12))),
                        child: Text(busy ? 'Sending…' : 'Submit rating', style: const TextStyle(fontWeight: FontWeight.w800)),
                      ),
                      TextButton(
                        onPressed: busy ? null : () => Navigator.pop(c),
                        child: Text('Skip', style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w700, color: fgc(const Color(0xFF64748B)))),
                      ),
                    ],
                  ]),
          ),
        ),
      );
    }),
  );
}

/// TSSC-REVISION-V1: the paper a question belongs to (a revision practice mixes questions of many papers).
String _reportPaper(Paper paper, Question q) {
  if (paper.rev == null) return paper.rules.mockId;
  final m = '${q.raw['mockId'] ?? ''}', pid = '${q.raw['paperId'] ?? ''}';
  return m.isNotEmpty ? m : (pid.isNotEmpty ? pid : paper.rules.mockId);
}
