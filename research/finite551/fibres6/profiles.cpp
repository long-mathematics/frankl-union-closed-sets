// Enumerate nonempty sections on two triples, ignoring the empty trace.
// Requires C++20. Output is one vector per distinct profile, in mixed-radix order.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>
using Word = std::uint64_t;
constexpr Word bit(int i) { return Word{1} << i; }
Word byRank[7], requiresMask[64], allowed[64][8][256];
int digit[64];
constexpr int radix[] = {1,7,10,7,19,10,3,7,7,1};
std::vector<unsigned char> found;
std::vector<std::array<int,64>> group;
Word labelled = 0;
void initialize() {
    int size = 1;
    for (int d : radix) size *= d;
    found.resize(size);
    int capacity[10]{};
    for (int i=1; i<64; ++i) {
        byRank[std::popcount(unsigned(i))] |= bit(i);
        requiresMask[i|7] |= bit(i);
        requiresMask[i|56] |= bit(i);
        int a = std::popcount(unsigned(i&7)), b = std::popcount(unsigned(i>>3));
        if (a>b) std::swap(a,b);
        int position = b*(b+1)/2+a;
        ++capacity[position];
        digit[i] = 1;
        for (int j=0; j<position; ++j) digit[i] *= radix[j];
        for (int j=1; j<64; ++j) {
            int u = i|j;
            for (int v=0; v<256; ++v)
                if (v & (1<<(u%8))) allowed[i][u/8][v] |= bit(j);
        }
    }
    for(int j=0;j<9;++j) if(capacity[j]+1!=radix[j]) throw std::logic_error("wrong radix");
    std::array<int,6> perm{0,1,2,3,4,5};
    do {
        std::array<int,64> image{};
        for (int i=1; i<64; ++i)
            for (int j=0; j<6; ++j)
                if (i & (1<<j)) image[i] |= 1<<perm[j];
        if (image[7]==7 || image[7]==56) group.push_back(image);
    } while (std::next_permutation(perm.begin(),perm.end()));
}
// Keep only the least rank-four-and-above prefix in its orbit.
int multiplicity(Word prefix) {
    int fixed = 0;
    for (const auto &g : group) {
        Word image = 0;
        for (Word s=prefix; s; s&=s-1) image |= bit(g[std::countr_zero(s)]);
        if (image < prefix) return 0;
        if (image == prefix) ++fixed;
    }
    return int(group.size())/fixed;
}
void search(int rank, Word candidates, Word chosen, int index, int copies) {
    if (rank==3 && !copies) {
        copies = multiplicity(chosen);
        if (!copies) return;
    }
    if (!rank) {
        labelled += copies;
        found[index] = 1;
        return;
    }
    for (Word layer = candidates & byRank[rank]; layer; layer&=layer-1) {
        int i = std::countr_zero(layer);
        candidates &= ~bit(i);
        Word next = chosen | bit(i);
        Word compatible = 0;
        for (int b=0; b<8; ++b)
            compatible |= allowed[i][b][(next>>(8*b)) & 255];
        // Selecting i requires every future j to have i|j already selected.
        // Continue this rank without repeating the orbit check.
        Word pending = candidates & compatible;
        search(rank,pending,next,index+digit[i],copies);
        candidates &= ~requiresMask[i];
    }
    search(rank-1,candidates,chosen,index,copies);
}
int main() {
    initialize();
    if (group.size()!=72) throw std::logic_error("wrong group");
    search(5,bit(63)-2,bit(63),0,0);
    if (labelled!=14748666157ULL) throw std::logic_error("wrong section count");
    std::cerr << "Labelled sections " << labelled << '\n';
    std::cerr << "Profiles " << std::count(found.begin(),found.end(),1) << '\n';
    for (int i=0; i<int(found.size()); ++i) if (found[i]) {
        int n=i;
        for (int j=1;j<9;++j) {
            std::cout << n%radix[j] << ' ';
            n/=radix[j];
        }
        std::cout << "1\n";
    }
}
