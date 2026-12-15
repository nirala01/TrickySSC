// TSSC-OPEN-V2: a page of trickyssc.com opened inside the app (a browser sheet over the app, with the phone
// browser's own login), for a card or a course the app has no screen of its own for. The phone's browser app
// is the fallback when the sheet cannot open.
import 'package:url_launcher/url_launcher.dart';

Future<void> openWebInApp(String url) async {
  final u = Uri.tryParse(url);
  if (u == null || !u.hasScheme) return;
  try {
    if (await launchUrl(u, mode: LaunchMode.inAppBrowserView)) return;
  } catch (_) {}
  try {
    await launchUrl(u, mode: LaunchMode.externalApplication);
  } catch (_) {}
}
