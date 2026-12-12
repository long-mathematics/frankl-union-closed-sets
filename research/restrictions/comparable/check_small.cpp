// Independent regression test for Sections 6 and 10 of the strict half proof.
// c++ -std=c++17 -O2 check_small.cpp -o check_small && ./check_small
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Bits = std::uint32_t;
constexpr int A = 3, B = 4;
constexpr Bits bit(int j) { return Bits{1} << j; }
using Generators = std::array<Bits,5>;

// The first d labels form the specified maximal mask. The three ordinary
// generators have labels 0,1,2. The only relation is A strictly below B.
void check(int d) {
    const int mask = (1 << d) - 1;
    std::vector<int> options;
    for (int m = 1; m < 32; ++m) {
        if ((m & bit(A)) && !(m & bit(B))) continue;
        if ((m & mask) == mask) continue;
        options.push_back(m);
    }
    const Bits total = bit(options.size());
    std::uint64_t eligible = 0, special = 0, tight = 0;
    for (Bits pattern = 0; pattern < total; ++pattern) {
        // Each point is identified with its incidence mask. The distinguished
        // point has bit 0. A column may be present at most once.
        Generators S{};
        for (int j = 0; j < d; ++j) S[j] = 1;
        for (std::size_t a = 0; a < options.size(); ++a)
            if (pattern & bit(a))
                for (int j = 0; j < 5; ++j)
                    if (options[a] & bit(j)) S[j] |= bit(a+1);

        bool valid = true;
        for (int j = 0; j < 5; ++j)
            for (int k = 0; k < 5; ++k)
                if (j != k && !(j == A && k == B) && !(S[j] & ~S[k]))
                    valid = false;
        if (!valid) continue;
        // The containment test also implies irreducibility, because every
        // generator contains at most one other generator.
        Bits reached = S[0];
        for (int pass = 0; pass < 4; ++pass)
            for (Bits s : S) if (s & reached) reached |= s;
        for (Bits s : S) if (!(s & reached)) valid = false;
        if (!valid) continue;

        std::array<Bits,32> rows{};
        for (int j = 0; j < 5; ++j)
            for (int k = 0; k < (1 << j); ++k) rows[k+(1 << j)] = rows[k] | S[j];
        std::sort(rows.begin(),rows.end());
        const int l = std::unique(rows.begin(),rows.end())-rows.begin();
        if (l < 16) continue;
        ++eligible;
        // For a difference X, each of its points gives a separate upper
        // bound on Pr(X is contained in Z). Return the least numerator.
        auto omitted = [&](Bits X) {
            int best = l;
            for (Bits left = X; left; left &= left-1) {
                const Bits point = left & -left;
                int count = 0;
                for (int j = 0; j < l; ++j) count += (rows[j] & point) == 0;
                best = std::min(best,count);
            }
            return best;
        };
        if (d == 2) {
            int r = omitted(S[0] & ~S[1]), s = omitted(S[1] & ~S[0]);
            if (r > s) std::swap(r,s);
            const bool ordinary = (32*r <= 12*l && 32*s <= 19*l) ||
                                  (32*r <= 8*l && 32*s <= 22*l);
            const bool onlyB = !( (S[0] ^ S[1]) & (S[2] | S[A]) );
            if (onlyB) {
                ++special;
                if (32*omitted(1) > 11*l || 2*r > l || 16*s > 9*l)
                    throw std::logic_error("B-only estimate failed");
            } else if (!ordinary) {
                throw std::logic_error("pair estimate failed");
            }
        } else {
            std::array<int,3> sums{};
            for (int j = 0; j < 3; ++j) {
                Bits x = S[j], y = S[(j+1)%3];
                sums[j] = omitted(x & ~y) + omitted(y & ~x);
            }
            std::sort(sums.rbegin(),sums.rend());
            int sum = 0;
            const std::array<int,3> caps{19,35,50};
            for (int j = 0; j < 3; ++j) {
                sum += sums[j];
                if (16*sum > caps[j]*l)
                    throw std::logic_error("triple partial sum failed");
            }
            if (16*sum == 50*l) ++tight;
        }
    }
    std::cout << "Mask size " << d << ", patterns " << total
              << ", eligible " << eligible;
    if (d == 2) std::cout << ", B-only cases " << special;
    if (d == 3) std::cout << ", final partial sum equalities " << tight;
    std::cout << '\n';
}
int main() {
    check(2);
    check(3);
}
