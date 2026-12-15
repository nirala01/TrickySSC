import 'dart:async';
import 'dart:convert';
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/material.dart';
import 'ui/dark.dart';
import 'ui/billing_overlay.dart';
import 'ui/soft.dart';
import 'ui/web_open.dart';
import 'package:google_fonts/google_fonts.dart';
import 'package:google_sign_in/google_sign_in.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

import 'app_update.dart';
import 'billing.dart' show playApi;
import 'data.dart';
import 'firebase_options.dart';
import 'profile.dart';
import 'screens/choose_exam.dart';
import 'screens/login.dart';
import 'screens/shell.dart';
import 'ucb.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  if (FbConfig.ready) {
    await Firebase.initializeApp(
      options: const FirebaseOptions(
        apiKey: FbConfig.apiKey,
        appId: FbConfig.appId,
        messagingSenderId: FbConfig.senderId,
        projectId: FbConfig.projectId,
        storageBucket: FbConfig.storageBucket,
      ),
    );
    bootUid = FirebaseAuth.instance.currentUser?.uid ?? ''; // TSSC-STAYIN-V1
  }
  await Catalog.init();
  await AppTheme.init(); // TSSC-DARK-V1
  runApp(const TrickyApp());
}

class TrickyApp extends StatefulWidget {
  const TrickyApp({super.key});

  @override
  State<TrickyApp> createState() => _TrickyAppState();
}

/// TSSC-DARK-V1: light and dark themes; a change of mode (Me tab, or the phone's own setting while
/// "Same as phone" is chosen) redraws every screen at once, keeping where the student is.
class _TrickyAppState extends State<TrickyApp> with WidgetsBindingObserver {
  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    AppTheme.mode.addListener(_modeChanged);
  }

  @override
  void dispose() {
    AppTheme.mode.removeListener(_modeChanged);
    WidgetsBinding.instance.removeObserver(this);
    super.dispose();
  }

  @override
  void didChangePlatformBrightness() => _modeChanged();

  void _modeChanged() {
    if (!AppTheme.resolve() || !mounted) return;
    setState(() {});
    rebuildAll(context);
  }

  static ThemeData _light() => ThemeData(
        useMaterial3: true,
        textTheme: GoogleFonts.nunitoTextTheme(),
        colorScheme: ColorScheme.fromSeed(seedColor: saffron, primary: saffron),
        scaffoldBackgroundColor: const Color(0xFFEEF2FF),
        appBarTheme: const AppBarTheme(backgroundColor: Color(0xFFEEF2FF), surfaceTintColor: Color(0xFFEEF2FF), elevation: 0, scrolledUnderElevation: 0),
      );

  static ThemeData _dark() => ThemeData(
        useMaterial3: true,
        brightness: Brightness.dark,
        textTheme: GoogleFonts.nunitoTextTheme(ThemeData(brightness: Brightness.dark).textTheme),
        colorScheme: ColorScheme.fromSeed(seedColor: saffron, primary: saffron, brightness: Brightness.dark, surface: dSurface),
        scaffoldBackgroundColor: dBg,
        canvasColor: dSurface,
        cardColor: dSurface,
        dividerColor: dLine,
        appBarTheme: const AppBarTheme(backgroundColor: dBg, surfaceTintColor: dBg, elevation: 0, scrolledUnderElevation: 0),
        dialogTheme: const DialogThemeData(backgroundColor: dSurface, surfaceTintColor: Colors.transparent),
        bottomSheetTheme: const BottomSheetThemeData(backgroundColor: dSurface, surfaceTintColor: Colors.transparent),
      );

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      navigatorKey: appNavigator, // TSSC-UCB-V1
      title: 'TrickySSC',
      debugShowCheckedModeBanner: false,
      theme: _light(),
      darkTheme: _dark(),
      themeMode: AppTheme.dark ? ThemeMode.dark : ThemeMode.light,
      builder: (context, child) => LargeScreen(child: BillingOverlay(child: child ?? const SizedBox.shrink())),
      home: FbConfig.ready ? const UpdateGate(child: AuthGate()) : const _SetupMissing(),
    );
  }
}

/// TSSC-TABLET-V1: tablets and unfolded foldables.
/// The app is drawn for a phone-sized canvas; on a large screen that canvas is scaled up to fill the whole
/// display, so text, buttons and cards grow with the screen and nothing sits small in one corner.
/// Phones (shortest side under 600) are untouched.
class LargeScreen extends StatelessWidget {
  final Widget child;
  const LargeScreen({super.key, required this.child});

  static double scaleFor(Size z) {
    if (z.shortestSide < 600) return 1;
    final s = z.height >= z.width ? z.width / 480 : z.height / 640;
    return s < 1 ? 1 : (s > 1.8 ? 1.8 : s);
  }

  @override
  Widget build(BuildContext context) {
    final mq = MediaQuery.of(context);
    final s = scaleFor(mq.size);
    if (s <= 1.02) return child;
    return SizedBox.expand(
      child: FittedBox(
        fit: BoxFit.fill,
        alignment: Alignment.topLeft,
        child: SizedBox(
          width: mq.size.width / s,
          height: mq.size.height / s,
          child: MediaQuery(
            data: mq.copyWith(
              size: mq.size / s,
              padding: mq.padding / s,
              viewPadding: mq.viewPadding / s,
              viewInsets: mq.viewInsets / s,
              devicePixelRatio: mq.devicePixelRatio * s,
            ),
            child: child,
          ),
        ),
      ),
    );
  }
}

class _SetupMissing extends StatelessWidget {
  const _SetupMissing();

  @override
  Widget build(BuildContext context) {
    return const Scaffold(
      body: Center(
        child: Padding(
          padding: EdgeInsets.all(28),
          child: Text(
            'App setup is not finished.\n\ngoogle-services.json has not been added to flutter_app/config yet.',
            textAlign: TextAlign.center,
            style: TextStyle(fontSize: 16, height: 1.4),
          ),
        ),
      ),
    );
  }
}

/// TSSC-STAYIN-V1: the account Firebase restored at start ('' = none).
String bootUid = '';
/// Sign in first, then choose an exam, then the app.
/// TSSC-STAYIN-V1: the student stays signed in. The account Firebase restored is used at once; if the first
/// answer is "no account" on a phone that was signed in before, the splash waits a few seconds for the account
/// to come back before the login screen is shown. A login that was lost anyway is noted on the account
/// (users/{uid}.appAuthLost) so the cause can be found.
class AuthGate extends StatefulWidget {
  const AuthGate({super.key});

  @override
  State<AuthGate> createState() => _AuthGateState();
}

class _AuthGateState extends State<AuthGate> {
  User? _user = FirebaseAuth.instance.currentUser;
  bool _ready = FirebaseAuth.instance.currentUser != null;
  String? _lastUid; // null until read
  bool _gotNull = false;
  Timer? _grace;
  StreamSubscription<User?>? _sub;

  @override
  void initState() {
    super.initState();
    SharedPreferences.getInstance().then((sp) {
      _lastUid = sp.getString(lastUidKey) ?? '';
      if (_gotNull && !_ready) _decideNull();
    }).catchError((_) {
      _lastUid = '';
      if (_gotNull && !_ready) _decideNull();
    });
    _sub = FirebaseAuth.instance.authStateChanges().listen((u) {
      if (!mounted) return;
      if (u != null) {
        _grace?.cancel();
        _retry?.cancel();
        final was = _user?.uid;
        setState(() {
          _user = u;
          _ready = true;
          _offline = false;
        });
        if (was != u.uid || _lastUid != u.uid) {
          _keepAsked = false;
          _remember(u);
        }
        _keepFresh(u); // TSSC-STAYIN-V3
        return;
      }
      _gotNull = true;
      if (_ready && _user == null) return;
      if (_ready) {
        // signed out while the app was open
        setState(() => _user = null);
        return;
      }
      if (_lastUid != null) _decideNull();
    });
  }

  /// First answer is "no account". Wait a little if this phone was signed in before.
  void _decideNull() {
    if (_ready || _grace != null) return;
    if ((_lastUid ?? '').isEmpty) {
      setState(() => _ready = true);
      return;
    }
    // TSSC-STAYIN-V2: some phones do not give the saved login back after the app is closed (seen on a Samsung).
    // A Google account is then signed in again silently, with no screen; only if that fails is the login shown.
    // TSSC-STAYIN-V3: an OTP account has no silent Google way back, so the login saved from our own server is
    // tried first (any account), then the silent Google sign-in.
    _grace = Timer(const Duration(seconds: 18), _giveUp);
    _restore();
  }

  Future<void> _restore() async {
    final k = await _keepSignIn();
    if (k == 1) {
      _silent = 'keep';
      await _noteLost();
      final u = FirebaseAuth.instance.currentUser;
      if (u != null) await _remember(u);
      return;
    }
    if (k == -2) {
      // TSSC-STAYIN-V4: no internet. The student is still signed in on this phone, so the login screen is not
      // shown; the app waits and tries again by itself until the internet is back.
      _grace?.cancel();
      if (!mounted || _ready) return;
      setState(() => _offline = true);
      _retry?.cancel();
      _retry = Timer(const Duration(seconds: 4), () {
        if (mounted && !_ready) _restore();
      });
      return;
    }
    if (_offline && mounted) setState(() => _offline = false);
    if (!(_grace?.isActive ?? false)) _grace = Timer(const Duration(seconds: 12), _giveUp);
    await _silentGoogle();
  }

  bool _offline = false;
  Timer? _retry;

  /// Swap the saved login for a fresh sign-in.
  /// 1 = signed in, 0 = no saved login for this account, -1 = the server refused it, -2 = could not reach the server.
  Future<int> _keepSignIn() async {
    String token;
    try {
      final sp = await SharedPreferences.getInstance();
      final parts = (sp.getString(keepKey) ?? '').split('|');
      if (parts.length != 3 || parts[0] != _lastUid || parts[2].isEmpty) return 0;
      final http.Response r;
      try {
        r = await http
            .post(Uri.parse('$playApi/restore'), headers: const {'content-type': 'application/json'}, body: jsonEncode({'keep': parts[2]}))
            .timeout(const Duration(seconds: 8));
      } catch (_) {
        return -2;
      }
      if (r.statusCode == 400 || r.statusCode == 401) return -1;
      if (r.statusCode != 200) return -2;
      final t = (jsonDecode(r.body) as Map)['token'];
      if (t is! String || t.isEmpty) return -1;
      token = t;
    } catch (_) {
      return -1;
    }
    if (_ready) return 0;
    try {
      await FirebaseAuth.instance.signInWithCustomToken(token);
      return 1;
    } on FirebaseAuthException catch (e) {
      return e.code == 'network-request-failed' ? -2 : -1;
    } catch (_) {
      return -2;
    }
  }

  bool _keepAsked = false;

  /// Save (or renew, once a week) the login from our own server while the student is signed in.
  Future<void> _keepFresh(User u) async {
    if (_keepAsked) return;
    _keepAsked = true;
    try {
      final sp = await SharedPreferences.getInstance();
      final parts = (sp.getString(keepKey) ?? '').split('|');
      final now = DateTime.now().millisecondsSinceEpoch;
      if (parts.length == 3 && parts[0] == u.uid && now - (int.tryParse(parts[1]) ?? 0) < 7 * 86400000) return;
      final idToken = await u.getIdToken();
      final r = await http
          .post(Uri.parse('$playApi/keep'), headers: const {'content-type': 'application/json'}, body: jsonEncode({'idToken': idToken}))
          .timeout(const Duration(seconds: 15));
      final k = r.statusCode == 200 ? (jsonDecode(r.body) as Map)['keep'] : null;
      if (k is String && k.isNotEmpty && FirebaseAuth.instance.currentUser?.uid == u.uid) {
        await sp.setString(keepKey, '${u.uid}|$now|$k');
      } else {
        _keepAsked = false;
      }
    } catch (_) {
      _keepAsked = false;
    }
  }

  void _giveUp() {
    if (!mounted || _ready) return;
    _grace?.cancel();
    _noteLost();
    setState(() => _ready = true);
  }

  Future<void> _silentGoogle() async {
    var how = 'none';
    try {
      final g = GoogleSignIn(serverClientId: FbConfig.webClientId.isEmpty ? null : FbConfig.webClientId);
      final acct = await g.signInSilently();
      if (acct != null && !_ready) {
        final auth = await acct.authentication;
        final cred = GoogleAuthProvider.credential(idToken: auth.idToken, accessToken: auth.accessToken);
        await FirebaseAuth.instance.signInWithCredential(cred);
        how = 'ok';
      }
    } catch (e) {
      how = 'err';
    }
    _silent = how;
    if (how == 'ok') {
      await _noteLost(); // signed in again without a screen; still noted so the cause can be found
      final u = FirebaseAuth.instance.currentUser;
      if (u != null) await _remember(u);
    } else {
      _giveUp();
    }
  }

  String _silent = '';

  Future<void> _noteLost() async {
    try {
      final sp = await SharedPreferences.getInstance();
      final d = DateTime.now().toUtc().add(const Duration(hours: 5, minutes: 30)).toIso8601String().substring(0, 16);
      await sp.setString(authLostKey, '$d|v$appVersion|boot:${bootUid.isEmpty ? 0 : 1}|was:${(_lastUid ?? '').length > 6 ? _lastUid!.substring(0, 6) : _lastUid}|silent:$_silent');
    } catch (_) {}
  }

  Future<void> _remember(User u) async {
    try {
      final sp = await SharedPreferences.getInstance();
      _lastUid = u.uid;
      await sp.setString(lastUidKey, u.uid);
      final lost = sp.getString(authLostKey) ?? '';
      if (lost.isNotEmpty) {
        await sp.remove(authLostKey);
        await FirebaseFirestore.instance.collection('users').doc(u.uid).set({
          'appAuthLost': FieldValue.arrayUnion([lost]),
        }, SetOptions(merge: true));
      }
    } catch (_) {}
  }

  @override
  void dispose() {
    _grace?.cancel();
    _retry?.cancel();
    _sub?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    if (!_ready && _offline) {
      return _WaitNet(
        onRetry: () {
          _retry?.cancel();
          _restore();
        },
        onLogin: () {
          _retry?.cancel();
          setState(() => _offline = false);
          _giveUp();
        },
      );
    }
    if (!_ready) return const BrandSplash();
    final user = _user;
    if (user == null) return const LoginScreen();
    return ProfileGate(key: ValueKey(user.uid), user: user, child: ExamGate(user: user));
  }
}

/// TSSC-STAYIN-V4: shown instead of the login screen when a signed-in phone has no internet at start.
class _WaitNet extends StatelessWidget {
  final VoidCallback onRetry, onLogin;
  const _WaitNet({required this.onRetry, required this.onLogin});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: Center(
          child: Padding(
            padding: const EdgeInsets.all(28),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                Icon(Icons.wifi_off_rounded, size: 56, color: fgc(saffron)),
                const SizedBox(height: 16),
                const Text('No internet', style: TextStyle(fontSize: 22, fontWeight: FontWeight.w800)),
                const SizedBox(height: 8),
                Text('You are still signed in. Turn on the internet and the app will open by itself.',
                    textAlign: TextAlign.center, style: TextStyle(fontSize: 15, height: 1.4, color: fgc(const Color(0xFF475569)))),
                const SizedBox(height: 20),
                const SizedBox(width: 22, height: 22, child: CircularProgressIndicator(strokeWidth: 2.5)),
                const SizedBox(height: 20),
                FilledButton(onPressed: onRetry, child: const Text('Try again')),
                TextButton(onPressed: onLogin, child: const Text('Log in with another account')),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class ExamGate extends StatefulWidget {
  final User user;
  const ExamGate({super.key, required this.user});

  @override
  State<ExamGate> createState() => _ExamGateState();
}

class _ExamGateState extends State<ExamGate> {
  bool _loaded = false;
  Exam? _exam, _last;

  @override
  void initState() {
    super.initState();
    Prefs.exam().then((k) {
      if (!mounted) return;
      setState(() {
        _exam = examByKey(k);
        _loaded = true;
      });
    });
  }

  void _pick(Exam e) {
    if (e.web.isNotEmpty) {
      openWebInApp(e.web); // TSSC-OPEN-V2: a course the app has no screens for opens its page inside the app
      return;
    }
    Prefs.setExam(e.k);
    setState(() => _exam = e);
  }

  @override
  Widget build(BuildContext context) {
    if (!_loaded) return const BrandSplash();
    final exam = _exam;
    if (exam == null) {
      final last = _last;
      return PopScope(
        canPop: last == null,
        onPopInvokedWithResult: (didPop, _) {
          if (!didPop && last != null) setState(() => _exam = last);
        },
        child: ValueListenableBuilder<int>(valueListenable: catalogVersion, builder: (_, __, ___) => ChooseExamScreen(onPick: _pick)),
      );
    }
    subjExam = exam.id; // TSSC-OPEN-V2: the catalog subjects of this course apply
    return AppShell(
        key: ValueKey(exam.k),
        user: widget.user,
        exam: exam,
        onChangeExam: () => setState(() {
              _last = exam;
              _exam = null;
            }));
  }
}

/// Shown while the app starts: the same look as the Android splash, then the soft theme.
class BrandSplash extends StatelessWidget {
  const BrandSplash({super.key});

  @override
  Widget build(BuildContext context) => Container(
        decoration: softBg,
        child: Scaffold(
          backgroundColor: Colors.transparent,
          body: Center(
            child: Column(mainAxisSize: MainAxisSize.min, children: [
              Container(
                decoration: BoxDecoration(shape: BoxShape.circle, boxShadow: [BoxShadow(color: const Color(0xFFFF6B00).withValues(alpha: .35), blurRadius: 30, offset: const Offset(0, 12))]),
                child: Image.asset('assets/logo.png', width: 110, height: 110),
              ),
              const SizedBox(height: 18),
              Text.rich(TextSpan(children: [
                TextSpan(text: 'Tricky', style: baloo(34)),
                TextSpan(text: 'SSC', style: baloo(34, color: const Color(0xFFFF6B00))),
              ])),
              const SizedBox(height: 2),
              Text('Mocks · PYQs · Chapter tests', style: TextStyle(color: fgc(softMuted), fontWeight: FontWeight.w700)),
              const SizedBox(height: 26),
              const SizedBox(width: 26, height: 26, child: CircularProgressIndicator(strokeWidth: 3, color: Color(0xFFFF6B00))),
            ]),
          ),
        ),
      );
}

/// TSSC-MUSTUPDATE-V1: when catalog.json asks for a newer version than this build ("minVersion") and Google Play
/// has one, the app shows only an "Update to continue" page. It replaces the home screen, so a test that is
/// already open stays open. If Play cannot be asked or has nothing newer, the student is let in as usual.
class UpdateGate extends StatefulWidget {
  final Widget child;
  const UpdateGate({super.key, required this.child});

  @override
  State<UpdateGate> createState() => _UpdateGateState();
}

class _UpdateGateState extends State<UpdateGate> with WidgetsBindingObserver {
  bool _block = false, _asking = false;

  @override
  void initState() {
    super.initState();
    WidgetsBinding.instance.addObserver(this);
    catalogVersion.addListener(_look);
    _look();
  }

  @override
  void dispose() {
    WidgetsBinding.instance.removeObserver(this);
    catalogVersion.removeListener(_look);
    super.dispose();
  }

  @override
  void didChangeAppLifecycleState(AppLifecycleState state) {
    if (state == AppLifecycleState.resumed) _look();
  }

  Future<void> _look() async {
    if (!mustUpdate) {
      if (_block && mounted) setState(() => _block = false);
      return;
    }
    if (_block || _asking) return;
    _asking = true;
    var has = false;
    try {
      has = await AppUpdater.check().timeout(const Duration(seconds: 8), onTimeout: () => false);
    } catch (_) {}
    _asking = false;
    if (mounted && has && mustUpdate) setState(() => _block = true);
  }

  @override
  Widget build(BuildContext context) {
    if (!_block) return widget.child;
    return Container(
      decoration: softBg,
      child: Scaffold(
        backgroundColor: Colors.transparent,
        body: SafeArea(
          child: Center(
            child: Padding(
              padding: const EdgeInsets.all(22),
              child: Container(
                padding: const EdgeInsets.fromLTRB(20, 24, 20, 20),
                decoration: softCard(radius: 22, glow: const Color(0xFFFF6B00)),
                child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  Image.asset('assets/logo.png', width: 72, height: 72),
                  const SizedBox(height: 14),
                  Text('Update to continue', textAlign: TextAlign.center, style: baloo(24)),
                  const SizedBox(height: 6),
                  Text('A new version of TrickySSC is ready. Please update the app to keep using it. Your tests, passes and progress stay safe.',
                      textAlign: TextAlign.center, style: TextStyle(color: fgc(softMuted), fontWeight: FontWeight.w600, height: 1.4)),
                  const SizedBox(height: 18),
                  Builder(
                    builder: (c) => FilledButton.icon(
                      onPressed: () => AppUpdater.update(c),
                      style: FilledButton.styleFrom(backgroundColor: const Color(0xFFFF6B00), minimumSize: const Size.fromHeight(52), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
                      icon: const Icon(Icons.system_update_rounded),
                      label: const Text('Update now', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
                    ),
                  ),
                ]),
              ),
            ),
          ),
        ),
      ),
    );
  }
}
