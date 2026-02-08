import 'dart:convert';
import 'package:dio/dio.dart';

class ApiService {
  static final Dio _dio = Dio(
    BaseOptions(
      baseUrl: "http://10.0.2.2:8000", // Android emulator -> localhost
      connectTimeout: const Duration(seconds: 10),
      receiveTimeout: const Duration(seconds: 10),
      headers: {
        "Content-Type": "application/json",
      },
    ),
  );

  /// Crop advisory API
  static Future<Map<String, dynamic>> getCropAdvice({
    required double ph,
    required double moisture,
    required double nitrogen,
    required double rainfall,
  }) async {
    try {
      final response = await _dio.post(
        "/advisory/crop",
        data: {
          "ph": ph,
          "moisture": moisture,
          "nitrogen": nitrogen,
          "rainfall": rainfall,
        },
      );
      return Map<String, dynamic>.from(response.data);
    } catch (e) {
      throw Exception("Failed to get crop advice: $e");
    }
  }

  /// Climate forecast API
  static Future<Map<String, dynamic>> getClimateForecast({
    required double lat,
    required double lon,
  }) async {
    try {
      final response = await _dio.get(
        "/climate/forecast",
        queryParameters: {"lat": lat, "lon": lon},
      );
      return Map<String, dynamic>.from(response.data);
    } catch (e) {
      throw Exception("Failed to get climate forecast: $e");
    }
  }

  /// Market prices API
  static Future<Map<String, dynamic>> getMarketPrice(String crop) async {
    try {
      final response = await _dio.get(
        "/market/prices",
        queryParameters: {"crop": crop},
      );
      return Map<String, dynamic>.from(response.data);
    } catch (e) {
      throw Exception("Failed to get market price: $e");
    }
  }
}
