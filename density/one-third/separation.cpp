#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>

int main() {
    for (int n = 2; n <= 7; ++n) {
        const int M = 1 << n;
        std::vector<int> profile(M + 1);
        int internal_edges = 0;
        for (int k = 1; k <= M; ++k) {
            internal_edges += __builtin_popcount(static_cast<unsigned>(k - 1));
            profile[k] = 2 * (n * k - 2 * internal_edges);
        }

        long long histograms = 0;
        long long small_cells = 0;
        for (int A = 1; A <= M; ++A) {
            for (int C = 0; C < A; ++C) {
                if (3 * (A + C) <= 4 * M) continue;
                for (int b = 0; b <= A; ++b) {
                    for (int c = 0; c <= C; ++c) {
                        const int a = A - b;
                        const int d = C - c;
                        if (a + c <= b + d) continue;
                        ++histograms;

                        const int exits = std::max(0, a - b) + std::max(0, a - c)
                                        + std::max(0, b - d) + std::max(0, c - d);
                        const int lower = 4 * exits + profile[a] + profile[b]
                                        + profile[c] + profile[d];
                        assert(lower > 8 * M + (A - C) + profile[b] - 14 * b);
                        if (a >= b) assert(lower > 8 * M + (A - C) - 8 * b);
                        if (96 * b <= M) {
                            ++small_cells;
                            assert(lower > 8 * M);
                        }
                    }
                }
            }
        }
        std::cout << "M=" << M << " admissible strict-rarity histograms=" << histograms
                  << " at b<=M/96=" << small_cells << "\n";
    }
}
