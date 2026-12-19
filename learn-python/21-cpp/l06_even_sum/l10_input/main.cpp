#include <iostream>
#include <optional>
#include <stdexcept>
#include <string>

std::optional<int> parse(std::string text) {
    try {
        return std::stoi(text);
    } catch (const std::invalid_argument&) {
        return std::nullopt;
    }
}

int main() {
    for (int i = 0; i < 2; i++) {
        std::string line;
        std::getline(std::cin, line);

        auto number = parse(line);

        if (number) {
            std::cout << *number * 2 << '\n';
        } else {
            std::cout << "Not a number" << '\n';
        }
    }
}