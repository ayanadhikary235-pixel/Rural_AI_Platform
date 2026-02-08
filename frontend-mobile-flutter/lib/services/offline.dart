import 'dart:convert';
import 'package:hive_flutter/hive_flutter.dart';
import 'package:connectivity_plus/connectivity_plus.dart';

class OfflineService {
  static const String _boxName = "offlineQueue";

  /// Initialize Hive for offline storage
  static Future<void> init() async {
    await Hive.initFlutter();
    await Hive.openBox(_boxName);
  }

  /// Save API request for offline sync
  static Future<void> savePendingRequest(Map<String, dynamic> request) async {
    final box = Hive.box(_boxName);
    final List queue = box.get("queue", defaultValue: []);
    queue.add(request);
    await box.put("queue", queue);
  }

  /// Check network connectivity
  static Future<bool> isOnline() async {
    final result = await Connectivity().checkConnectivity();
    return result != ConnectivityResult.none;
  }

  /// Sync pending requests when online
  static Future<void> syncPending(
      Future<void> Function(Map<String, dynamic>) sender) async {
    final box = Hive.box(_boxName);
    final List queue = List.from(box.get("queue", defaultValue: []));

    if (queue.isEmpty) return;

    for (final item in queue) {
      try {
        await sender(Map<String, dynamic>.from(item));
        queue.remove(item);
      } catch (_) {
        // Stop if still offline or error
        break;
      }
    }

    await box.put("queue", queue);
  }

  /// Clear offline queue (admin/debug)
  static Future<void> clearQueue() async {
    final box = Hive.box(_boxName);
    await box.put("queue", []);
  }
}
