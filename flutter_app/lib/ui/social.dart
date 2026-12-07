// TSSC-SOCIAL-V1 (2026-12-02): Telegram and YouTube links, the same channels the website shows
// (a strip on Home, two rows in the Me tab).
import 'package:flutter/material.dart';
import 'dark.dart';
import 'package:url_launcher/url_launcher.dart';

const telegramUrl = 'https://t.me/trickyssc';
const youtubeUrl = 'https://www.youtube.com/@trickysscofficial?sub_confirmation=1';
const telegramBlue = Color(0xFF1288D0);
const youtubeRed = Color(0xFFFF0000);

Future<void> openSocial(BuildContext context, String url) async {
  final ok = await launchUrl(Uri.parse(url), mode: LaunchMode.externalApplication).catchError((_) => false);
  if (!ok && context.mounted) {
    ScaffoldMessenger.maybeOf(context)?.showSnackBar(SnackBar(content: Text('Could not open $url')));
  }
}

/// Round Telegram mark (white plane on blue).
class TelegramMark extends StatelessWidget {
  final double size;
  const TelegramMark({super.key, this.size = 26});
  @override
  Widget build(BuildContext context) => Container(
        width: size,
        height: size,
        decoration: BoxDecoration(color: bgc(telegramBlue), shape: BoxShape.circle),
        alignment: Alignment.center,
        child: Icon(Icons.telegram, color: Colors.white, size: size * .82),
      );
}

/// YouTube mark (white play on a red rounded box).
class YoutubeMark extends StatelessWidget {
  final double size;
  const YoutubeMark({super.key, this.size = 26});
  @override
  Widget build(BuildContext context) => Container(
        width: size * 1.3,
        height: size * .92,
        decoration: BoxDecoration(color: bgc(youtubeRed), borderRadius: BorderRadius.circular(size * .26)),
        alignment: Alignment.center,
        child: Icon(Icons.play_arrow_rounded, color: Colors.white, size: size * .75),
      );
}

/// Two pill buttons side by side: Telegram and YouTube.
class SocialStrip extends StatelessWidget {
  const SocialStrip({super.key});

  Widget _pill(BuildContext context, String label, Color c1, Color c2, Widget mark, String url) => Expanded(
        child: Material(
          color: Colors.transparent,
          child: Ink(
            height: 44,
            decoration: BoxDecoration(
              gradient: LinearGradient(colors: [c1, c2]),
              borderRadius: BorderRadius.circular(999),
              boxShadow: [BoxShadow(color: c2.withValues(alpha: .28), blurRadius: 10, offset: const Offset(0, 4))],
            ),
            child: InkWell(
              borderRadius: BorderRadius.circular(999),
              onTap: () => openSocial(context, url),
              child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                Container(
                  width: 30,
                  height: 30,
                  decoration: BoxDecoration(color: bgc(Colors.white), shape: BoxShape.circle),
                  alignment: Alignment.center,
                  child: mark,
                ),
                const SizedBox(width: 8),
                Flexible(
                  child: Text(label,
                      maxLines: 1, overflow: TextOverflow.ellipsis, style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w800, fontSize: 14.5)),
                ),
              ]),
            ),
          ),
        ),
      );

  @override
  Widget build(BuildContext context) => Row(children: [
        _pill(context, 'Telegram', const Color(0xFF1288D0), const Color(0xFF0B6CAB), Icon(Icons.telegram, color: fgc(telegramBlue), size: 26), telegramUrl),
        const SizedBox(width: 8),
        _pill(context, 'YouTube', const Color(0xFFFF0000), const Color(0xFFCC0000), Icon(Icons.play_arrow_rounded, color: fgc(youtubeRed), size: 24), youtubeUrl),
      ]);
}
