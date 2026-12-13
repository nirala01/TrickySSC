import 'dart:async';

import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import '../ui/dark.dart';
import 'package:flutter/services.dart';
import 'package:google_sign_in/google_sign_in.dart';
import 'package:url_launcher/url_launcher.dart';

import '../app_rating.dart';
import '../billing.dart';
import '../data.dart';
import '../ucb.dart' show appNavigator; // TSSC-LIVEPASS-V2
import '../test/engine.dart';
import 'dashboard.dart';
import 'pyq.dart';
import 'chapter_pyq.dart';
import 'dash/logic.dart';
import 'dash/pages.dart';
import 'chapters.dart';
import 'plans.dart';
import 'subject_mocks.dart';
import 'cards.dart';
import 'current_affairs.dart';
import 'report_issue.dart';
import 'about.dart';
import 'aic_screens.dart';
import '../aic.dart';
import '../app_update.dart';
import '../profile.dart' show appVersion, forgetLogin;
import '../ui/icons3d.dart';
import '../ui/soft.dart';
import '../ui/soft_list.dart';
import '../ui/levels.dart';
import '../ui/nav.dart';
import '../ui/social.dart';
import '../test/test_screen.dart';

/// The app after sign-in: Home, Mocks, PYQs and Me. Tabs stay loaded, so switching is instant.
class AppShell extends StatefulWidget {
  final User user;
  final Exam exam;
  final VoidCallback onChangeExam;
  const AppShell({super.key, required this.user, required this.exam, required this.onChangeExam});

  @override
  State<AppShell> createState() => _AppShellState();
}

class _AppShellState extends State<AppShell> {
  int _tab = 0;
  int _seenTab = 0; // the tab the last build showed: a change to 3 is one Dashboard open

  /// Dashboard tab opened: the same stamp as the website's dashboard.html (TSSC-DASHVISIT-V1),
  /// so the admin Candidates page counts app dashboard users too. appDashLastOpened = opened in the app.
  void _stampDashOpen() {
    FirebaseFirestore.instance.collection('users').doc(widget.user.uid).set({
      'dashboardLastOpened': FieldValue.serverTimestamp(),
      'dashboardOpens': FieldValue.increment(1),
      'appDashLastOpened': FieldValue.serverTimestamp(),
    }, SetOptions(merge: true)).catchError((_) {});
  }
  int _tier = 1;
  String _mockSub = ''; // Mocks tab: the subject picked ('' = full mocks)
  String _mockYear = ''; // Mocks tab: the year picked ('' = the newest series) TSSC-MOCKYEARS-V1
  bool _mockTopper = false; // Mocks tab: Topper Level picked (TSSC-LEVELS-V1)
  String _name = 'Student';
  Set<String> _owned = <String>{};
  Set<String> _attempted = <String>{};
  Map<String, Map<String, dynamic>> _last = {};
  Map<String, List<String>> _resume = {};
  int _version = 0;
  List<MockItem>? _mocks;
  List<MockItem> _cardMocks = const []; // TSSC-CARDS-V1: the tests of the Home cards' own lists
  final _rev = ValueNotifier<int>(0); // TSSC-CARDS-V1: a card's list screen redraws when this screen's data changes

  @override
  void setState(VoidCallback fn) {
    super.setState(fn);
    _rev.value++;
  }
  bool _mocksFailed = false;
  int? _price;
  // until the name and the passes are loaded, a "please wait" screen covers the app, so a paid student on a
  // slow connection never sees "Student" or a locked course first (2026-11-18)
  bool _nameReady = false, _ownedReady = false;
  bool get _ready => _nameReady && _ownedReady;
  // what was loaded last for this student in this app run: shown at once when the exam is changed,
  // so the wait screen appears only when the app is opened
  static String? _cUid;
  static String? _cName;
  static Set<String>? _cOwned;

  bool get _hasPass => _owned.contains(widget.exam.pass);

  /// Payment confirmed and pass opened: say so clearly, and offer to go straight to the mocks.
  void _onUnlocked() {
    final name = Billing.I.unlocked.value;
    if (name == null || !mounted) return;
    Billing.I.unlocked.value = null;
    // TSSC-PAYDONE-V1 (2026-12-03): close any plans / Full Access / upgrade popup still open behind the
    // payment, so "Start practising" leads to the mocks and not back to a buy popup
    Navigator.of(context).popUntil((r) => r is! PopupRoute);
    showDialog<void>(
      context: context,
      builder: (c) => AlertDialog(
        icon: Icon(Icons.check_circle_rounded, color: fgc(const Color(0xFF16A34A)), size: 48),
        title: const Text('Payment successful', textAlign: TextAlign.center),
        content: Text('Your $name is unlocked. All the best!', textAlign: TextAlign.center, style: const TextStyle(fontSize: 15.5, height: 1.4)),
        actionsAlignment: MainAxisAlignment.center,
        actions: [
          TextButton(onPressed: () => Navigator.pop(c), child: const Text('OK')),
          FilledButton(
            onPressed: () {
              Navigator.pop(c);
              setState(() {
                _mockSub = '';
                _tab = 2;
              });
            },
            child: const Text('Start practising'),
          ),
        ],
      ),
    );
  }

  void _toHome() {
    if (mounted && _tab != 0) setState(() => _tab = 0);
  }

  @override
  void dispose() {
    homeRequest.removeListener(_toHome);
    Billing.I.unlocked.removeListener(_onUnlocked);
    AppUpdater.available.removeListener(_onUpdate);
    _life?.dispose();
    _ownedSub?.cancel();
    _ownedPoll?.cancel();
    Billing.I
      ..onMessage = null
      ..onGranted = null;
    super.dispose();
  }

  @override
  void initState() {
    super.initState();
    homeRequest.addListener(_toHome);
    Billing.I.unlocked.addListener(_onUnlocked);
    Billing.I
      ..onMessage = _say
      ..onGranted = () {
        loadOwned(widget.user.uid).then((o) {
          _cOwned = o;
          if (mounted) setState(() => _setOwned(o));
        });
      }
      ..start();
    _loadMocks();
    if (_cUid == widget.user.uid) {
      if (_cName != null) { _name = _cName!; _nameReady = true; }
      if (_cOwned != null) { _setOwned(_cOwned!); _ownedReady = true; }
    } else {
      _cUid = widget.user.uid;
      _cName = null;
      _cOwned = null;
    }
    loadName(widget.user.uid, widget.user.displayName).then((n) {
      _cName = n;
      if (mounted) setState(() { _name = n; _nameReady = true; });
    }).catchError((_) {
      if (mounted) setState(() => _nameReady = true);
    });
    loadOwnedOrNull(widget.user.uid).then((o) {
      if (o != null) _cOwned = o;
      if (!mounted) return;
      setState(() { _setOwned(o ?? <String>{}); _ownedReady = true; });
      if (o != null) _welcome(o);
    }).catchError((_) {
      if (mounted) setState(() => _ownedReady = true);
    });
    // never hold the app for long: after 12 seconds it opens with whatever has loaded
    Future.delayed(const Duration(seconds: 12), () {
      if (mounted && !_ready) setState(() { _nameReady = true; _ownedReady = true; });
    });
    _loadAtt();
    _loadResume();
    _watchOwned(); // TSSC-LIVEPASS-V1
    // TSSC-LIVEPASS-V2: a safety check every 2 minutes while the app is open, in case the live watch went quiet
    _ownedPoll = Timer.periodic(const Duration(minutes: 2), (_) => _recheckOwned());
    // TSSC-INAPPUPDATE-V3: the update popup no longer waits for the account to load; it shows as soon as
    // Play says a newer version exists, and the check runs again each time the app comes back to the front
    AppUpdater.available.addListener(_onUpdate);
    _life = AppLifecycleListener(onResume: () {
      AppUpdater.check();
      _recheckOwned(force: true); // TSSC-AUDIT-V2 / TSSC-LIVEPASS-V2: always read again on coming back
      _watchOwned(); // and restart the live watch, which the phone may have paused in the background
    });
    AppUpdater.check();
    loadPrice(widget.exam).then((p) {
      if (mounted) setState(() => _price = p);
    });
  }

  /// TSSC-AUDIT-V2: back in the app (for example after buying a pass on the website): read the passes again, so a
  /// new pass opens by itself. At most once in 10 seconds (always on coming back to the app); if it cannot be read,
  /// what is shown stays as it is.
  DateTime _ownedAt = DateTime.now();

  /// TSSC-LIVEPASS-V2 (2026-12-08): every change to the passes goes through here, so screens opened earlier
  /// (they read [livePasses]) are redrawn and unlock too.
  void _setOwned(Set<String> o) {
    _owned = o;
    final before = livePasses.value;
    if (before.length == o.length && before.containsAll(o)) return;
    livePasses.value = Set.of(o);
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final nav = appNavigator.currentContext;
      if (nav != null) rebuildAll(nav);
    });
  }

  void _recheckOwned({bool force = false}) {
    if (!force && DateTime.now().difference(_ownedAt).inSeconds < 10) return;
    _ownedAt = DateTime.now();
    loadOwnedOrNull(widget.user.uid).then((o) {
      if (o == null) return;
      _cOwned = o;
      if (mounted && (o.length != _owned.length || !o.containsAll(_owned))) setState(() => _setOwned(o));
    }).catchError((_) {});
  }

  // TSSC-LIVEPASS-V1 (2026-12-05): the passes are watched live. A pass bought on the website (or opened from the
  // admin page) unlocks here by itself within a second or two; one taken back locks again. While nothing is sold
  // in the app, a newly opened pass is announced with a small popup (never over a running test).
  StreamSubscription<Set<String>>? _ownedSub;
  Timer? _ownedPoll;
  void _watchOwned() {
    // TSSC-LIVEPASS-V2: a fresh watch each time (on opening, on coming back to the app, after an error)
    _ownedSub?.cancel();
    _ownedSub = ownedLive(widget.user.uid).listen((o) {
      if (!mounted) return;
      final added = o.difference(_owned);
      final first = !_ownedReady;
      final same = o.length == _owned.length && added.isEmpty;
      _cOwned = o;
      _ownedAt = DateTime.now();
      if (same && !first) return;
      setState(() {
        _setOwned(o);
        _ownedReady = true;
      });
      if (first || added.isEmpty || sellInApp) return;
      if (!(ModalRoute.of(context)?.isCurrent ?? false)) return; // a test or another screen is open: unlock silently
      final names = [for (final e in exams) if (added.contains(e.pass)) e.name];
      final what = o.length >= exams.length && names.length > 1 ? 'Full Access is' : 'Your ${names.join(', ')} pass is';
      showDialog<void>(
        context: context,
        builder: (c) => AlertDialog(
          icon: Icon(Icons.lock_open_rounded, color: fgc(const Color(0xFF16A34A)), size: 44),
          title: const Text('Pass opened', textAlign: TextAlign.center),
          content: Text('$what now open. All the best!', textAlign: TextAlign.center, style: const TextStyle(fontSize: 15.5, height: 1.4)),
          actionsAlignment: MainAxisAlignment.center,
          actions: [FilledButton(onPressed: () => Navigator.pop(c), child: const Text('OK'))],
        ),
      );
    }, onError: (_) {
      // TSSC-LIVEPASS-V2: the watch had stopped for good on an error; now it starts again after a short wait
      Future.delayed(const Duration(seconds: 20), () {
        if (mounted) _watchOwned();
      });
    });
  }

  void _loadMocks() {
    setState(() => _mocksFailed = false);
    loadMocks(widget.exam).then((list) {
      if (mounted) {
        setState(() {
          _mocks = [for (final m in list) if (!widget.exam.isCardTier(m.tier)) m];
          _cardMocks = [for (final m in list) if (widget.exam.isCardTier(m.tier)) m];
        });
      }
    }).catchError((_) {
      if (mounted) setState(() => _mocksFailed = true);
    });
  }

  static String? _welcomed; // once per app open, per student

  AppLifecycleListener? _life;

  void _onUpdate() {
    if (AppUpdater.available.value == null) return;
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (mounted) showUpdatePopup(context);
    });
  }

  /// On entering the app: a student with no pass sees Full Access (with a link to every other pass);
  /// a paid student sees only their upgrade; full access sees nothing.
  Future<void> _welcome(Set<String> owned) async {
    if (_welcomed == widget.user.uid) return;
    _welcomed = widget.user.uid;
    // TSSC-INAPPUPDATE-V2: a waiting app update comes first, as a popup
    final upd = await AppUpdater.check().timeout(const Duration(seconds: 6), onTimeout: () => false);
    if (upd && mounted) await showUpdatePopup(context);
    if (!mounted) return;
    if (!sellInApp) {
      // TSSC-WEBONLY-V1: nothing is sold in the app, so no pass offer on entering
    } else if (owned.isEmpty) {
      await Billing.I.showFullAccessPopup(context, onExplore: () {
        if (mounted) setState(() => _tab = 1);
      });
    } else if (!exams.every((e) => owned.contains(e.pass))) {
      final q = await Billing.I.quote();
      if (mounted && q != null && q.offer) await Billing.I.showUpgradeSheet(context, widget.exam, q);
    }
    // then the All India Challenge popup (once a day, and again when its state changes)
    if (mounted) await maybeShowAicPopup(context, widget.user, widget.exam);
  }

  void _buy() {
    // TSSC-UGHOLD-V1: already holds this course's pass, but the course is on hold
    if (widget.exam.held && heldOwned.contains(widget.exam.pass)) {
      _say('Available by ${widget.exam.holdDay}. Your ${widget.exam.name} pass opens these mocks on ${widget.exam.holdDay}.');
      return;
    }
    if (!sellInApp) return _showLocked(); // TSSC-WEBONLY-V1
    Billing.I.showBuySheet(context, widget.exam);
  }

  /// TSSC-WEBONLY-V1: a locked mock while nothing is sold in the app. It only says the mock is locked and lets a
  /// student who already has access re-check it; no price, no link and no word about buying.
  void _showLocked() {
    final exam = widget.exam;
    showModalBottomSheet<void>(
      context: context,
      backgroundColor: bgc(Colors.white),
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(22))),
      builder: (c) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(22, 20, 22, 18),
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            Row(children: [
              Icon(Icons.lock_outline_rounded, size: 26, color: fgc(const Color(0xFF475569))),
              const SizedBox(width: 10),
              Expanded(child: Text('This mock is locked', style: baloo(21, color: fgc(exam.ink)))),
            ]),
            const SizedBox(height: 10),
            Text('Your account does not have access to it yet. Mocks 1 to ${exam.free} of ${exam.name} are open for everyone.',
                style: TextStyle(fontSize: 15, height: 1.45, color: fgc(const Color(0xFF334155)))),
            const SizedBox(height: 8),
            Text('Already have access? Make sure you are signed in with the same account, then tap Refresh access.',
                style: TextStyle(fontSize: 14, height: 1.45, color: fgc(const Color(0xFF64748B)))),
            const SizedBox(height: 16),
            Row(children: [
              Expanded(
                child: OutlinedButton(
                  onPressed: () async {
                    Navigator.of(c).pop();
                    final o = await loadOwnedOrNull(widget.user.uid);
                    if (!mounted) return;
                    if (o != null) {
                      _cOwned = o;
                      setState(() => _setOwned(o));
                    }
                    _say(o == null
                        ? 'Could not check right now. Please check your internet and try again.'
                        : (o.contains(exam.pass) ? 'Access found. Your ${exam.name} mocks are open.' : 'No access to these mocks on this account yet.'));
                  },
                  child: const Text('Refresh access'),
                ),
              ),
              const SizedBox(width: 10),
              Expanded(child: FilledButton(onPressed: () => Navigator.of(c).pop(), child: const Text('OK'))),
            ]),
          ]),
        ),
      ),
    );
  }

  void _say(String t) {
    if (!mounted) return;
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(content: Text(t), duration: const Duration(seconds: 4)));
  }

  void _soon(String what) {
    if (what == 'Buying a pass') return _buy();
    ScaffoldMessenger.of(context)
      ..hideCurrentSnackBar()
      ..showSnackBar(SnackBar(content: Text('$what comes in the next build.'), duration: const Duration(seconds: 2)));
  }

  Future<void> _signOut() async {
    await forgetLogin(); // TSSC-STAYIN-V1
    try {
      await GoogleSignIn().signOut();
    } catch (_) {}
    await FirebaseAuth.instance.signOut();
  }

  void _loadAtt() => loadAttemptInfo(widget.user.uid).then((r) {
        if (mounted) {
          setState(() {
            _attempted = r.$1;
            _last = r.$2;
          });
        }
      });

  /// TSSC-CARDS-V1: a Home card from catalog.json: its own list of tests, or a page on trickyssc.com.
  void _openCard(CardDef c) {
    final exam = widget.exam;
    final list = c.list;
    if (c.open == 'topq') {
      // TSSC-TOPQ-V1: Top Questions — the Chapter PYQs screens on the /top-questions/ lists
      Navigator.of(context).push(MaterialPageRoute(
        builder: (_) => ChapterPyqScreen(user: widget.user, exam: exam, paid: _owned.isNotEmpty, attempted: _attempted, onReturn: _afterTest, top: true),
      ));
      return;
    }
    if (list == null) {
      launchUrl(Uri.parse(c.url), mode: LaunchMode.externalApplication).catchError((_) => false);
      return;
    }
    final tier = exam.tierOfTag(list.tag);
    Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => CardScreen(
        exam: exam,
        card: c,
        list: list,
        tier: tier,
        rev: _rev,
        mocks: () => _mocks == null ? null : _cardMocks.where((m) => m.tier == tier).toList(),
        failed: () => _mocksFailed,
        hasPass: () => _hasPass,
        attempted: () => _attempted,
        last: () => _last,
        isOpen: _open,
        resuming: _resuming,
        onStart: _mockTap,
        onRetake: _startMock,
        onLocked: () => _soon('Buying a pass'),
        onRetry: _loadMocks,
      ),
    ));
  }

  void _mockTap(MockItem m) {
    final exam = widget.exam;
    if (_open(m) && !_resuming(m) && isAttempted(_attempted, exam, m)) {
      showDoneSheet(context, user: widget.user, exam: exam, a: _last[mockBase(exam, m)], title: '${exam.name} ${mockYearTag(exam, m)}${tierWord(m.tier, exam)}${cardWord(exam, m.tier, m.n)}${itemWord(exam, m.tier)} ${mockNo(exam, m)}', onRetake: () => _startMock(m));
    } else {
      _startMock(m);
    }
  }

  bool _open(MockItem m) => _hasPass || isFreeMock(widget.exam, m);

  void _loadResume() => loadInProgress(widget.user.uid).then((r) {
        if (mounted) setState(() => _resume = r);
      });

  bool _resuming(MockItem m) => _resume.containsKey(mockBase(widget.exam, m));

  Future<void> _startMock(MockItem m) async {
    final exam = widget.exam;
    if (!_open(m)) {
      _buy();
      return;
    }
    String lang = m.en ? 'en' : 'hi';
    String partD = lang;
    final both = m.en && m.hi;
    final saved = _resume[mockBase(exam, m)];
    if (saved != null) {
      lang = saved[0];
      partD = saved[1].isEmpty ? lang : saved[1];
    } else if (both || exam.partD) {
      final picked = await showModalBottomSheet<List<String>>(
        context: context,
        backgroundColor: bgc(Colors.white),
        shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(20))),
        builder: (c) {
          var l = lang, d = partD;
          return StatefulBuilder(builder: (c, set) {
            Widget opt(String label, bool on, VoidCallback tap) => Expanded(
                  child: Material(
                    color: bgc(on ? Color.lerp(Colors.white, exam.c2, 0.3) : const Color(0xFFF1F5F9)),
                    borderRadius: BorderRadius.circular(12),
                    child: InkWell(
                      borderRadius: BorderRadius.circular(12),
                      onTap: tap,
                      child: Container(
                        height: 48,
                        alignment: Alignment.center,
                        decoration: BoxDecoration(borderRadius: BorderRadius.circular(12), border: Border.all(color: lnc(on ? exam.c1 : Colors.transparent), width: 2)),
                        child: Text(label, style: TextStyle(fontWeight: FontWeight.w800, color: fgc(on ? exam.c1 : const Color(0xFF334155)))),
                      ),
                    ),
                  ),
                );
            return SafeArea(
              child: Padding(
                padding: const EdgeInsets.fromLTRB(16, 16, 16, 12),
                child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  Text('${exam.name} ${exam.isCardTier(m.tier) ? tierWord(m.tier, exam) : ''}${cardWord(exam, m.tier, m.n)}${itemWord(exam, m.tier)} ${mockNo(exam, m)}', style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w800)),
                  const SizedBox(height: 12),
                  if (both) ...[
                    Text('Paper language', style: TextStyle(fontWeight: FontWeight.w700, color: fgc(const Color(0xFF475569)))),
                    const SizedBox(height: 6),
                    Row(children: [
                      opt('English', l == 'en', () => set(() { if (d == l) d = 'en'; l = 'en'; })),
                      const SizedBox(width: 8),
                      opt('हिंदी', l == 'hi', () => set(() { if (d == l) d = 'hi'; l = 'hi'; })),
                    ]),
                    const SizedBox(height: 12),
                  ],
                  if (exam.partD && both) ...[
                    Text('Part D (Q61–80)', style: TextStyle(fontWeight: FontWeight.w700, color: fgc(const Color(0xFF475569)))),
                    const SizedBox(height: 6),
                    Row(children: [
                      opt('English', d == 'en', () => set(() => d = 'en')),
                      const SizedBox(width: 8),
                      opt('Hindi', d == 'hi', () => set(() => d = 'hi')),
                    ]),
                    const SizedBox(height: 12),
                  ],
                  FilledButton(
                    onPressed: () => Navigator.pop(c, [l, d]),
                    style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(50), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
                    child: const Text('Continue', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
                  ),
                ]),
              ),
            );
          });
        },
      );
      if (picked == null || !mounted) return;
      lang = picked[0];
      partD = picked[1];
    }
    final mockId = '${mockBase(exam, m)}_$lang';
    await Navigator.of(context).push(MaterialPageRoute(
      builder: (_) => TestFlow(
        user: widget.user,
        exam: exam,
        mockId: mockId,
        lang: lang,
        partD: exam.partD ? partD : null,
        paid: _owned.isNotEmpty,
        title: '${exam.name} ${mockYearTag(exam, m)}${exam.isCardTier(m.tier) ? tierWord(m.tier, exam) : ''}${cardWord(exam, m.tier, m.n)}${itemWord(exam, m.tier)} ${mockNo(exam, m)}',
      ),
    ));
    _afterTest();
  }

  void _afterTest() {
    _loadAtt();
    if (mounted) AppRating.maybeAsk(context, widget.exam.id); // TSSC-APPRATING-V1
    _loadResume();
    if (mounted) setState(() => _version++);
  }

  DateTime? _backAt; // TSSC-BACKEXIT-V1

  @override
  Widget build(BuildContext context) {
    if (_tab != _seenTab) {
      if (_tab == 3) _stampDashOpen();
      _seenTab = _tab;
    }
    final exam = widget.exam;
    final first = _name.split(' ').first;
    final mocks = _mocks ?? const <MockItem>[];
    return PopScope(
      canPop: false,
      onPopInvokedWithResult: (didPop, _) {
        if (didPop) return;
        if (_tab == 0) {
          // TSSC-BACKEXIT-V1: Back on Home closes the app (press twice), instead of looping to the exam picker.
          final now = DateTime.now();
          if (_backAt != null && now.difference(_backAt!) < const Duration(seconds: 2)) {
            SystemNavigator.pop();
            return;
          }
          _backAt = now;
          ScaffoldMessenger.of(context)
            ..hideCurrentSnackBar()
            ..showSnackBar(const SnackBar(content: Text('Press back again to exit'), duration: Duration(seconds: 2)));
        } else {
          setState(() => _tab = 0);
        }
      },
      child: Stack(children: [examTheme(context, exam, Container(decoration: softBg, child: Scaffold(
      backgroundColor: Colors.transparent,
      appBar: AppBar(
        backgroundColor: Colors.transparent,
        surfaceTintColor: Colors.transparent,
        scrolledUnderElevation: 0,
        automaticallyImplyLeading: false,
        // TSSC-HOME-TILES-V1: purple header on the Home tab
        foregroundColor: fgc(_tab == 0 ? Colors.white : null),
        iconTheme: _tab == 0 ? const IconThemeData(color: Colors.white) : null,
        systemOverlayStyle: _tab == 0 ? SystemUiOverlayStyle.light : null,
        flexibleSpace: _tab == 0
            ? Container(
                decoration: const BoxDecoration(
                  gradient: LinearGradient(colors: [Color(0xFF6D28D9), Color(0xFF4C1D95)], begin: Alignment.topLeft, end: Alignment.bottomRight),
                  borderRadius: BorderRadius.vertical(bottom: Radius.circular(22)),
                ),
              )
            : null,
        leading: IconButton(
          tooltip: _tab == 0 ? 'Change exam' : 'Back',
          icon: const Icon(Icons.arrow_back_rounded),
          onPressed: () => _tab == 0 ? widget.onChangeExam() : setState(() => _tab = 0),
        ),
        titleSpacing: 0,
        toolbarHeight: 58,
        title: InkWell(
          borderRadius: BorderRadius.circular(20),
          onTap: widget.onChangeExam,
          child: Padding(
            padding: const EdgeInsets.symmetric(vertical: 6, horizontal: 4),
            child: Row(mainAxisSize: MainAxisSize.min, children: [
              Icon3D(exam.icon3d, size: 32),
              const SizedBox(width: 8),
              Flexible(child: Text(exam.name, maxLines: 1, overflow: TextOverflow.ellipsis, style: _tab == 0 ? baloo(21, color: Colors.white) : baloo(24))),
              const SizedBox(width: 2),
              Icon(Icons.expand_more, size: 24, color: fgc(_tab == 0 ? Colors.white : exam.c1)),
            ]),
          ),
        ),
        actions: [
          if (_tab != 1 && sellInApp) // TSSC-WEBONLY-V1: no Plans while nothing is sold in the app
            Padding(
              padding: const EdgeInsets.only(right: 6),
              child: Center(
                child: Tooltip(
                  message: 'Plans',
                  child: InkWell(
                    borderRadius: BorderRadius.circular(14),
                    onTap: () => setState(() => _tab = 1),
                    child: Container(
                      width: 38,
                      height: 38,
                      decoration: BoxDecoration(
                        gradient: const LinearGradient(colors: [Color(0xFFFDE68A), Color(0xFFF59E0B)], begin: Alignment.topLeft, end: Alignment.bottomRight),
                        borderRadius: BorderRadius.circular(14),
                        boxShadow: const [BoxShadow(color: Color(0x40F59E0B), blurRadius: 10, offset: Offset(0, 4))],
                      ),
                      child: const Icon(Icons.workspace_premium, color: Colors.white, size: 22),
                    ),
                  ),
                ),
              ),
            ),
          // TSSC-DARK-V3: dark mode On / Off in one tap, on every tab
          DarkToggle(color: _tab == 0 ? Colors.white : null),
          if (_tab == 0)
            Padding(
              padding: const EdgeInsets.only(right: 12),
              child: Center(child: NameCard(name: first, color: exam.c1, onTap: () => setState(() => _tab = 5))),
            )
          else
            IconButton(tooltip: 'Home', icon: const Icon(Icons.home_rounded), onPressed: () => setState(() => _tab = 0)),
        ],
      ),
      body: IndexedStack(
        index: (!sellInApp && _tab == 1) ? 0 : _tab, // TSSC-WEBONLY-V1: the Plans tab is not shown
        children: [
          _HomeTab(
            user: widget.user,
            exam: exam,
            hasPass: _hasPass,
            price: (_owned.isNotEmpty || !sellInApp) ? null : _price, // paid students see only the Full Access upgrade; web-only: no prices
            mocks: mocks,
            loaded: _mocks != null,
            attempted: _attempted,
            isOpen: _open,
            resuming: _resuming,
            onMocks: () => setState(() => _tab = 2),
            onDashboard: () => setState(() => _tab = 3),
            onPyq: () => setState(() => _tab = 4),
            onSubjects: () => Navigator.of(context).push(MaterialPageRoute(
              builder: (_) => SubjectMocksScreen(
                user: widget.user,
                exam: exam,
                mocks: _mocks ?? const [],
                hasPass: _hasPass,
                paid: _owned.isNotEmpty,
                attempted: _attempted,
                onReturn: _afterTest,
                onBuy: () => _buy(),
              ),
            )),
            onCa: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => CurrentAffairsScreen(user: widget.user, exam: exam, paid: _owned.isNotEmpty, attempted: _attempted, onReturn: _afterTest))),
            onChapterPyq: () => Navigator.of(context).push(MaterialPageRoute(
              builder: (_) => ChapterPyqScreen(user: widget.user, exam: exam, paid: _owned.isNotEmpty, attempted: _attempted, onReturn: _afterTest),
            )),
            onChapters: () => Navigator.of(context).push(MaterialPageRoute(
              builder: (_) => ChapterSubjectsScreen(user: widget.user, exam: exam, paid: _owned.isNotEmpty, attempted: _attempted, onReturn: _afterTest),
            )),
            onCard: _openCard,
            onStart: _startMock,
            onSoon: _soon,
          ),
          PlansTab(exam: exam, owned: _owned),
          if (_mockSub.isNotEmpty && (_tier == 1 || _tier == 2) && _mocks != null)
            // Mocks tab, one subject picked: the subject-wise list, with a "Full mock" chip to come back
            SubjectMocksScreen(
              key: ValueKey('mock-sub-${exam.id}'),
              embedded: true,
              initialSubject: _mockSub,
              tier: _tier,
              onTier: (t) => setState(() => _tier = t),
              year: _mockYear,
              onYear: (y) => setState(() => _mockYear = y),
              onFull: () => setState(() => _mockSub = ''),
              user: widget.user,
              exam: exam,
              mocks: _mocks ?? const [],
              hasPass: _hasPass,
              paid: _owned.isNotEmpty,
              attempted: _attempted,
              onReturn: _afterTest,
              onBuy: () => _buy(),
            )
          else
          _MocksTab(
            // the Challenge Mock card is on Home only (not on the Mocks tab)
            onSubject: (k) => setState(() => _mockSub = k),
            exam: exam,
            mocks: _mocks,
            failed: _mocksFailed,
            hasPass: _hasPass,
            price: (_owned.isNotEmpty || !sellInApp) ? null : _price, // paid students see only the Full Access upgrade; web-only: no prices
            tier: _tier,
            year: _mockYear,
            onYear: (y) => setState(() => _mockYear = y),
            topper: _mockTopper,
            onLevel: (t) => setState(() => _mockTopper = t),
            attempted: _attempted,
            isOpen: _open,
            resuming: _resuming,
            onTier: (t) => setState(() => _tier = t),
            onStart: _mockTap,
            onRetake: _startMock,
            last: _last,
            onSoon: _soon,
            onRetry: _loadMocks,
          ),
          DashboardTab(user: widget.user, exam: exam, version: _version, onMocks: () => setState(() => _tab = 2)),
          PyqTab(
            user: widget.user,
            exam: exam,
            attempted: _attempted,
            resume: _resume,
            last: _last,
            paid: _owned.isNotEmpty,
            onReturn: _afterTest,
          ),
          _MeTab(name: _name, exam: exam, onChangeExam: widget.onChangeExam, onSignOut: _signOut, onDashboard: () => setState(() => _tab = 3)),
        ],
      ),
      bottomNavigationBar: NavigationBar(
        height: 64,
        backgroundColor: bgc(Colors.white),
        surfaceTintColor: bgc(Colors.white),
        indicatorColor: bgc(Color.lerp(Colors.white, exam.c1, 0.16)),
        // TSSC-WEBONLY-V1: without the Plans tab the bar has one place less; _tab keeps its usual numbers
        selectedIndex: sellInApp ? _tab : (_tab <= 1 ? 0 : _tab - 1),
        onDestinationSelected: (i) => setState(() => _tab = sellInApp ? i : (i == 0 ? 0 : i + 1)),
        destinations: [
          const NavigationDestination(icon: Icon(Icons.home_outlined), selectedIcon: Icon(Icons.home), label: 'Home'),
          if (sellInApp) const NavigationDestination(icon: Icon(Icons.workspace_premium_outlined), selectedIcon: Icon(Icons.workspace_premium), label: 'Plans'),
          const NavigationDestination(icon: Icon(Icons.track_changes_outlined), selectedIcon: Icon(Icons.track_changes), label: 'Mocks'),
          const NavigationDestination(icon: Icon(Icons.insights_outlined), selectedIcon: Icon(Icons.insights), label: 'Dashboard'),
          const NavigationDestination(icon: Icon(Icons.description_outlined), selectedIcon: Icon(Icons.description), label: 'PYQs'),
          NavigationDestination(
            icon: ValueListenableBuilder<int?>(
              valueListenable: AppUpdater.available,
              builder: (_, v, __) => Badge(isLabelVisible: v != null, child: const Icon(Icons.person_outline)),
            ),
            selectedIcon: ValueListenableBuilder<int?>(
              valueListenable: AppUpdater.available,
              builder: (_, v, __) => Badge(isLabelVisible: v != null, child: const Icon(Icons.person)),
            ),
            label: 'Me',
          ),
        ],
      ),
    ))),
        if (!_ready) _wait('Please wait while we load your account…', opaque: true),
        // TSSC-PAYSTEPS-V1: the payment layers (opening Google Play, confirming, waiting for the bank) are drawn
        // over every screen by BillingOverlay (ui/billing_overlay.dart), not only over this one.
      ]),
    );
  }

  /// A "please wait" layer over the whole screen. [opaque]: nothing behind it shows.
  Widget _wait(String text, {bool opaque = false}) => Positioned.fill(
        child: Material(
          color: bgc(opaque ? softBgMid : Colors.black.withValues(alpha: .45)),
          child: Center(
            child: Container(
              margin: const EdgeInsets.all(32),
              padding: const EdgeInsets.fromLTRB(22, 24, 22, 22),
              decoration: BoxDecoration(color: bgc(Colors.white), borderRadius: BorderRadius.circular(20)),
              child: Column(mainAxisSize: MainAxisSize.min, children: [
                SizedBox(width: 34, height: 34, child: CircularProgressIndicator(strokeWidth: 3.2, color: widget.exam.c1)),
                const SizedBox(height: 16),
                Text(text, textAlign: TextAlign.center, style: TextStyle(fontSize: 15.5, fontWeight: FontWeight.w700, color: fgc(softInk), height: 1.4)),
              ]),
            ),
          ),
        ),
      );
}

/// The pass banner: price and Unlock for non-owners, "Pass active" for owners.
class _PassCard extends StatelessWidget {
  final Exam exam;
  final bool hasPass;
  final int? price;
  final String title;
  final String sub;
  final VoidCallback onTap;
  final bool plain;
  const _PassCard({required this.exam, required this.hasPass, required this.price, required this.title, required this.sub, required this.onTap, this.plain = false});

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.transparent,
      child: Ink(
        decoration: plain
            ? softCard(radius: 20, glow: const Color(0xFF6D28D9))
            : BoxDecoration(
                borderRadius: BorderRadius.circular(24),
                gradient: LinearGradient(colors: [Color.lerp(exam.c1, Colors.white, 0.22)!, exam.c1], begin: Alignment.topLeft, end: Alignment.bottomRight),
                boxShadow: [BoxShadow(color: exam.c1.withValues(alpha: .28), blurRadius: 22, offset: const Offset(0, 10))],
              ),
        child: InkWell(
          borderRadius: BorderRadius.circular(24),
          onTap: onTap,
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 15),
            child: Row(children: [
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(title, maxLines: 1, overflow: TextOverflow.ellipsis, style: plain ? baloo(19) : baloo(20, color: Colors.white)),
                  const SizedBox(height: 2),
                  Text(sub, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(color: fgc(plain ? softMuted : const Color(0xEEFFFFFF)), fontSize: 14, fontWeight: FontWeight.w600)),
                ]),
              ),
              const SizedBox(width: 8),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 9),
                decoration: BoxDecoration(color: bgc(!plain ? Colors.white : (hasPass ? const Color(0xFFDDF5EA) : const Color(0xFF6D28D9))), borderRadius: BorderRadius.circular(plain ? 999 : 14)),
                child: Text(hasPass ? '✓ Active' : (price == null ? 'Unlock' : 'Unlock ₹$price'), style: TextStyle(color: fgc(!plain ? exam.c1 : (hasPass ? const Color(0xFF0B6B49) : Colors.white)), fontWeight: FontWeight.w900, fontSize: 14.5)),
              ),
            ]),
          ),
        ),
      ),
    );
  }
}

class _HomeTab extends StatelessWidget {
  final User user;
  final Exam exam;
  final bool hasPass;
  final int? price;
  final List<MockItem> mocks;
  final bool loaded;
  final Set<String> attempted;
  final bool Function(MockItem) isOpen;
  final bool Function(MockItem) resuming;
  final VoidCallback onMocks;
  final VoidCallback onDashboard;
  final VoidCallback onPyq;
  final VoidCallback onChapters;
  final VoidCallback onChapterPyq;
  final VoidCallback onSubjects;
  final VoidCallback onCa;
  final void Function(CardDef) onCard; // TSSC-CARDS-V1
  final void Function(MockItem) onStart;
  final void Function(String) onSoon;
  const _HomeTab({
    required this.user,
    required this.exam,
    required this.hasPass,
    required this.price,
    required this.mocks,
    required this.loaded,
    required this.attempted,
    required this.isOpen,
    required this.resuming,
    required this.onMocks,
    required this.onDashboard,
    required this.onPyq,
    required this.onChapters,
    required this.onChapterPyq,
    required this.onSubjects,
    required this.onCa,
    required this.onCard,
    required this.onStart,
    required this.onSoon,
  });

  @override
  Widget build(BuildContext context) {
    final live = mocks.length;
    final open = mocks.where(isOpen).length;
    final done = mocks.where((m) => isAttempted(attempted, exam, m)).length;
    MockItem? next;
    for (final m in mocks) {
      if (isOpen(m) && resuming(m)) {
        next = m;
        break;
      }
    }
    if (next == null) {
      for (final m in mocks) {
        if (isOpen(m) && !isAttempted(attempted, exam, m)) {
          next = m;
          break;
        }
      }
    }
    final resumeNext = next != null && resuming(next);
    final hasAic = (exam.id == 'ssc-cgl' && aicCgl.on) || (exam.id == 'ssc-chsl' && aicChsl.on);
    String num(int v) => loaded ? '$v' : '–';
    // "View details" on each card: what is inside, in plain words
    final passLine = hasPass ? 'Your pass is active, so every one of them is open for you.' : (sellInApp ? 'Mocks 1 to ${exam.free} are free. The ${exam.name} pass opens all of them for 1 year.' : 'Mocks 1 to ${exam.free} are free for everyone.');
    final subj = subjectChoices(exam).map((x) => x.$2).join(', ');
    // TSSC-LISTUI-V2: the exact number of mocks in each part, counted from the live list
    int tc(int t) => mocks.where((m) => m.tier == t).length;
    final tierParts = [
      if (tc(1) > 0) '${tc(1)} Tier 1',
      if (tc(2) > 0) '${tc(2)} Tier 2',
      if (tc(3) > 0) '${tc(3)} Statistics (JSO)',
      if (tc(4) > 0) '${tc(4)} Finance (AAO)',
      // TSSC-OPENCAT-V1: the course's own papers from catalog.json
      for (var i = 0; i < exam.papers.length; i++)
        if (!exam.papers[i].card && tc(11 + i) > 0) '${tc(11 + i)} ${exam.papers[i].name}',
    ];
    final split = loaded && (exam.tier2 || exam.papers.where((p) => !p.card).length > 1) && tierParts.length > 1;
    final mocksSub = !split ? exam.mocks : (exam.tier2 ? '${tc(1)} Tier 1 + ${tc(2)} Tier 2' : tierParts.take(2).join(' + '));
    // TSSC-LEVELS-V1: once a list has its Topper Level, the Mocks band says so
    final hasLevels = loaded && exam.mockLevels.any((l) => l.topper > 0 && (l.show || mocks.any((m) => (exam.paper(m.tier)?.tag ?? tierName(m.tier)) == l.list && m.n >= l.topper)));
    // TSSC-LEVELS-V2: with the levels on, the two mock bands name the tiers beside the title (no counts)
    final lvBesideSub = hasLevels && exam.tier2 ? '${exam.tier1Name} + Tier 2' : null; // section tests: Tier 1 / Tier 2 only
    // full mocks: also CBT 1 + CBT 2 (a course with a list added beside its first one)
    final lvBeside = !hasLevels ? null : (exam.tier2 ? lvBesideSub : (exam.base && exam.hasTabPapers ? [exam.tier1Name, for (final p in exam.papers) if (!p.card) p.name].join(' + ') : null));
    final dMocks = [
      if (split) '$live mocks in all: ${tierParts.join(' + ')}.' else '${exam.mocks}, full length, on the latest ${exam.name} pattern.',
      if (split) 'Full length, on the latest ${exam.name} pattern.',
      if (exam.meta.isNotEmpty) 'Each ${split && exam.tier2 ? 'Tier 1 ' : ''}mock: ${exam.meta}, the same as the real exam.',
      if (loaded && !split) '$live mocks are live now; new ones keep being added.',
      passLine,
      'Hindi and English, with a solution for every question.',
      'After each test: your score, accuracy, time taken and section-wise analysis.',
      'Leave a test half-way and resume it later from the same question.',
    ];
    final dPyq = [
      'Real question papers from previous ${exam.name} exams, exactly as asked.',
      'Attempt the full paper on the real exam clock.',
      if (exam.secTests.isEmpty && subj.isNotEmpty) 'Or attempt just one subject of a paper: $subj.',
      'Hindi and English, with solutions.',
      'Free for everyone.',
    ];
    final dChap = [
      'Short practice tests for every chapter of every subject.',
      'Two levels: Level 1 to build the basics, Level 2 at real exam level.',
      'Solutions after every test, so you learn the method.',
      'Best for fixing weak topics you find in mocks.',
      'Free for everyone.',
    ];
    final dChapPyq = [
      'Previous year questions sorted chapter by chapter.',
      'See exactly what the exam asks from each topic, and how often.',
      'Solutions with every question.',
      'Free for everyone.',
    ];
    final dSub = [
      if (exam.sectNote) 'These are not new mocks: each one is a section of a full mock.',
      'One section of a full mock on its own shorter timer.',
      if (subj.isNotEmpty) 'Sections: $subj.',
      'Good for daily practice when you do not have time for a full mock.',
      'Your score is saved separately from the full mock.',
      hasPass ? 'Your pass is active, so every section of every mock is open.' : (sellInApp ? 'Free for Mocks 1 to ${exam.free}; the pass opens the rest.' : 'Free for Mocks 1 to ${exam.free}.'),
    ];
    final dCa = [
      'Daily current affairs, updated every day.',
      'Topic-wise collections: read a topic, then attempt a short test on it.',
      'Covers the questions asked in the GK section of the exam.',
      'Free for everyone.',
    ];
    // TSSC-TABLET-V1: the six tiles, laid out 2 per row on phones and 3 per row on wide screens
    final tiles = <Widget>[
          _Tile('target', 'Full Mock tests', hasLevels ? 'Selection Level + Topper Level' : mocksSub, beside: lvBeside, const Color(0xFF1552C4), onMocks, details: dMocks, glyph: Icons.track_changes_rounded, g1: const Color(0xFF2F7BEA), g2: const Color(0xFF1552C4), tag: hasPass ? const SoftTag('PREMIUM', Color(0xFF6B4A00), Color(0xFFFDE68A)) : SoftTag('${exam.free} FREE', const Color(0xFF0B5E3F), const Color(0xFFC9F5DC))),
          if (exam.shows('pyq'))
            _Tile('paper', 'PYQs', 'Real exam papers', const Color(0xFF5B2BD1), onPyq, details: dPyq, glyph: Icons.description_outlined, g1: const Color(0xFF8B5CF6), g2: const Color(0xFF5B2BD1), tag: const SoftTag('FREE', Color(0xFF0B5E3F), Color(0xFFC9F5DC))),
          if (exam.shows('chapters'))
            _Tile('book', 'Chapter tests', '2 levels', const Color(0xFFD2560A), onChapters, details: dChap, glyph: Icons.layers_outlined, g1: const Color(0xFFF58A1F), g2: const Color(0xFFD2560A), tag: const SoftTag('FREE', Color(0xFF0B5E3F), Color(0xFFC9F5DC))),
          if (exam.shows('chapterPyq'))
            _Tile('folder', 'Chapter PYQs', 'Real questions', const Color(0xFF0B7A55), onChapterPyq, details: dChapPyq, glyph: Icons.menu_book_rounded, g1: const Color(0xFF19A974), g2: const Color(0xFF0B7A55), tag: const SoftTag('FREE', Color(0xFF0B5E3F), Color(0xFFC9F5DC))),
          if (exam.hasSubjectMocks && exam.shows('subjects'))
            _Tile('puzzle', 'Subject mocks', !hasLevels ? (exam.sectNote ? 'Sectional · not new mocks' : 'Section-wise tests') : (exam.sectNote ? 'Selection Level · not new mocks' : 'Selection Level + Topper Level'), beside: lvBesideSub, const Color(0xFFC21A55), onSubjects, details: dSub, glyph: Icons.dashboard_customize_outlined, g1: const Color(0xFFF0477B), g2: const Color(0xFFC21A55), tag: hasPass ? const SoftTag('PREMIUM', Color(0xFF6B4A00), Color(0xFFFDE68A)) : SoftTag('${exam.free} FREE', const Color(0xFF0B5E3F), const Color(0xFFC9F5DC))),
          if (exam.shows('ca'))
            _Tile('news', 'Current affairs', 'Daily · Topic-wise', const Color(0xFF4A22B3), onCa, details: dCa, glyph: Icons.emoji_events_outlined, g1: const Color(0xFF7C4DE8), g2: const Color(0xFF4A22B3), tag: const SoftTag('FREE', Color(0xFF0B5E3F), Color(0xFFC9F5DC))),
          // TSSC-CARDS-V1: extra cards from catalog.json
          for (final c in exam.cards)
            _Tile('star', c.title, c.sub, c.c2, () => onCard(c), details: c.details.isEmpty ? null : c.details, glyph: cardGlyph(c.icon), g1: c.c1, g2: c.c2,
                tag: c.tag.isEmpty ? null : (c.tag.toUpperCase() == 'PREMIUM' ? SoftTag(c.tag.toUpperCase(), const Color(0xFF6B4A00), const Color(0xFFFDE68A)) : SoftTag(c.tag.toUpperCase(), const Color(0xFF0B5E3F), const Color(0xFFC9F5DC)))),
    ];
    return LayoutBuilder(builder: (context, bc) {
      final cols = bc.maxWidth >= 840 ? 2 : 1; // TSSC-HOME-BANDS-V1
      final rows = <List<Widget>>[];
      for (var i = 0; i < tiles.length; i += cols) {
        rows.add(tiles.sublist(i, i + cols > tiles.length ? tiles.length : i + cols));
      }
      Widget row(List<Widget> r) => Row(children: [
            for (var i = 0; i < r.length; i++) ...[if (i > 0) const SizedBox(width: 8), r[i]],
          ]);
      // a short screen (a phone or tablet held sideways) cannot fit everything: it scrolls
      final scroll = bc.maxHeight < 354 + rows.length * 66;
      final top = <Widget>[
          const UpdateStrip(),
          if (sellInApp || hasPass) // TSSC-WEBONLY-V1: no "Unlock" card while nothing is sold in the app
          _PassCard(
            exam: exam,
            hasPass: hasPass,
            price: price,
            title: '${exam.name} Mock Pass',
            sub: '${exam.mocks} · Hindi & English · valid 1 year',
            onTap: () => hasPass ? onMocks() : onSoon('Buying a pass'),
            plain: true,
          ),
          const SizedBox(height: 8),
          Row(children: [
            _Stat('Mocks live', num(live), exam, color: const Color(0xFF1552C4), icon: Icons.assignment_outlined),
            const SizedBox(width: 8),
            _Stat(hasPass ? 'Unlocked' : 'Free for you', num(open), exam, color: const Color(0xFF0B7A55), icon: Icons.card_giftcard_rounded),
            const SizedBox(width: 8),
            _Stat('Attempted ›', num(done), exam, onTap: onDashboard, color: const Color(0xFFC21A55), icon: Icons.track_changes_rounded),
          ]),
          // TSSC-AIC-HOME-V2: the Challenge Mock card takes the place of the "Start Mock" card
          if (!hasAic) const SizedBox(height: 8),
          if (!hasAic)
          Material(
            color: Colors.transparent,
            child: Ink(
              decoration: softCard(radius: 20, glow: exam.c1),
              child: InkWell(
                borderRadius: BorderRadius.circular(20),
                onTap: next == null ? onMocks : () => onStart(next!),
                child: Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 11),
                  child: Row(children: [
                    Expanded(
                      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Text(
                          next == null
                              ? 'See all mocks'
                              : resumeNext ? 'Resume Mock ${mockNo(exam, next)}' : 'Start ${tierWord(next.tier, exam)}${levelWordAt(exam, next.tier, next.n)}Mock ${mockNo(exam, next)}${isFreeMock(exam, next) ? ' · free' : ''}',
                          style: baloo(19),
                        ),
                        Text(next != null && next.tier == 1 ? exam.meta : 'Full-length papers with solutions', style: TextStyle(fontSize: 14, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                      ]),
                    ),
                    Container(
                      width: 44,
                      height: 44,
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        gradient: const LinearGradient(colors: [Color(0xFF34D399), Color(0xFF059669)], begin: Alignment.topCenter, end: Alignment.bottomCenter),
                        boxShadow: [BoxShadow(color: const Color(0xFF059669).withValues(alpha: .35), blurRadius: 12, offset: const Offset(0, 5))],
                      ),
                      child: const Icon(Icons.play_arrow_rounded, color: Colors.white, size: 28),
                    ),
                  ]),
                ),
              ),
            ),
          ),
          // TSSC-AIC-HOME-V1: Challenge Mock card on SSC CGL and SSC CHSL
          if (exam.id == 'ssc-cgl' && aicCgl.on) ...[const SizedBox(height: 8), AicHomeCard(user: user, exam: exam, series: aicCgl)],
          if (exam.id == 'ssc-chsl' && aicChsl.on) ...[const SizedBox(height: 8), AicHomeCard(user: user, exam: exam, series: aicChsl)],
          const SizedBox(height: 8),
      ];
      final body = Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        mainAxisSize: scroll ? MainAxisSize.min : MainAxisSize.max,
        children: [
          ...top,
          if (scroll)
            for (var i = 0; i < rows.length; i++) ...[if (i > 0) const SizedBox(height: 8), SizedBox(height: 66, child: row(rows[i]))]
          else
            // the bands share the space left: never thinner than 58, never thicker than 80
            Expanded(
              child: LayoutBuilder(builder: (_, c) {
                final h = ((c.maxHeight - (rows.length - 1) * 8) / (rows.isEmpty ? 1 : rows.length)).clamp(58.0, 80.0);
                return SingleChildScrollView(
                  child: Column(children: [
                    for (var i = 0; i < rows.length; i++) ...[if (i > 0) const SizedBox(height: 8), SizedBox(height: h, child: row(rows[i]))],
                  ]),
                );
              }),
            ),
          // TSSC-SOCIAL-V1: Telegram and YouTube under the tiles
          const SizedBox(height: 10),
          const SocialStrip(),
        ],
      );
      return scroll
          ? SingleChildScrollView(padding: const EdgeInsets.fromLTRB(12, 10, 12, 10), child: body)
          : Padding(padding: const EdgeInsets.fromLTRB(12, 10, 12, 10), child: body);
    });
  }
}

class _Stat extends StatelessWidget {
  final String label;
  final String value;
  final Exam exam;
  final VoidCallback? onTap;
  final Color? color;
  final IconData? icon;
  const _Stat(this.label, this.value, this.exam, {this.onTap, this.color, this.icon});

  @override
  Widget build(BuildContext context) {
    return Expanded(
      child: GestureDetector(onTap: onTap, child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 9, vertical: 9),
        decoration: softCard(radius: 18),
        child: Row(children: [
          // TSSC-HOME-BANDS-V1: a small tinted icon beside each number
          if (icon != null) ...[
            Container(
              width: 34,
              height: 34,
              alignment: Alignment.center,
              decoration: BoxDecoration(color: bgc(Color.lerp(Colors.white, color ?? exam.c1, .14)), borderRadius: BorderRadius.circular(10)),
              child: Icon(icon, size: 20, color: fgc(color ?? exam.c1)),
            ),
            const SizedBox(width: 7),
          ],
          Expanded(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(value, style: baloo(22, color: fgc(color ?? exam.c1))),
              FittedBox(fit: BoxFit.scaleDown, alignment: Alignment.centerLeft, child: Text(label, maxLines: 1, style: TextStyle(fontSize: 12.5, color: fgc(softMuted), fontWeight: FontWeight.w700))),
            ]),
          ),
        ]),
      )),
    );
  }
}

class _Tile extends StatelessWidget {
  final String icon;
  final String title;
  final String sub;
  final Color accent;
  final VoidCallback onTap;
  final Widget? tag;
  final List<String>? details;
  final IconData glyph;
  final Color g1, g2;
  final String? beside; // small words right after the title ("Tier 1 + Tier 2")
  const _Tile(this.icon, this.title, this.sub, this.accent, this.onTap, {this.tag, this.details, this.beside, required this.glyph, required this.g1, required this.g2});

  void _showDetails(BuildContext context) {
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      backgroundColor: bgc(Colors.white),
      shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(24))),
      builder: (c) => SafeArea(
        child: Padding(
          padding: const EdgeInsets.fromLTRB(20, 14, 20, 16),
          child: Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
            Center(child: Container(width: 40, height: 4, decoration: BoxDecoration(color: bgc(const Color(0xFFE2E8F0)), borderRadius: BorderRadius.circular(4)))),
            const SizedBox(height: 14),
            Row(children: [
              Container(width: 48, height: 48, alignment: Alignment.center, decoration: BoxDecoration(borderRadius: BorderRadius.circular(14), gradient: LinearGradient(colors: [g1, g2], begin: Alignment.topLeft, end: Alignment.bottomRight)), child: Icon(glyph, color: Colors.white, size: 28)),
              const SizedBox(width: 12),
              Expanded(child: Text(title, style: baloo(21))),
              if (tag != null) tag!,
            ]),
            const SizedBox(height: 12),
            for (final l in details!)
              Padding(
                padding: const EdgeInsets.only(bottom: 9),
                child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Padding(padding: const EdgeInsets.only(top: 2), child: Icon(Icons.check_circle_rounded, size: 18, color: fgc(accent))),
                  const SizedBox(width: 10),
                  Expanded(child: Text(l, style: TextStyle(fontSize: 15, height: 1.4, color: fgc(softInk)))),
                ]),
              ),
            const SizedBox(height: 8),
            SizedBox(
              width: double.infinity,
              child: FilledButton(
                style: FilledButton.styleFrom(backgroundColor: bgc(accent), padding: const EdgeInsets.symmetric(vertical: 14), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
                onPressed: () {
                  Navigator.pop(c);
                  onTap();
                },
                child: Text('Open $title', style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w800)),
              ),
            ),
          ]),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    // TSSC-HOME-BANDS-V1 (2026-12-10): every Home card is a full-width glossy band: icon, name with its tag, one
    // line under it, and an arrow. "View details" is the small (i) before the arrow.
    return Expanded(
      child: Material(
        color: Colors.transparent,
        child: Ink(
          decoration: BoxDecoration(
            borderRadius: BorderRadius.circular(18),
            gradient: LinearGradient(colors: [g1, g2], begin: Alignment.centerLeft, end: Alignment.centerRight),
            boxShadow: [BoxShadow(color: g2.withValues(alpha: .30), blurRadius: 12, offset: const Offset(0, 5))],
          ),
          child: InkWell(
            borderRadius: BorderRadius.circular(18),
            onTap: onTap,
            child: ClipRRect(
              borderRadius: BorderRadius.circular(18),
              child: Stack(children: [
                // the gloss: a soft white sheen over the top half
                const Positioned(
                  left: 0,
                  right: 0,
                  top: 0,
                  child: FractionallySizedBox(
                    widthFactor: 1,
                    child: SizedBox(
                      height: 30,
                      child: DecoratedBox(decoration: BoxDecoration(gradient: LinearGradient(colors: [Color(0x38FFFFFF), Color(0x00FFFFFF)], begin: Alignment.topCenter, end: Alignment.bottomCenter))),
                    ),
                  ),
                ),
                Positioned.fill(
                  child: Padding(
                    padding: const EdgeInsets.fromLTRB(12, 6, 6, 6),
                    child: Row(children: [
                      Container(
                        width: 44,
                        height: 44,
                        alignment: Alignment.center,
                        decoration: BoxDecoration(color: const Color(0x33FFFFFF), borderRadius: BorderRadius.circular(13), border: Border.all(color: const Color(0x4DFFFFFF))),
                        child: Icon(glyph, color: Colors.white, size: 26),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: Column(mainAxisAlignment: MainAxisAlignment.center, crossAxisAlignment: CrossAxisAlignment.start, children: [
                          // title, the tiers beside it, the tag: shrinks a little when the three do not fit
                          FittedBox(
                            fit: BoxFit.scaleDown,
                            alignment: Alignment.centerLeft,
                            child: Row(mainAxisSize: MainAxisSize.min, children: [
                              Text(title, maxLines: 1, style: baloo(18.5, color: Colors.white)),
                              if (beside != null) ...[const SizedBox(width: 7), Text(beside!, maxLines: 1, style: const TextStyle(fontSize: 13, color: Colors.white, fontWeight: FontWeight.w800))],
                              if (tag != null) ...[const SizedBox(width: 8), tag!],
                            ]),
                          ),
                          // a longer line ("Sectional · not new mocks") shrinks a little to stay on one line
                          FittedBox(fit: BoxFit.scaleDown, alignment: Alignment.centerLeft, child: Text(sub, maxLines: 1, style: const TextStyle(fontSize: 13.5, color: Colors.white, fontWeight: FontWeight.w700))),
                        ]),
                      ),
                      if (details != null)
                        IconButton(
                          tooltip: 'View details',
                          visualDensity: VisualDensity.compact,
                          onPressed: () => _showDetails(context),
                          icon: const Icon(Icons.info_outline_rounded, color: Color(0xD9FFFFFF), size: 20),
                        ),
                      const Icon(Icons.chevron_right_rounded, color: Colors.white, size: 26),
                      const SizedBox(width: 2),
                    ]),
                  ),
                ),
              ]),
            ),
          ),
        ),
      ),
    );
  }
}

class _MocksTab extends StatelessWidget {
  final Exam exam;
  final List<MockItem>? mocks;
  final bool failed;
  final bool hasPass;
  final int? price;
  final int tier;
  final String year; // TSSC-MOCKYEARS-V1: the year tab picked ('' = newest)
  final void Function(String) onYear;
  final bool topper; // TSSC-LEVELS-V1: Topper Level picked (used only where the list has the two level tabs)
  final void Function(bool) onLevel;
  final Set<String> attempted;
  final bool Function(MockItem) isOpen;
  final bool Function(MockItem) resuming;
  final void Function(int) onTier;
  final void Function(String) onSubject;
  final void Function(MockItem) onStart;
  final void Function(MockItem) onRetake;
  final void Function(String) onSoon;
  final VoidCallback onRetry;
  final Map<String, Map<String, dynamic>> last;
  final Widget? top2; // shown on top of the Tier 2 list (SSC CGL: the All India Challenge entry)
  final Widget? top1; // shown on top of the Tier 1 list (SSC CHSL: the All India Challenge entry)
  final int only; // TSSC-CARDS-V1: a Home card's list: just this one list, no tabs (0 = the Mocks screen)
  const _MocksTab({
    this.top2,
    this.top1,
    this.only = 0,
    required this.onSubject,
    required this.last,
    required this.onRetake,
    required this.exam,
    required this.mocks,
    required this.failed,
    required this.hasPass,
    required this.price,
    required this.tier,
    required this.year,
    required this.onYear,
    this.topper = false,
    required this.onLevel,
    required this.attempted,
    required this.isOpen,
    required this.resuming,
    required this.onTier,
    required this.onStart,
    required this.onSoon,
    required this.onRetry,
  });

  @override
  Widget build(BuildContext context) {
    if (failed) {
      return _Placeholder(icon: Icons.wifi_off, title: 'Could not load the mocks', text: 'Check your internet and try again.', action: 'Retry', onAction: onRetry);
    }
    final all = mocks;
    if (all == null) return const Center(child: CircularProgressIndicator());
    // TSSC-OPENCAT-V1: the lists this exam has, in order (Tier 1, Tier 2, Paper II / III, then its catalog papers);
    // a tier with no list here (a course made only of catalog papers) falls back to the first one
    // TSSC-EXTRAPAPERS-V1: a list added beside the built-in one (NTPC CBT 2) has its tab before its first mock is out
    final tiersHere = only > 0
        ? <int>[only]
        : (<int>{for (final m in all) m.tier, if (exam.base && exam.hasTabPapers) ...[1, for (var i = 0; i < exam.papers.length; i++) if (!exam.papers[i].card) 11 + i]}.toList()..sort());
    final tier = only > 0 ? only : (tiersHere.isEmpty || tiersHere.contains(this.tier) || (exam.tier2 && this.tier <= 2) ? this.tier : tiersHere.first);
    final tierList = all.where((m) => m.tier == tier).toList();
    // TSSC-MOCKYEARS-V1: one year's series at a time (no "All years"); the newest opens first
    final years = mockYearsIn(exam, tierList);
    final yr = mockYearPick(years, year);
    final yearList = yr.isEmpty ? tierList : tierList.where((m) => mockYearOf(exam, m) == yr).toList();
    // TSSC-LEVELS-V1: Selection Level | Topper Level inside the year, once the list has a Topper mock
    const noLevels = MockLevel('', '', 0, 0, 0, 0, true, false, [], []);
    final lv = (only > 0 ? null : mockLevelDef(exam, tier, yr)) ?? noLevels;
    final lvTabs = only == 0 && hasLevelTabs(exam, tier, yr, tierList);
    final top = lvTabs && topper;
    final list = lvTabs ? yearList.where((m) => (m.n >= lv.topper) == top).toList() : yearList;
    final lvTotal = top ? lv.top : lv.sel;
    final lvNext = [for (final x in top ? lv.nextTop : lv.nextSel) if (x.$1 > list.length) x];
    final open = list.where(isOpen).length;
    final rows = <Widget>[];
    var offered = hasPass;
    var ri = 0;
    for (final m in list) {
      if (!offered && !isOpen(m)) {
        offered = true;
        if (sellInApp) rows.add(Padding(
          padding: const EdgeInsets.only(bottom: 12),
          child: _PassCard(
            exam: exam,
            hasPass: false,
            price: price,
            title: only > 0 ? 'Unlock with the ${exam.name} pass' : 'Unlock all ${exam.mocks}',
            sub: 'One payment · valid 1 year',
            onTap: () => onSoon('Buying a pass'),
          ),
        ));
      }
      rows.add(_MockRow(exam: exam, m: m, open: isOpen(m), free: isFreeMock(exam, m), premium: hasPass && !isFreeMock(exam, m), done: isAttempted(attempted, exam, m), resume: resuming(m), last: last[mockBase(exam, m)], onStart: onStart, onRetake: onRetake, bar: rowBar(ri++)));
    }
    // the mocks coming next, with the day each goes live
    for (final x in lvNext.take(3)) {
      rows.add(SoonRow(title: '${exam.name.replaceFirst('SSC ', '')} ${tierWord(tier, exam)}${top ? 'Topper ' : ''}${itemWord(exam, tier)} ${x.$1.toString().padLeft(2, '0')}', sub: 'Full mock · Hindi & English', on: x.$2));
    }
    final doneN = list.where((m) => isAttempted(attempted, exam, m)).length;
    final head = <Widget>[
      SoftSummary(
        icon: exam.icon3d,
        title: '$doneN of ${list.length} done',
        progress: list.isEmpty ? 0 : doneN / list.length,
        sub: hasPass ? 'All ${list.length} unlocked · Hindi & English' : '$open free · ${list.length - open} locked',
        accent: exam.c1,
        pct: true,
      ),
      const SizedBox(height: 12),
      // TSSC-LISTUI-V2: big tier buttons with the number of mocks in each
      if (only == 0 && (exam.tier2 || tiersHere.length > 1))
        Builder(builder: (_) {
          int cnt(int t) => all.where((m) => m.tier == t).length;
          final tiers = [if (exam.tier2) ...[1, 2, if (cnt(3) > 0) 3, if (cnt(4) > 0) 4], for (final t in tiersHere) if (!exam.tier2 || t > 4) t];
          final names = {1: exam.tier1Name, 2: 'Tier 2', 3: 'Statistics (JSO)', 4: 'Finance (AAO)'};
          const icons = {1: Icons.emoji_events_outlined, 2: Icons.layers_outlined, 3: Icons.bar_chart_rounded, 4: Icons.account_balance_outlined};
          return Padding(
            padding: EdgeInsets.only(bottom: tiers.length <= 2 ? 12 : 0),
            child: SoftTabs(
              items: [for (final t in tiers) ('${exam.paper(t)?.name ?? names[t] ?? 'Paper $t'} (${cnt(t)})', icons[t] ?? Icons.description_outlined)],
              index: tiers.indexOf(tier) < 0 ? 0 : tiers.indexOf(tier),
              accent: exam.c1,
              onTap: (i) => onTier(tiers[i]),
            ),
          );
        }),
      if (only == 0 && tier == 2 && top2 != null) top2!,
      if (only == 0 && tier != 2 && top1 != null) top1!,
      // 2026-12-02: the Mocks tab lists full mocks only; subject (section) mocks open from the Home tile
      if (years.isNotEmpty) MockYearChips(exam: exam, mocks: tierList, years: years, picked: yr, onPick: onYear),
      if (lvTabs)
        LevelTabs(
          topper: top,
          topNew: lv.topNew,
          selSub: lv.sectSame ? (exam.hasSubjectMocks && tier <= 2 ? 'Full + Sectional (same papers)' : 'Full mocks') : '${lv.sel > 0 ? lv.sel : yearList.where((m) => m.n < lv.topper).length} full mocks',
          topSub: lv.sectSame ? 'Full mocks only' : '${lv.top > 0 ? lv.top : yearList.where((m) => m.n >= lv.topper).length} full mocks',
          onPick: onLevel,
        ),
      if (lvTotal > 0)
        LiveStatus(
          live: list.length,
          total: lvTotal,
          right: lvNext.isNotEmpty ? 'Next: ${itemWord(exam, tier)} ${lvNext.first.$1} on ${lvNext.first.$2}' : (list.length >= lvTotal ? 'All mocks are live' : ''),
          accent: lvTabs ? (top ? topColor : selColor) : exam.c1,
        ),
      // the notes of a year whose section tests are the Selection Level full mocks split into sections
      if (lvTabs && lv.sectSame && !top && exam.hasSubjectMocks && tier <= 2) const LevelNote('Same papers, two ways.', 'Attempt each Selection Level mock in full here, or section-wise under Subject mocks. They are not separate tests.'),
      if (lvTabs && lv.sectSame && top) LevelNote('Full mocks only.', 'Topper Level mocks are not available as section tests${yr.isEmpty ? '' : ' in the $yr series'}.'),
    ];
    if (rows.isEmpty) {
      return ListView(padding: const EdgeInsets.fromLTRB(16, 8, 16, 14), children: [
        ...head,
        SizedBox(height: 260, child: _Placeholder(icon: Icons.hourglass_empty, title: 'Releasing soon', text: (exam.paper(tier)?.soon ?? '').isNotEmpty ? exam.paper(tier)!.soon : (only > 0 ? 'These are on the way.' : 'These mocks are on the way.'))),
      ]);
    }
    return ListView.builder(
      padding: const EdgeInsets.fromLTRB(16, 8, 16, 14),
      itemCount: head.length + rows.length,
      itemBuilder: (_, i) => i < head.length ? head[i] : rows[i - head.length],
    );
  }
}

class _Chip extends StatelessWidget {
  final String text;
  final bool on;
  final Exam exam;
  final VoidCallback onTap;
  const _Chip(this.text, this.on, this.exam, this.onTap);

  @override
  Widget build(BuildContext context) {
    return Material(
      color: bgc(on ? exam.c1 : Colors.white),
      borderRadius: BorderRadius.circular(20),
      child: InkWell(
        borderRadius: BorderRadius.circular(20),
        onTap: onTap,
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
          child: Text(text, style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: fgc(on ? Colors.white : const Color(0xFF334155)))),
        ),
      ),
    );
  }
}

class _MockRow extends StatelessWidget {
  final Exam exam;
  final MockItem m;
  final bool open;
  final bool free;
  final bool premium;
  final bool done;
  final bool resume;
  final Map<String, dynamic>? last;
  final void Function(MockItem) onStart;
  final void Function(MockItem) onRetake;
  final Color? bar;
  const _MockRow({this.bar, required this.onRetake, required this.exam, required this.m, required this.open, required this.free, required this.premium, required this.done, required this.resume, required this.last, required this.onStart});

  @override
  Widget build(BuildContext context) {
    final langs = [if (m.en) 'EN', if (m.hi) 'हिंदी'].join(', ');
    final own = exam.paper(m.tier); // TSSC-OPENCAT-V1: a paper written in catalog.json
    final parts = (own != null && own.meta.isNotEmpty ? own.meta : exam.meta).split(' · ');
    final state = !open ? RowState.locked : (resume ? RowState.progress : (done ? RowState.done : RowState.todo));
    final a = last;
    final meta = <(IconData, String)>[
      if (state == RowState.done && a != null) (Icons.calendar_today_outlined, shortDate(attemptMs(a))) else if ((m.tier == 1 || own != null) && parts.isNotEmpty) (Icons.help_outline_rounded, parts.first) else (Icons.help_outline_rounded, m.tier >= 3 ? '100 Qs' : 'Tier 2'),
      (Icons.schedule_rounded, (m.tier == 1 || own != null) && parts.length > 1 ? parts[1] : (own != null ? 'Timed' : (m.tier >= 3 ? '120 min' : '135 min'))),
    ];
    return TestRow(
      tags: [
        if (free) const SoftTag.free(),
        if (!free) const SoftTag.premium(),
        if ((own?.levelOf(mockNo(exam, m)) ?? '').isNotEmpty) SoftTag(own!.levelOf(mockNo(exam, m)), const Color(0xFF3730A3), const Color(0xFFE0E7FF)), // TSSC-EXTRAPAPERS-V1
      ],
      title: '${exam.name.replaceFirst('SSC ', '')} ${tierWord(m.tier, exam)}${cardWord(exam, m.tier, m.n)}${itemWord(exam, m.tier)} ${mockNo(exam, m).toString().padLeft(2, '0')}',
      sub: '${own != null ? (own.sub.isNotEmpty ? own.sub : own.name) : m.tier == 3 ? 'Paper II · Statistics' : m.tier == 4 ? 'Paper III · Finance & Economics' : 'Mixed (All Subjects)'}${langs.isNotEmpty ? ' · $langs' : ''}',
      meta: meta,
      state: state,
      score: state == RowState.done && a != null ? '${n1(marksOf(a))} / ${n1(maxOf(a))}' : null,
      accent: exam.c1,
      bar: bar,
      onTap: () => onStart(m),
      onAction: state == RowState.done ? () => onRetake(m) : null,
      // TSSC-T2TIMING-V1: SSC CGL Tier 2 mocks run on the 2026 timing (five timed parts)
      note: exam.id == 'ssc-cgl' && m.tier == 2 ? const TimingNote() : null,
    );
  }
}

class _Tag extends StatelessWidget {
  final String text;
  final Color fg;
  final Color bg;
  const _Tag(this.text, this.fg, this.bg);

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
      decoration: BoxDecoration(color: bgc(bg), borderRadius: BorderRadius.circular(8)),
      child: Text(text, style: TextStyle(color: fgc(fg), fontSize: 12, fontWeight: FontWeight.w800)),
    );
  }
}

class _MeTab extends StatelessWidget {
  final String name;
  final Exam exam;
  final VoidCallback onChangeExam;
  final VoidCallback onSignOut;
  final VoidCallback onDashboard;
  const _MeTab({required this.name, required this.exam, required this.onChangeExam, required this.onSignOut, required this.onDashboard});

  @override
  Widget build(BuildContext context) {
    final u = FirebaseAuth.instance.currentUser;
    final prov = u == null || u.providerData.isEmpty ? '' : u.providerData.first.providerId;
    final method = prov == 'google.com' ? 'Google' : (prov == 'phone' ? 'Phone OTP' : (prov == 'password' ? 'Email' : 'TrickySSC account'));
    final joined = u?.metadata.creationTime;
    const mo = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
    Widget row(Widget icon, String title, String sub, VoidCallback onTap, {Color? color}) => Padding(
          padding: const EdgeInsets.only(bottom: 10),
          child: Material(
            color: Colors.transparent,
            child: Ink(
              decoration: softCard(radius: 18),
              child: InkWell(
                borderRadius: BorderRadius.circular(18),
                onTap: onTap,
                child: Padding(
                  padding: const EdgeInsets.fromLTRB(12, 10, 8, 10),
                  child: Row(children: [
                    Container(width: 46, height: 46, alignment: Alignment.center, decoration: softWell(), child: icon),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Text(title, style: baloo(17, color: fgc(color ?? softInk))),
                        if (sub.isNotEmpty) Text(sub, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(fontSize: 13, color: fgc(softMuted), fontWeight: FontWeight.w600)),
                      ]),
                    ),
                    Icon(Icons.chevron_right_rounded, color: fgc(color ?? exam.c1)),
                  ]),
                ),
              ),
            ),
          ),
        );
    return ListView(
      padding: EdgeInsets.fromLTRB(14, 8, 14, 20 + MediaQuery.of(context).padding.bottom),
      children: [
        Container(
          padding: const EdgeInsets.all(16),
          margin: const EdgeInsets.only(bottom: 12),
          decoration: softCard(radius: 22, glow: exam.c1),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Row(children: [
              CircleAvatar(
                radius: 30,
                backgroundColor: bgc(exam.c1),
                backgroundImage: u?.photoURL != null ? NetworkImage(u!.photoURL!) : null,
                child: u?.photoURL == null ? Text(name.isEmpty ? 'S' : name[0].toUpperCase(), style: baloo(26, color: Colors.white)) : null,
              ),
              const SizedBox(width: 14),
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(name, maxLines: 1, overflow: TextOverflow.ellipsis, style: baloo(21)),
                  Text(u?.email ?? u?.phoneNumber ?? '', maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(color: fgc(softMuted), fontWeight: FontWeight.w600)),
                ]),
              ),
            ]),
            const SizedBox(height: 12),
            Wrap(spacing: 8, runSpacing: 6, children: [
              SoftTag('${prov == 'google.com' ? '🔵' : '📱'} Signed in with $method', const Color(0xFF1D4ED8), const Color(0xFFDBEAFE)),
              if (joined != null) SoftTag('Member since ${mo[joined.month - 1]} ${joined.year}', const Color(0xFF475569), const Color(0xFFF1F5F9)),
            ]),
          ]),
        ),
        row(const Text('📈', style: TextStyle(fontSize: 22)), 'My dashboard', 'Scores, ranks, cut-off gap and weak areas', onDashboard),
        row(Icon3D(exam.icon3d, size: 34), 'My exam', '${exam.name} · tap to change', onChangeExam),
        // TSSC-DARK-V1: Dark mode - Same as phone / On / Off
        ValueListenableBuilder<ThemeMode>(
          valueListenable: AppTheme.mode,
          builder: (_, m, __) => row(const Text('🌙', style: TextStyle(fontSize: 22)), 'Dark mode', '${AppTheme.label(m)} · easier on the eyes at night',
              () => AppTheme.choose(context)),
        ),
        if (u != null)
          row(const Text('🧾', style: TextStyle(fontSize: 22)), 'My orders', 'Your plan, purchases and payment IDs',
              () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => OrdersPage(x: DashCtx(u, exam, const [], '', 'GEN'))))),
        if (u != null)
          row(const Text('👤', style: TextStyle(fontSize: 22)), 'My profile', 'Name, phone and login method',
              () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => ProfilePage(x: DashCtx(u, exam, const [], '', 'GEN'))))),
        if (u != null)
          row(const Text('🐞', style: TextStyle(fontSize: 22)), 'Report an issue', 'Something not working in the app? Tell us',
              () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => ReportIssuePage(user: u, exam: exam)))),
        // TSSC-SOCIAL-V1: the Telegram and YouTube channels
        row(const TelegramMark(size: 28), 'Join us on Telegram', 'Daily quiz, PYQ, exam alerts and a doubt group', () => openSocial(context, telegramUrl)),
        row(const YoutubeMark(size: 24), 'Subscribe on YouTube', 'A 40-second concept Short every day', () => openSocial(context, youtubeUrl)),
        if (u != null)
          row(const Text('⭐', style: TextStyle(fontSize: 22)), 'Rate this app', 'Stars and a suggestion, both optional', () => AppRating.show(context, exam.id)),
        // TSSC-INAPPUPDATE-V1: App updates, with a red dot while a newer version is waiting
        ValueListenableBuilder<int?>(
          valueListenable: AppUpdater.available,
          builder: (_, v, __) => row(
            Badge(isLabelVisible: v != null, child: Icon(Icons.system_update_rounded, color: fgc(const Color(0xFF16A34A)), size: 26)),
            v != null ? 'Update available' : 'App updates',
            v != null ? 'Tap to install the new version' : 'Version $appVersion · tap to check',
            () => v != null ? AppUpdater.update(context) : AppUpdater.checkNow(context),
            color: v != null ? const Color(0xFF15803D) : null,
          ),
        ),
        row(const Text('🏛️', style: TextStyle(fontSize: 22)), 'Disclaimer & official sources', 'Not a government app · ssc.gov.in, rrbapply.gov.in',
            () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => AboutPage(color: exam.c1)))),
        // TSSC-HELPFAQ-V1 (2026-12-02): Help opens a short FAQ; the first answer is "update the app" for a missing course
        row(const Text('✉️', style: TextStyle(fontSize: 22)), 'Help', 'FAQ · contact@trickyssc.com', () => _showHelp(context, exam)),
        // TSSC-AUDIT-V1 (2026-12-04): Google Play asks for the privacy policy and a way to delete the account inside the app
        row(const Text('🔒', style: TextStyle(fontSize: 22)), 'Privacy policy and terms', 'How your data is used', () => openSocial(context, 'https://trickyssc.com/privacy-policy.html')),
        row(const Icon(Icons.logout_rounded, color: Color(0xFFDC2626)), 'Sign out', '', onSignOut, color: const Color(0xFFDC2626)),
        if (u != null) row(const Icon(Icons.person_remove_outlined, color: Color(0xFF94A3B8)), 'Delete my account', 'Remove your account and data', () => _deleteAccount(context, u), color: const Color(0xFF64748B)),
        Padding(
          padding: EdgeInsets.fromLTRB(6, 10, 6, 0),
          child: Text('TrickySSC is a private practice app, not affiliated with SSC, RRB or any government body. Official information: ssc.gov.in, rrbapply.gov.in.',
              textAlign: TextAlign.center, style: TextStyle(fontSize: 12, color: fgc(softMuted), height: 1.35)),
        ),
      ],
    );
  }
}

/// TSSC-AUDIT-V1: "Delete my account" on the Me tab. The request goes to contact@trickyssc.com (email or WhatsApp)
/// with the account id, the same way as trickyssc.com/delete-account.html (acknowledged within 48 hours, deleted within 30 days).
Future<void> _deleteAccount(BuildContext context, User u) async {
  final who = u.email ?? u.phoneNumber ?? '';
  final body = 'Please delete my TrickySSC account and all its data.\n\nSign-in: $who\nAccount id: ${u.uid}';
  final pick = await showDialog<String>(
    context: context,
    builder: (c) => AlertDialog(
      title: const Text('Delete your account?'),
      content: const Text(
          'Your account, test attempts, ranks and saved questions will be deleted permanently within 30 days, and any pass on it ends. Passes are not refunded. Payment records are kept as the law requires.\n\nSend the request by email or WhatsApp. It already carries your account details.'),
      actions: [
        TextButton(onPressed: () => Navigator.pop(c), child: const Text('Keep my account')),
        TextButton(onPressed: () => Navigator.pop(c, 'wa'), child: const Text('WhatsApp')),
        FilledButton(onPressed: () => Navigator.pop(c, 'mail'), style: FilledButton.styleFrom(backgroundColor: const Color(0xFFDC2626)), child: const Text('Email')),
      ],
    ),
  );
  if (pick == null || !context.mounted) return;
  final url = pick == 'mail'
      ? 'mailto:contact@trickyssc.com?subject=${Uri.encodeComponent('Delete my TrickySSC account')}&body=${Uri.encodeComponent(body)}'
      : 'https://wa.me/918957116586?text=${Uri.encodeComponent(body)}';
  final ok = await launchUrl(Uri.parse(url), mode: LaunchMode.externalApplication).catchError((_) => false);
  if (!ok && context.mounted) {
    ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Write to contact@trickyssc.com from your sign-in email to delete your account.'), duration: Duration(seconds: 6)));
  }
}

/// TSSC-HELPFAQ-V1: the Help sheet on the Me tab.
void _showHelp(BuildContext context, Exam exam) {
  Widget qa(String q, String ans, {Widget? action}) => Container(
        margin: const EdgeInsets.only(bottom: 10),
        padding: const EdgeInsets.fromLTRB(14, 12, 14, 12),
        decoration: BoxDecoration(color: bgc(const Color(0xFFF8FAFC)), borderRadius: BorderRadius.circular(14), border: Border.all(color: lnc(const Color(0xFFE2E8F0)))),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(q, style: TextStyle(fontSize: 15.5, fontWeight: FontWeight.w800, color: fgc(exam.ink))),
          const SizedBox(height: 4),
          Text(ans, style: TextStyle(fontSize: 14, height: 1.4, color: fgc(const Color(0xFF334155)), fontWeight: FontWeight.w600)),
          if (action != null) ...[const SizedBox(height: 8), action],
        ]),
      );
  showModalBottomSheet<void>(
    context: context,
    isScrollControlled: true,
    backgroundColor: bgc(Colors.white),
    shape: const RoundedRectangleBorder(borderRadius: BorderRadius.vertical(top: Radius.circular(22))),
    builder: (c) => SafeArea(
      child: ConstrainedBox(
        constraints: BoxConstraints(maxHeight: MediaQuery.of(c).size.height * .85),
        child: ListView(shrinkWrap: true, padding: const EdgeInsets.fromLTRB(16, 16, 16, 16), children: [
          Text('Help', style: baloo(22, color: fgc(exam.ink))),
          const SizedBox(height: 10),
          qa(
            'My course is not showing in the app',
            'New courses open only in the latest version of the app. Update the app from Play Store, then open it again and choose your course from My exam.',
            action: FilledButton.icon(
              style: FilledButton.styleFrom(backgroundColor: const Color(0xFF16A34A)),
              onPressed: () {
                Navigator.of(c).pop();
                AppUpdater.available.value != null ? AppUpdater.update(context) : AppUpdater.checkNow(context);
              },
              icon: const Icon(Icons.system_update_rounded, size: 18),
              label: const Text('Update the app'),
            ),
          ),
          qa(sellInApp ? 'I bought a pass on the website. Will it work here?' : 'I already have a pass. Will it open here?',
              sellInApp ? 'Yes. Sign in with the same Google account or phone number you used on trickyssc.com and your pass opens here too.'
                  : 'Yes. Sign in with the same Google account or phone number as your pass and it opens here too.'),
          // TSSC-PAYFAQ-V1 (2026-12-02): Google Play payment FAQs (TSSC-WEBONLY-V1: only while passes are sold in the app)
          if (sellInApp) ...[
          const SizedBox(height: 6),
          Text('Payments (Google Play)', style: baloo(18, color: fgc(exam.ink))),
          const SizedBox(height: 8),
          qa(
            'Where can I see my payment details?',
            '• Email: Google Play sends a receipt to your Play Store Gmail right after you pay. It shows the order number (GPA.xxxx-xxxx-xxxx-xxxxx), the pass name and the amount.\n'
                '• Play Store app: tap your profile photo → Payments & subscriptions → Budget & history.\n'
                '• Website: play.google.com → profile → Payments & subscriptions → Budget & history.',
            action: OutlinedButton.icon(
              onPressed: () => launchUrl(Uri.parse('https://play.google.com/store/account/orderhistory'), mode: LaunchMode.externalApplication).catchError((_) => false),
              icon: const Icon(Icons.receipt_long_rounded, size: 18),
              label: const Text('Open my Google Play orders'),
            ),
          ),
          qa(
            'Money was deducted but my pass did not open',
            'Please do not pay again. Close and reopen the app, or tap Check my payment below: the app asks Google Play again and opens your pass by itself. '
                'If it still does not open, write to contact@trickyssc.com with your GPA order number from the receipt email and we will open it for you. '
                'If a pass is never opened, Google Play refunds the payment automatically within 3 days.',
            action: FilledButton.icon(
              style: FilledButton.styleFrom(backgroundColor: const Color(0xFF16A34A)),
              onPressed: () {
                Billing.I.recheck();
                Navigator.of(c).pop();
                ScaffoldMessenger.maybeOf(context)?.showSnackBar(const SnackBar(content: Text('Checking with Google Play… your pass opens by itself if the payment is confirmed.')));
              },
              icon: const Icon(Icons.refresh_rounded, size: 18),
              label: const Text('Check my payment'),
            ),
          ),
          qa(
            'My payment is showing "pending"',
            'UPI and net banking payments can take a few minutes, sometimes longer, to be confirmed by your bank. Keep using the app: your pass opens by itself once Google Play confirms it. '
                'Please do not pay again. If the bank does not confirm, Google Play cancels the order and the money goes back to your account.',
          ),
          qa(
            'The app said "Payment did not go through"',
            'This means Google Play did not charge you, so you can try again. If money still left your account, it is a temporary hold by your bank and it is returned to you, usually within a few working days. '
                'Your Google Play order history will show that order as cancelled or failed.',
          ),
          qa(
            'I closed Google Play in the middle of paying',
            'Nothing is charged when you close the payment screen. Open Plans again whenever you are ready.',
          ),
          qa(
            'I paid twice by mistake',
            'Write to contact@trickyssc.com with both GPA order numbers from your receipt emails and we will refund the extra payment.',
          ),
          qa(
            'The app said my upgrade "does not match your account"',
            'The upgrade was bought on an account that already has Full Access or no matching pass, so it was not used. Google Play refunds it automatically within 3 days. You do not need to do anything.',
          ),
          qa(
            'I want a refund or have another payment problem',
            'Write to contact@trickyssc.com with your GPA order number and the Gmail you paid from. We reply within 24 hours.',
          ),
          const SizedBox(height: 6),
          ],
          qa('Still need help?', 'Write to contact@trickyssc.com. We reply within 24 hours. For a problem inside the app, use Report an issue on this screen.'),
        ]),
      ),
    ),
  );
}

class _Placeholder extends StatelessWidget {
  final IconData icon;
  final String title;
  final String text;
  final String? action;
  final VoidCallback? onAction;
  const _Placeholder({required this.icon, required this.title, required this.text, this.action, this.onAction});

  @override
  Widget build(BuildContext context) {
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(28),
        child: Column(mainAxisSize: MainAxisSize.min, children: [
          Icon(icon, size: 46, color: const Color(0xFF94A3B8)),
          const SizedBox(height: 12),
          Text(title, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w800)),
          const SizedBox(height: 4),
          Text(text, textAlign: TextAlign.center, style: TextStyle(color: fgc(const Color(0xFF64748B)))),
          if (action != null) ...[const SizedBox(height: 14), FilledButton(onPressed: onAction, child: Text(action!))],
        ]),
      ),
    );
  }
}

/// The student's name in a small card (top bar and wherever the name is shown).
class NameCard extends StatelessWidget {
  final String name;
  final Color color;
  final VoidCallback? onTap;
  const NameCard({super.key, required this.name, required this.color, this.onTap});

  @override
  Widget build(BuildContext context) {
    final n = name.trim().isEmpty ? 'Student' : name.trim();
    return InkWell(
      borderRadius: BorderRadius.circular(999),
      onTap: onTap,
      child: Container(
        constraints: const BoxConstraints(maxWidth: 118),
        padding: const EdgeInsets.fromLTRB(4, 4, 11, 4),
        decoration: BoxDecoration(
          color: bgc(Colors.white),
          borderRadius: BorderRadius.circular(999),
          border: Border.all(color: color.withValues(alpha: .25)),
          boxShadow: [BoxShadow(color: color.withValues(alpha: .16), blurRadius: 10, offset: const Offset(0, 4))],
        ),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          Container(
            width: 28,
            height: 28,
            alignment: Alignment.center,
            decoration: BoxDecoration(shape: BoxShape.circle, gradient: LinearGradient(colors: [Color.lerp(color, Colors.white, .3)!, color])),
            child: Text(n[0].toUpperCase(), style: const TextStyle(color: Colors.white, fontWeight: FontWeight.w900, fontSize: 14)),
          ),
          const SizedBox(width: 6),
          Flexible(child: Text(n, maxLines: 1, overflow: TextOverflow.ellipsis, style: TextStyle(fontWeight: FontWeight.w800, fontSize: 14, color: fgc(color)))),
        ]),
      ),
    );
  }
}

/// TSSC-CARDS-V1: the icon of a catalog card, by name ("icon" in catalog.json). Unknown names show a star.
IconData cardGlyph(String name) => const {
      'star': Icons.star_rounded,
      'fire': Icons.local_fire_department_rounded,
      'bolt': Icons.bolt_rounded,
      'trophy': Icons.emoji_events_rounded,
      'repeat': Icons.repeat_rounded,
      'timer': Icons.timer_outlined,
      'bulb': Icons.lightbulb_outline_rounded,
      'book': Icons.menu_book_rounded,
      'target': Icons.track_changes_rounded,
      'chart': Icons.insights_rounded,
      'check': Icons.task_alt_rounded,
      'pencil': Icons.edit_note_rounded,
      'calendar': Icons.calendar_month_rounded,
      'rocket': Icons.rocket_launch_rounded,
      'brain': Icons.psychology_alt_outlined,
    }[name] ?? Icons.star_rounded;
