// Turns question, option and solution text into widgets, following the website's
// formatQText / renderContent: [IMG]…[/IMG] figures, [BR] line breaks, **bold**,
// *italic*, pipe tables, and LaTeX between \( \) or \[ \].
import 'package:flutter/material.dart';
import '../ui/dark.dart';
import 'package:flutter_math_fork/flutter_math.dart';
import 'package:flutter_widget_from_html_core/flutter_widget_from_html_core.dart';

/// imgbb figures load through the same image CDN the website uses.
String figureUrl(String u) {
  if (RegExp(r'^https?://(i\.)?ibb\.co/', caseSensitive: false).hasMatch(u)) {
    return 'https://wsrv.nl/?url=${Uri.encodeComponent(u.replaceFirst(RegExp(r'^https?://', caseSensitive: false), ''))}&w=1000&we';
  }
  return u;
}

String stripFigRef(String t) =>
    RegExp(r'^\s*\(\s*(?:figure|आकृति|चित्र)\s*[1-4]\s*\)\s*$', caseSensitive: false).hasMatch(t) ? '' : t;

String _esc(String s) => s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');

/// LaTeX pieces become <tex> elements (rendered by flutter_math_fork).
String _texify(String s) {
  s = s.replaceAllMapped(RegExp(r'\\\[(.+?)\\\]', dotAll: true), (m) => '<tex data-d="1">${_esc(m[1]!)}</tex>');
  // TSSC-TEXDOT-V1: a full stop or comma written right after a formula stays with it (it used to drop alone to the next line)
  s = s.replaceAllMapped(RegExp(r'\\\(((?:(?!\\\)).)+?)\\\)\s*([.,])(?=\s|<|$)', dotAll: true), (m) => '<tex>${_esc(m[1]!)}${m[2]}</tex>');
  s = s.replaceAllMapped(RegExp(r'\\\((.+?)\\\)', dotAll: true), (m) => '<tex>${_esc(m[1]!)}</tex>');
  return s;
}

String _brBold(String text) {
  var s = text.split('[BR]').join('<br>');
  s = s.replaceAllMapped(RegExp(r'\*\*(.+?)\*\*'), (m) => '<b>${m[1]}</b>');
  s = s.replaceAllMapped(RegExp(r'(^|[^*])\*([^*\n]+?)\*(?!\*)'), (m) => '${m[1]}<i>${m[2]}</i>');
  return s;
}

String _resolveImg(String t) => t.replaceAllMapped(RegExp(r'\[IMG\](.*?)\[/IMG\]'), (m) => '<img src="${figureUrl(m[1]!.trim())}">');

List<String> _lines(String raw) => raw.split(RegExp(r'\[BR\]|<br\s*/?>|\n', caseSensitive: false)).map((s) => s.trim()).toList();

bool _isPipeRow(String s) => '|'.allMatches(s).length >= 2;

String? _table(List<String> parts) {
  final rows = <String>[], caption = <String>[], after = <String>[];
  var inTable = false, past = false;
  for (final seg in parts) {
    if (seg.isEmpty) {
      if (inTable) {
        past = true;
        inTable = false;
      }
      continue;
    }
    if (_isPipeRow(seg)) {
      if (RegExp(r'^\|[\s\-|:]+\|$').hasMatch(seg)) continue;
      inTable = true;
      past = false;
      rows.add(seg);
    } else if (past || (rows.isNotEmpty && !inTable)) {
      after.add(seg);
    } else {
      caption.add(seg);
    }
  }
  if (rows.isEmpty) return null;
  List<String> cells(String r) => r.split('|').map((c) => c.trim()).where((c) => c.isNotEmpty).toList();
  final b = StringBuffer();
  if (caption.isNotEmpty) b.write('<p>${caption.join(' ')}</p>');
  b.write('<table border="1" cellpadding="6"><tr>');
  for (final h in cells(rows.first)) {
    b.write('<th>$h</th>');
  }
  b.write('</tr>');
  for (final r in rows.skip(1)) {
    b.write('<tr>');
    for (final c in cells(r)) {
      b.write('<td>$c</td>');
    }
    b.write('</tr>');
  }
  b.write('</table>');
  if (after.isNotEmpty) b.write('<p>${after.join('<br>')}</p>');
  return b.toString();
}

// TSSC-PARTLABEL-V1: spot-the-error part labels "(1)/ word" are shown as "(1) word" (same as the website).
final RegExp _partLbl = RegExp(r'\(([A-Ea-e1-9]|[ivIV]{1,4})\)\s*/(?=\s+[A-Za-z]|[A-Za-z]{2})\s*');
String _labels(String s) => s.replaceAllMapped(_partLbl, (m) => '(${m[1]}) ');

/// Question text → HTML (website: formatQText).
String questionHtml(String raw) {
  raw = _labels(raw);
  raw = raw.replaceFirst(RegExp(r'^\s*\[FIGURE-BASED\]\s*', caseSensitive: false), '');
  if (raw.isEmpty) return '';
  raw = _resolveImg(raw);
  String out;
  if (raw.contains('||')) {
    final halves = raw.split('||');
    final instr = halves.first.trim();
    final body = halves.skip(1).join('').trim();
    final t = _lines(body).any(_isPipeRow) ? _table(_lines(body)) : null;
    out = '<p><i>${_brBold(instr)}</i></p>${t ?? '<p>${_brBold(body)}</p>'}';
  } else {
    final t = _lines(raw).any(_isPipeRow) ? _table(_lines(raw)) : null;
    out = t ?? _brBold(raw);
  }
  return _texify(out);
}

/// Option and solution text → HTML (website: [BR] handling + renderContent).
String contentHtml(String raw) {
  if (raw.isEmpty) return '';
  raw = _labels(raw);
  var s = _resolveImg(raw.split('[BR]').join('<br>'));
  final hasTags = RegExp(r'<[a-z]', caseSensitive: false).hasMatch(s);
  if (!hasTags) s = s.replaceAll('\n', '<br>');
  s = s.replaceAllMapped(RegExp(r'\*\*(.+?)\*\*'), (m) => '<b>${m[1]}</b>');
  return _texify(s);
}

// TSSC-SHORTTRICK-V1: the "Short trick" part of a solution is shown in its own box,
// one line per step, each line starting with an arrow (same as tssc-shorttrick.js on the website).
final RegExp _stRe = RegExp(
  r'<div[^>]*>\s*<(?:strong|b)[^>]*>\s*(short\s*trick|शॉर्ट\s*ट्रिक|शार्ट\s*ट्रिक)\s*[:：]?\s*</(?:strong|b)>\s*</div>\s*<div[^>]*>(.*?)</div>',
  caseSensitive: false,
  dotAll: true,
);
final RegExp _stAbbr = RegExp(r'(?:\b(?:Rs|No|Nos|approx|vs|etc|i\.e|e\.g|viz|cm|km|kg|hr|hrs|min|sec|sq|cu|p\.a|a\.m|p\.m|St|Dr|Mr)|\b[A-Za-z])\.$');

/// Splits text at sentence ends. Formulas (\( … \), \[ … \]) and HTML tags are never split.
List<String> _stSentences(String s) {
  final out = <String>[];
  var buf = '';
  final keep = RegExp(r'\\\(.*?\\\)|\\\[.*?\\\]|<[^>]+>', dotAll: true);
  final end = RegExp(r'([.!?।])\s+');
  final lower = RegExp(r'[a-z]');
  void plain(String t) {
    var last = 0;
    for (final m in end.allMatches(t)) {
      final next = m.end < t.length ? t[m.end] : '';
      final whole = buf + t.substring(last, m.start + 1);
      if (lower.hasMatch(next) || (m[1] == '.' && _stAbbr.hasMatch(whole))) continue;
      out.add(whole);
      buf = '';
      last = m.end;
    }
    buf += t.substring(last);
  }

  var pos = 0;
  for (final m in keep.allMatches(s)) {
    if (m.start > pos) plain(s.substring(pos, m.start));
    buf += m[0]!;
    pos = m.end;
  }
  if (pos < s.length) plain(s.substring(pos));
  out.add(buf);
  return out.map((e) => e.trim()).where((e) => e.replaceAll(RegExp(r'<[^>]+>'), '').trim().isNotEmpty).toList();
}

/// Solution text. A "Short trick" block inside it becomes a box with arrow lines; the rest is unchanged.
class SolutionBody extends StatelessWidget {
  final String raw;
  final double size;
  const SolutionBody(this.raw, {super.key, this.size = 14.5});

  @override
  Widget build(BuildContext context) {
    final m = _stRe.firstMatch(raw);
    if (m == null) return Rich(contentHtml(raw), size: size);
    final body = (m[2] ?? '')
        .replaceFirst(RegExp(r'^\s*<span[^>]*>\s*(?:&mdash;|—|–|-)\s*</span>\s*'), '')
        .replaceFirst(RegExp(r'^\s*(?:&mdash;|—|–)\s*'), '');
    final rows = _stSentences(body);
    if (rows.isEmpty) return Rich(contentHtml(raw), size: size);
    final before = raw.substring(0, m.start), after = raw.substring(m.end);
    const amber = Color(0xFF92400E);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      if (before.trim().isNotEmpty) Rich(contentHtml(before), size: size),
      Container(
        width: double.infinity,
        margin: const EdgeInsets.only(top: 2, bottom: 8),
        clipBehavior: Clip.antiAlias,
        decoration: BoxDecoration(
          color: bgc(const Color(0xFFFFFBEB)),
          borderRadius: BorderRadius.circular(12),
          border: Border.all(color: const Color(0xFFFCD34D)),
        ),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Container(
            width: double.infinity,
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
            decoration: BoxDecoration(gradient: LinearGradient(colors: [bgc(const Color(0xFFFDE68A)), bgc(const Color(0xFFFEF3C7))])),
            child: Row(children: [
              Icon(Icons.bolt, size: 16, color: fgc(amber)),
              const SizedBox(width: 5),
              Text((m[1] ?? 'Short trick').trim().toUpperCase(),
                  style: TextStyle(fontSize: 12.5, fontWeight: FontWeight.w800, color: fgc(amber), letterSpacing: 0.7)),
            ]),
          ),
          Padding(
            padding: const EdgeInsets.fromLTRB(12, 6, 12, 7),
            child: Column(children: [
              for (var i = 0; i < rows.length; i++)
                Container(
                  padding: const EdgeInsets.symmetric(vertical: 5),
                  decoration: i == 0 ? null : BoxDecoration(border: Border(top: BorderSide(color: lnc(const Color(0xFFFDE68A))))),
                  child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Container(
                      width: 20,
                      height: 20,
                      margin: const EdgeInsets.only(top: 1),
                      decoration: const BoxDecoration(color: Color(0xFFF59E0B), shape: BoxShape.circle),
                      child: const Icon(Icons.arrow_forward, size: 13, color: Colors.white),
                    ),
                    const SizedBox(width: 9),
                    Expanded(
                      child: i == rows.length - 1
                          ? Rich(contentHtml(rows[i]), size: size, color: amber, weight: FontWeight.w700)
                          : Rich(contentHtml(rows[i]), size: size),
                    ),
                  ]),
                ),
            ]),
          ),
        ]),
      ),
      if (after.trim().isNotEmpty) Rich(contentHtml(after), size: size),
    ]);
  }
}

class Rich extends StatelessWidget {
  final String html;
  final double size;
  final Color color;
  final FontWeight weight;
  final double height; // line height (TSSC-COMPACT-V1: the Classic test screen uses a tighter one)
  const Rich(this.html, {super.key, this.size = 16, this.color = const Color(0xFF1E293B), this.weight = FontWeight.w500, this.height = 1.45});

  @override
  Widget build(BuildContext context) {
    return HtmlWidget(
      darkHtml(html), // TSSC-DARK-V4: colours written inside a question / solution follow dark mode
      textStyle: TextStyle(fontSize: size, color: fgc(color), height: height, fontWeight: weight),
      customStylesBuilder: (e) {
        if (e.localName == 'th') return {'background-color': AppTheme.dark ? '#232A40' : '#F1F5F9', 'font-weight': 'bold'};
        if (e.localName == 'table') return {'border-collapse': 'collapse'};
        if (e.localName == 'a' && AppTheme.dark) return {'color': '#93C5FD'};
        if (e.localName == 'mark' && AppTheme.dark) return {'background-color': '#5C4A12', 'color': '#FDE68A'};
        return null;
      },
      customWidgetBuilder: (e) {
        if (e.localName == 'tex') {
          final display = e.attributes['data-d'] == '1';
          final w = Math.tex(
            e.text,
            mathStyle: display ? MathStyle.display : MathStyle.text,
            textStyle: TextStyle(fontSize: size, color: fgc(color)),
            onErrorFallback: (err) => Text(e.text, style: TextStyle(fontSize: size, color: fgc(color))),
          );
          // TSSC-FITMATH-V1: a wide formula shrinks to fit the screen width instead of running off
          // the right edge (website: fitMath).
          final fit = _FitMath(child: w);
          return display ? Center(child: Padding(padding: const EdgeInsets.symmetric(vertical: 4), child: fit)) : InlineCustomWidget(child: fit);
        }
        if (e.localName == 'img') {
          final src = e.attributes['src'] ?? '';
          if (src.isEmpty) return null;
          return Figure(src);
        }
        return null;
      },
    );
  }
}

/// Scales a formula down so it never overflows the line (it is never enlarged).
class _FitMath extends StatelessWidget {
  final Widget child;
  const _FitMath({required this.child});

  @override
  Widget build(BuildContext context) => FittedBox(fit: BoxFit.scaleDown, alignment: Alignment.centerLeft, child: child);
}

/// A figure that shows a loader, and a "Tap to retry" box if it fails.
class Figure extends StatefulWidget {
  final String url;
  final double maxHeight;
  final bool tapZoom;
  const Figure(this.url, {super.key, this.maxHeight = 320, this.tapZoom = true});

  @override
  State<Figure> createState() => _FigureState();
}

void openFigure(BuildContext context, String url) {
  Navigator.of(context).push(PageRouteBuilder(
    opaque: false,
    barrierColor: Colors.black,
    pageBuilder: (c, _, __) => _FigureViewer(figureUrl(url)),
  ));
}

class _FigureViewer extends StatelessWidget {
  final String src;
  const _FigureViewer(this.src);
  @override
  Widget build(BuildContext context) => Scaffold(
        backgroundColor: Colors.black,
        body: SafeArea(
          child: Stack(children: [
            Positioned.fill(
              child: InteractiveViewer(
                minScale: 1,
                maxScale: 6,
                child: Center(
                  child: Container(
                    color: bgc(Colors.white),
                    child: Image.network(src, fit: BoxFit.contain, width: double.infinity),
                  ),
                ),
              ),
            ),
            Positioned(
              top: 8,
              right: 8,
              child: IconButton.filled(
                style: IconButton.styleFrom(backgroundColor: bgc(Colors.white24)),
                onPressed: () => Navigator.of(context).pop(),
                icon: const Icon(Icons.close, color: Colors.white),
              ),
            ),
            Positioned(
              bottom: 12,
              left: 0,
              right: 0,
              child: Text('Pinch to zoom', textAlign: TextAlign.center, style: TextStyle(color: fgc(Colors.white70), fontSize: 12)),
            ),
          ]),
        ),
      );
}

class _FigureState extends State<Figure> {
  int _try = 0;

  Widget _loader() => Container(
        height: 90,
        alignment: Alignment.center,
        decoration: BoxDecoration(color: bgc(const Color(0xFFF8FAFC)), borderRadius: BorderRadius.circular(10)),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          SizedBox(width: 20, height: 20, child: CircularProgressIndicator(strokeWidth: 2.5)),
          SizedBox(width: 10),
          Text('Loading figure…', style: TextStyle(color: fgc(const Color(0xFF64748B)), fontSize: 13)),
        ]),
      );

  @override
  Widget build(BuildContext context) {
    final u = figureUrl(widget.url);
    final src = _try == 0 ? u : '$u${u.contains('?') ? '&' : '?'}_r=$_try';
    bool ok = false;
    final img = Image.network(
      src,
      key: ValueKey(src),
      fit: BoxFit.contain,
      frameBuilder: (c, child, frame, sync) {
        if (sync || frame != null) {
          ok = true;
          return child;
        }
        return _loader();
      },
      loadingBuilder: (c, child, p) => p == null ? child : _loader(),
      errorBuilder: (c, e, s) => InkWell(
        onTap: () => setState(() => _try++),
        child: Container(
          height: 64,
          alignment: Alignment.center,
          decoration: BoxDecoration(color: bgc(const Color(0xFFF1F5F9)), borderRadius: BorderRadius.circular(10)),
          child: Text('Figure could not load · Tap to retry', style: TextStyle(color: fgc(const Color(0xFF475569)), fontSize: 13)),
        ),
      ),
    );
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6),
      child: ConstrainedBox(
        constraints: BoxConstraints(maxHeight: widget.maxHeight),
        child: Stack(alignment: Alignment.center, children: [
          GestureDetector(
            onTap: widget.tapZoom ? () { if (ok) openFigure(context, widget.url); } : null,
            // TSSC-DARK-V1: figures are drawn for a white page, so in dark mode they sit on a white card
            child: AppTheme.dark
                ? Container(padding: const EdgeInsets.all(6), decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(10)), child: img)
                : img,
          ),
          Positioned(
            right: 0,
            top: 0,
            child: GestureDetector(
              onTap: () => openFigure(context, widget.url),
              child: Container(
                padding: const EdgeInsets.all(4),
                decoration: BoxDecoration(color: const Color(0xCCFFFFFF), borderRadius: BorderRadius.circular(8), border: Border.all(color: const Color(0xFFE2E8F0))),
                child: const Icon(Icons.zoom_out_map, size: 16, color: Color(0xFF475569)), // on the figure's white card, so it stays dark
              ),
            ),
          ),
        ]),
      ),
    );
  }
}
