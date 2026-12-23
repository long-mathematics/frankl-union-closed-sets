// Enumerate every nonempty union-closed family on five labelled points.
// Compile with assertions enabled, C++20 and the Boost headers.
#include <algorithm>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <boost/multiprecision/cpp_int.hpp>
#ifdef NDEBUG
#error Enable assertions
#endif
using boost::multiprecision::cpp_int;
using Mask = std::uint32_t;
constexpr int n = 5, N = 1 << n;
constexpr Mask bit(int x) { return Mask(1) << x; }
Mask cube[N];
int size_of[N], row[N], needed[N+1][N+1];
bool attainable[N+1][N+1];
long long tested, equal, nontrivial, transfers, counter_checks;

cpp_int power(int x) {
    cpp_int v = 1;
    for (int j = 0; j < x; ++j) v *= x;
    return v;
}

void inspect(Mask f, int m, int weight) {
    // A maximum in inclusion order has the largest integer mask.
    Mask seen = 0, K = 0;
    int entries = 0;
    for (int i = 0; i < N; ++i) {
        Mask a = std::bit_floor(f & cube[N-1-i]);
        if (a && !(a & seen)) {
            seen |= a;
            K |= bit(i);
            entries += size_of[i];
        }
    }
    assert(seen == f && std::popcount(K) == m);
    int d = m;
    for (int t = 0; t < N; ++t) {
        int outside = std::popcount(f & ~cube[t]);
        int extra = std::popcount(K & ~cube[t]);
        assert(outside <= extra + weight - entries);
        ++transfers;
        int gap = std::popcount(f ^ cube[t]);
        if (t && 2*gap <= m) {
            int sum = 0;
            for (int j = 0; j < m; ++j) sum += size_of[row[j] & t];
            assert(2*sum >= size_of[t]*m);
            ++counter_checks;
        }
        d = std::min(d, gap);
    }
    assert(weight >= needed[m][d]);
    ++tested;
    if (attainable[m][d] && weight == needed[m][d]) {
        ++equal;
        nontrivial += d > 0;
    }
}

void enumerate(Mask f, int m, int limit, int weight) {
    // In decreasing order any strict union must already have been inserted.
    for (int x = 0; x < limit; ++x) {
        int j = 0;
        while (j < m && (f & bit(row[j] | x))) ++j;
        if (j < m) continue;
        row[m] = x;
        inspect(f | bit(x), m+1, weight+size_of[x]);
        enumerate(f | bit(x), m+1, x, weight+size_of[x]);
    }
}

int main() {
    for (int t = 0; t < N; ++t) {
        size_of[t] = std::popcount(unsigned(t));
        for (int x = 0; x < N; ++x) if ((x & t) == x) cube[t] |= bit(x);
    }
    for (int m = 1; m <= N; ++m) for (int d = 0; d <= m; ++d) {
        cpp_int lhs = power(d) << (2*d), rhs = power(m+d);
        while (lhs < rhs) { lhs <<= 2; ++needed[m][d]; }
        attainable[m][d] = lhs == rhs;
    }
    enumerate(0, 0, N, 0);
    assert(tested == 2771103);
    std::cout << "Families " << tested << ", exterior comparisons " << transfers
              << "\nHalf-distance mean checks " << counter_checks
              << "\nEqualities " << equal << ", positive distance " << nontrivial << "\n";
}
