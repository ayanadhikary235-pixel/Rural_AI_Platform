import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Rural AI',
      home: Scaffold(
        appBar: AppBar(title: const Text('Rural AI')),
        body: const Center(child: Text('Offline-first Rural AI App')),
      ),
    );
  }
}
