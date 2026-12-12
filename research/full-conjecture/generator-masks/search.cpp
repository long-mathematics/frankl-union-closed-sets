// Necessary conditions on incidence masks of generators. C++20.
// Enumerate antichains only until all incident covers need at least three masks.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <vector>

namespace {
using U = unsigned;
using Count = std::uint64_t;
using Seed = std::array<U, 3>;
constexpr U max_t = 11, N = 1u << max_t, max_limit = 128;
bool subset(U x, U y) { return (x & y) == x; }
U size(U x) { return std::popcount(x); }
U low(U k) { return (1u << k) - 1; }

struct Test {
    // A is a mask of maximum size a. Among pairs with one mask
    // of size a, maximize union size r, breaking ties by size b.
    U t, a, r, b, A, B, limit;
    bool charge[N]{};
    std::vector<U> masks;
    std::vector<Seed> starts;
    bool compatible(U x, U y) const {
        if (subset(x, y) || subset(y, x)) return false;
        U i = size(x), j = size(y);
        if (i == a || j == a) {
            U h = size(x | y);
            if (h > r || (h == r && std::min(i, j) > b)) return false;
        }
        return true;
    }
    // Canonical form of five columns. Sort the incidence signatures
    // of the vertices and minimize over allowed column permutations.
    using Key = std::array<U, max_t>;
    Key key(Seed z) const {
        Key best;
        best.fill(32);
        do {
            for (int sw = 0; sw <= (a == b); ++sw) {
                Key signature{};
                for (U i = 0; i < t; ++i)
                    for (U x : {sw ? B : A, sw ? A : B, z[0], z[1], z[2]})
                        signature[i] = signature[i] * 2 + ((x >> i) & 1u);
                std::sort(signature.begin(), signature.end());
                best = std::min(best, signature);
            }
        } while (std::next_permutation(z.begin(), z.end()));
        return best;
    }
    Test(U t0, U a0, U r0, U b0)
        : t(t0), a(a0), r(r0), b(b0), A(low(a)),
          B((low(r) ^ A) | low(a + b - r)), limit(1u << (t - r)) {
        assert(t <= max_t && a >= b && b >= r - a && r < t);
        assert(size(A | B) == r && size(B) == b && compatible(A,B));
        assert(limit <= max_limit);
        std::vector<U> incident;
        for (U x = 0; x < (1u << t); ++x) {
            charge[x] = !subset(A, x) && !subset(B, x);
            if (size(x) >= 2 && size(x) <= a && compatible(A, x) && compatible(B, x)) {
                masks.push_back(x);
                if (x & (1u << r)) incident.push_back(x);
            }
        }
        std::set<Key> seen;
        for (U i = 0; i < incident.size(); ++i)
            for (U j = 0; j < i; ++j)
                for (U k = 0; k < j; ++k) {
                    U x = incident[k], y = incident[j], z = incident[i];
                    if (subset(x,y|z) || subset(y,z|x) || subset(z,x|y)) continue;
                    if (!compatible(x,y) || !compatible(x,z) || !compatible(y,z)) continue;
                    Seed seed{x,y,z};
                    if (seen.insert(key(seed)).second) starts.push_back(seed);
                }
    }
};

struct Search {
    const Test& p;
    Count visits = 0, leaves = 0;
    // Mask stack and incident lists, with their unions.
    U depth = 0, chosen[max_limit+2]{};
    U degree[max_t]{}, incident[max_t][max_limit+2]{}, cover[max_t]{};
    // Distinct unions not completing either A or B.
    U length = 1, rows[max_limit]{};
    bool present[N]{true};

    bool need(U v) const {
        if (degree[v] <= 2) return true;
        for (U i = 1; i < degree[v]; ++i)
            for (U j = 0; j < i; ++j)
                if ((incident[v][i] | incident[v][j]) == cover[v]) return true;
        return false;
    }
    void shrink(U saved) {
        while (length > saved) present[rows[--length]] = false;
    }
    bool extend(U e) {
        U old = length;
        for (U i = 0; i < old; ++i) {
            U x = e | rows[i];
            if (present[x] || !p.charge[x]) continue;
            rows[length++] = x;
            present[x] = true;
            if (length == p.limit) {
                shrink(old);
                return false;
            }
        }
        return true;
    }
    void push(U e) {
        assert(depth < max_limit + 2);
        chosen[depth++] = e;
        for (U bits = e; bits; bits &= bits - 1) {
            U v = std::countr_zero(bits);
            incident[v][degree[v]++] = e;
            cover[v] |= e;
        }
    }
    void pop() {
        for (U bits = chosen[--depth]; bits; bits &= bits - 1) {
            U v = std::countr_zero(bits);
            --degree[v];
            cover[v] = 0;
            for (U i = 0; i < degree[v]; ++i) cover[v] |= incident[v][i];
        }
    }
    bool feasible(U e) {
        for (U i = 2; i < depth; ++i)
            if (!p.compatible(e, chosen[i])) return false;
        U saved = length;
        if (!extend(e)) return false;
        assert(length > saved);
        shrink(saved);
        return true;
    }
    void visit(const std::vector<U>& pool) {
        ++visits;
        U required = 0, demand = 0;
        for (U v = 0; v < p.t; ++v) {
            if (!need(v)) continue;
            required |= 1u << v;
            demand += 3 - std::min(2u, degree[v]);
        }
        if (!required) {
            ++leaves;
            return;
        }
        if (demand > p.a * (p.limit - 1 - length)) return;
        std::vector<U> options;
        options.reserve(pool.size());
        U ways[max_t]{};
        for (U e : pool) {
            if (!feasible(e)) continue;
            options.push_back(e);
            for (U bits = required & e; bits; bits &= bits - 1) {
                U v = std::countr_zero(bits);
                if (!subset(e, cover[v])) ++ways[v];
            }
        }
        U pivot = 0, best = N;
        for (U bits = required; bits; bits &= bits - 1) {
            U v = std::countr_zero(bits);
            if (!ways[v] || degree[v] + ways[v] < 3) return;
            if (ways[v] < best) {
                pivot = v;
                best = ways[v];
            }
        }
        // Select the first expanding incident mask present in a completion.
        // Remove earlier options for this pivot only.
        for (U i = 0; i < options.size();) {
            U e = options[i];
            if (!(e & (1u << pivot)) || subset(e, cover[pivot])) { ++i; continue; }
            options[i] = options.back();
            options.pop_back();
            U saved = length;
            if (!extend(e)) std::abort();
            push(e);
            visit(options);
            pop();
            shrink(saved);
            if (--best == 0 || degree[pivot] + best < 3) break;
        }
    }
    void check(Seed z) {
        push(p.A);
        push(p.B);
        for (U x : z) {
            if (!extend(x)) return;
            push(x);
        }
        visit(p.masks);
    }
};

Count test(U t, U a, U r, U b) {
    const Test p(t,a,r,b);
    Count visits = 0, leaves = 0;
    #ifdef _OPENMP
    #pragma omp parallel for schedule(dynamic) reduction(+:visits,leaves)
    #endif
    for (int i = 0; i < int(p.starts.size()); ++i) {
        Search s{p};
        s.check(p.starts[i]);
        visits += s.visits;
        leaves += s.leaves;
    }
    std::cout << t << " " << a << " " << r << " " << b << " " << p.masks.size()
              << " " << p.starts.size() << " " << visits << " " << leaves << std::endl;
    return leaves;
}
}
int main() {
    std::cout << "t a r b choices seeds visits survivors\n";
    Count left = 0;
    for (U t = 7; t <= max_t; ++t)
        for (U a = 2; a + 5 <= t; ++a)
            for (U r = std::min(2*a,t-3); r >= a+2; --r)
                for (U b = a; b >= r-a; --b) {
                    if (3*t > a*(1u+(1u<<(t-r)))) continue;
                    left += test(t,a,r,b);
                }
    return left ? 1 : 0;
}
