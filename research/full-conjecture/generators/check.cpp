// Finite local lemma for three exceptional generators.
// C++17, one thread, no external libraries, no floating point.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using Masks = std::vector<int>;
using Balance = std::array<int, 9>;

void require(bool condition, const char* message) {
    if (!condition) throw std::runtime_error(message);
}

Masks distinct(Masks masks) {
    std::sort(masks.begin(), masks.end());
    masks.erase(std::unique(masks.begin(), masks.end()), masks.end());
    return masks;
}

Masks joins(const Masks& generators) {
    Masks result{0};
    for (int generator : generators) {
        const auto previous = result;
        for (int mask : previous) result.push_back(mask | generator);
        result = distinct(result);
    }
    return result;
}

struct Component {
    std::string name;
    int points = 0;
    int top = 0;
    Masks edges;
    std::vector<Masks> translates;
    // For edge e, mandatory[e] is the set of points hit as singleton
    // intersections by some other internal edge. The second table is
    // the additional singleton intersection supplied by an exterior mask.
    Masks mandatory;
    std::vector<Masks> singleton;

    Component(std::string id, std::vector<std::string> labels) : name(id) {
        for (const auto& label : labels) {
            require(label.size() == 3, "bad triple");
            int mask = 0;
            for (char c : label) {
                require(c >= 'a' && c <= 'i', "bad point");
                mask |= 1 << (c - 'a');
                points = std::max(points, c - 'a' + 1);
            }
            edges.push_back(mask);
            top |= mask;
        }
        require(top == (1 << points) - 1, "unused point");
        const auto base = joins(edges);
        for (int t = 0; t <= top; ++t) {
            Masks translated;
            for (int a : base) translated.push_back(t | a);
            translates.push_back(distinct(translated));
        }
        for (int e : edges) {
            Masks hits(top + 1, 0);
            for (int a = 1; a <= top; ++a) {
                int meet = e & a;
                if (meet != 0 && (meet & (meet - 1)) == 0) hits[a] = meet;
            }
            int forced = 0;
            for (int f : edges) forced |= hits[f];
            mandatory.push_back(forced);
            singleton.push_back(hits);
        }
    }

    bool two_neighbors(int a, int b, int c) const {
        for (std::size_t i = 0; i < edges.size(); ++i) {
            const auto& hit = singleton[i];
            if ((mandatory[i] | hit[a] | hit[b] | hit[c]) != edges[i]) return true;
        }
        return false;
    }

    // Return the support size of the first weight that works for ALL
    // occupied fibre types for these fixed traces. A zero means no single
    // point or equally weighted pair survived.
    int common_witness(const Masks& generators) const {
        const Masks lattice = joins(generators);
        const int length = static_cast<int>(lattice.size());
        require(length <= 8, "too many traces");
        std::vector<Balance> balances;
        for (int chosen = 1; chosen < (1 << length); ++chosen) {
            std::array<bool, 512> present{};
            Balance degrees{};
            int size = 0;
            for (int i = 0; i < length; ++i) {
                if (!(chosen & (1 << i))) continue;
                for (int mask : translates[lattice[i]]) {
                    if (present[mask]) continue;
                    present[mask] = true;
                    ++size;
                    for (int v = 0; v < points; ++v) degrees[v] += (mask >> v) & 1;
                }
            }
            for (int v = 0; v < points; ++v) degrees[v] = 2 * degrees[v] - size;
            balances.push_back(degrees);
        }
        for (int i = 0; i < points; ++i) {
            if (std::all_of(balances.begin(), balances.end(),
                            [i](const Balance& b) { return b[i] >= 0; })) return 1;
        }
        for (int i = 0; i < points; ++i) {
            for (int j = i + 1; j < points; ++j) {
                if (std::all_of(balances.begin(), balances.end(),
                                [i,j](const Balance& b) { return b[i] + b[j] >= 0; })) return 2;
            }
        }
        return 0;
    }
};

int main() {
    const std::vector<Component> systems = {
        {"P1", {"abc"}}, {"P2", {"abc","cde"}}, {"D2", {"abc","abd"}},
        {"P3", {"abc","cde","efg"}}, {"D3", {"abc","abd","cef"}},
        {"P4", {"abc","cde","efg","ghi"}}, {"D4", {"abc","abd","cef","fgh"}}
    };
    std::cout << "type two_masks singleton pair | three_masks two_neighbor singleton pair exceptional\n";
    for (const auto& system : systems) {
        const int u = system.top;
        std::array<int, 3> two{};
        for (int a = 0; a <= u; ++a) {
            for (int b = a; b <= u; ++b) ++two[system.common_witness({a,b})];
        }
        require(two[0] == 0, "two-mask failure");
        std::array<int, 3> three{};
        std::int64_t immediate = 0;
        for (int a = 1; a <= u; ++a) {
            for (int b = a + 1; b <= u; ++b) {
                for (int c = b + 1; c <= u; ++c) {
                    if (system.two_neighbors(a,b,c)) {
                        ++immediate;
                        continue;
                    }
                    const int support = system.common_witness({a,b,c});
                    if (!support)
                        require(system.name == "P1" && a == 1 && b == 2 && c == 4,
                                "unexpected three-mask failure");
                    ++three[support];
                }
            }
        }
        const auto total = immediate + three[0] + three[1] + three[2];
        require(total == std::int64_t(u) * (u - 1) * (u - 2) / 6, "three-mask count");
        require(three[0] == (system.name == "P1" ? 1 : 0), "wrong exception count");
        std::cout << system.name << ' ' << two[1]+two[2] << ' ' << two[1] << ' ' << two[2]
                  << " | " << total << ' ' << immediate << ' ' << three[1] << ' '
                  << three[2] << ' ' << three[0] << '\n';
    }
    std::cout << "PASS: only the three singleton masks on an isolated triple lack a witness.\n";
}
