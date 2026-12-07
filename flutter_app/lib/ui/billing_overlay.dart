// TSSC-PAYSTEPS-V1 (2026-12-03): what the student sees at every step of a payment, over whichever screen is
// open (home, plans, a test result): opening Google Play, confirming the payment, waiting for the bank.
import 'package:flutter/material.dart';
import 'dark.dart';

import '../billing.dart';
import 'soft.dart';

class BillingOverlay extends StatefulWidget {
  final Widget child;
  const BillingOverlay({super.key, required this.child});

  @override
  State<BillingOverlay> createState() => _BillingOverlayState();
}

class _BillingOverlayState extends State<BillingOverlay> {
  // "Hide" on the waiting card: hidden until the payment's state changes again
  String? _hidden;

  Widget _wait(String text) => Positioned.fill(
        child: Material(
          color: Colors.black.withValues(alpha: .45),
          child: Center(
            child: Container(
              margin: const EdgeInsets.all(32),
              padding: const EdgeInsets.fromLTRB(22, 24, 22, 22),
              decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(20)),
              child: Column(mainAxisSize: MainAxisSize.min, children: [
                const SizedBox(width: 34, height: 34, child: CircularProgressIndicator(strokeWidth: 3.2, color: Color(0xFF6D28D9))),
                const SizedBox(height: 16),
                Text(text, textAlign: TextAlign.center, style: TextStyle(fontSize: 15.5, fontWeight: FontWeight.w700, color: fgc(softInk), height: 1.4)),
              ]),
            ),
          ),
        ),
      );

  @override
  Widget build(BuildContext context) {
    return Stack(children: [
      widget.child,
      // Google Play has the payment but the bank has not confirmed it yet (UPI, net banking)
      ValueListenableBuilder<String?>(
        valueListenable: Billing.I.waiting,
        builder: (_, w, __) {
          if (w == null) _hidden = null;
          if (w == null || w == _hidden) return const SizedBox.shrink();
          return Positioned(
            left: 12,
            right: 12,
            bottom: 86 + MediaQuery.of(context).padding.bottom,
            child: Material(
              elevation: 8,
              color: bgc(const Color(0xFFFFFBEB)),
              borderRadius: BorderRadius.circular(18),
              child: Padding(
                padding: const EdgeInsets.fromLTRB(16, 14, 12, 8),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
                  Row(children: [
                    SizedBox(width: 20, height: 20, child: CircularProgressIndicator(strokeWidth: 2.6, color: Color(0xFFD97706))),
                    SizedBox(width: 12),
                    Expanded(child: Text('Waiting for Google Play to confirm your payment', style: TextStyle(fontWeight: FontWeight.w800, fontSize: 15, color: fgc(softInk)))),
                  ]),
                  const SizedBox(height: 8),
                  Text('UPI and net banking payments can take a few minutes. You can keep using the app: your pass opens by itself as soon as it is confirmed. Please do not pay again.',
                      style: TextStyle(fontSize: 13.5, height: 1.4, color: fgc(softInk))),
                  Row(mainAxisAlignment: MainAxisAlignment.end, children: [
                    TextButton(onPressed: () => setState(() => _hidden = w), child: const Text('Hide')),
                    TextButton(onPressed: Billing.I.checkNow, child: const Text('Check now')),
                  ]),
                ]),
              ),
            ),
          );
        },
      ),
      ValueListenableBuilder<bool>(
        valueListenable: Billing.I.opening,
        builder: (_, b, __) => b ? _wait('Opening Google Play…') : const SizedBox.shrink(),
      ),
      ValueListenableBuilder<bool>(
        valueListenable: Billing.I.busy,
        builder: (_, b, __) => b ? _wait('Confirming your payment…\nPlease wait, do not close the app.') : const SizedBox.shrink(),
      ),
      ValueListenableBuilder<String?>(
        valueListenable: Billing.I.step, // TSSC-UCB-V1: Razorpay steps
        builder: (_, t, __) => t != null ? _wait(t) : const SizedBox.shrink(),
      ),
    ]);
  }
}
