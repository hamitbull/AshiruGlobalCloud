import 'package:flutter/material.dart';
import 'screens/login.dart';

void main() {
  runApp(const AshiruGlobalCloudApp());
}

class AshiruGlobalCloudApp extends StatelessWidget {
  const AshiruGlobalCloudApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Ashiru Global Cloud',
      home: LoginScreen(),
    );
  }
}
