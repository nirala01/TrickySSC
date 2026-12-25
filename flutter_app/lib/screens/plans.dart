// "Plans" tab: what is free, what each pass gives, prices (Google Play price when Play lists it,
// otherwise the website price from config/pricing) and a Buy button for each pass.
import 'dart:ui' show ImageFilter;

import 'package:flutter/material.dart';
import '../ui/dark.dart';
import 'package:in_app_purchase/in_app_purchase.dart';

import '../billing.dart';
import '../data.dart';
import '../test/engine.dart' show freeLimit, paidLimit;
import '../ui/sect_note.dart';
import '../ui/soft.dart';

class _Cat {
  final int? price, mrp, days;
  final String blurb, label;
  final List<String> grants;
  const _Cat({this.price, this.mrp, this.days, this.blurb = '', this.label = '', this.grants = const []});
}

class PlansTab extends StatefulWidget {
  final Exam exam;
  final Set<String> owned;
  const PlansTab({super.key, required this.exam, required this.owned});

  @override
  State<PlansTab> createState() => _PlansTabState();
}

class _PlansTabState extends State<PlansTab> {
  Map<String, _Cat> _cat = {}; // entitlement key ('all-mocks' or an exam pass) -> website product
  Map<String, ProductDetails> _play = {};
  UpgradeQuote? _q;
  bool _loaded = false;

  Map<String, String> _live = const {}; // TSSC-LIVECOUNT-V1: exam id -> its live line

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    final cat = <String, _Cat>{};
    try {
      final products = await pricingProducts();
      {
        int? n(dynamic v) => v is num ? v.toInt() : int.tryParse('${v ?? ''}');
        for (final p in products) {
          if (p is! Map || p['live'] == false) continue;
          if ('${p['id'] ?? ''}'.startsWith('p-upgrade-')) continue;
          // only mock keys count (the CGL pass also grants ssc-cgl-dashboard)
          final grants = p['grants'] is List
              ? (p['grants'] as List).map((e) => '$e').where((g) => g == 'all-mocks' || exams.any((e) => e.pass == g)).toList()
              : <String>[];
          final passes = exams.where((e) => grants.contains(e.pass)).length;
          final combo = passes >= 2 && passes == grants.length && passes < exams.length ? comboProduct(grants) : null;
          final key = grants.contains('all-mocks') || passes >= exams.length ? 'all-mocks' : (combo ?? (grants.length == 1 ? grants.first : null));
          final price = n(p['price']);
          if (key == null || price == null || price <= 0) continue;
          final old = cat[key];
          if (old != null && (old.price ?? 1 << 30) <= price) continue;
          cat[key] = _Cat(price: price, mrp: n(p['mrp']), days: n(p['durationDays']) ?? 365, blurb: '${p['blurb'] ?? ''}', label: '${p['label'] ?? ''}', grants: grants);
        }
      }
    } catch (_) {}
    final res = await Future.wait([
      Billing.I.playProducts({for (final k in cat.keys) if (k.startsWith('combo_')) k}),
      widget.owned.isEmpty ? Future<UpgradeQuote?>.value(null) : Billing.I.quote(),
    ]);
    final play = res[0] as Map<String, ProductDetails>;
    // TSSC-LIVECOUNT-V1: how many mocks are live now, for a course still being uploaded
    final live = {for (final e in exams.toList()) if (e.liveTotal.isNotEmpty) e.id: await liveMocksLine(e)};
    if (mounted) {
      setState(() {
        _cat = cat;
        _live = live;
        _play = play;
        _q = res[1] as UpgradeQuote?;
        _loaded = true;
      });
    }
  }

  @override
  void didUpdateWidget(covariant PlansTab old) {
    super.didUpdateWidget(old);
    if (old.owned.length != widget.owned.length || !old.owned.containsAll(widget.owned)) _load();
  }

  bool get _all => exams.every((e) => widget.owned.contains(e.pass));

  String? _priceText(String productId, String key) {
    final d = _play[productId];
    if (d != null) return d.price;
    final p = _cat[key]?.price;
    return p == null ? null : '₹$p';
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    final owned = widget.owned;
    final mine = exams.where((e) => owned.contains(e.pass)).toList()
      ..sort((a, b) => a == exam ? -1 : (b == exam ? 1 : 0));
    final others = exams.where((e) => !owned.contains(e.pass)).toList()
      ..sort((a, b) => a == exam ? -1 : (b == exam ? 1 : 0));
    return RefreshIndicator(
      onRefresh: _load,
      child: ListView(
        padding: const EdgeInsets.fromLTRB(16, 8, 16, 28),
        children: [
          Text('Explore plans', style: baloo(26, color: fgc(exam.ink))),
          const SizedBox(height: 4),
          Text('One payment · valid 1 year · Hindi & English · same login on the app and trickyssc.com',
              style: TextStyle(fontSize: 13.5, color: fgc(softMuted), fontWeight: FontWeight.w600, height: 1.35)),
          // TSSC-SECTNOTE-V2: say it before any pass is bought, blinking
          if (!_all && exam.sectNote) const SectNote(margin: EdgeInsets.only(top: 12)),
          const SizedBox(height: 14),
          if (mine.isNotEmpty) _yours(mine),
          if (mine.isNotEmpty && !_all) ...[
            // paid students see one thing only: the upgrade to Full Access. The other passes are not
            // listed any more, they cannot buy them and it was confusing (2026-11-18)
            _upgrade(),
          ] else if (!_all) ...[
            _allPass(),
            for (final k in _combos) _comboPass(k),
            for (final e in others) _examPass(e),
          ],
          if (mine.isEmpty) _free(),
          if (mine.isEmpty) _compare(),
          const SizedBox(height: 12),
          Text(
            'Payments are handled by Google Play. A pass bought here also works on trickyssc.com with the same login, and a pass bought on the website works here.',
            textAlign: TextAlign.center,
            style: TextStyle(fontSize: 12, color: fgc(softMuted), height: 1.4),
          ),
          if (!_loaded) const Padding(padding: EdgeInsets.only(top: 14), child: Center(child: CircularProgressIndicator(strokeWidth: 2.5))),
        ],
      ),
    );
  }

  Widget _yours(List<Exam> mine) => Container(
        margin: const EdgeInsets.only(bottom: 14),
        padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
        decoration: BoxDecoration(color: bgc(const Color(0xFFECFDF5)), borderRadius: BorderRadius.circular(18), border: Border.all(color: lnc(const Color(0xFFA7F3D0)))),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(children: [
            Icon(Icons.verified_rounded, color: fgc(const Color(0xFF059669)), size: 20),
            const SizedBox(width: 6),
            Text(_all ? 'You have full access' : 'Your passes', style: baloo(17, color: fgc(const Color(0xFF065F46)))),
          ]),
          const SizedBox(height: 8),
          Wrap(spacing: 6, runSpacing: 6, children: [
            for (final e in mine)
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 5),
                decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(999), border: Border.all(color: lnc(const Color(0xFFA7F3D0)))),
                child: Text('${e.icon} ${e.name} · Active', style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF065F46)))),
              ),
          ]),
          const SizedBox(height: 6),
          Text('Up to $paidLimit tests a day on your account.', style: TextStyle(fontSize: 12.5, color: fgc(const Color(0xFF047857)), fontWeight: FontWeight.w600)),
        ]),
      );

  bool get _paid => widget.owned.isNotEmpty;

  /// A pass the student already has: blurred, with a label on top.
  Widget _ownedPass(Widget card) => Stack(children: [
        ImageFiltered(imageFilter: ImageFilter.blur(sigmaX: 3.2, sigmaY: 3.2), child: Opacity(opacity: .75, child: IgnorePointer(child: card))),
        Positioned.fill(
          child: Padding(
            padding: const EdgeInsets.only(bottom: 12),
            child: Center(
              child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                decoration: BoxDecoration(
                  color: const Color(0xFF065F46),
                  borderRadius: BorderRadius.circular(999),
                  boxShadow: const [BoxShadow(color: Color(0x33000000), blurRadius: 12, offset: Offset(0, 4))],
                ),
                child: const Row(mainAxisSize: MainAxisSize.min, children: [
                  Icon(Icons.verified_rounded, color: Colors.white, size: 18),
                  SizedBox(width: 6),
                  Text('You already own this pass', style: TextStyle(color: Colors.white, fontSize: 14.5, fontWeight: FontWeight.w900)),
                ]),
              ),
            ),
          ),
        ),
      ]);

  Widget _upgrade() {
    final q = _q;
    if (q == null || !q.offer) {
      return _card(
        c1: const Color(0xFFD97706),
        leading: '👑',
        title: 'Get Full Access',
        sub: _loaded ? 'Your upgrade price could not be loaded.' : 'Loading your upgrade price…',
        points: const ['Every exam: all mocks and subject mocks', 'Pull down to try again'],
      );
    }
    final price = _play[q.product]?.price ?? '₹${q.price}';
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.fromLTRB(16, 14, 16, 14),
      decoration: softCard(radius: 20, glow: const Color(0xFFD97706)),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        const Text('👑', textAlign: TextAlign.center, style: TextStyle(fontSize: 34)),
        Text('Get Full Access', textAlign: TextAlign.center, style: baloo(23)),
        const SizedBox(height: 4),
        Text('Every exam: ${exams.map((e) => e.name.replaceFirst('SSC ', '').replaceFirst('RRB ', '')).join(', ')} · all mocks and subject mocks',
            textAlign: TextAlign.center, style: TextStyle(fontSize: 13.5, color: fgc(softMuted), fontWeight: FontWeight.w600)),
        const SizedBox(height: 10),
        Container(
          padding: const EdgeInsets.all(10),
          decoration: BoxDecoration(color: bgc(const Color(0xFFFFFBEB)), borderRadius: BorderRadius.circular(12), border: Border.all(color: lnc(const Color(0xFFFDE68A)))),
          child: Text(q.validity, style: TextStyle(fontSize: 13, color: fgc(const Color(0xFF92400E)), fontWeight: FontWeight.w700, height: 1.35)),
        ),
        const SizedBox(height: 12),
        FilledButton(
          onPressed: () => Billing.I.upgrade(q),
          style: FilledButton.styleFrom(backgroundColor: const Color(0xFFD97706), minimumSize: const Size.fromHeight(50), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
          child: Text('Upgrade to Full Access @ $price', style: const TextStyle(fontSize: 17, fontWeight: FontWeight.w900)),
        ),
      ]),
    );
  }

  Widget _card({
    required Color c1,
    required String title,
    required String sub,
    required List<String> points,
    String? price,
    int? mrp,
    int? catPrice,
    String? badge,
    String? leading,
    VoidCallback? onBuy,
  }) {
    final off = mrp != null && catPrice != null && mrp > catPrice ? ((mrp - catPrice) * 100 / mrp).round() : 0;
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
      decoration: softCard(radius: 20, glow: c1),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        if (badge != null)
          Align(
            alignment: Alignment.centerLeft,
            child: Container(
              margin: const EdgeInsets.only(bottom: 6),
              padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
              decoration: BoxDecoration(color: bgc(const Color(0xFFFEF3C7)), borderRadius: BorderRadius.circular(999)),
              child: Text(badge, style: TextStyle(fontSize: 10.5, fontWeight: FontWeight.w900, color: fgc(const Color(0xFF92400E)))),
            ),
          ),
        Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          if (leading != null) Padding(padding: const EdgeInsets.only(right: 8, top: 1), child: Text(leading, style: const TextStyle(fontSize: 24))),
          Expanded(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(title, style: baloo(19)),
              Text(sub, style: TextStyle(fontSize: 13, color: fgc(softMuted), fontWeight: FontWeight.w600)),
            ]),
          ),
          if (price != null)
            Column(crossAxisAlignment: CrossAxisAlignment.end, children: [
              Text(price, style: baloo(22, color: fgc(c1))),
              if (off > 0)
                Text('₹$mrp', style: TextStyle(fontSize: 12.5, color: fgc(softMuted), decoration: TextDecoration.lineThrough, fontWeight: FontWeight.w600)),
              if (off > 0) Text('$off% off', style: TextStyle(fontSize: 11.5, color: fgc(const Color(0xFF16A34A)), fontWeight: FontWeight.w900)),
            ]),
        ]),
        const SizedBox(height: 8),
        for (final t in points)
          Padding(
            padding: const EdgeInsets.only(bottom: 4),
            child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Icon(Icons.check_circle_rounded, size: 17, color: fgc(c1)),
              const SizedBox(width: 6),
              Expanded(child: Text(t, style: TextStyle(fontSize: 13.5, color: fgc(softInk), fontWeight: FontWeight.w600, height: 1.3))),
            ]),
          ),
        if (onBuy != null) ...[
          const SizedBox(height: 6),
          FilledButton(
            onPressed: onBuy,
            style: FilledButton.styleFrom(backgroundColor: bgc(c1), minimumSize: const Size.fromHeight(46), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(13))),
            child: Text(price == null ? 'Buy' : 'Buy for $price', style: const TextStyle(fontSize: 15.5, fontWeight: FontWeight.w800)),
          ),
        ],
      ]),
    );
  }

  String _mockLine(Exam e) => e.tier2 ? 'All ${e.mocks} (Tier I + Tier II), incl. new ones added during the year' : 'All ${e.mocks}, incl. new ones added during the year';

  Widget _allPass() {
    final c = _cat['all-mocks'];
    return _card(
      c1: const Color(0xFFD97706),
      badge: 'BEST VALUE · FULL ACCESS',
      leading: '👑',
      title: 'All Mocks Pass',
      sub: 'All ${exams.length} courses on TrickySSC in one pass',
      price: _priceText(allMocksProduct, 'all-mocks'),
      mrp: c?.mrp,
      catPrice: c?.price,
      points: [
        'Full mock series of ${exams.map((e) => e.name.replaceFirst('SSC ', '')).join(', ')}',
        'Subject-wise mocks for every exam (sections of the same mocks)',
        'Only the exams named above are included',
        'Up to $paidLimit tests a day (free: $freeLimit)',
        'Valid ${(c?.days ?? 365) >= 365 ? '1 year' : '${c!.days} days'} from purchase',
        if (c != null && c.blurb.isNotEmpty) c.blurb,
      ],
      onBuy: _paid ? null : () => Billing.I.buy(allMocksProduct, 'all-mocks', via: 'Plans tab'),
    );
  }

  /// Combos the student does not fully own yet, cheapest first.
  List<String> get _combos {
    final out = [
      for (final k in _cat.keys)
        if (k.startsWith('combo_') && !_cat[k]!.grants.every(widget.owned.contains)) k
    ];
    out.sort((a, b) => (_cat[a]!.price ?? 0).compareTo(_cat[b]!.price ?? 0));
    return out;
  }

  Widget _comboPass(String k) {
    final c = _cat[k]!;
    final inc = exams.where((e) => c.grants.contains(e.pass)).toList();
    return _card(
      c1: const Color(0xFF7C3AED),
      badge: 'COMBO',
      leading: inc.map((e) => e.icon).join(),
      title: c.label.isNotEmpty ? c.label : '${inc.map((e) => e.name).join(' + ')} Combo',
      sub: '${inc.length} mock series in one pass',
      price: _priceText(k, k),
      mrp: c.mrp,
      catPrice: c.price,
      points: [
        for (final e in inc) '${e.name}: ${_mockLine(e).replaceFirst('All ', 'all ')}',
        for (final e in inc)
          if ((_live[e.id] ?? '').isNotEmpty) '${e.name}: ${_live[e.id]}',
        'Subject-wise mocks of each (sections of the same mocks)',
        'Up to $paidLimit tests a day · valid ${(c.days ?? 365) >= 365 ? '1 year' : '${c.days} days'}',
        if (c.blurb.isNotEmpty) c.blurb,
      ],
      onBuy: _paid ? null : () => Billing.I.buy(k, k, via: 'Plans tab (combo)'),
    );
  }

  /// TSSC-PASSSOON-V2: a course that is launched but has no pass on sale yet (catalog "passSoon", or no live
  /// price in admin pricing and no Google Play product). Its card says so and has no Buy button.
  bool _soon(Exam e) => e.passSoon || (_loaded && _cat[e.pass] == null && _play[productFor(e)] == null);

  Widget _examPass(Exam e) {
    final c = _cat[e.pass];
    if (_soon(e)) {
      return _card(
        c1: e.c1,
        leading: e.icon,
        title: '${e.name} Mock Pass',
        sub: '${e.sub} · ${e.meta}',
        badge: 'Pass available soon · पास जल्द उपलब्ध होगा',
        points: ['Full Access opens every mock of this course'],
      );
    }
    return _card(
      c1: e.c1,
      leading: e.icon,
      title: '${e.name} Mock Pass',
      sub: '${e.sub} · ${e.meta}',
      price: _priceText(productFor(e), e.pass),
      mrp: c?.mrp,
      catPrice: c?.price,
      points: [
        _mockLine(e),
        if ((_live[e.id] ?? '').isNotEmpty) _live[e.id]!,
        'Subject-wise mocks (sections of the same mocks)',
        'Detailed solutions, all-India rank and section analysis',
        'Up to $paidLimit tests a day · valid ${(c?.days ?? 365) >= 365 ? '1 year' : '${c!.days} days'}',
        if (c != null && c.blurb.isNotEmpty) c.blurb,
      ],
      onBuy: _paid ? null : () => Billing.I.buy(productFor(e), e.pass, via: 'Plans tab'),
    );
  }

  Widget _free() => _card(
        c1: const Color(0xFF64748B),
        leading: '🎁',
        title: 'Free',
        sub: 'No payment needed',
        price: '₹0',
        points: [
          'Free mocks of every exam, full and subject-wise (${exams.map((e) => '${e.name.replaceFirst('SSC ', '').replaceFirst('RRB ', '')} ${e.free}').join(', ')})',
          'All previous year papers (PYQs) and chapter-wise PYQs',
          'Chapter tests and current affairs',
          'Up to $freeLimit tests a day',
        ],
      );

  Widget _compare() {
    Widget row(String a, String b, String c, {bool head = false}) {
      final st = TextStyle(fontSize: 12.5, fontWeight: head ? FontWeight.w900 : FontWeight.w600, color: fgc(head ? softInk : softMuted));
      return Padding(
        padding: const EdgeInsets.symmetric(vertical: 5),
        child: Row(children: [
          Expanded(flex: 5, child: Text(a, style: st.copyWith(color: softInk))),
          Expanded(flex: 2, child: Text(b, textAlign: TextAlign.center, style: st)),
          Expanded(flex: 2, child: Text(c, textAlign: TextAlign.center, style: st.copyWith(color: head ? softInk : const Color(0xFF16A34A)))),
        ]),
      );
    }

    return Container(
      margin: const EdgeInsets.only(bottom: 4),
      padding: const EdgeInsets.fromLTRB(14, 10, 14, 10),
      decoration: softCard(radius: 20),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Text('Free vs Pass', style: baloo(17)),
        const SizedBox(height: 4),
        row('', 'Free', 'Pass', head: true),
        const Divider(height: 8),
        row('Full-length mocks', 'First few', 'All'),
        row('Subject-wise mocks', 'First few', 'All'),
        row('PYQs & chapter tests', '✓', '✓'),
        row('Current affairs', '✓', '✓'),
        row('Tests per day', '$freeLimit', '$paidLimit'),
        row('Solutions & all-India rank', '✓', '✓'),
      ]),
    );
  }
}
