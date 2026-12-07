// TSSC-DARK-V1 (2026-12-07): dark mode for the app (a student asked for it, for less strain on the eyes).
// Me tab -> Dark mode: Off (default) / On / Same as phone, saved on the phone. TSSC-DARK-V3: the moon / sun
// button in the header of every screen (DarkToggle) switches it On / Off in one tap.
// The screens keep their light colours in the code; in dark mode the light backgrounds, dark text and pale
// borders are swapped for dark ones on the fly (bgc / fgc / lnc). Bright accents (saffron, green, red, the exam
// colours) and white text on coloured tiles stay as they are.
import 'package:flutter/material.dart';
import 'package:flutter/scheduler.dart';
import 'package:flutter/services.dart';
import 'package:shared_preferences/shared_preferences.dart';

/// Page background, card and raised-card colours in dark mode.
const dBg = Color(0xFF0E1322);
const dSurface = Color(0xFF1A2033);
const dRaised = Color(0xFF232A40);
const dLine = Color(0xFF2E3650);

class AppTheme {
  static const _key = 'tsscThemeMode';
  static final mode = ValueNotifier<ThemeMode>(ThemeMode.light); // TSSC-DARK-V2: Off unless the student turns it on
  static bool dark = false;

  static Future<void> init() async {
    try {
      final sp = await SharedPreferences.getInstance();
      final v = sp.getString(_key);
      mode.value = v == 'dark' ? ThemeMode.dark : (v == 'system' ? ThemeMode.system : ThemeMode.light);
    } catch (_) {}
    resolve();
  }

  /// Works out whether the app is dark now. True when that changed.
  static bool resolve() {
    final m = mode.value;
    final d = m == ThemeMode.dark || (m == ThemeMode.system && SchedulerBinding.instance.platformDispatcher.platformBrightness == Brightness.dark);
    final changed = d != dark;
    dark = d;
    SystemChrome.setSystemUIOverlayStyle(d ? SystemUiOverlayStyle.light : SystemUiOverlayStyle.dark);
    return changed;
  }

  static Future<void> set(ThemeMode m) async {
    mode.value = m;
    try {
      final sp = await SharedPreferences.getInstance();
      await sp.setString(_key, m == ThemeMode.dark ? 'dark' : (m == ThemeMode.light ? 'light' : 'system'));
    } catch (_) {}
  }

  /// Home header button: On <-> Off in one tap.
  static Future<void> toggle() => set(dark ? ThemeMode.light : ThemeMode.dark);

  static String label(ThemeMode m) => m == ThemeMode.dark ? 'On' : (m == ThemeMode.light ? 'Off' : 'Same as phone');

  /// The Me tab choice: Same as phone / On / Off.
  static Future<void> choose(BuildContext context) async {
    final picked = await showModalBottomSheet<ThemeMode>(
      context: context,
      showDragHandle: true,
      builder: (c) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(8, 0, 8, 12),
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            const Padding(
              padding: EdgeInsets.fromLTRB(16, 0, 16, 8),
              child: Text('Dark mode', style: TextStyle(fontSize: 20, fontWeight: FontWeight.w800)),
            ),
            for (final m in const [ThemeMode.light, ThemeMode.dark, ThemeMode.system])
              ListTile(
                leading: Icon(m == ThemeMode.dark ? Icons.dark_mode_rounded : (m == ThemeMode.light ? Icons.light_mode_rounded : Icons.brightness_auto_rounded)),
                title: Text(label(m), style: const TextStyle(fontWeight: FontWeight.w700)),
                subtitle: m == ThemeMode.system ? const Text('Dark when your phone is in dark mode') : null,
                trailing: mode.value == m ? const Icon(Icons.check_circle_rounded, color: Color(0xFF16A34A)) : null,
                onTap: () => Navigator.of(c).pop(m),
              ),
          ]),
        ),
      ),
    );
    if (picked != null) await set(picked);
  }
}

/// TSSC-DARK-V3: the moon / sun button in the header of every screen (dark mode On / Off in one tap).
class DarkToggle extends StatelessWidget {
  final Color? color;
  const DarkToggle({super.key, this.color});

  @override
  Widget build(BuildContext context) => IconButton(
        tooltip: AppTheme.dark ? 'Dark mode off' : 'Dark mode on',
        visualDensity: VisualDensity.compact,
        icon: Icon(AppTheme.dark ? Icons.light_mode_rounded : Icons.dark_mode_rounded, color: color),
        onPressed: AppTheme.toggle,
      );
}

final _bgCache = <int, Color>{}, _fgCache = <int, Color>{}, _lnCache = <int, Color>{};

/// A background colour: light backgrounds turn dark in dark mode.
T bgc<T extends Color?>(T c) {
  if (c == null || !AppTheme.dark) return c;
  final r = _bgCache.putIfAbsent(c.toARGB32(), () => _toBg(c));
  return r is T ? r as T : c;
}

/// A text / icon colour: dark text turns light in dark mode.
T fgc<T extends Color?>(T c) {
  if (c == null || !AppTheme.dark) return c;
  final r = _fgCache.putIfAbsent(c.toARGB32(), () => _toFg(c));
  return r is T ? r as T : c;
}

/// A border / divider colour: pale lines turn dark in dark mode.
T lnc<T extends Color?>(T c) {
  if (c == null || !AppTheme.dark) return c;
  final r = _lnCache.putIfAbsent(c.toARGB32(), () => _toLine(c));
  return r is T ? r as T : c;
}

Color _toBg(Color c) {
  if (c.a < 0.85) return c;
  final h = HSLColor.fromColor(c);
  if (h.lightness < 0.74) return c;
  switch (c.toARGB32() | 0xFF000000) {
    case 0xFFFFFFFF:
      return dSurface.withValues(alpha: c.a);
    case 0xFFEEF2FF:
    case 0xFFF0F9FF:
    case 0xFFF5F3FF:
      return dBg;
    case 0xFFF8FAFC:
    case 0xFFF1F5F9:
    case 0xFFF8FAFF:
      return dRaised;
  }
  final neutral = h.saturation < 0.12 || h.lightness > 0.985;
  final l = 0.13 + (1 - h.lightness) * 0.55;
  return HSLColor.fromAHSL(c.a, neutral ? 225 : h.hue, neutral ? 0.25 : (h.saturation * 0.5).clamp(0.0, 1.0), l.clamp(0.0, 1.0)).toColor();
}

Color _toFg(Color c) {
  final h = HSLColor.fromColor(c);
  if (h.lightness >= 0.5) return c;
  final l = 0.93 - h.lightness * 0.55;
  final s = h.saturation < 0.25 ? h.saturation : h.saturation * 0.85;
  return HSLColor.fromAHSL(c.a, h.hue, s.clamp(0.0, 1.0), l.clamp(0.0, 1.0)).toColor();
}

Color _toLine(Color c) {
  if (c.a < 0.85) return c;
  final h = HSLColor.fromColor(c);
  if (h.lightness < 0.7) return c;
  if (h.saturation < 0.12 || h.lightness > 0.985) return dLine.withValues(alpha: c.a);
  final l = 0.22 + (1 - h.lightness) * 0.3;
  return HSLColor.fromAHSL(c.a, h.hue, (h.saturation * 0.35).clamp(0.0, 1.0), l.clamp(0.0, 1.0)).toColor();
}

/// Marks every widget for a rebuild (keeps the screen and its state), so a new mode shows at once.
void rebuildAll(BuildContext context) {
  void walk(Element e) {
    e.markNeedsBuild();
    e.visitChildren(walk);
  }

  (context as Element).visitChildren(walk);
}
