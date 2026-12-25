// Google Play billing: buy a mock pass in the app.
// The purchase is checked by the trickyssc-play Worker (play_worker/worker.js), which opens the pass in Firestore.
import 'dart:async';
import 'dart:convert';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'ui/dark.dart';
import 'package:http/http.dart' as http;
import 'package:in_app_purchase/in_app_purchase.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'data.dart';
import 'profile.dart';
import 'ucb.dart';
import 'ui/sect_note.dart';
import 'ui/soft.dart';

/// The line under a Buy button: who takes the payment.
String get payNote => Ucb.I.on ? 'Pay with Google Play or TrickySSC. TrickySSC option: UPI and cards, powered by Razorpay.' : 'Payment is handled by Google Play.';

const String playApi = 'https://trickyssc-play.nirala01.workers.dev';
const String allMocksProduct = 'pass_all_mocks';
const List<String> upgradeProducts = ['upgrade_full_49', 'upgrade_full_20'];

/// The student's upgrade offer, worked out by the trickyssc-play Worker from their paid orders.
class UpgradeQuote {
  final bool paid, full;
  final int? price; // 49, 20 or null (free user / already full access)
  final String? product;
  final Map<String, int> owned; // exam pass key -> expiry (ms)
  const UpgradeQuote({required this.paid, required this.full, this.price, this.product, this.owned = const {}});
  bool get offer => paid && !full && price != null;

  /// TSSC-SYNC-V1 (2026-12-03): Full Access is one key for every course (the website's rule), a year from the upgrade.
  String get validity => 'Every course opens for 1 year from today, including courses added later.';
}

/// TSSC-LIVECOUNT-V1: "32 of 50 full mocks and 108 of 200 sectional tests are live now" for a series still being
/// uploaded (catalog "liveCount"), counted in the database. '' for the others, when all are out, or when it cannot be read.
final Map<String, (DateTime, String)> _liveLines = {};
Future<String> liveMocksLine(Exam e) async {
  if (e.liveTotal.length != 2) return '';
  final old = _liveLines[e.id];
  if (old != null && DateTime.now().difference(old.$1).inMinutes < 5) return old.$2;
  try {
    Future<int> n(String tier) async {
      final q = FirebaseFirestore.instance
          .collection('mock_tests')
          .where('exam', isEqualTo: e.id)
          .where('tier', isEqualTo: tier)
          .where('lang', isEqualTo: 'en')
          .where('isPublished', isEqualTo: true);
      return (await q.count().get().timeout(const Duration(seconds: 4))).count ?? 0;
    }

    final c = await Future.wait([n('tier1'), n('sec')]);
    final full = e.liveTotal[0], sec = e.liveTotal[1];
    final done = c[0] >= full && c[1] >= sec;
    final line = done || c[0] + c[1] == 0 ? '' : '${c[0]} of $full full mocks and ${c[1]} of $sec sectional tests are live now';
    _liveLines[e.id] = (DateTime.now(), line);
    return line;
  } catch (_) {
    return '';
  }
}

/// Play product id of a combo: combo_cgl_chsl (exams in app order). Null if [passes] is not 2 or more exams (but not all of them).
String? comboProduct(Iterable<String> passes) {
  final ks = [for (final e in exams) if (passes.contains(e.pass)) e.k];
  return ks.length >= 2 && ks.length < exams.length && ks.length == passes.length ? 'combo_${ks.join('_')}' : null;
}

/// Play product id of an exam's pass: ssc-cgl-mocks -> pass_ssc_cgl.
String productFor(Exam e) => e.play.isNotEmpty ? e.play : 'pass_${e.pass.replaceAll('-mocks', '').replaceAll('-', '_')}';

class Billing with WidgetsBindingObserver {
  Billing._();
  static final Billing I = Billing._();

  final _iap = InAppPurchase.instance;
  StreamSubscription<List<PurchaseDetails>>? _sub;
  final _prices = <String, double>{};

  /// Called when a pass has been opened (reload what the account owns).
  VoidCallback? onGranted;

  /// Shows a short message to the student.
  void Function(String)? onMessage;

  /// True while a payment just made is being confirmed and the pass opened (a few seconds after the
  /// Google Play sheet closes). The app shows "please wait" over the screen. (2026-11-18)
  final ValueNotifier<bool> busy = ValueNotifier<bool>(false);

  /// True from the tap on a Buy button until the Google Play sheet is on screen ("Opening Google Play…"). (2026-12-03)
  final ValueNotifier<bool> opening = ValueNotifier<bool>(false);

  /// A payment Google Play has taken but not confirmed yet (UPI, net banking: the bank confirms a few
  /// minutes later). The app shows a "waiting for Google Play" card until it is confirmed. (2026-11-19)
  final ValueNotifier<String?> waiting = ValueNotifier<String?>(null);
  final _waitIds = <String>{};

  /// The name of a pass just opened, for the "Payment successful" message.
  final ValueNotifier<String?> unlocked = ValueNotifier<String?>(null);

  /// TSSC-UCB-V1: a Razorpay step in progress ("Opening Razorpay…", "Opening your pass…"); null = none.
  final ValueNotifier<String?> step = ValueNotifier<String?>(null);

  /// The pass last sent to Google Play (also the one a Razorpay choice is for).
  String get lastProduct => _lastProduct;
  String keyOf(String productId) => _keyOf(productId);

  /// Ask Google Play again for purchases it has confirmed (the "Check now" button, and on returning to the app).
  void recheck() {
    _restoring = true;
    _iap.restorePurchases().catchError((_) {
      _restoring = false;
    });
    // the server may have opened the pass already (Google told it directly); then Play has nothing left to restore
    _tellNewOrders();
  }

  /// The "Check now" button (yellow waiting card): the same re-check, with a reply whatever the result (2026-12-03).
  bool _userCheck = false;
  void checkNow() {
    _userCheck = true;
    onMessage?.call('Checking with Google Play…');
    recheck();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state == AppLifecycleState.resumed && waiting.value != null) recheck();
  }

  String passName(String productId) {
    if (productId == allMocksProduct || productId.startsWith('upgrade_')) return 'Full Access';
    for (final e in exams) {
      if (productFor(e) == productId) return '${e.name} pass';
    }
    // TSSC-PAYDONE-V1: a combo is named by its courses ("RRB NTPC + RRB Station Master combo pass")
    if (productId.startsWith('combo_')) {
      final names = productId.substring(6).split('_').map((k) {
        for (final e in exams) {
          if (e.k == k) return e.name;
        }
        return null;
      }).whereType<String>().toList();
      return names.length >= 2 ? '${names.join(' + ')} combo pass' : 'combo pass';
    }
    return 'pass';
  }

  void _stopWaiting(String id) {
    _waitIds.remove(id);
    if (waiting.value == id) waiting.value = _waitIds.isEmpty ? null : _waitIds.first;
  }

  /// Same breadcrumb as the website checkout (checkoutIntents/{uid}), so a student who opened the
  /// app's buy sheet but did not pay shows on admin-premium.html under "Started, not paid".
  void recordIntent(String stage, String courseId, [Map<String, dynamic> extra = const {}]) {
    final u = FirebaseAuth.instance.currentUser;
    if (u == null) return;
    FirebaseFirestore.instance.collection('checkoutIntents').doc(u.uid).set({
      'uid': u.uid,
      'email': u.email ?? '',
      'stage': stage,
      'courseId': courseId,
      'page': 'android-app',
      'build': 'app-$appVersion',
      'clicks': FieldValue.increment(1),
      'lastAt': FieldValue.serverTimestamp(),
      ...extra,
    }, SetOptions(merge: true)).catchError((_) {});
  }

  /// TSSC-LOCKTAP-V1 (2026-12-21): a signed-in student tapped a locked test. Saved on the same
  /// checkoutIntents/{uid} record the website writes when its pass popup opens, so admin-premium.html lists
  /// the student under "Started, not paid" with the test they tapped. The screen puts the test in
  /// [lockedWhat] just before it asks for the pass. [sheet] = the buy sheet opens next (it writes the
  /// 'opened' stage itself), so only the tapped test is added. Never awaited, never shown to the student.
  String lockedWhat = '';
  String _lockLast = '';
  DateTime _lockAt = DateTime.fromMillisecondsSinceEpoch(0);
  void noteLockedTap(String courseId, {required bool sheet}) {
    final what = lockedWhat;
    lockedWhat = '';
    final u = FirebaseAuth.instance.currentUser;
    if (u == null) return;
    final now = DateTime.now(); // the same test tapped again and again is one note
    if (what == _lockLast && now.difference(_lockAt).inSeconds < 20) return;
    _lockLast = what;
    _lockAt = now;
    FirebaseFirestore.instance.collection('checkoutIntents').doc(u.uid).set({
      'uid': u.uid,
      'email': u.email ?? '',
      'page': 'android-app',
      'build': 'app-$appVersion',
      'tapped': what,
      'tappedAt': FieldValue.serverTimestamp(),
      'lockTaps': FieldValue.increment(1),
      if (!sheet) ...{
        'stage': 'locked-app',
        'courseId': courseId,
        'clicks': FieldValue.increment(1),
        'lastAt': FieldValue.serverTimestamp(),
        'failedAt': '',
        'lastError': '',
      },
    }, SetOptions(merge: true)).catchError((_) {});
  }

  // ---- TSSC-PAYTRACK-V1 (2026-12-05): every step of an app payment, for the tracker on admin-premium.html.
  // Sent to the trickyssc-play Worker (POST /track), which keeps one record per attempt (no Firestore rules
  // change). An attempt starts at the Buy tap; its id is kept on the phone per pass, so a slow payment that
  // finishes after the app was closed still lands on the same record.
  final _attempts = <String, String>{};
  Future<String> _attemptFor(String pid, {bool fresh = false}) async {
    if (!fresh && _attempts[pid] != null) return _attempts[pid]!;
    SharedPreferences? p;
    try {
      p = await SharedPreferences.getInstance();
    } catch (_) {}
    if (!fresh) {
      final kept = p?.getString('pay_attempt.$pid');
      if (kept != null && kept.isNotEmpty) return _attempts[pid] = kept;
    }
    final id = '${DateTime.now().millisecondsSinceEpoch}-${(DateTime.now().microsecond * 7919 % 100000).toString().padLeft(5, '0')}';
    _attempts[pid] = id;
    try {
      await p?.setString('pay_attempt.$pid', id);
    } catch (_) {}
    return id;
  }

  /// One tracker step. [where]: app, play, choice, razorpay. Never throws, never blocks a payment for long.
  Future<void> track(String step, String pid, {String detail = '', String where = 'app', String? token, bool fresh = false, String via = '', String gateway = 'google-play', String? orderId}) async {
    try {
      final u = FirebaseAuth.instance.currentUser;
      if (u == null) return;
      final attempt = pid.isEmpty ? '' : await _attemptFor(pid, fresh: fresh);
      final google = u.providerData.any((x) => x.providerId == 'google.com');
      await http
          .post(Uri.parse('$playApi/track'),
              headers: {'content-type': 'application/json'},
              body: jsonEncode({
                'idToken': await u.getIdToken(),
                'attempt': attempt,
                'step': step,
                'clientMs': DateTime.now().millisecondsSinceEpoch,
                'where': where,
                'detail': detail,
                'productId': pid,
                'label': pid.isEmpty ? '' : passName(pid),
                'price': _prices[pid],
                'priceText': _priceText[pid] ?? '',
                'purchaseToken': token ?? '',
                'orderId': orderId ?? '',
                'gateway': gateway,
                'via': via,
                'appVersion': appVersion,
                'loginEmail': u.email ?? '',
                'loginPhone': u.phoneNumber ?? '',
                'loginMethod': google ? 'google' : (u.phoneNumber ?? '').isNotEmpty ? 'mobile' : 'email',
              }))
          .timeout(const Duration(seconds: 8));
    } catch (_) {}
  }

  final _priceText = <String, String>{};

  /// A message shown to the student during a payment, also written on the tracker (exact text).
  void _tell(String pid, String msg) {
    onMessage?.call(msg);
    track('message', pid, detail: 'Shown to student: "$msg"');
  }

  String _keyOf(String productId) {
    for (final e in exams) {
      if (productFor(e) == productId) return e.pass;
    }
    return _keyOfId(productId);
  }

  String _keyOfId(String productId) => productId.startsWith('combo_') || productId.startsWith('upgrade_') ? productId : productId == allMocksProduct ? 'all-mocks' : '${productId.replaceFirst('pass_', '').replaceAll('_', '-')}-mocks';

  void start() {
    if (_sub == null) WidgetsBinding.instance.addObserver(this);
    _sub ??= _iap.purchaseStream.listen(_onPurchases, onError: (_) {});
    // purchases paid for but not yet opened (app closed mid-way, slow payment)
    _iap.isAvailable().then((ok) {
      if (ok) {
        _restoring = true;
        _iap.restorePurchases().catchError((_) {
          _restoring = false;
        });
      }
    }).catchError((_) {});
    _tellNewOrders();
    // TSSC-FULLNEW-V1: a Full Access holder gets a course added after they paid. The Worker opens it when asked
    // for the student's offer, so ask once at start and reload the passes.
    quote().then((_) => onGranted?.call()).catchError((_) {});
    // TSSC-UCB-V1: Google Play's choice screen (Google Play or Razorpay), when catalog.json turns it on.
    // Also when a newer catalog.json arrives later (the switch is read from it).
    Ucb.I.init();
    if (!_catListen) {
      _catListen = true;
      catalogVersion.addListener(Ucb.I.init);
    }
  }

  // TSSC-PAYSTEPS-V1: "Payment successful" also for a pass that opened while the app was closed (Google told the
  // Worker directly, or the app was closed before the payment was confirmed). Each Google Play order is announced
  // once per phone: the order numbers already announced are kept on the phone.
  bool _catListen = false;
  bool _telling = false, _tellAgain = false;
  Future<void> _markTold(String orderId) async {
    final u = FirebaseAuth.instance.currentUser;
    if (u == null || orderId.isEmpty) return;
    try {
      final p = await SharedPreferences.getInstance();
      final key = 'play_orders_told.${u.uid}';
      final told = p.getStringList(key) ?? <String>[];
      if (!told.contains(orderId)) await p.setStringList(key, [...told, orderId]);
    } catch (_) {}
  }

  /// True when a new order was announced ("Payment successful").
  Future<bool> _tellNewOrders() async {
    if (_telling) {
      _tellAgain = true;
      return false;
    }
    var announced = false;
    _telling = true;
    try {
      final u = FirebaseAuth.instance.currentUser;
      if (u == null) return false;
      final p = await SharedPreferences.getInstance();
      final key = 'play_orders_told.${u.uid}';
      final first = !p.containsKey(key); // first run of this version: nothing old is announced
      final told = (p.getStringList(key) ?? <String>[]).toSet();
      final sn = await FirebaseFirestore.instance.collection('payments').where('uid', isEqualTo: u.uid).get();
      final now = DateTime.now().millisecondsSinceEpoch;
      String? name;
      for (final d in sn.docs) {
        final m = d.data();
        if (m['gateway'] != 'google-play' || m['status'] != 'paid') continue;
        final id = '${m['orderId'] ?? ''}'.isEmpty ? d.id : '${m['orderId']}';
        if (told.contains(id)) continue;
        told.add(id);
        final paidAt = expiryMs(m['paidAt']);
        if (!first && m['refunded'] != true && paidAt != null && now - paidAt < 7 * 86400000) name = passName('${m['productId'] ?? ''}');
      }
      await p.setStringList(key, told.toList());
      if (name != null) {
        // opened by the server: nothing is waiting any more
        _waitIds.clear();
        waiting.value = null;
        onGranted?.call();
        unlocked.value = name;
        announced = true;
        _lastTold = DateTime.now();
      }
    } catch (_) {
    } finally {
      _telling = false;
      if (_tellAgain) {
        _tellAgain = false;
        _tellNewOrders();
      }
    }
    return announced;
  }

  // TSSC-PAYSTEPS-V2 (2026-12-03): a payment that was pending and that the bank then declined simply disappears
  // from Google Play (no update arrives), so the "waiting" card stayed up for ever. A re-check (restorePurchases)
  // lists every purchase Play still holds, pending ones included: a waited-for pass missing from that list is no
  // longer pending. Either the server opened it (Google told it directly: "Payment successful") or it was cancelled.
  bool _restoring = false;
  DateTime? _lastTold;
  Future<void> _afterRestore(Set<String> listed) async {
    final asked = _userCheck;
    _userCheck = false;
    final gone = _waitIds.where((id) => !listed.contains(id)).toList();
    if (gone.isEmpty) {
      if (asked && _waitIds.isNotEmpty) {
        onMessage?.call('Still waiting for your bank to confirm this payment. You have not been charged yet. Your pass opens by itself once it is confirmed.');
      }
      return;
    }
    for (final id in gone) {
      _stopWaiting(id);
    }
    // another check may be announcing this order right now: wait for it, then look again
    while (_telling) {
      await Future<void>.delayed(const Duration(milliseconds: 200));
    }
    if (await _tellNewOrders()) return;
    final lt = _lastTold;
    if (lt != null && DateTime.now().difference(lt) < const Duration(minutes: 2)) return;
    onMessage?.call('Your pending payment was not completed by the bank, so Google Play cancelled it. You have not been charged.');
    for (final id in gone) {
      recordIntent('failed', _keyOf(id), {'failedAt': 'pending-cancelled', 'lastError': 'pending payment not completed'});
      track('pending-cancelled', id, where: 'play', detail: 'The bank did not complete the pending payment; Google Play cancelled it. Shown: "Your pending payment was not completed by the bank, so Google Play cancelled it. You have not been charged."');
    }
  }

  Future<void> _onPurchases(List<PurchaseDetails> list) async {
    final fromRestore = _restoring && list.every((p) => p.status == PurchaseStatus.restored);
    if (fromRestore) _restoring = false;
    for (final p in list) {
      if (p.status == PurchaseStatus.pending) {
        _waitIds.add(p.productID);
        waiting.value = p.productID;
        recordIntent('google-play', _keyOf(p.productID), {'failedAt': '', 'lastError': 'payment pending in Google Play'});
        track('pending', p.productID, where: 'play', token: p.verificationData.serverVerificationData,
            detail: 'Payment started but not confirmed yet (UPI / net banking: the bank confirms later). Student sees the yellow "waiting for Google Play" card.');
        continue;
      }
      final wasWaiting = _waitIds.contains(p.productID);
      if (p.status == PurchaseStatus.error || p.status == PurchaseStatus.canceled) _stopWaiting(p.productID);
      if (p.status == PurchaseStatus.error) {
        // 2026-12-03: Google Play refused the purchase because this Play account already holds this pass (an
        // earlier payment not closed yet). Nothing new is charged: check that earlier payment again, which opens
        // the pass, instead of saying the payment failed.
        final owned = (p.error?.message ?? '').contains('itemAlreadyOwned');
        final pid = p.productID.isEmpty ? _lastProduct : p.productID;
        if (owned) {
          track('already-owned', pid, where: 'play', detail: 'Google Play: this Play account already owns this pass (an earlier payment not closed yet). Nothing new charged; re-checking the earlier payment.');
          _tell(pid, 'You have already paid for this pass. You were not charged again. Opening it now…');
          recordIntent('google-play', _keyOf(pid), {'failedAt': '', 'lastError': 'already owned on Google Play, re-checking'});
          recheck();
          Future<void>.delayed(const Duration(seconds: 4), () => onGranted?.call());
        } else if (_waitIds.isNotEmpty) {
          // 2026-12-03: an error from Play while an earlier payment is still being confirmed (slow UPI / bank).
          // That payment may well succeed, so never say "not charged" here.
          track('error', pid, where: 'play', detail: 'Google Play error while an earlier payment is still pending: ${p.error?.code ?? ''} ${p.error?.message ?? ''}'.trim());
          _tell(pid, 'Your payment is still being confirmed by Google Play. Please do not pay again. Your pass opens by itself.');
          recordIntent('google-play', _keyOf(pid), {'failedAt': '', 'lastError': 'error while a payment is pending: ${p.error?.message ?? ''}'});
          recheck();
        } else {
          track('error', pid, where: 'play', detail: 'Google Play error: ${p.error?.code ?? ''} ${p.error?.message ?? 'unknown'}'.trim());
          _tell(pid, 'Payment did not go through. You have not been charged.');
          recordIntent('failed', _keyOf(pid), {'failedAt': 'google-play', 'lastError': p.error?.message ?? 'error'});
        }
      }
      if (p.status == PurchaseStatus.canceled) {
        // 2026-12-03: closing the Google Play sheet used to show nothing
        // TSSC-AUDIT-V1: picking Razorpay on Google's choice screen closes the Play sheet too: no "cancelled" then
        final pid = p.productID;
        Future<void>.delayed(const Duration(milliseconds: 1500), () {
          if (Ucb.I.busy) return;
          track('cancelled', pid, where: 'play', detail: wasWaiting ? 'The pending payment was cancelled.' : 'Student closed the Google Play sheet without paying.');
          _tell(pid, wasWaiting ? 'Your pending payment was cancelled. You have not been charged.' : 'Payment cancelled. You have not been charged.');
          recordIntent('failed', _keyOf(pid), {'failedAt': 'dismissed', 'lastError': 'closed Google Play'});
        });
      }
      if (p.status == PurchaseStatus.purchased || p.status == PurchaseStatus.restored) {
        // fresh: paid just now, or a payment we were waiting on (it may come back as "restored")
        final fresh = p.status == PurchaseStatus.purchased || _waitIds.contains(p.productID);
        if (fresh) {
          await track('paid-at-google', p.productID, where: 'play', token: p.verificationData.serverVerificationData, orderId: p.purchaseID,
              detail: p.status == PurchaseStatus.purchased ? 'Google Play says: paid. Order ${p.purchaseID ?? ''}. Student sees "please wait" while our server checks it.'
                  : 'A payment we were waiting for is now paid at Google Play. Order ${p.purchaseID ?? ''}.');
        }
        if (fresh) busy.value = true;
        bool ok;
        try {
          ok = await _verify(p);
        } finally {
          if (fresh) busy.value = false;
          if (_lastError != 'pending') _stopWaiting(p.productID);
        }
        // 2026-12-03: Google Play has the payment but the bank has not confirmed it yet (the app re-checked
        // too early). Keep the "waiting" card; no error message. It is checked again on returning to the app.
        if (!ok && _lastError == 'pending') {
          if (fresh) track('pending', p.productID, detail: 'Re-checked too early: the bank has not confirmed yet. Yellow waiting card stays; checked again when the student returns to the app.');
          _waitIds.add(p.productID);
          waiting.value ??= p.productID;
          continue;
        }
        if (ok) {
          if (fresh) recordIntent('paid', _keyOf(p.productID), {'failedAt': '', 'lastError': ''});
          onGranted?.call();
          if (fresh) {
            track('pass-opened', p.productID, detail: 'App shows "Payment successful — ${passName(p.productID)} unlocked".');
            await _markTold(p.purchaseID ?? '');
            unlocked.value = passName(p.productID);
          } else {
            // paid earlier, opened only now (the app was closed before the payment was confirmed): announced once
            // from the order row; an old pass re-checked at start stays silent
            _tellNewOrders();
          }
        } else {
          recordIntent('failed', _keyOf(p.productID), {'failedAt': 'verify', 'lastError': _lastError.isEmpty ? 'paid on Google Play, pass not opened yet' : _lastError});
          track('not-opened', p.productID, detail: 'Paid at Google Play but the pass did not open from the app${_lastError.isEmpty ? ' (no reply from our server: internet?)' : ': $_lastError'}.');
          _tell(p.productID, _lastError == 'already-full' || _lastError == 'not-eligible'
              ? 'This upgrade does not match your account, so it was not used. Google Play refunds it automatically within 3 days.'
              : _lastError == 'other-account' || _lastError == 'used'
                  ? 'This payment was made from another TrickySSC login. Sign in with that login and the pass opens.'
              : 'Payment received, but the pass could not be opened yet. It will open automatically; if not, write to contact@trickyssc.com.');
        }
      }
      if (p.pendingCompletePurchase && p.status != PurchaseStatus.purchased && p.status != PurchaseStatus.restored) {
        try {
          await _iap.completePurchase(p);
        } catch (_) {}
      }
    }
    if (fromRestore) await _afterRestore({for (final p in list) p.productID});
  }

  String _lastError = '';
  String _lastProduct = ''; // the pass last sent to Google Play (an error from Play carries no product id)

  Future<bool> _verify(PurchaseDetails p) async {
    // "busy": the Worker is opening this same purchase from Google's own notification right now — ask again.
    for (var i = 0; i < 3; i++) {
      if (await _verifyOnce(p)) return true;
      if (_lastError != 'busy') return false;
      await Future<void>.delayed(const Duration(seconds: 3));
    }
    return false;
  }

  Future<bool> _verifyOnce(PurchaseDetails p) async {
    _lastError = '';
    try {
      final u = FirebaseAuth.instance.currentUser;
      if (u == null) return false;
      final r = await http
          .post(Uri.parse('$playApi/verify'),
              headers: {'content-type': 'application/json'},
              body: jsonEncode({
                'idToken': await u.getIdToken(),
                'productId': p.productID,
                'purchaseToken': p.verificationData.serverVerificationData,
                'amount': _prices[p.productID],
                'attempt': _attempts[p.productID] ?? '',
              }))
          .timeout(const Duration(seconds: 25));
      final j = jsonDecode(r.body);
      if (r.statusCode == 200 && j is Map && j['ok'] == true) {
        try {
          if (p.pendingCompletePurchase) await _iap.completePurchase(p);
        } catch (_) {}
        return true;
      }
      if (j is Map) _lastError = '${j['error'] ?? ''}';
    } catch (_) {}
    return false;
  }

  /// All six passes as Google Play lists them (price in the buyer's currency). Empty when Play is unavailable.
  Future<Map<String, ProductDetails>> playProducts([Set<String> extra = const {}]) async {
    final out = <String, ProductDetails>{};
    try {
      if (!await _iap.isAvailable()) return out;
      final res = await _iap.queryProductDetails({for (final e in exams) productFor(e), allMocksProduct, ...upgradeProducts, ...extra});
      for (final d in res.productDetails) {
        out[d.id] = d;
        _prices[d.id] = d.rawPrice;
        _priceText[d.id] = d.price;
      }
    } catch (_) {}
    return out;
  }

  /// Same rule as the Worker, worked out in the app from the student's own records. Used to show the
  /// offer when the Worker cannot be reached; the Worker still checks everything before granting.
  Future<UpgradeQuote?> _localQuote(String uid) async {
    try {
      final db = FirebaseFirestore.instance;
      final ent = (await db.collection('entitlements').doc(uid).get()).data() ?? const <String, dynamic>{};
      final now = DateTime.now().millisecondsSinceEpoch;
      // a pass opened by hand (active, no expiry date) counts as owned, as in data.dart _active: -1
      int exp(dynamic m) {
        if (m is! Map || m['active'] != true) return 0;
        final ms = expiryMs(m['expiresAt']);
        if (ms == null) return -1;
        return ms > now ? ms : 0;
      }

      final mods = ent['modules'] is Map ? ent['modules'] as Map : const {};
      final owned = <String, int>{};
      var have = 0;
      for (final e in exams) {
        final x = exp(mods[e.pass]);
        if (x != 0) have++;
        if (x > 0) owned[e.pass] = x;
      }
      final full = exp(ent['allAccess']) != 0 || exp(mods['all-mocks']) != 0 || have == exams.length;
      final paid = have > 0;
      // TSSC-SYNC-V1: the website's rule — one course held: Rs 49, two or more: Rs 20
      final int? price = full || !paid ? null : (have >= 2 ? 20 : 49);
      return UpgradeQuote(paid: paid, full: full, price: price, product: price == 49 ? 'upgrade_full_49' : (price == 20 ? 'upgrade_full_20' : null), owned: owned);
    } catch (_) {
      return null;
    }
  }

  /// From the Worker; if it cannot be reached, worked out in the app.
  Future<UpgradeQuote?> quote() async {
    final u = FirebaseAuth.instance.currentUser;
    if (u == null) return null;
    return (await _workerQuote(u)) ?? await _localQuote(u.uid);
  }

  Future<UpgradeQuote?> _workerQuote(User u) async {
    try {
      final r = await http
          .post(Uri.parse('$playApi/quote'), headers: {'content-type': 'application/json'}, body: jsonEncode({'idToken': await u.getIdToken()}))
          .timeout(const Duration(seconds: 8));
      final j = jsonDecode(r.body);
      if (r.statusCode != 200 || j is! Map || j['ok'] != true) return null;
      final o = j['owned'];
      return UpgradeQuote(
        paid: j['paid'] == true,
        full: j['full'] == true,
        price: j['price'] is num ? (j['price'] as num).toInt() : null,
        product: j['product'] is String ? j['product'] as String : null,
        owned: {if (o is Map) for (final e in o.entries) if (e.value is num) '${e.key}': (e.value as num).toInt()},
      );
    } catch (_) {
      return null;
    }
  }

  /// Paid students: their one offer.
  Future<void> upgrade(UpgradeQuote q) async {
    if (q.product != null) await buy(q.product!, q.product!, via: 'Full Access upgrade offer');
  }

  /// Opens Google Play for one pass (from the Plans tab).
  Future<void> buy(String productId, String courseId, {String via = ''}) async {
    recordIntent('opened', courseId, {'via': 'plans'});
    opening.value = true; // "Opening Google Play…" from the tap, while the price is fetched
    try {
      await _attemptFor(productId, fresh: true); // TSSC-PAYTRACK-V1: a new tracker record for this tap
      final d = (await playProducts({productId}))[productId];
      final tapped = track('opened', productId, via: via, detail: 'Tapped Buy: ${passName(productId)}${d != null ? ' at ${d.price}' : ''}${via.isNotEmpty ? ' (from $via)' : ''}.');
      if (d == null) {
        await tapped;
        track('not-on-sale', productId, detail: 'Google Play did not list this pass for this Play account (not available in its country, product inactive, or Play not working on the phone).');
        _tell(productId, 'Google Play could not load this pass right now. Please check your internet and try again in a few minutes.');
        return;
      }
      await _launch(d);
    } finally {
      opening.value = false;
    }
  }

  Future<void> _launch(ProductDetails d) async {
    final u = FirebaseAuth.instance.currentUser;
    if (u == null) return;
    recordIntent('google-play', _keyOf(d.id));
    _lastProduct = d.id;
    opening.value = true;
    try {
      final started = await _iap.buyConsumable(purchaseParam: PurchaseParam(productDetails: d, applicationUserName: u.uid), autoConsume: false);
      track(started ? 'play-open' : 'play-open-failed', d.id, where: 'play',
          detail: started ? 'Google Play payment sheet opened (${d.price}${Ucb.I.on ? ', with the Google Play / Razorpay choice' : ''}).' : 'Google Play refused to open the payment sheet.');
    } catch (e) {
      track('play-open-failed', d.id, where: 'play', detail: 'Google Play sheet could not open: ${'$e'.length > 200 ? '$e'.substring(0, 200) : e}');
      _tell(d.id, 'Could not open Google Play. Please try again.');
    } finally {
      opening.value = false;
    }
  }

  /// Welcome popup for a student with no pass: Full Access first, then a link to every other pass.
  /// [top]: shown first in the popup (the All India Challenge strip, as on the website's offers pop-up).
  Future<void> showFullAccessPopup(BuildContext context, {required VoidCallback onExplore, Widget Function(BuildContext)? top}) async {
    int? cat, mrp;
    for (final p in await pricingProducts()) {
      if (p is Map && p['id'] == 'p-all-mocks' && p['live'] != false) {
        cat = p['price'] is num ? (p['price'] as num).toInt() : null;
        mrp = p['mrp'] is num ? (p['mrp'] as num).toInt() : null;
      }
    }
    final play = await playProducts();
    if (!context.mounted) return;
    final price = play[allMocksProduct]?.price ?? (cat == null ? null : '₹$cat');
    Widget point(String t) => Padding(
          padding: const EdgeInsets.only(bottom: 5),
          child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Icon(Icons.check_circle_rounded, size: 18, color: fgc(const Color(0xFFD97706))),
            const SizedBox(width: 7),
            Expanded(child: Text(t, style: TextStyle(fontSize: 14, color: fgc(softInk), fontWeight: FontWeight.w600, height: 1.3))),
          ]),
        );
    await showDialog<void>(
      context: context,
      builder: (c) => Dialog(
        backgroundColor: bgc(Colors.white),
        insetPadding: const EdgeInsets.symmetric(horizontal: 22, vertical: 24),
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(24)),
        child: SingleChildScrollView(
          padding: const EdgeInsets.fromLTRB(18, 8, 18, 14),
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            Align(alignment: Alignment.centerRight, child: IconButton(onPressed: () => Navigator.pop(c), icon: Icon(Icons.close, color: fgc(softMuted)))),
            if (top != null) top(c),
            const Text('👑', textAlign: TextAlign.center, style: TextStyle(fontSize: 38)),
            Text('Full Access', textAlign: TextAlign.center, style: baloo(26)),
            if (price != null)
              Row(mainAxisAlignment: MainAxisAlignment.center, crossAxisAlignment: CrossAxisAlignment.end, children: [
                Text(price, style: baloo(34, color: fgc(const Color(0xFFD97706)))),
                if (mrp != null && cat != null && mrp > cat)
                  Padding(
                    padding: const EdgeInsets.only(left: 8, bottom: 9),
                    child: Text('₹$mrp', style: TextStyle(fontSize: 15, color: fgc(softMuted), decoration: TextDecoration.lineThrough, fontWeight: FontWeight.w700)),
                  ),
                Padding(padding: EdgeInsets.only(left: 6, bottom: 9), child: Text('for 1 year', style: TextStyle(fontSize: 13.5, color: fgc(softMuted), fontWeight: FontWeight.w700))),
              ]),
            const SizedBox(height: 10),
            point('Every mock of ${exams.map((e) => e.name.replaceFirst('SSC ', '').replaceFirst('RRB ', '')).join(', ')}'),
            point('Tier I and Tier II, plus subject-wise mocks (sections of the same mocks)'),
            point('Only these exams are included; new series added during the year join by themselves'),
            point('Hindi & English, solutions and all-India rank'),
            point('Works on the app and trickyssc.com with the same login'),
            const SizedBox(height: 10),
            FilledButton(
              onPressed: () {
                Navigator.pop(c);
                buy(allMocksProduct, 'all-mocks', via: 'Full Access popup');
              },
              style: FilledButton.styleFrom(backgroundColor: const Color(0xFFD97706), minimumSize: const Size.fromHeight(52), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
              child: Text(price == null ? 'Get Full Access' : 'Get Full Access for $price', style: const TextStyle(fontSize: 16.5, fontWeight: FontWeight.w900)),
            ),
            const SizedBox(height: 4),
            TextButton(
              onPressed: () {
                Navigator.pop(c);
                onExplore();
              },
              child: const Text('Explore other passes →', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800)),
            ),
          ]),
        ),
      ),
    );
  }

  /// Upgrade sheet for students who already paid: one offer only (plan doc).
  Future<void> showUpgradeSheet(BuildContext context, Exam exam, UpgradeQuote q, {Widget Function(BuildContext)? top}) async {
    final play = q.product == null ? <String, ProductDetails>{} : await playProducts({q.product!});
    if (!context.mounted) return;
    final price = play[q.product]?.price ?? '₹${q.price}';
    await showModalBottomSheet<void>(
      context: context,
      backgroundColor: bgc(Colors.white),
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(22))),
      builder: (c) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(18, 18, 18, 14),
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
            if (top != null) top(c),
            const Text('👑', textAlign: TextAlign.center, style: TextStyle(fontSize: 34)),
            Text('Get Full Access', textAlign: TextAlign.center, style: baloo(23)),
            const SizedBox(height: 4),
            Text('Every exam: ${exams.map((e) => e.short).join(', ')} · all mocks${exams.any((e) => e.subjects.isNotEmpty) ? ' and subject mocks' : ''}',
                textAlign: TextAlign.center, style: TextStyle(fontSize: 13.5, color: fgc(softMuted), fontWeight: FontWeight.w600)),
            const SizedBox(height: 10),
            Container(
              padding: const EdgeInsets.all(10),
              decoration: BoxDecoration(color: bgc(const Color(0xFFFFFBEB)), borderRadius: BorderRadius.circular(12), border: Border.all(color: lnc(const Color(0xFFFDE68A)))),
              child: Text(q.validity, style: TextStyle(fontSize: 13, color: fgc(const Color(0xFF92400E)), fontWeight: FontWeight.w700, height: 1.35)),
            ),
            // TSSC-SECTNOTE-V2
            if (exams.any((e) => e.hasSubjectMocks && e.sectNote)) const SectNote(margin: EdgeInsets.only(top: 10)),
            const SizedBox(height: 12),
            FilledButton(
              onPressed: () {
                Navigator.pop(c);
                upgrade(q);
              },
              style: FilledButton.styleFrom(backgroundColor: const Color(0xFFD97706), minimumSize: const Size.fromHeight(52), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
              child: Text('Get Full Access, pay $price more', style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w900)),
            ),
            const SizedBox(height: 6),
            Text(payNote,
                textAlign: TextAlign.center, style: TextStyle(fontSize: 12, color: fgc(softMuted))),
          ]),
        ),
      ),
    );
  }

  /// Opens the "choose a pass" sheet for this exam.
  // TSSC-PLANS-LOADING-V1: a "Loading plans…" box from the tap until the plans sheet opens, so the
  // lock button gives an instant response and a second tap does nothing.
  bool _opening = false;
  Future<void> showBuySheet(BuildContext context, Exam exam) async {
    if (_opening) return;
    _opening = true;
    final nav = Navigator.of(context, rootNavigator: true);
    var loading = true;
    showDialog<void>(
      context: context,
      useRootNavigator: true,
      barrierDismissible: false,
      barrierColor: Colors.black38,
      builder: (_) => PopScope(
        canPop: false,
        child: Center(
          child: Material(
            color: bgc(Colors.white),
            borderRadius: BorderRadius.circular(16),
            child: Padding(
              padding: EdgeInsets.symmetric(horizontal: 24, vertical: 18),
              child: Row(mainAxisSize: MainAxisSize.min, children: [
                SizedBox(width: 22, height: 22, child: CircularProgressIndicator(strokeWidth: 2.6, color: Color(0xFF6D28D9))),
                SizedBox(width: 14),
                Text('Loading plans…', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w700, color: fgc(const Color(0xFF1E293B)))),
              ]),
            ),
          ),
        ),
      ),
    );
    void closeLoad() {
      if (!loading) return;
      loading = false;
      _opening = false;
      try {
        nav.pop();
      } catch (_) {}
    }

    try {
      await _buySheet(context, exam, closeLoad);
    } finally {
      closeLoad();
    }
  }

  Future<void> _buySheet(BuildContext context, Exam exam, VoidCallback closeLoad) async {
    final u = FirebaseAuth.instance.currentUser;
    if (u == null) return;
    final q = await quote();
    if (!context.mounted) return;
    if (q != null && q.offer) {
      closeLoad();
      return showUpgradeSheet(context, exam, q);
    }
    // combos that include this exam, from admin-pricing
    final combos = <String, String>{}; // play id -> label
    final comboNote = <String, String>{}; // TSSC-UPSIPASS-V1: play id -> the line written in admin pricing (e.g. SI mocks live by 31 Jan)
    // TSSC-SM-PRICING-V1: as on the website, this exam's own pass is sold only while a live admin-pricing
    // product grants it (a new course stays locked until its pass is switched Live in admin pricing).
    var passLive = false;
    final prods = await pricingProducts();
    for (final p in prods) {
      if (p is! Map || p['live'] == false || '${p['id'] ?? ''}'.startsWith('p-upgrade-')) continue;
      final g = p['grants'] is List ? (p['grants'] as List).map((e) => '$e').where((k) => exams.any((e) => e.pass == k)).toList() : <String>[];
      if (g.length == 1 && g.first == exam.pass) passLive = true;
      final id = g.contains(exam.pass) && g.length < exams.length ? comboProduct(g) : null;
      if (id != null) combos[id] = '${p['label'] ?? ''}'.replaceAll(' Mock Tests (Combo)', ' Combo');
      if (id != null) {
        comboNote[id] = '${p['blurb'] ?? ''}'.trim();
        // TSSC-LIVECOUNT-V1: how many are live now, for each course still being uploaded
        for (final e in exams.where((e) => g.contains(e.pass)).toList()) {
          final l = await liveMocksLine(e);
          if (l.isNotEmpty) comboNote[id] = '${comboNote[id]}${comboNote[id]!.isEmpty ? '' : '\n'}${e.name}: $l.';
        }
      }
    }
    final liveLine = await liveMocksLine(exam);
    List<ProductDetails> products = [];
    var available = false;
    try {
      available = await _iap.isAvailable();
      if (available) {
        final res = await _iap.queryProductDetails({productFor(exam), allMocksProduct, ...combos.keys});
        products = res.productDetails;
        for (final d in products) {
          _prices[d.id] = d.rawPrice;
          _priceText[d.id] = d.price;
        }
      }
    } catch (_) {}
    if (!context.mounted) return;
    closeLoad();
    ProductDetails? find(String id) {
      for (final d in products) {
        if (d.id == id) return d;
      }
      return null;
    }

    final one = passLive || prods.isEmpty ? find(productFor(exam)) : null, all = find(allMocksProduct);
    recordIntent('opened', exam.pass);
    await showModalBottomSheet<void>(
      context: context,
      backgroundColor: bgc(Colors.white),
      isScrollControlled: true,
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(22))),
      builder: (c) {
        Widget option(ProductDetails d, String title, String sub, {bool best = false}) => Padding(
              padding: const EdgeInsets.only(bottom: 10),
              child: Material(
                color: Colors.transparent,
                child: Ink(
                  decoration: softCard(radius: 18, glow: best ? const Color(0xFFF59E0B) : exam.c1),
                  child: InkWell(
                    borderRadius: BorderRadius.circular(18),
                    onTap: () async {
                      Navigator.pop(c);
                      // TSSC-PAYTRACK-V1: a new tracker record for this tap
                      await _attemptFor(d.id, fresh: true);
                      track('opened', d.id, via: '${exam.name} buy sheet', detail: 'Tapped Buy: ${passName(d.id)} at ${d.price} (from the ${exam.name} buy sheet).');
                      _launch(d);
                    },
                    child: Padding(
                      padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
                      child: Row(children: [
                        Expanded(
                          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                            if (best)
                              Container(
                                margin: const EdgeInsets.only(bottom: 4),
                                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                                decoration: BoxDecoration(color: bgc(const Color(0xFFFEF3C7)), borderRadius: BorderRadius.circular(999)),
                                child: Text('BEST VALUE', style: TextStyle(fontSize: 10.5, fontWeight: FontWeight.w900, color: fgc(const Color(0xFF92400E)))),
                              ),
                            Text(title, style: baloo(17.5)),
                            Text(sub, style: TextStyle(fontSize: 13, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                          ]),
                        ),
                        const SizedBox(width: 10),
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 9),
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(12),
                            gradient: LinearGradient(colors: [Color.lerp(exam.c1, Colors.white, .3)!, exam.c1], begin: Alignment.topCenter, end: Alignment.bottomCenter),
                          ),
                          child: Text(d.price, style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w900, fontSize: 15.5)),
                        ),
                      ]),
                    ),
                  ),
                ),
              ),
            );
        return SafeArea(
          child: Padding(
            padding: const EdgeInsets.fromLTRB(16, 18, 16, 12),
            child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Text('Unlock ${exam.name} mocks', style: baloo(21)),
              Text('One payment · valid 1 year · Hindi & English · works on the website too', style: TextStyle(fontSize: 13.5, color: fgc(softMuted), fontWeight: FontWeight.w600)),
              // TSSC-SECTNOTE-V2: top of the sheet, blinking
              if (exam.hasSubjectMocks && exam.sectNote) const SectNote(margin: EdgeInsets.only(top: 10)),
              if (exam.held)
                Container(
                  margin: const EdgeInsets.only(top: 10),
                  padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 9),
                  decoration: BoxDecoration(color: bgc(const Color(0xFFFEF3C7)), borderRadius: BorderRadius.circular(12)),
                  child: Text('📅 ${exam.name} mocks open on ${exam.holdDay}. Full Access opens the mocks already uploaded today.',
                      style: TextStyle(fontSize: 13.5, fontWeight: FontWeight.w700, color: fgc(const Color(0xFF92400E)))),
                ),
              const SizedBox(height: 14),
              if (all != null) option(all, 'Full Access · All Mocks Pass', 'Every exam: ${exams.map((e) => e.short).join(', ')}', best: true),
              for (final e in combos.entries)
                if (find(e.key) != null) option(find(e.key)!, e.value.isEmpty ? 'Combo' : e.value, (comboNote[e.key] ?? '').isNotEmpty ? comboNote[e.key]! : 'Two mock series in one pass'),
              if (one != null) option(one, '${exam.name} Mock Pass', '${exam.subjects.isEmpty ? 'All ${exam.mocks}' : 'All ${exam.mocks} + subject mocks'}${liveLine.isEmpty ? '' : '\n$liveLine'}'),
              if (one == null && all == null && combos.keys.every((k) => find(k) == null))
                Padding(
                  padding: const EdgeInsets.symmetric(vertical: 14),
                  child: Text(
                    available ? 'Passes are not on sale in this version of the app yet. Please update the app from the Play Store.' : 'Google Play is not available on this phone right now. Please try again later.',
                    style: TextStyle(fontSize: 15, color: fgc(softInk), fontWeight: FontWeight.w600),
                  ),
                ),
              Text(payNote, textAlign: TextAlign.center, style: TextStyle(fontSize: 12, color: fgc(softMuted))),
            ]),
          ),
        );
      },
    );
  }
}
