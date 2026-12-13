// Exhaustive rank checks with no external dependencies. C++20.
#include <algorithm>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>

namespace {
using Word = std::uint64_t;
using Row = unsigned;
constexpr int D = 6, N = 1 << D;
int binom[2*D+1][2*D+1];
int profile[N+1][D+1], normal[D+1][N+1][D+1];
int width[N+1];
Word columns[D];
Row rows[N];
int hist[D+1];
long long tested, separating, joint, thresholds;

void ensure(bool yes) {
    if (!yes) {
        std::cerr << "rank check failed\n";
        std::exit(1);
    }
}

void profiles() {
    for (int i = 0; i <= 2*D; ++i) {
        binom[i][0] = 1;
        for (int j = 1; j <= i; ++j)
            binom[i][j] = binom[i-1][j] + binom[i-1][j-1];
    }
    for (int m = 1; m <= N; ++m) {
        int k = width[m] = std::bit_width(Row(m-1));
        // Add the next member of the nested family. Check against
        // the formula using the colex segment of omission witnesses.
        int size = (m > 1) + std::popcount((1u << k) - m);
        for (int t = 0; t <= D; ++t) {
            profile[m][t] = profile[m-1][t] + (size <= t);
            int bound = binom[k][t];
            for (int r = 0; r < m; ++r)
                bound += std::popcount(Row(r)) > k-t;
            ensure(profile[m][t] == bound);
        }
    }
    for (int n = 1; n <= D; ++n) {
        for (int m = n; m <= (1 << n); ++m) {
            int ell = m;
            while (ell && ell - width[ell] != m - n)
                --ell;
            if (m > n)
                ensure(ell && width[ell] <= n);
            for (int t = 0; t <= D; ++t) {
                normal[n][m][t] = m == n ? std::min(t, n) :
                    profile[ell][t] + std::max(0, std::min(n,t) - width[ell]);
                if (m > n) {
                    int inc = normal[n][m][t] - normal[n][m-1][t];
                    ensure(0 <= inc && inc <= 1);
                }
            }
        }
    }
    for (int i = 0; i < D; ++i)
        for (Row x = 0; x < N; ++x)
            if ((x >> i) & 1)
                columns[i] |= Word(1) << x;
}

void check(Word mask, int m, bool with_marks) {
    ++tested;
    const Row top = rows[0];
    const int n = std::popcount(top);
    bool sep = n != 0;
    for (int i = 0; i < D; ++i)
        if ((top >> i) & 1)
            for (int j = 0; j < i; ++j)
                if (!(mask & (columns[i] ^ columns[j])))
                    sep = false;
    separating += sep;
    int count = 0;
    for (int t = 0; t <= n; ++t) {
        count += hist[t];
        ensure(count <= profile[m][t]);
        if (t < n && 2*m <= (1 << n))
            ensure(count <= profile[m-1][t]);
        if (sep) {
            ensure(m >= n);
            ensure(count <= normal[n][m][t]);
        }
        ++thresholds;
    }
    ensure(count == m);
    if (!with_marks)
        return;

    // For each row find a shortest omission set, independently of
    // other rows. This tests the strongest count for each rectangle.
    int counts[D+1][D+1] = {};
    int mins[N];
    std::fill_n(mins, m, n+1);
    for (Row s = top;; s = (s-1)&top) {
        for (int j = 0; j < m; ++j) {
            if (!(s & rows[j])) {
                mins[j] = std::min(mins[j], std::popcount(s));
                break;
            }
        }
        if (s == 0)
            break;
    }
    for (int j = 0; j < m; ++j) {
        ensure(mins[j] <= n);
        ++counts[std::popcount(rows[j])][mins[j]];
    }
    for (int a = 0; a <= n; ++a) {
        int prefix = 0;
        for (int b = 0; b <= n; ++b) {
            prefix += counts[a][b];
            counts[a][b] = prefix + (a == 0 ? 0 : counts[a-1][b]);
            ensure(counts[a][b] <= binom[a+b][a]);
            ++joint;
        }
    }
}

// Insert the rows in decreasing binary order. Every union with an
// earlier row is larger than the new row and so must already be present.
void visit(Word mask, int m, Row last, int limit, bool with_marks) {
    for (Row x = 0; x < last; ++x) {
        int j = 0;
        while (j < m && ((mask >> (x | rows[j])) & 1))
            ++j;
        if (j != m)
            continue;
        Word next = mask | (Word(1) << x);
        rows[m] = x;
        ++hist[std::popcount(x)];
        check(next, m+1, with_marks);
        if (m+1 < limit)
            visit(next, m+1, x, limit, with_marks);
        --hist[std::popcount(x)];
    }
}

void run(int d, int limit, bool with_marks) {
    tested = separating = joint = thresholds = 0;
    visit(0, 0, 1u << d, limit, with_marks);
    std::cout << "ground " << d << ", up to " << limit << " rows, "
              << tested << " families, " << separating << " separating on nonempty union\n"
              << "rank thresholds " << thresholds << ", joint rectangles " << joint << '\n';
}
}

int main() {
    profiles();
    run(5, 32, true);
    run(6, 8, false);
}
