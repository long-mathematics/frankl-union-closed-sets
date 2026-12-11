// The cost of directions added to a five-bit quotient of a higher-dimensional cube.
struct QuotientChecks {
    std::array<std::vector<unsigned>,16> translate;
    std::array<std::uint64_t,17> below_profile{}, positive_ties{};
    QuotientChecks() {
        for(int v=0; v<16; ++v) {
            auto &table = translate[v];
            table.resize(65536);
            for(unsigned mask=1; mask<65536; ++mask) {
                unsigned low = mask & -mask;
                table[mask] = table[mask^low] | (1U << (__builtin_ctz(low)^v));
            }
        }
    }
    bool verify(unsigned x, unsigned y, const Slice &a, const Slice &b,
                int I, int target, std::uint64_t orbit) {
        // Nonnegative extra costs make every case I>=target immediate.
        if(I>=target) return true;
        const int k=a.size+b.size;
        below_profile[k]+=orbit;
        std::array<int,5> bias{};
        for(int j=0;j<4;++j) bias[j]=std::abs(a.bias[j]+b.bias[j]);
        bias[4]=std::abs(a.size-b.size);
        std::array<int,32> cheapest, remaining{};
        cheapest.fill(1000);
        cheapest[0]=0;
        for(int mask=0;mask<32;++mask) {
            for(int j=0;j<5;++j) if(!(mask & (1<<j))) remaining[mask]+=bias[j];
        }
        for(int v=1; v<32; ++v) {
            const auto &perm=translate[v&15];
            int cost;
            if(v&16) cost=__builtin_popcount(x^perm[y]);
            else cost=(__builtin_popcount(x^perm[x])+__builtin_popcount(y^perm[y]))/2;
            if(cost>target-I) continue;
            // OR only moves to supersets. A repeated direction cannot improve a cost.
            for(int mask=31;mask>=0;--mask) {
                const int next=mask|v;
                cheapest[next]=std::min(cheapest[next],cheapest[mask]+cost);
            }
        }
        bool positive=false;
        for(int mask=0;mask<32;++mask) {
            int score=I+cheapest[mask]+remaining[mask];
            if(score<target) {
                std::cerr << "Quotient violation " << x << ' ' << y << ' ' << mask << '\n';
                return false;
            }
            if(score==target && remaining[mask]>0) positive=true;
        }
        if(positive) positive_ties[k]+=orbit;
        return true;
    }
};
