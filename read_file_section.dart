import 'dart:io';

void main() {
  final file = File('smart-water/lib/screens/admin/advanced_reports_screen.dart');
  final lines = file.readAsLinesSync();
  
  for (int i = 0; i < lines.length; i++) {
    if (lines[i].contains('_getMeterReadingsData') && lines[i].contains('Future')) {
      print('Found at line $i');
      // Print 70 lines starting from this point
      for (int j = i; j < i + 70 && j < lines.length; j++) {
        print('$j: ${lines[j]}');
      }
      break;
    }
  }
}
