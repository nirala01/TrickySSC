// TSSC-INSTALLSRC-V1 — where this install came from, for the "App downloads today" cards on candidates.html.
//
// Google Play hands every install its referrer: links on trickyssc.com carry
// referrer=utm_source=trickyssc.com, a Play Store search gives
// utm_source=google-play&utm_medium=organic. Read once per install (on the first
// signed-in open) and written to users/{uid} as appInstallSrc / appInstallAt.
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:play_install_referrer/play_install_referrer.dart';
import 'package:shared_preferences/shared_preferences.dart';

const _doneKey = 'tssc_install_src_sent';

/// 'website' (a trickyssc.com link), 'play' (found in the Play Store) or 'other'.
String _source(String ref) {
  final r = Uri.decodeComponent(ref).toLowerCase();
  if (r.contains('trickyssc')) return 'website';
  if (r.isEmpty || r.contains('google-play') || r.contains('organic')) return 'play';
  return 'other';
}

/// utm_medium of a trickyssc.com link (popup, app-page, after-purchase …), '' if none.
String _medium(String ref) {
  try {
    return Uri.splitQueryString(Uri.decodeComponent(ref))['utm_medium'] ?? '';
  } catch (_) {
    return '';
  }
}

Future<void> stampInstallSource(DocumentReference<Map<String, dynamic>> ref, String uid) async {
  try {
    final sp = await SharedPreferences.getInstance();
    if (sp.getString(_doneKey) == uid) return;
    final body = <String, dynamic>{};
    try {
      final d = await PlayInstallReferrer.installReferrer;
      final raw = (d.installReferrer ?? '').trim();
      final secs = d.installBeginTimestampSeconds;
      body['appInstallSrc'] = _source(raw);
      body['appInstallRef'] = raw.length > 200 ? raw.substring(0, 200) : raw;
      final med = _medium(raw);
      if (med.isNotEmpty) body['appInstallMedium'] = med;
      // Play's own install time (stays the same on updates), so an existing user who
      // updates is not counted as a new download.
      if (secs > 0) body['appInstallAt'] = Timestamp.fromMillisecondsSinceEpoch(secs * 1000);
    } catch (_) {
      // not installed from Play (APK) or Play services missing: source unknown,
      // the admin page falls back to the first day the app was used
      body['appInstallSrc'] = 'unknown';
    }
    await ref.set(body, SetOptions(merge: true));
    await sp.setString(_doneKey, uid);
  } catch (_) {
    // offline: try again next open
  }
}
