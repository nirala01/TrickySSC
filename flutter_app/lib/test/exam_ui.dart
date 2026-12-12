// TSSC-EDQ-V1 (2026-12-12): the student's choice of exam screen — "New SSC (Eduquity)" or "Classic".
// Same key and meaning as the website (tssc-eduquity.js): full mocks and PYQs start on the new SSC screen,
// subject (sectional) mocks on Classic, until the student picks one; the pick is then used everywhere.
// Chapter tests and untimed practice always keep the Classic screen.
import 'package:shared_preferences/shared_preferences.dart';

class ExamUi {
  static const _key = 'tssc_examui';
  static const _zoomKey = 'tssc_examui_zoom';
  static String? _v; // 'edq' / 'classic' once the student picked
  static double zoom = 1;
  static bool _loaded = false;

  static Future<void> load() async {
    if (_loaded) return;
    try {
      final sp = await SharedPreferences.getInstance();
      final v = sp.getString(_key);
      _v = (v == 'edq' || v == 'classic') ? v : null;
      zoom = sp.getDouble(_zoomKey) ?? 1;
      _loaded = true;
    } catch (_) {}
  }

  /// Subject mocks have ids like "<mock>__quant".
  static bool edqFor(String mockId) => _v == null ? !mockId.contains('__') : _v == 'edq';

  static Future<void> set(bool edq) async {
    _v = edq ? 'edq' : 'classic';
    try {
      final sp = await SharedPreferences.getInstance();
      await sp.setString(_key, _v!);
    } catch (_) {}
  }

  static Future<void> setZoom(double z) async {
    zoom = z;
    try {
      final sp = await SharedPreferences.getInstance();
      await sp.setDouble(_zoomKey, z);
    } catch (_) {}
  }
}
