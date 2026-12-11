// Exhaust the possible systems on three to six points for components.md.
// The empty row and the full row are mandatory. No one- or two-point rows.
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#ifdef NDEBUG
#error Enable assertions
#endif

namespace {
using U = std::uint64_t;
using Counts = std::array<int,5>;
// lower bounds for the mean occupied trace size, scaled by 15
constexpr int cost[] = {0,0,0,20,24,27,30};

struct Search {
    int n, full;
    int candidates[64], used=0;
    int rows[64]{};
    int degrees[6]{};
    Counts sub{};
    explicit Search(int k): n(k),full((1<<n)-1) {
        for (int i=full-1;i>0;--i) if (std::popcount(unsigned(i))>=3)
            candidates[used++]=i;
        for (int i=0;i<n;++i) degrees[i]=1;
        rows[0]=full;
    }
    int classify(int a,int common) const {
        if (common) return 1;
        for (int t=0;t<a-1;++t) {
            int s=rows[t], k=std::popcount(unsigned(s));
            int inside=0;
            for (int x=s;x;x&=x-1) inside+=degrees[std::countr_zero(unsigned(x))];
            if (15*inside >= a*(15*k-cost[k])) return 2;
        }
        if (a==4 && (rows[1]^rows[2])==full &&
            std::popcount(unsigned(rows[1]))==3 &&
            std::popcount(unsigned(rows[2]))==3) return 3;
        return 4;
    }
    void visit(int i, U family, int count, int common) {
        if (i==used) {
            ++sub[0];
            ++sub[classify(count+1,common)]; // include empty
            return;
        }
        int x=candidates[i];
        visit(i+1,family,count,common);
        for (int t=0;t<count;++t)
            if (!(family & (U(1)<<(x|rows[t])))) return;
        rows[count]=x;
        for (int s=x;s;s&=s-1) ++degrees[std::countr_zero(unsigned(s))];
        visit(i+1,family|(U(1)<<x),count+1,common&x);
        for (int s=x;s;s&=s-1) --degrees[std::countr_zero(unsigned(s))];
    }
};
} // namespace

int main() {
    std::cout<<"points total common score two_triples other\n";
    for (int n=3;n<=6;++n) {
        Search s(n);
        s.visit(0,U(1)<<s.full,1,s.full);
        std::cout<<n;
        for (auto v:s.sub) std::cout<<" "<<v;
        std::cout<<std::endl;
        assert(s.sub[4]==0);
        assert(s.sub[3]==(n==6?10:0));
        assert(s.sub[0]==s.sub[1]+s.sub[2]+s.sub[3]);
    }
}
