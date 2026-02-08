import 'dart:convert';
import 'package:flutter/services.dart';
import 'package:intl/intl.dart';

class I18nService {
  static Map<String, dynamic> _localizedStrings = {};

  static String currentLanguage = "en";

  /// Load language JSON file from assets
  static Future<void> load(String langCode) async {
    currentLanguage = langCode;

    final String jsonString =
        await rootBundle.loadString('assets/lang/$langCode.json');

    _localizedStrings = json.decode(jsonString);
  }

  /// Translate key
  static String t(String key) {
    return _localizedStrings[key] ?? key;
  }

  /// Format date/time localized
  static String formatDate(DateTime date) {
    return DateFormat.yMMMd(currentLanguage).format(date);
  }
}
