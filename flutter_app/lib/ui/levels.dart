// TSSC-LEVELS-V1 (2026-12-10): the year band and the Selection Level / Topper Level tabs of the mock lists,
// with "x of y live", the mocks coming next and the short notes of a year whose section tests are the full
// mocks split into sections. Everything is driven by catalog.json ("mockYears", "mockLevels").
import 'package:flutter/material.dart';
import 'dark.dart';
import 'soft.dart';

const _navy = Color(0xFF1E1B4B);
const selColor = Color(0xFFC2410C);
const topColor = Color(0xFF5B21B6);

/// The year of the series as a dark band; "Change year" opens the list of years.
class YearBand extends StatelessWidget {
  final String year;
  final List<(String, String)> years; // year, line under it ("Selection 60 of 60 live · Topper 8 of 40 live")
  final void Function(String) onPick;
  const YearBand({super.key, required this.year, required this.years, required this.onPick});

  void _open(BuildContext context) {
    showModalBottomSheet<void>(
      context: context,
      backgroundColor: bgc(Colors.white),
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(22))),
      builder: (c) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(14, 14, 14, 12),
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            Padding(padding: const EdgeInsets.fromLTRB(6, 0, 6, 8), child: Text('Choose the mock series', style: baloo(19))),
            for (final y in years)
              Padding(
                padding: const EdgeInsets.only(bottom: 6),
                child: Material(
                  color: bgc(y.$1 == year ? const Color(0xFFEEF2FF) : Colors.white),
                  borderRadius: BorderRadius.circular(14),
                  child: InkWell(
                    borderRadius: BorderRadius.circular(14),
                    onTap: () {
                      Navigator.pop(c);
                      if (y.$1 != year) onPick(y.$1);
                    },
                    child: Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
                      child: Row(children: [
                        Expanded(
                          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                            Text(y.$1, style: baloo(18)),
                            if (y.$2.isNotEmpty) Text(y.$2, style: TextStyle(fontSize: 13, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                          ]),
                        ),
                        if (y.$1 == year) const Icon(Icons.check_circle_rounded, color: Color(0xFF059669)),
                      ]),
                    ),
                  ),
                ),
              ),
          ]),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final many = years.length > 1;
    return Padding(
      padding: const EdgeInsets.only(bottom: 10),
      child: Material(
        color: Colors.transparent,
        child: Ink(
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(16),
            gradient: const LinearGradient(colors: [Color(0xFF312E81), _navy], begin: Alignment.topLeft, end: Alignment.bottomRight),
            boxShadow: [BoxShadow(color: _navy.withValues(alpha: .25), blurRadius: 12, offset: const Offset(0, 5))],
          ),
          child: InkWell(
            borderRadius: BorderRadius.circular(16),
            onTap: many ? () => _open(context) : null,
            child: Padding(
              padding: const EdgeInsets.fromLTRB(16, 9, 10, 9),
              child: Row(children: [
                Expanded(
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    const Text('MOCK SERIES', style: TextStyle(fontSize: 11, letterSpacing: 1, color: Color(0xFFC7D2FE), fontWeight: FontWeight.w700)),
                    Text(year, style: baloo(21, color: Colors.white)),
                  ]),
                ),
                if (many)
                  Container(
                    padding: const EdgeInsets.fromLTRB(13, 8, 8, 8),
                    decoration: BoxDecoration(color: const Color(0xFF4338CA), borderRadius: BorderRadius.circular(999)),
                    child: const Row(mainAxisSize: MainAxisSize.min, children: [
                      Text('Change year', style: TextStyle(fontSize: 13.5, color: Colors.white, fontWeight: FontWeight.w800)),
                      Icon(Icons.keyboard_arrow_down_rounded, color: Colors.white, size: 20),
                    ]),
                  ),
              ]),
            ),
          ),
        ),
      ),
    );
  }
}

/// Selection Level | Topper Level. [topLocked]: the Topper tab is shown but cannot be opened (section tests of a
/// year whose Topper Level mocks are full papers only); a tap calls [onLocked].
class LevelTabs extends StatelessWidget {
  final bool topper;
  final String selSub, topSub;
  final bool topLocked;
  final bool topNew; // blinking NEW star on the Topper tab
  final void Function(bool topper) onPick;
  final VoidCallback? onLocked;
  const LevelTabs({super.key, required this.topper, required this.selSub, required this.topSub, required this.onPick, this.topLocked = false, this.topNew = false, this.onLocked});

  Widget _tab(String name, String sub, bool on, Color col, bool locked, VoidCallback onTap, {bool isNew = false}) => Expanded(
        child: Material(
          color: Colors.transparent,
          child: Ink(
            decoration: BoxDecoration(
              borderRadius: BorderRadius.circular(16),
              color: on ? null : bgc(locked ? const Color(0xFFECEEF3) : Colors.white),
              gradient: on ? LinearGradient(colors: [Color.lerp(col, Colors.white, .18)!, col], begin: Alignment.topCenter, end: Alignment.bottomCenter) : null,
              border: on ? null : Border.all(color: lnc(const Color(0xFFD1D5DB)), width: 1.5),
              boxShadow: on ? [BoxShadow(color: col.withValues(alpha: .30), blurRadius: 12, offset: const Offset(0, 5))] : null,
            ),
            child: InkWell(
              borderRadius: BorderRadius.circular(16),
              onTap: onTap,
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 9),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisAlignment: MainAxisAlignment.center, children: [
                  FittedBox(
                    fit: BoxFit.scaleDown,
                    alignment: Alignment.centerLeft,
                    child: Row(mainAxisSize: MainAxisSize.min, children: [
                      Text(name, maxLines: 1, style: baloo(16.5, color: on ? Colors.white : (locked ? const Color(0xFF4B5563) : _navy))),
                      if (isNew) ...[const SizedBox(width: 6), const BlinkNew()],
                    ]),
                  ),
                  const SizedBox(height: 1),
                  if (locked)
                    FittedBox(
                      fit: BoxFit.scaleDown,
                      alignment: Alignment.centerLeft,
                      child: Row(mainAxisSize: MainAxisSize.min, children: [
                        Icon(Icons.lock_outline_rounded, size: 13, color: fgc(const Color(0xFF4B5563))),
                        const SizedBox(width: 3),
                        Text(sub, maxLines: 1, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(const Color(0xFF4B5563)))),
                      ]),
                    )
                  else
                    // up to two lines ("Full + Sectional (same papers)")
                    Text(sub, maxLines: 2, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 12.5, height: 1.25, fontWeight: FontWeight.w700, color: on ? Colors.white : fgc(const Color(0xFF4B5563)))),
                ]),
              ),
            ),
          ),
        ),
      );

  @override
  Widget build(BuildContext context) => Padding(
        padding: const EdgeInsets.only(bottom: 10),
        child: IntrinsicHeight(
          child: Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            _tab('Selection Level', selSub, !topper, selColor, false, () => onPick(false)),
            const SizedBox(width: 10),
            _tab('Topper Level', topSub, topper, topColor, topLocked, () => topLocked ? onLocked?.call() : onPick(true), isNew: topNew),
          ]),
        ),
      );
}

/// TSSC-LEVELS-V3: a small amber "★ NEW" that blinks.
class BlinkNew extends StatefulWidget {
  const BlinkNew({super.key});
  @override
  State<BlinkNew> createState() => _BlinkNewState();
}

class _BlinkNewState extends State<BlinkNew> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(vsync: this, duration: const Duration(milliseconds: 1100))..repeat(reverse: true);

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => FadeTransition(
        opacity: Tween(begin: 1.0, end: .35).animate(_c),
        child: Container(
          padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
          decoration: BoxDecoration(color: const Color(0xFFF59E0B), borderRadius: BorderRadius.circular(999)),
          child: const Text('★ NEW', style: TextStyle(fontSize: 10.5, fontWeight: FontWeight.w900, color: _navy, letterSpacing: .3)),
        ),
      );
}

/// "8 of 40 live" with a bar, and what comes next on the right.
class LiveStatus extends StatelessWidget {
  final int live, total;
  final String right;
  final Color accent;
  const LiveStatus({super.key, required this.live, required this.total, required this.right, required this.accent});

  @override
  Widget build(BuildContext context) => Padding(
        padding: const EdgeInsets.fromLTRB(2, 0, 2, 10),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(crossAxisAlignment: CrossAxisAlignment.end, children: [
            Text('$live of $total live', style: baloo(17)),
            const SizedBox(width: 8),
            Expanded(child: Text(right, textAlign: TextAlign.right, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 13, color: fgc(softMuted), fontWeight: FontWeight.w700))),
          ]),
          const SizedBox(height: 5),
          ClipRRect(
            borderRadius: BorderRadius.circular(8),
            child: SizedBox(
              height: 6,
              child: Stack(children: [
                Container(color: bgc(const Color(0xFFDDE1F0))),
                FractionallySizedBox(widthFactor: total <= 0 ? 0 : (live / total).clamp(0.0, 1.0), child: Container(color: accent)),
              ]),
            ),
          ),
        ]),
      );
}

/// A calm blue note: bold lead, then the rest.
class LevelNote extends StatelessWidget {
  final String lead, text;
  const LevelNote(this.lead, this.text, {super.key});

  @override
  Widget build(BuildContext context) => Container(
        margin: const EdgeInsets.only(bottom: 12),
        padding: const EdgeInsets.fromLTRB(11, 9, 12, 9),
        decoration: BoxDecoration(color: bgc(const Color(0xFFE8ECFF)), borderRadius: BorderRadius.circular(14), border: Border.all(color: lnc(const Color(0xFFC7D2FE)))),
        child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Icon(Icons.info_outline_rounded, size: 18, color: fgc(const Color(0xFF312E81))),
          const SizedBox(width: 8),
          Expanded(
            child: Text.rich(
              TextSpan(children: [TextSpan(text: '$lead ', style: const TextStyle(fontWeight: FontWeight.w900)), TextSpan(text: text)]),
              style: TextStyle(fontSize: 13.5, height: 1.35, color: fgc(const Color(0xFF312E81)), fontWeight: FontWeight.w600),
            ),
          ),
        ]),
      );
}

/// A mock that is not live yet: dashed card with "Live on 15 Dec".
class SoonRow extends StatelessWidget {
  final String title, sub, on;
  const SoonRow({super.key, required this.title, required this.sub, required this.on});

  @override
  Widget build(BuildContext context) => Padding(
        padding: const EdgeInsets.only(bottom: 12),
        child: CustomPaint(
          painter: _Dashed(lnc(const Color(0xFFA5B4FC))),
          child: Padding(
            padding: const EdgeInsets.fromLTRB(16, 12, 12, 12),
            child: Row(children: [
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(title, style: baloo(17, color: const Color(0xFF3F3D6B))),
                  if (sub.isNotEmpty) Text(sub, style: TextStyle(fontSize: 13, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                ]),
              ),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 11, vertical: 8),
                decoration: BoxDecoration(color: bgc(const Color(0xFFE0E7FF)), borderRadius: BorderRadius.circular(11)),
                child: Text('Live on $on', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF312E81)))),
              ),
            ]),
          ),
        ),
      );
}

/// TSSC-COMING-V1: "42 live" and "18 coming" as two small pills with the first day beside them (Home cards).
/// [left] < 0 = no plan is known: only the live pill.
class ComingChips extends StatelessWidget {
  final int live, left;
  final String by;
  final String unit; // '' or "mocks"
  const ComingChips({super.key, required this.live, required this.left, this.by = '', this.unit = ''});

  Widget _pill(String t, Color bg, Color fg, IconData ic) => Container(
        padding: const EdgeInsets.fromLTRB(7, 4, 10, 4),
        decoration: BoxDecoration(color: bgc(bg), borderRadius: BorderRadius.circular(999)),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          Icon(ic, size: 14, color: fgc(fg)),
          const SizedBox(width: 4),
          Text(t, style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w800, color: fgc(fg))),
        ]),
      );

  @override
  Widget build(BuildContext context) {
    final u = unit.isEmpty ? '' : ' $unit';
    return Wrap(spacing: 6, runSpacing: 5, crossAxisAlignment: WrapCrossAlignment.center, children: [
      _pill('$live$u live', const Color(0xFFDCFCE7), const Color(0xFF166534), Icons.check_circle_rounded),
      if (left > 0) _pill('$left coming', const Color(0xFFFFEDD5), const Color(0xFF9A3412), Icons.schedule_rounded),
      if (left == 0 && live > 0) _pill('All live', const Color(0xFFE0E7FF), const Color(0xFF312E81), Icons.done_all_rounded),
      if (left > 0 && by.isNotEmpty) Text('Next by $by', style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(softMuted))),
    ]);
  }
}

/// TSSC-COMING-V1: the box at the end of a list: "18 more mocks coming", the batches with their days, and
/// "42 of 60 live". Nothing when the list has no plan; one quiet line when everything is live.
class ComingBox extends StatelessWidget {
  final int live, total;
  final List<(String, String)> batches; // what, by
  final String noun; // "mocks", "tests"
  final String foot; // own last line ('' = "42 of 60 live")
  const ComingBox({super.key, required this.live, required this.total, required this.batches, this.noun = 'mocks', this.foot = ''});

  @override
  Widget build(BuildContext context) {
    if (total <= 0) return const SizedBox();
    final left = total - live;
    if (left <= 0) {
      return Padding(
        padding: const EdgeInsets.fromLTRB(4, 2, 4, 12),
        child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
          Icon(Icons.done_all_rounded, size: 16, color: fgc(const Color(0xFF166534))),
          const SizedBox(width: 6),
          Flexible(child: Text('All $total $noun are live', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: fgc(softMuted)))),
        ]),
      );
    }
    return Padding(
      padding: const EdgeInsets.only(bottom: 12, top: 2),
      child: CustomPaint(
        painter: _Dashed(lnc(const Color(0xFFFDBA74))),
        child: Padding(
          padding: const EdgeInsets.fromLTRB(16, 12, 14, 12),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Row(children: [
              Icon(Icons.event_available_rounded, size: 20, color: fgc(const Color(0xFF9A3412))),
              const SizedBox(width: 8),
              Expanded(child: Text('$left more $noun coming', style: baloo(17, color: const Color(0xFF7C2D12)))),
            ]),
            for (final b in batches)
              Padding(
                padding: const EdgeInsets.only(top: 6),
                child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Expanded(child: Text(b.$1, style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w700, color: fgc(const Color(0xFF4A4A4A))))),
                  const SizedBox(width: 10),
                  Text(b.$2.isEmpty ? 'Coming soon' : 'by ${b.$2}', style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF312E81)))),
                ]),
              ),
            const SizedBox(height: 8),
            Text(foot.isNotEmpty ? foot : '$live of $total live', style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700, color: fgc(softMuted))),
          ]),
        ),
      ),
    );
  }
}

class _Dashed extends CustomPainter {
  final Color color;
  const _Dashed(this.color);

  @override
  void paint(Canvas canvas, Size size) {
    final p = Paint()
      ..color = color
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.5;
    final path = Path()..addRRect(RRect.fromRectAndRadius(Offset.zero & size, const Radius.circular(18)));
    for (final m in path.computeMetrics()) {
      for (var d = 0.0; d < m.length; d += 10) {
        canvas.drawPath(m.extractPath(d, d + 6 > m.length ? m.length : d + 6), p);
      }
    }
  }

  @override
  bool shouldRepaint(_Dashed old) => old.color != color;
}
