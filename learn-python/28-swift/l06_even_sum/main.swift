
import Foundation

func parse(_ text: String) -> Int? {
    return Int(text.trimmingCharacters(in: .whitespacesAndNewlines))
}

for _ in 0..<2 {
    if let line = readLine() {
        let n = parse(line)

        if let n = n {
            print(n * 2)
        } else {
            print("Not a number")
        }
    }
}
