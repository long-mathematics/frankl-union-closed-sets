// Enumerate the four-set systems inside a 5-, 6- or 7-point member.
// Each line is ground size, number of four-sets, unordered full-union pairs,
// and the numbers of forced proper five-sets and six-sets.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>

using System = std::uint64_t;
using Profile = std::array<int, 4>;

struct Subset {
    int rank;
    System contained = 0;
    std::vector<System> covers;
};

class Enumeration {
    int n, full, cap;
    std::vector<int> fours;
    std::vector<System> neighbors;
    std::vector<Subset> proper;
    std::set<Profile> profiles;

    void search(int first, int count, int pairs, System chosen) {
        int forced5 = 0, forced6 = 0;
        for (const auto& subset : proper) {
            System members = chosen & subset.contained;
            if (__builtin_popcountll(members) > (subset.rank == 5 ? 4 : 6))
                return;
            // A subset is generated iff all its points occur among the chosen
            // four-sets contained in it. Their union then equals that subset.
            bool generated = std::all_of(subset.covers.begin(), subset.covers.end(),
                [members](System point) { return (members & point) != 0; });
            if (generated) {
                if (subset.rank == 5) ++forced5;
                else ++forced6;
            }
        }
        // A seven-point member contains at most thirteen five-sets.
        if (n == 7 && forced5 > 13) return;
        profiles.insert({count, pairs, forced5, forced6});
        if (count == cap) return;
        for (int j = first; j < static_cast<int>(fours.size()); ++j)
            search(j + 1, count + 1, pairs + __builtin_popcountll(chosen & neighbors[j]),
                   chosen | (System{1} << j));
    }

public:
    explicit Enumeration(int points) : n(points), full((1 << n) - 1),
                                      cap(n == 5 ? 4 : n == 6 ? 6 : 9) {
        for (int s = 0; s < full; ++s)
            if (__builtin_popcount(static_cast<unsigned>(s)) == 4) fours.push_back(s);
        neighbors.resize(fours.size());
        for (int j = 0; j < static_cast<int>(fours.size()); ++j)
            for (int i = 0; i < j; ++i)
                if ((fours[i] | fours[j]) == full) neighbors[j] |= System{1} << i;
        for (int s = 0; s < full; ++s) {
            int r = __builtin_popcount(static_cast<unsigned>(s));
            if (r < 5) continue;
            Subset subset{r, 0, {}};
            for (int j = 0; j < static_cast<int>(fours.size()); ++j)
                if ((s & fours[j]) == fours[j]) subset.contained |= System{1} << j;
            for (int x = 0; x < n; ++x) if (s & (1 << x)) {
                System incident = 0;
                for (int j = 0; j < static_cast<int>(fours.size()); ++j)
                    if (fours[j] & (1 << x)) incident |= System{1} << j;
                subset.covers.push_back(incident);
            }
            proper.push_back(subset);
        }
    }

    void run() {
        profiles.insert({0, 0, 0, 0});
        // Any nonempty system may be relabeled to contain the first four-set.
        search(1, 1, 0, 1);
        for (auto row : profiles)
            std::cout << n << ' ' << row[0] << ' ' << row[1] << ' '
                      << row[2] << ' ' << row[3] << '\n';
    }
};

int main() {
    for (int n : {5, 6, 7}) Enumeration(n).run();
}
