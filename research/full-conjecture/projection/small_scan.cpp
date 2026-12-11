// Exhaust all separating union-closed families containing empty and full on <=5 points.
// A direction is tested when its complete-edge bases have nonempty union.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <vector>

struct Census {
    int n, size;
    std::array<bool, 32> present{};
    std::vector<int> rows;
    std::uint64_t families = 0, directions = 0, failed = 0;

    explicit Census(int dimension) : n(dimension), size(1 << n), rows{0, size - 1} {
        present[0] = present[size - 1] = true;
    }

    void count() {
        std::array<int, 5> degree{}, distinguished{}, edges{}, base_union{};
        std::array<std::array<int, 5>, 5> edge_degree{};
        for (int row : rows) {
            for (int i = 0; i < n; ++i) {
                if (!(row & (1 << i))) continue;
                ++degree[i];
                distinguished[i] |= (size - 1) ^ row;
                int base = row ^ (1 << i);
                if (!present[base]) continue;
                ++edges[i];
                base_union[i] |= base;
                for (int j = 0; j < n; ++j)
                    if (base & (1 << j)) ++edge_degree[i][j];
            }
        }
        for (int i = 0; i < n; ++i)
            for (int j = 0; j < i; ++j)
                if (!(distinguished[i] & (1 << j)) && !(distinguished[j] & (1 << i))) return;
        ++families;
        for (int i = 0; i < n; ++i) {
            if (!base_union[i]) continue;
            ++directions;
            bool shared = false;
            for (int j = 0; j < n; ++j) {
                if (i == j) continue;
                int base_degree = edge_degree[i][j];
                int projected_degree = degree[j] - base_degree;
                if (2 * base_degree >= edges[i] &&
                    2 * projected_degree >= static_cast<int>(rows.size()) - edges[i])
                    shared = true;
            }
            if (!shared) ++failed;
        }
    }

    void visit(int mask) {
        if (mask == 0) {
            count();
            return;
        }
        visit(mask - 1);
        for (int row : rows) {
            int joined = mask | row;
            if (joined != mask && !present[joined]) return;
        }
        rows.push_back(mask);
        present[mask] = true;
        visit(mask - 1);
        present[mask] = false;
        rows.pop_back();
    }
};

int main() {
    std::cout << "n,separating_families,nontrivial_directions,disjoint_witness_lists\n";
    for (int n = 2; n <= 5; ++n) {
        Census census(n);
        census.visit(census.size - 2);
        std::cout << n << ',' << census.families << ',' << census.directions
                  << ',' << census.failed << '\n';
    }
}
