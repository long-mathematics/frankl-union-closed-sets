// Exhaust the five-dimensional Boolean inequality over 12..15 positive
// vertices. Negating the output covers 17..20, while 16 has mean zero
// and is explicitly outside Theorem 2. Influence and B are scaled by 16.
// g++ -std=c++17 -O3 -march=native check_boolean_5.cpp -o check_boolean_5
#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

struct Slice {
    unsigned mask;
    int weight = 0, boundary = 0, bias[4] = {};
};
int main() {
    std::vector<Slice> slices[17];
    for (unsigned f = 0; f < 65536; ++f) {
        Slice s{};
        s.mask = f;
        s.weight = __builtin_popcount(f);
        for (int i = 0; i < 4; ++i) {
            for (int v = 0; v < 16; ++v) {
                int a = (f >> v) & 1;
                bool pos = v & (1 << i);
                s.bias[i] += pos ? a : -a;
                if (pos && a != int((f >> (v ^ (1 << i))) & 1))
                    ++s.boundary;
            }
        }
        slices[s.weight].push_back(s);
    }
    std::cout << "positive,functions,min_scaled_I_plus_B,equalities\n";
    for (int k = 12; k <= 15; ++k) {
        std::uint64_t count = 0, eq = 0;
        int best = 10000;
        for (int a = 0; a <= k; ++a)
            for (const auto& x : slices[a])
                for (const auto& y : slices[k-a]) {
                    int I = x.boundary + y.boundary +
                            __builtin_popcount(x.mask ^ y.mask);
                    int B = std::abs(x.weight-y.weight);
                    for (int j = 0; j < 4; ++j)
                        B += std::abs(x.bias[j] + y.bias[j]);
                    ++count;
                    best = std::min(best, I+B);
                    if (I+B==32) ++eq;
                    if (I+B <= 32 && (I!=32 || B!=0)) {
                        std::cerr << "Violation " << x.mask << ' ' << y.mask << '\n';
                        return 1;
                    }
                }
        std::cout << k << ',' << count << ',' << best << ',' << eq << std::endl;
    }
}
