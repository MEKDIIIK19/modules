#include <iostream>

int main() {
    int n = 10;
    int total = 0;

    for (int i = 1; i <= n; i++) {
        if (i % 2 == 0) {
            std::cout << i << '\n';
            total += i;
        }
    }

    std::cout << total << '\n';

    return 0;
}