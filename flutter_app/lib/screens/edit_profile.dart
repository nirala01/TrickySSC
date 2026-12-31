// TSSC-EDITPROFILE-V1 (2026-12-31): Edit profile (Me tab -> pencil on the name card, or My profile -> Edit profile).
// The same fields and rules as the website's dashboard.html#profile:
//  - Name: always editable (leaderboards, dashboard, report card).
//  - The sign-in itself is never changed here: the mobile number of an OTP account and the email of a Google
//    account are shown locked.
//  - The other one is a contact detail and is saved on its own as contactPhone / contactEmail. It must NOT go into
//    `phone` or `email`: the OTP server refuses a new account for a number found in users.phone, and the admin pages
//    find an account by users.email, so an unchecked number or email there could block or mix up another student.
import 'package:cloud_firestore/cloud_firestore.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';

import '../data.dart';
import '../profile.dart' show loginMethodOf, profileName;
import '../ui/dark.dart';
import '../ui/soft.dart';
import 'dash/ui.dart';

/// Mobile number to show: the contact number the student saved, else the one on the account.
String profilePhone(Map<String, dynamic>? d, User u) {
  final c = d?['contactPhone'];
  if (loginMethodOf(u) == 'google' && c is String) return c.trim();
  final p = '${d?['phone'] ?? ''}'.trim();
  return p.isNotEmpty ? p : (u.phoneNumber ?? '');
}

/// Email to show: the Google email, else the contact email the student saved.
String profileEmail(Map<String, dynamic>? d, User u) {
  if ((u.email ?? '').isNotEmpty) return u.email!;
  final c = '${d?['contactEmail'] ?? ''}'.trim();
  return c.isNotEmpty ? c : '${d?['email'] ?? ''}'.trim();
}

/// Ten digits of an Indian mobile number, or '' when it is not one.
String _ten(String v) {
  var d = v.replaceAll(RegExp(r'\D'), '');
  if (d.length == 12 && d.startsWith('91')) d = d.substring(2);
  if (d.length == 11 && d.startsWith('0')) d = d.substring(1);
  return RegExp(r'^[6-9]\d{9}$').hasMatch(d) ? d : '';
}

class EditProfilePage extends StatefulWidget {
  final User user;
  final Exam exam;
  const EditProfilePage({super.key, required this.user, required this.exam});

  @override
  State<EditProfilePage> createState() => _EditProfilePageState();
}

class _EditProfilePageState extends State<EditProfilePage> {
  final _name = TextEditingController(), _phone = TextEditingController(), _email = TextEditingController();
  bool _loading = true, _failed = false, _saving = false;
  String _err = '';

  bool get _google => loginMethodOf(widget.user) == 'google';
  DocumentReference<Map<String, dynamic>> get _ref => FirebaseFirestore.instance.collection('users').doc(widget.user.uid);

  @override
  void initState() {
    super.initState();
    _load();
  }

  @override
  void dispose() {
    _name.dispose();
    _phone.dispose();
    _email.dispose();
    super.dispose();
  }

  Future<void> _load() async {
    setState(() {
      _loading = true;
      _failed = false;
    });
    try {
      final d = (await _ref.get().timeout(const Duration(seconds: 15))).data();
      if (!mounted) return;
      final n = '${d?['name'] ?? ''}'.trim();
      _name.text = n.isNotEmpty && n != 'Student' ? n : (widget.user.displayName ?? '');
      final p = profilePhone(d, widget.user);
      _phone.text = _google && _ten(p).isNotEmpty ? _ten(p) : p;
      _email.text = profileEmail(d, widget.user);
      setState(() => _loading = false);
    } catch (_) {
      if (mounted) {
        setState(() {
          _loading = false;
          _failed = true;
        });
      }
    }
  }

  Future<void> _save() async {
    final name = _name.text.replaceAll(RegExp(r'[<>"`\\]'), '').replaceAll(RegExp(r'\s+'), ' ').trim();
    final phone = _phone.text.trim(), email = _email.text.trim();
    var bad = '';
    if (RegExp(r'\p{L}', unicode: true).allMatches(name).length < 2 || name.toLowerCase() == 'student') {
      bad = 'Please enter your full name.';
    } else if (name.length > 40) {
      bad = 'Please keep the name within 40 letters.';
    } else if (_google && phone.isNotEmpty && _ten(phone).isEmpty) {
      bad = 'Enter a valid 10-digit mobile number, or leave it empty.';
    } else if (!_google && email.isNotEmpty && !RegExp(r'^[^\s@<>"]+@[^\s@<>"]+\.[^\s@<>"]+$').hasMatch(email)) {
      bad = 'Check your email address, or leave it empty.';
    }
    if (bad.isNotEmpty) {
      setState(() => _err = bad);
      return;
    }
    FocusScope.of(context).unfocus();
    setState(() {
      _saving = true;
      _err = '';
    });
    try {
      // a server read first: without internet it fails here, so nothing is left half saved on the phone
      await _ref.get(const GetOptions(source: Source.server)).timeout(const Duration(seconds: 15));
      await _ref.set({
        'name': name,
        if (_google) 'contactPhone': phone.isEmpty ? '' : '+91${_ten(phone)}',
        if (!_google) 'contactEmail': email,
      }, SetOptions(merge: true)).timeout(const Duration(seconds: 15));
    } catch (_) {
      if (mounted) {
        setState(() {
          _saving = false;
          _err = 'Could not save. Please check your internet and try again.';
        });
      }
      return;
    }
    try {
      await widget.user.updateDisplayName(name).timeout(const Duration(seconds: 10));
    } catch (_) {} // the profile is saved; the sign-in's own copy of the name is only a fallback
    profileName.value = name;
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Profile updated')));
    Navigator.of(context).pop(true);
  }

  Widget _field(String label, TextEditingController c, {String hint = '', String note = '', bool locked = false, TextInputType? type, TextCapitalization caps = TextCapitalization.none, int? max, String? prefix}) {
    final line = OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: BorderSide(color: lnc(const Color(0xFFE2E8F0))));
    return Padding(
      padding: const EdgeInsets.only(bottom: 14),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(label, style: TextStyle(fontWeight: FontWeight.w800, color: fgc(softInk))),
        const SizedBox(height: 6),
        TextField(
          controller: c,
          enabled: !locked && !_saving,
          keyboardType: type,
          textCapitalization: caps,
          maxLength: max,
          style: TextStyle(fontWeight: FontWeight.w700, color: fgc(locked ? softMuted : softInk)),
          decoration: InputDecoration(
            hintText: hint,
            counterText: '',
            prefixText: prefix,
            suffixIcon: locked ? Icon(Icons.lock_outline_rounded, size: 20, color: fgc(softMuted)) : null,
            filled: true,
            fillColor: bgc(locked ? const Color(0xFFF1F5F9) : const Color(0xFFF8FAFC)),
            contentPadding: const EdgeInsets.all(12),
            border: line,
            enabledBorder: line,
            disabledBorder: line,
          ),
        ),
        if (note.isNotEmpty) Padding(padding: const EdgeInsets.only(top: 5), child: Text(note, style: TextStyle(fontSize: 12.5, color: fgc(softMuted), fontWeight: FontWeight.w600))),
      ]),
    );
  }

  @override
  Widget build(BuildContext context) {
    final exam = widget.exam;
    return DashPage(exam: exam, title: 'Edit profile', children: [
      if (_loading)
        const Padding(padding: EdgeInsets.all(40), child: Center(child: CircularProgressIndicator()))
      else if (_failed)
        PCard(children: [
          Text('Could not load your profile. Please check your internet.', textAlign: TextAlign.center, style: TextStyle(color: fgc(softInk), fontWeight: FontWeight.w700)),
          TextButton(onPressed: _load, child: const Text('Try again')),
        ])
      else
        PCard(children: [
          _field('Full name', _name, hint: 'Your full name', caps: TextCapitalization.words, max: 40, note: 'Shown on leaderboards and your dashboard.'),
          _google
              ? _field('Mobile number (optional)', _phone, hint: '10-digit number', type: TextInputType.phone, max: 16, prefix: '+91 ', note: 'Only for contacting you. You still sign in with Google.')
              : _field('Mobile number', _phone, locked: true, note: 'You sign in with this number, so it cannot be changed here.'),
          _google
              ? _field('Email', _email, locked: true, note: 'You sign in with this Google account, so it cannot be changed here.')
              : _field('Email (optional)', _email, hint: 'you@gmail.com', type: TextInputType.emailAddress, max: 100, note: 'Only for contacting you. You still sign in with your mobile number.'),
          if (_err.isNotEmpty) Padding(padding: const EdgeInsets.only(bottom: 10), child: Text(_err, style: const TextStyle(color: Color(0xFFDC2626), fontWeight: FontWeight.w700))),
          FilledButton(
            onPressed: _saving ? null : _save,
            style: FilledButton.styleFrom(backgroundColor: bgc(exam.c1), minimumSize: const Size.fromHeight(50), shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(14))),
            child: Text(_saving ? 'Saving…' : 'Save changes', style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w900)),
          ),
        ]),
    ]);
  }
}
