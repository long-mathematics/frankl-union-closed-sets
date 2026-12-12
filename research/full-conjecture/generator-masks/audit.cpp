// A second search for the two-mask test, C++20.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string_view>
#include <vector>

namespace {
using U = unsigned;
using Seed = std::array<U, 3>;
constexpr U max_n = 12, N = 1u << max_n;
constexpr U max_edges = 1800;
template<U words> using Bits = std::array<std::uint64_t, words>;
template<class S> void put(S& s, U i) { s[i / 64] |= UINT64_C(1) << (i % 64); }
bool in(U a, U b) { return (a & b) == a; }
U cardinal(U x) { return std::popcount(x); }

struct Problem {
    U n, a, b, k, A, B, limit;
    std::vector<U> masks;
    bool charge[N]{};
    // k counts the entries of B outside A.
    bool ok(U x, U y) const {
        if (in(x, y) || in(y, x)) return false;
        for (int d = 0; d < 2; ++d) {
            if (cardinal(x) == a && (cardinal(y & ~x) > k ||
                (cardinal(y & ~x) == k && cardinal(y) > b))) return false;
            std::swap(x, y);
        }
        return true;
    }
    Problem(U n0, U a0, U b0, U k0)
        : n(n0), a(a0), b(b0), k(k0), A((1u << a) - 1),
          B(((1u << b) - 1) << (a + k - b)), limit(1u << (n - a - k)) {
        assert(limit <= 128 && ok(A,B) && n <= max_n);
        for (U u = 0; u < (1u << n); ++u) {
            charge[u] = !in(A, u) && !in(B, u);
            if (cardinal(u) >= 2 && cardinal(u) <= a && ok(u, A) && ok(u, B))
                masks.push_back(u);
        }
        assert(masks.size() <= max_edges);
    }
    // Order A, B, then the three witnesses by invariant statistics.
    // Order vertices in each cell of the partition by A and B, keeping
    // the distinguished last vertex fixed. Ties can produce duplicates.
    std::vector<Seed> seeds() const {
        std::vector<Seed> list;
        std::vector<U> incident;
        for (U i = 0; i < masks.size(); ++i)
            if (masks[i] & (1u << (n - 1))) incident.push_back(i);
        auto counts = [&](U x) {
            return std::array<U,4>{cardinal(x), cardinal(x&A), cardinal(x&B), cardinal(x&A&B)};
        };
        for (U i : incident)
          for (U j : incident)
            if (ok(masks[i], masks[j]) && counts(masks[i]) <= counts(masks[j]))
              for (U h : incident) {
                U x = masks[i], y = masks[j], z = masks[h];
                if (in(x, y | z) || in(y, x | z) || in(z, x | y)) continue;
                if (!ok(x, z) || !ok(y, z) || counts(y) > counts(z)) continue;
                auto weight = [&](U m) {return cardinal(x&m)+cardinal(y&m)+cardinal(z&m);};
                if (a == b && weight(A) > weight(B)) continue;
                bool ordered = true;
                for (U v = 1; v + 1 < n; ++v) {
                    for (U mask : {A,B,x,y,z}) {
                        U two = (mask >> (v - 1)) & 3u;
                        if (two == 0 || two == 3) continue;
                        if (two == 1 && mask != A && mask != B) ordered = false;
                        break;
                    }
                }
                if (ordered) list.push_back({i,j,h});
            }
        return list;
    }
};

template<U W> struct Tables {
    Bits<W> allowed[max_edges]{}, touch[max_n]{};
    explicit Tables(const Problem& p) {
        assert(p.masks.size() <= W * 64);
        for (U i = 0; i < p.masks.size(); ++i) {
            for (U j = 0; j < p.masks.size(); ++j)
                if (p.ok(p.masks[i], p.masks[j])) put(allowed[i], j);
            for (U v = 0; v < p.n; ++v)
                if ((p.masks[i] >> v) & 1) put(touch[v], i);
        }
    }
};

template<U W> struct Node {
    Bits<W> available{};
    U length = 1;
    U counted[128]{}; // empty union
    U used[130]{}, depth = 2;
};

template<U W> struct Audit {
    const Problem& p;
    const Tables<W>& table;
    std::uint64_t nodes = 0, leaves = 0;
    // Copy the state. On each insertion rebuild the membership test
    // from the old list. A completed mask remains completed under union.
    bool append(Node<W>& child, U i) {
        U edge = p.masks[i];
        U old = child.length;
        std::uint64_t present[N / 64]{};
        for (U j = 0; j < old; ++j) {
            U x = child.counted[j];
            present[x / 64] |= UINT64_C(1) << (x % 64);
        }
        for (U j = 0; j < old; ++j) {
            U x = child.counted[j] | edge;
            if (!p.charge[x]) continue;
            auto bit = UINT64_C(1) << (x % 64);
            if (present[x / 64] & bit) continue;
            if (child.length + 1 >= p.limit) return false;
            present[x / 64] |= bit;
            child.counted[child.length++] = x;
        }
        assert(child.length > old);
        child.used[child.depth++] = edge;
        for (U j = 0; j < W; ++j) child.available[j] &= table.allowed[i][j];
        return true;
    }
    void visit(Node<W>& s) {
        ++nodes;
        // First search for an old pair that is still a cover. Empty
        // links are treated as having the empty cover. A continuation
        // must break the cover by some additional edge.
        U best = 1000, lack = 0;
        Bits<W> options{};
        for (U v = 0; v < p.n; ++v) {
            U inc[130], d = 0, all = 0;
            for (U j = 0; j < s.depth; ++j)
                if ((s.used[j] >> v) & 1) all |= inc[d++] = s.used[j];
            bool covered = d <= 2;
            for (U j = 1; j < d && !covered; ++j)
                for (U k = 0; k < j; ++k)
                    if ((inc[j] | inc[k]) == all) covered = true;
            if (!covered) continue;
            lack += d == 0 ? 3 : d == 1 ? 2 : 1;
            Bits<W> trial{};
            U total = 0;
            for (U j = 0; j < W; ++j) {
                trial[j] = s.available[j] & table.touch[v][j];
                if (d >= 2) {
                    for (auto w = trial[j]; w; w &= w - 1) {
                        U i = j * 64 + std::countr_zero(w);
                        if (in(p.masks[i], all)) trial[j] &= ~(w & -w);
                    }
                }
                total += std::popcount(trial[j]);
            }
            if (!total) return;
            if (total <= best) { best = total; options = trial; }
        }
        if (!lack) { ++leaves; return; }
        if (p.a * (p.limit - 1 - s.length) < lack) return;
        for (U j = 0; j < W; ++j)
            for (auto w = options[j]; w; w &= w - 1) {
                s.available[j] ^= w & -w;
                Node<W> child = s;
                if (append(child, j * 64 + std::countr_zero(w))) visit(child);
            }
    }
    void check(Seed t) {
        Node<W> start;
        start.used[0] = p.A;
        start.used[1] = p.B;
        for (U i = 0; i < p.masks.size(); ++i) put(start.available, i);
        for (U i : t) if (!append(start, i)) return;
        visit(start);
    }
};
template<U W> bool run(const Problem& p) {
    const Tables<W> tab(p);
    auto list = p.seeds();
    std::uint64_t total = 0, leaves = 0;
    #ifdef _OPENMP
    #pragma omp parallel for schedule(dynamic) reduction(+:total,leaves)
    #endif
    for (int i = 0; i < int(list.size()); ++i) {
        Audit<W> a{p,tab};
        a.check(list[i]);
        total += a.nodes;
        leaves += a.leaves;
    }
    std::cout << p.n << " " << p.a << " " << p.a+p.k << " " << p.b << " "
              << p.masks.size() << " " << list.size() << " " << total << " "
              << leaves << std::endl;
    return !leaves;
}
}
int main(int argc, char **argv) {
    const bool twelve = argc == 2 && std::string_view(argv[1]) == "twelve";
    if (argc > 1 && !twelve) return 2;
    std::cout << "t a r b choices seeds visits survivors\n";
    for (U n = twelve ? 12 : 1; n <= (twelve ? 12 : 11); ++n)
      for (U a = twelve ? 4 : 2; a <= n; ++a)
        for (U b = a; b >= 2; --b)
          for (U k = twelve ? 3 : 2; k <= b && a+k+3 <= n; ++k) {
              U limit = 1u << (n-a-k);
              if ((3*n+a-1)/a > limit+1) continue;
              Problem p(n,a,b,k);
              bool success = p.masks.size() <= 64 ? run<1>(p) :
                             p.masks.size() <= 256 ? run<4>(p) :
                             p.masks.size() <= 832 ? run<13>(p) : run<29>(p);
              if (!success) return 1;
          }
}
