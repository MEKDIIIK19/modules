
import 'dart:io';

int? parse(String text) {
  return int.tryParse(text.trim());
}

void main() {
  for (int i = 0; i < 2; i++) {
    String? line = stdin.readLineSync();

    if (line == null) {
      break;
    }

    int? n = parse(line);

    if (n == null) {
      print('Not a number');
    } else {
      print(n * 2);
    }
  }
}
