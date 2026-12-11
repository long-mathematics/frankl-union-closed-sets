// Enumerate a five-cube base and its lifts invariant under one six-cube translation.
// The first four-cube slice is classified under isometries preserving the translation.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

struct Slice {
    int size = 0, boundary = 0;
    std::array<int, 4> bias{};
};
#include "quotient.hpp"

int main(int argc, char **argv) {
    if (argc>2) return 3;
    const bool quotient = argc==2 && std::string(argv[1])=="--linear";
    const bool lifted = argc==2 && !quotient;
    const int weight = lifted ? std::stoi(argv[1]) : 0;
    if (lifted && (weight<1 || weight>6)) return 3;
    // The sixth bit toggles along with the low (weight-1) bits of the base.
    const int h = lifted ? (1 << (weight-1))-1 : 0;
    const int inner = h & 15;
    constexpr int total = 1 << 16;
    std::vector<Slice> slices(total);
    std::array<int,17> best, minB, maxB;
    best.fill(10000); minB.fill(10000); maxB.fill(-1);
    std::array<std::uint64_t,17> counts{}, equality{}, tie_positive{}, tie_nonantipodal{};
    for (unsigned mask = 0; mask < total; ++mask) {
        auto &s = slices[mask];
        s.size = __builtin_popcount(mask);
        for (int x=0; x<16; ++x) {
            if (!(mask & (1U << x))) continue;
            for (int i=0; i<4; ++i) {
                s.bias[i] += ((x >> i) & 1) ? 1 : -1;
                s.boundary += !(mask & (1U << (x ^ (1<<i))));
            }
        }
    }
    std::vector<unsigned> flipped(total);
    std::vector<int> targets(17);
    for(int k=1;k<=16;++k) {
        targets[k]=targets[k-1]+6-2*__builtin_popcount(static_cast<unsigned>(k-1));
    }
    for (unsigned mask=1;mask<total;++mask) {
        const unsigned low = mask & -mask;
        flipped[mask]=flipped[mask^low] | (1U << (__builtin_ctz(low)^inner));
    }
    QuotientChecks linear;
    std::vector<bool> seen(total);
    int orbits = 0;
    for (unsigned mask=0; mask<total; ++mask) {
        if (seen[mask]) continue;
        std::array<int,4> perm{0,1,2,3};
        int orbit = 0;
        do {
            int image=0;
            for(int j=0;j<4;++j) image |= ((inner>>j)&1)<<perm[j];
            if(image!=inner) continue;
            for (int v=0; v<16; ++v) {
                unsigned translated = 0;
                for (int x=0; x<16; ++x) {
                    if (!(mask & (1U<<x))) continue;
                    int y=v;
                    for(int j=0;j<4;++j) y ^= ((x>>j)&1)<<perm[j];
                    translated |= 1U<<y;
                }
                if (!seen[translated]) { ++orbit; seen[translated] = true; }
            }
        } while (std::next_permutation(perm.begin(),perm.end()));
        ++orbits;
        const auto &a = slices[mask];
        unsigned antipode = 0;
        for(int x=0;x<16;++x) if(mask & (1U<<x)) antipode |= 1U<<(15^x);
        for (unsigned other=0; other<total; ++other) {
            const auto &b = slices[other];
            int k = a.size+b.size;
            if (k>16) continue;
            int B = (h&16) ? 0 : std::abs(a.size-b.size);
            for(int j=0;j<4;++j) if(!(inner & (1<<j))) B += std::abs(a.bias[j]+b.bias[j]);
            int I = a.boundary+b.boundary+__builtin_popcount(mask^other);
            if (h&16) I += __builtin_popcount(mask^flipped[other]);
            else I += (__builtin_popcount(mask^flipped[mask])+__builtin_popcount(other^flipped[other]))/2;
            const int target=targets[k];
            if(I+B<target) { std::cerr<<"violation "<<mask<<' '<<other<<'\n'; return 1; }
            if(quotient && !linear.verify(mask,other,a,b,I,target,orbit)) return 1;
            counts[k] += orbit;
            if (I+B < best[k]) { best[k]=I+B; minB[k]=B; maxB[k]=B; }
            else if (I+B == best[k]) { minB[k]=std::min(minB[k],B); maxB[k]=std::max(maxB[k],B); }
            if (I+B==target) {
                equality[k]+=orbit;
                if(B) tie_positive[k]+=orbit;
                // On the base, complementing all six bits induces translation by 31^h.
                const bool anti = (h==31) || (antipode==flipped[other]);
                if(!anti) tie_nonantipodal[k]+=orbit;
            }
        }
    }
    if(quotient) {
        std::cout<<"Base size, labelled bases with I<g, such bases admitting a positive-B tie:\n";
        for(int k=0;k<=16;++k) {
            std::cout<<k<<' '<<linear.below_profile[k]<<' '<<linear.positive_ties[k]<<'\n';
            if(k<16 && linear.positive_ties[k]) return 1;
        }
    }
    if(lifted) std::cout << "Six-cube translation weight: " << weight << "\n";
    std::cout<<"First-slice isometry orbits: "<<orbits<<"\n";
    std::cout<<"base_k labelled_sets min_16(I+B) 16g equality positive_B_ties nonantipodal_ties min_16B_at_min max_16B_at_min\n";
    std::uint64_t choose=1;
    for(int k=0;k<=16;++k) {
        if(counts[k]!=choose) return 2;
        int target=6*k;
        for(int v=0;v<k;++v) target-=2*__builtin_popcount(static_cast<unsigned>(v));
        std::cout<<k<<' '<<counts[k]<<' '<<best[k]<<' '<<target<<' '<<equality[k]<<' '
                 <<tie_positive[k]<<' '<<tie_nonantipodal[k]<<' '<<minB[k]<<' '<<maxB[k]<<'\n';
        choose=choose*(32-k)/(k+1);
    }
}
