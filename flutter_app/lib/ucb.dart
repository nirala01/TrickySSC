// TSSC-UCB-V1 (2026-12-04): user choice billing — Razorpay inside the app, next to Google Play.
//
// When a student taps Buy, Google Play shows its own choice screen: "Google Play" or "Razorpay (UPI, cards)".
//  - Google Play: the usual Play purchase (billing.dart).
//  - Razorpay: Google hands the app a token (userChoiceDetailsStream). The app asks the trickyssc-pay Worker
//    (the same Worker the website uses) for a Razorpay order, opens Razorpay's checkout, and the Worker checks the
//    payment and opens the pass, exactly as on the website. The trickyssc-play Worker then reports the sale to
//    Google Play (required within 24 hours; Google's fee on it is Play's fee less 4%).
//
// Off until Google approves the enrolment: catalog.json "payments": {"ucb": true} turns it on for everyone,
// "ucbTesters": [emails] for those accounts only. No app update is needed to switch it.
import 'dart:async';
import 'dart:convert';

import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'package:in_app_purchase/in_app_purchase.dart';
import 'package:in_app_purchase_android/billing_client_wrappers.dart';
import 'package:in_app_purchase_android/in_app_purchase_android.dart';
import 'package:razorpay_flutter/razorpay_flutter.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'billing.dart';
import 'data.dart';

const String payApi = 'https://trickyssc-pay.nirala01.workers.dev';

/// The app's navigator, for the state picker shown from outside any screen.
final GlobalKey<NavigatorState> appNavigator = GlobalKey<NavigatorState>();

/// Indian states and union territories, as Google Play's reporting expects them (tax is worked out by state).
const List<String> indiaStates = [
  'ANDAMAN AND NICOBAR ISLANDS', 'ANDHRA PRADESH', 'ARUNACHAL PRADESH', 'ASSAM', 'BIHAR', 'CHANDIGARH', 'CHHATTISGARH',
  'DADRA AND NAGAR HAVELI AND DAMAN AND DIU', 'DELHI', 'GOA', 'GUJARAT', 'HARYANA', 'HIMACHAL PRADESH', 'JAMMU AND KASHMIR',
  'JHARKHAND', 'KARNATAKA', 'KERALA', 'LADAKH', 'LAKSHADWEEP', 'MADHYA PRADESH', 'MAHARASHTRA', 'MANIPUR', 'MEGHALAYA',
  'MIZORAM', 'NAGALAND', 'ODISHA', 'PUDUCHERRY', 'PUNJAB', 'RAJASTHAN', 'SIKKIM', 'TAMIL NADU', 'TELANGANA', 'TRIPURA',
  'UTTAR PRADESH', 'UTTARAKHAND', 'WEST BENGAL',
];

String _title(String s) => s.split(' ').map((w) => w == 'AND' ? 'and' : (w.isEmpty ? w : w[0] + w.substring(1).toLowerCase())).join(' ');

class Ucb {
  Ucb._();
  static final Ucb I = Ucb._();

  bool _on = false;
  StreamSubscription<dynamic>? _sub;
  Razorpay? _rzp;
  String _productId = '';
  bool _paying = false;
  DateTime? _choiceAt;

  /// True when Google's choice screen is switched on for this account.
  bool get on => _on;

  /// True while a Razorpay payment chosen on Google's screen is under way (or was chosen a moment ago).
  /// Google Play may report the closed Play sheet as "cancelled" at the same time; that message is then not shown.
  bool get busy => _paying || (_choiceAt != null && DateTime.now().difference(_choiceAt!) < const Duration(seconds: 10));

  /// True when this account should get Google's choice screen (catalog.json "payments").
  static bool get wanted {
    if (payments['ucb'] == true) return true;
    final t = payments['ucbTesters'];
    final email = (FirebaseAuth.instance.currentUser?.email ?? '').toLowerCase();
    return t is List && email.isNotEmpty && t.map((e) => '$e'.toLowerCase()).contains(email);
  }

  /// Called by Billing.start(): switches the billing client to user choice billing when it is turned on.
  Future<void> init() async {
    if (_on || !wanted) return;
    try {
      final add = InAppPurchase.instance.getPlatformAddition<InAppPurchaseAndroidPlatformAddition>();
      _sub ??= add.userChoiceDetailsStream.listen(_onChoice, onError: (_) {});
      await add.setBillingChoice(BillingChoiceMode.userChoiceBilling);
      _on = true;
    } catch (_) {
      _on = false; // Google Play only, as before
    }
  }

  /// The student picked Razorpay on Google Play's choice screen.
  Future<void> _onChoice(dynamic details) async {
    _choiceAt = DateTime.now();
    if (_paying) return;
    String pid = Billing.I.lastProduct;
    try {
      final prods = details.products as List;
      if (prods.isNotEmpty) pid = '${(prods.first as dynamic).id}';
    } catch (_) {}
    final token = '${details.externalTransactionToken}';
    Billing.I.track('razorpay-chosen', pid, where: 'choice', gateway: 'razorpay', detail: 'Student picked Razorpay on Google\'s choice screen.'); // TSSC-PAYTRACK-V1
    if (pid.isEmpty || token.isEmpty || token == 'null') {
      Billing.I.onMessage?.call('Could not start the Razorpay payment. Please try again.');
      return;
    }
    _paying = true;
    try {
      await _pay(pid, token);
    } finally {
      _paying = false;
      Billing.I.step.value = null;
    }
  }

  Future<void> _pay(String pid, String token) async {
    final say = Billing.I.onMessage;
    final u = FirebaseAuth.instance.currentUser;
    if (u == null) return;
    final course = await websiteCourseFor(pid);
    if (course == null) {
      say?.call('This pass cannot be bought with Razorpay in the app yet. Please choose Google Play, or buy on trickyssc.com.');
      return;
    }
    final state = await _askState();
    if (state == null) {
      say?.call('Payment not started. You have not been charged.');
      return;
    }
    Billing.I.recordIntent('razorpay-app', course);
    Billing.I.track('razorpay-open', pid, where: 'razorpay', gateway: 'razorpay', detail: 'State: ${_title(state)}. Creating the Razorpay order.');
    Billing.I.step.value = 'Opening Razorpay…';
    Map<String, dynamic> order;
    try {
      final name = await loadName(u.uid, u.displayName);
      final r = await http
          .post(Uri.parse('$payApi/order'),
              headers: {'content-type': 'application/json'},
              body: jsonEncode({
                'idToken': await u.getIdToken(),
                'courseId': course,
                'name': name,
                'place': _title(state),
                'mobile': u.phoneNumber ?? '',
                'ucbToken': token,
                'ucbState': state,
                'playProductId': pid,
              }))
          .timeout(const Duration(seconds: 20));
      order = Map<String, dynamic>.from(jsonDecode(r.body) as Map);
      if (r.statusCode != 200 || order['orderId'] == null) {
        Billing.I.track('razorpay-failed', pid, where: 'razorpay', gateway: 'razorpay', detail: 'Our server could not create the Razorpay order: ${order['error'] ?? r.statusCode}. Student not charged.');
        say?.call('${order['error'] ?? 'Could not start the payment. Please try again.'}');
        return;
      }
    } catch (_) {
      Billing.I.track('razorpay-failed', pid, where: 'razorpay', gateway: 'razorpay', detail: 'Could not reach our payment server (internet?). Student not charged.');
      say?.call('Could not reach the payment server. Please check your internet and try again. You have not been charged.');
      return;
    }
    // TSSC-RZPWAIT-V1: shown whenever this app is on screen while Razorpay or the UPI app is at work
    // (for example on the way back from PhonePe), so the student is never left looking at a silent screen
    Billing.I.step.value = 'Complete the payment in Razorpay or your UPI app.\nAfter paying, come back here and wait. Do not press Back or close the app.';
    _productId = pid;
    Billing.I.track('razorpay-open', pid, where: 'razorpay', gateway: 'razorpay', detail: 'Razorpay checkout opened. Razorpay order ${order['orderId']}, ${order['amount'] is num ? '₹${(order['amount'] as num) / 100}' : ''}.');
    final rzp = _rzp ??= Razorpay();
    rzp.clear();
    rzp.on(Razorpay.EVENT_PAYMENT_SUCCESS, _onSuccess);
    rzp.on(Razorpay.EVENT_PAYMENT_ERROR, _onError);
    rzp.on(Razorpay.EVENT_EXTERNAL_WALLET, (_) {});
    _done = Completer<void>();
    rzp.open({
      'key': order['keyId'],
      'order_id': order['orderId'],
      'amount': order['amount'],
      'currency': 'INR',
      'name': 'TrickySSC',
      'description': '${order['productLabel'] ?? 'Mock test pass'}',
      'prefill': {'email': u.email ?? '', 'contact': (u.phoneNumber ?? '').replaceFirst('+91', '')},
      'theme': {'color': '#FF6B00'},
      'retry': {'enabled': true, 'max_count': 2},
    });
    await _done!.future.timeout(const Duration(minutes: 20), onTimeout: () {});
  }

  Completer<void>? _done;

  Future<void> _onSuccess(PaymentSuccessResponse r) async {
    final say = Billing.I.onMessage;
    Billing.I.step.value = 'Payment received. Opening your pass…\nPlease wait, do not close the app.';
    var ok = false;
    try {
      final u = FirebaseAuth.instance.currentUser!;
      final res = await http
          .post(Uri.parse('$payApi/verify'),
              headers: {'content-type': 'application/json'},
              body: jsonEncode({
                'idToken': await u.getIdToken(),
                'razorpay_order_id': r.orderId,
                'razorpay_payment_id': r.paymentId,
                'razorpay_signature': r.signature,
              }))
          .timeout(const Duration(seconds: 25));
      ok = res.statusCode == 200;
    } catch (_) {}
    Billing.I.step.value = null;
    Billing.I.onGranted?.call();
    Billing.I.track(ok ? 'razorpay-paid' : 'razorpay-not-confirmed', _productId, where: 'razorpay', gateway: 'razorpay',
        detail: ok ? 'Razorpay payment ${r.paymentId} (order ${r.orderId}) confirmed by our server. Pass opened.'
            : 'Razorpay took payment ${r.paymentId} (order ${r.orderId}) but our server check failed. Razorpay\'s webhook should open the pass within a minute.');
    if (ok) {
      Billing.I.recordIntent('paid', Billing.I.keyOf(_productId), {'failedAt': '', 'lastError': ''});
      Billing.I.unlocked.value = Billing.I.passName(_productId);
    } else {
      // Razorpay has the money; its server message (webhook) opens the pass in a minute even if this check failed
      say?.call('Payment received (${r.paymentId}). Your pass opens within a minute. Please do not pay again.');
      Future<void>.delayed(const Duration(seconds: 40), () => Billing.I.onGranted?.call());
    }
    _done?.complete();
  }

  void _onError(PaymentFailureResponse r) {
    Billing.I.recordIntent('failed', Billing.I.keyOf(_productId), {'failedAt': 'razorpay-app', 'lastError': '${r.code} ${r.message ?? ''}'.trim()});
    final cancelled = r.code == Razorpay.PAYMENT_CANCELLED;
    Billing.I.track(cancelled ? 'razorpay-cancelled' : 'razorpay-failed', _productId, where: 'razorpay', gateway: 'razorpay',
        detail: cancelled ? 'Student closed Razorpay without paying.' : 'Razorpay error ${r.code}: ${r.message ?? ''}');
    Billing.I.onMessage?.call(cancelled
        ? 'Payment cancelled. You have not been charged.'
        : 'Payment not completed. If money was taken, Razorpay returns it within 5-7 days, or your pass opens by itself. Please try again.');
    _done?.complete();
  }

  /// The student's state (Google Play works out tax by state). Asked once, kept on the phone.
  Future<String?> _askState() async {
    final p = await SharedPreferences.getInstance();
    final saved = p.getString('ucb_state');
    if (saved != null && indiaStates.contains(saved)) return saved;
    final ctx = appNavigator.currentContext;
    if (ctx == null) return null;
    final pick = await showModalBottomSheet<String>(
      context: ctx,
      isScrollControlled: true,
      showDragHandle: true,
      builder: (c) => SafeArea(
        child: SizedBox(
          height: MediaQuery.of(c).size.height * 0.7,
          child: Column(children: [
            const Padding(
              padding: EdgeInsets.fromLTRB(20, 0, 20, 4),
              child: Text('Your state', style: TextStyle(fontSize: 19, fontWeight: FontWeight.w900)),
            ),
            const Padding(
              padding: EdgeInsets.fromLTRB(20, 0, 20, 8),
              child: Text('Needed once for the payment record. Asked only the first time.', textAlign: TextAlign.center, style: TextStyle(fontSize: 13.5)),
            ),
            Expanded(
              child: ListView(children: [
                for (final s in indiaStates) ListTile(title: Text(_title(s)), onTap: () => Navigator.pop(c, s)),
              ]),
            ),
          ]),
        ),
      ),
    );
    if (pick != null) await p.setString('ucb_state', pick);
    return pick;
  }
}

/// The website product that matches a Google Play product (the Razorpay order is priced and opened from it).
Future<String?> websiteCourseFor(String productId) async {
  if (productId == allMocksProduct) return 'p-all-mocks';
  if (productId == 'upgrade_full_49') return 'p-upgrade-all-1';
  if (productId == 'upgrade_full_20') return 'p-upgrade-all-2';
  for (final e in exams) {
    if (productFor(e) == productId) return 'p-${e.pass}';
  }
  if (!productId.startsWith('combo_')) return null;
  final passes = <String>{};
  for (final k in productId.substring(6).split('_')) {
    final m = exams.where((e) => e.k == k).toList();
    if (m.isEmpty) return null;
    passes.add(m.first.pass);
  }
  for (final p in await pricingProducts()) {
    if (p is! Map || p['live'] == false) continue;
    final id = '${p['id'] ?? ''}';
    if (id.startsWith('p-upgrade-') || p['grants'] is! List) continue;
    final mocks = {for (final g in p['grants'] as List) if ('$g'.endsWith('-mocks') && g != 'all-mocks') '$g'};
    if (mocks.length == passes.length && mocks.containsAll(passes)) return id;
  }
  return null;
}
