// This is a search helper - will be deleted
import 'dart:io';

void main() {
  var dir = Directory('lib/screens');
  listFiles(dir);
}

void listFiles(Directory dir) {
  try {
    var files = dir.listSync(recursive: true);
    for (var file in files) {
      if (file is File && file.path.contains('monitor') || file.path.contains('dashboard')) {
        print(file.path);
      }
    }
  } catch (e) {
    print('Error: $e');
  }
}
