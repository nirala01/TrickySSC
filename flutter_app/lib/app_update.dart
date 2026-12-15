// TSSC-INAPPUPDATE-V1: Google Play in-app updates.
// When Play has a newer version for this phone (testers and, after launch, everyone), the app shows
// "Update available" on Home and a red dot on Me; one tap installs it without leaving the app.
//
// TSSC-INAPPUPDATE-V4: updates without asking the student to do anything.
// - On opening the app, a newer version starts downloading in the background (Google Play shows its own small
//   "Update" sheet once; the student keeps using the app while it downloads).
// - When the download is done, Home shows "Update ready - Restart". If the student ignores it, the update is
//   installed by itself the next time the app is opened, or when they come back after 5 minutes or more away.
// - Never while a test is open ([AppUpdater.hold]).
// - A release marked urgent in the build workflow (Play in-app update priority 4 or 5) opens Play's full-screen
//   update by itself instead.
import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'ui/dark.dart';
import 'package:in_app_update/in_app_update.dart';
import 'package:url_launcher/url_launcher.dart';

import 'profile.dart' show appVersion;

const _storeUrl = 'https://play.google.com/store/apps/details?id=com.trickyssc.app';

class AppUpdater {
  AppUpdater._();

  /// The newer version code on Play, or null when the app is up to date (or this is not a Play install).
  static final ValueNotifier<int?> available = ValueNotifier<int?>(null);
  static AppUpdateInfo? _info;
  static bool _busy = false;

  /// TSSC-INAPPUPDATE-V4: true once the update is downloaded and only has to be installed.
  static final ValueNotifier<bool> ready = ValueNotifier<bool>(false);

  /// True while the update is downloading in the background.
  static final ValueNotifier<bool> downloading = ValueNotifier<bool>(false);

  /// How many tests are open. An update is never installed while this is above 0.
  static int hold = 0;

  static bool _autoRan = false, _opened = false, _installing = false;
  static AppLifecycleListener? _life;
  static DateTime? _pausedAt;

  /// Installs a downloaded update (the app closes and comes back on the new version). Nothing while a test is open.
  static Future<void> installIfReady() async {
    if (!ready.value || hold > 0 || _installing) return;
    _installing = true;
    try {
      await InAppUpdate.completeFlexibleUpdate();
    } catch (_) {
    } finally {
      _installing = false;
    }
  }

  /// On opening the app (once per opening): an urgent release opens Play's full-screen update; any other newer
  /// version downloads in the background. Not awaited by the caller: it ends when the download ends.
  static Future<void> auto() async {
    if (_autoRan || _busy || hold > 0 || ready.value) return;
    final i = _info;
    if (i == null || available.value == null) return;
    _autoRan = true;
    _busy = true;
    try {
      // ignore: unnecessary_cast
      final urgent = ((i.updatePriority as int?) ?? 0) >= 4;
      if (urgent && i.immediateUpdateAllowed) {
        await InAppUpdate.performImmediateUpdate();
      } else if (i.flexibleUpdateAllowed) {
        downloading.value = true;
        final r = await InAppUpdate.startFlexibleUpdate();
        if (r == AppUpdateResult.success) ready.value = true;
      }
    } catch (_) {
    } finally {
      downloading.value = false;
      _busy = false;
    }
  }

  /// Why the last check found nothing: null = Play answered; otherwise Play's error (shown in Me > App updates).
  static String? lastError;

  /// Asks Play whether a newer version exists. Quiet: any error means "nothing to show".
  static Future<bool> check() async {
    if (kIsWeb || !Platform.isAndroid || kDebugMode) return false;
    try {
      final i = await InAppUpdate.checkForUpdate();
      _info = i;
      lastError = null;
      final has = i.updateAvailability == UpdateAvailability.updateAvailable ||
          i.updateAvailability == UpdateAvailability.developerTriggeredUpdateInProgress;
      // TSSC-INAPPUPDATE-V4: coming back after 5 minutes or more away installs a downloaded update, like a fresh
      // opening. Not at the moment of leaving: the student may only be on a web page, a payment or a sign-in that
      // the app itself opened, and installing would close it.
      _life ??= AppLifecycleListener(
        onPause: () => _pausedAt = DateTime.now(),
        onResume: () {
          final t = _pausedAt;
          _pausedAt = null;
          if (t != null && DateTime.now().difference(t) >= const Duration(minutes: 5)) installIfReady();
        },
      );
      final first = !_opened;
      _opened = true;
      if (i.installStatus == InstallStatus.downloaded) {
        ready.value = true;
        // downloaded in an earlier visit and never installed: install it now, on opening
        if (first) installIfReady();
      }
      available.value = has ? (i.availableVersionCode ?? 0) : null;
      return has;
    } catch (e) {
      lastError = e.toString();
      return false;
    }
  }

  /// Installs the update: full-screen Play update when allowed, else a background download and restart.
  /// Falls back to the Play Store page.
  static Future<void> update(BuildContext context) async {
    if (ready.value) {
      // TSSC-INAPPUPDATE-V4: already downloaded, so only the restart is left
      final h = hold;
      hold = 0; // the student asked for it
      await installIfReady();
      hold = h;
      return;
    }
    if (downloading.value) {
      ScaffoldMessenger.maybeOf(context)?.showSnackBar(const SnackBar(content: Text('The update is downloading. The app will offer a restart when it is ready.')));
      return;
    }
    if (_busy) return;
    _busy = true;
    final msg = ScaffoldMessenger.maybeOf(context);
    try {
      if (_info == null) await check();
      final i = _info;
      if (i != null && available.value != null) {
        if (i.immediateUpdateAllowed) {
          final r = await InAppUpdate.performImmediateUpdate();
          if (r == AppUpdateResult.success) return;
          if (r == AppUpdateResult.userDeniedUpdate) return;
        } else if (i.flexibleUpdateAllowed) {
          msg?.showSnackBar(const SnackBar(content: Text('Downloading the update… the app will restart when it is ready.')));
          final r = await InAppUpdate.startFlexibleUpdate();
          if (r == AppUpdateResult.success) {
            await InAppUpdate.completeFlexibleUpdate();
            return;
          }
          if (r == AppUpdateResult.userDeniedUpdate) return;
        }
      }
      await launchUrl(Uri.parse(_storeUrl), mode: LaunchMode.externalApplication);
    } catch (_) {
      try {
        await launchUrl(Uri.parse(_storeUrl), mode: LaunchMode.externalApplication);
      } catch (_) {}
    } finally {
      _busy = false;
    }
  }

  /// Me > App updates: checks now and tells the student what it found.
  static Future<void> checkNow(BuildContext context) async {
    final msg = ScaffoldMessenger.maybeOf(context);
    msg?.showSnackBar(const SnackBar(content: Text('Checking for updates…'), duration: Duration(seconds: 1)));
    final has = await check();
    if (!context.mounted) return;
    if (has) {
      await update(context);
    } else {
      final e = lastError;
      msg?.showSnackBar(SnackBar(
        duration: const Duration(seconds: 8),
        content: Text(e == null
            ? 'You have the latest version ($appVersion).'
            : 'Google Play could not check for updates on this phone (version $appVersion). ${e.length > 160 ? e.substring(0, 160) : e}'),
      ));
    }
  }
}

/// On opening the app: a popup, like the plans popup, while a newer version is waiting. Once per app open.
Future<void> showUpdatePopup(BuildContext context) async {
  if (_shownThisOpen) return;
  final v = AppUpdater.available.value;
  if (v == null) return;
  _shownThisOpen = true;
  await showDialog<void>(
    context: context,
    builder: (c) => Dialog(
      backgroundColor: bgc(Colors.white),
      insetPadding: const EdgeInsets.symmetric(horizontal: 22, vertical: 24),
      shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
      child: SingleChildScrollView(
        padding: const EdgeInsets.fromLTRB(18, 8, 18, 14),
        child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Align(alignment: Alignment.centerRight, child: IconButton(onPressed: () => Navigator.pop(c), icon: Icon(Icons.close, color: fgc(const Color(0xFF64748B))))),
          Center(
            child: Container(
              width: 72,
              height: 72,
              alignment: Alignment.center,
              decoration: BoxDecoration(color: bgc(const Color(0xFFDCFCE7)), borderRadius: BorderRadius.circular(22)),
              child: Icon(Icons.system_update_rounded, size: 40, color: fgc(const Color(0xFF16A34A))),
            ),
          ),
          const SizedBox(height: 12),
          Text('New version available', textAlign: TextAlign.center, style: TextStyle(fontSize: 23, fontWeight: FontWeight.w900, color: fgc(const Color(0xFF1E1B4B)))),
          const SizedBox(height: 4),
          Text(v > 0 ? 'Version 2.0.$v · you have $appVersion' : 'You have $appVersion',
              textAlign: TextAlign.center, style: TextStyle(fontSize: 13.5, color: fgc(const Color(0xFF64748B)), fontWeight: FontWeight.w700)),
          const SizedBox(height: 12),
          Text('Update now to get the latest features and fixes. It takes less than a minute and your tests, scores and pass stay as they are.',
              textAlign: TextAlign.center, style: TextStyle(fontSize: 14.5, height: 1.4, color: fgc(const Color(0xFF334155)), fontWeight: FontWeight.w600)),
          const SizedBox(height: 16),
          FilledButton(
            onPressed: () {
              Navigator.pop(c);
              AppUpdater.update(context);
            },
            style: FilledButton.styleFrom(backgroundColor: const Color(0xFF16A34A), minimumSize: const Size.fromHeight(52), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
            child: const Text('Update now', style: TextStyle(fontSize: 16.5, fontWeight: FontWeight.w900)),
          ),
          const SizedBox(height: 4),
          TextButton(onPressed: () => Navigator.pop(c), child: Text('Later', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: fgc(const Color(0xFF64748B))))),
        ]),
      ),
    ),
  );
}

bool _shownThisOpen = false;

/// Home: a slim strip shown only while an update is waiting.
class UpdateStrip extends StatelessWidget {
  const UpdateStrip({super.key});

  @override
  Widget build(BuildContext context) => ListenableBuilder(
        listenable: Listenable.merge([AppUpdater.available, AppUpdater.ready, AppUpdater.downloading]),
        builder: (_, __) => AppUpdater.available.value == null && !AppUpdater.ready.value
            ? const SizedBox.shrink()
            : Padding(
                padding: const EdgeInsets.only(bottom: 8),
                child: Material(
                  color: bgc(const Color(0xFFDCFCE7)),
                  borderRadius: BorderRadius.circular(14),
                  child: InkWell(
                    borderRadius: BorderRadius.circular(14),
                    onTap: () => AppUpdater.update(context),
                    child: Padding(
                      padding: const EdgeInsets.fromLTRB(12, 8, 8, 8),
                      child: Row(children: [
                        Icon(Icons.system_update_rounded, color: fgc(const Color(0xFF15803D)), size: 22),
                        const SizedBox(width: 10),
                        Expanded(
                          child: Text(
                              AppUpdater.ready.value
                                  ? 'Update ready'
                                  : AppUpdater.downloading.value
                                      ? 'Downloading the update…'
                                      : 'New version available',
                              style: TextStyle(fontWeight: FontWeight.w800, color: fgc(const Color(0xFF14532D)), fontSize: 14.5)),
                        ),
                        if (AppUpdater.ready.value || !AppUpdater.downloading.value)
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 7),
                            decoration: BoxDecoration(color: const Color(0xFF16A34A), borderRadius: BorderRadius.circular(10)),
                            child: Text(AppUpdater.ready.value ? 'Restart' : 'Update', style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w800)),
                          ),
                      ]),
                    ),
                  ),
                ),
              ),
      );
}
