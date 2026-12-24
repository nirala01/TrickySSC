// TSSC-NOTEPARTS-V1 (2026-12-24): the parts of a notes file, drawn the same way in Current Affairs, Study Notes and
// the notes of a Home card. The file decides the layout, so notes can be reorganised with no app update:
//
//   {"open": "last",
//    "parts": [{"title": "What's in news", "html": "...", "tab": "December 2026", "label": "NEWS", "color": "#0E7490"},
//              {"title": "Facts to remember", "html": "...", "tab": "December 2026", "label": "REMEMBER", "color": "#B45309"}]}
//
//   tab    parts with the same "tab" stand under one tab (a month, a unit). Two or more tabs = a row of tabs at the top;
//          a part with no "tab" shows under every tab. No part has a tab = one plain list, as before.
//   open   "last" opens the last tab first (the newest month); left out = the first tab.
//   label  a small tag above the part's title.   color = the part's side line and tag colour (#RRGGBB).
// An older app ignores these keys and shows every part one under another.

import 'package:flutter/material.dart';
import 'package:flutter_widget_from_html_core/flutter_widget_from_html_core.dart';

import 'dark.dart';
import 'soft_list.dart';

class NotePart {
  final String title, html, tab, label;
  final Color? color;
  const NotePart(this.title, this.html, {this.tab = '', this.label = '', this.color});
}

Color? _hexColor(dynamic v) {
  final s = '${v ?? ''}'.replaceAll('#', '').trim();
  if (!RegExp(r'^[0-9a-fA-F]{6}$').hasMatch(s)) return null;
  return Color(int.parse('FF$s', radix: 16));
}

List<NotePart> noteParts(Map? j) => [
      for (final x in (j?['parts'] as List? ?? const []))
        if (x is Map && '${x['html'] ?? ''}'.isNotEmpty)
          NotePart('${x['title'] ?? ''}', '${x['html']}', tab: '${x['tab'] ?? ''}'.trim(), label: '${x['label'] ?? ''}'.trim(), color: _hexColor(x['color'])),
    ];

bool notesOpenLast(Map? j) => '${j?['open'] ?? ''}' == 'last';

class NotePartsView extends StatefulWidget {
  final List<NotePart> parts;
  final Color accent, ink;
  final bool openLast;
  final Map<String, String>? Function(dynamic) styles;
  const NotePartsView({super.key, required this.parts, required this.accent, required this.ink, required this.styles, this.openLast = false});

  @override
  State<NotePartsView> createState() => _NotePartsViewState();
}

class _NotePartsViewState extends State<NotePartsView> {
  String _tab = '';

  @override
  Widget build(BuildContext context) {
    final tabs = <String>[];
    for (final p in widget.parts) {
      if (p.tab.isNotEmpty && !tabs.contains(p.tab)) tabs.add(p.tab);
    }
    final sel = tabs.isEmpty ? '' : (tabs.contains(_tab) ? _tab : (widget.openLast ? tabs.last : tabs.first));
    final shown = tabs.isEmpty ? widget.parts : [for (final p in widget.parts) if (p.tab.isEmpty || p.tab == sel) p];
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      if (tabs.length > 1)
        Padding(
          padding: const EdgeInsets.only(bottom: 10),
          child: SingleChildScrollView(
            scrollDirection: Axis.horizontal,
            child: Row(children: [for (final t in tabs) SoftChip(t, t == sel, widget.accent, () => setState(() => _tab = t))]),
          ),
        ),
      for (final p in shown)
        Container(
          margin: const EdgeInsets.only(bottom: 10),
          padding: const EdgeInsets.fromLTRB(14, 12, 14, 10),
          decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(16), border: Border(left: BorderSide(color: lnc(p.color ?? widget.accent), width: 4))),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            if (p.label.isNotEmpty)
              Container(
                margin: const EdgeInsets.only(bottom: 6),
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                decoration: BoxDecoration(color: (p.color ?? widget.accent).withValues(alpha: 0.14), borderRadius: BorderRadius.circular(999)),
                child: Text(p.label, style: TextStyle(fontSize: 11.5, fontWeight: FontWeight.w900, color: fgc(p.color ?? widget.accent))),
              ),
            if (p.title.isNotEmpty) ...[
              Text(p.title, style: TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: fgc(widget.ink), height: 1.25)),
              const SizedBox(height: 4),
            ],
            HtmlWidget(darkHtml(p.html), textStyle: TextStyle(fontSize: 15, height: 1.45, color: fgc(const Color(0xFF1E293B))), customStylesBuilder: widget.styles),
          ]),
        ),
    ]);
  }
}
