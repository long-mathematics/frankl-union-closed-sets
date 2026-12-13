// Integer checks for monotone subset maps. Compile with C++20.
// Every mask x denotes a subset. A family uses bit x for that subset.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using U = unsigned;
using L = std::uint64_t;
using Table = std::array<U,16>;

void require(bool p) {
    if (!p) throw std::logic_error("comparison failed");
}

std::vector<U> upsets(U n) {
    const U N = 1U<<n;
    std::vector<U> result;
    for (U a=0; a<(1U<<N); ++a) {
        bool ok = true;
        for (U x=0; x<N; ++x) if ((a>>x)&1U)
            for (U i=1; i<N; i*=2) if (!((a>>(x|i))&1U)) ok=false;
        if (ok) result.push_back(a);
    }
    return result;
}

struct Census {
    U n,N;
    std::vector<U> families, gates;
    Table f{};
    L maps=0, comparisons=0, upper_ties=0, rigid=0, other=0, linear=0;

    explicit Census(U d) : n(d), N(1U<<d), families(upsets(d)),
                           gates(d ? upsets(d-1) : std::vector<U>{}) {}

    bool blocks() const {
        // A used bit i must have a smallest activating set of size 1
        // or 2. Its activation must agree with those of all its mates.
        for (U i=1; i<N; i*=2) if (f[N-1]&i) {
            U a=N-1;
            for (U x=0; x<N; ++x) if (f[x]&i) a&=x;
            if (std::popcount(a)>2 || !(f[a]&i)) return false;
            for (U x=0; x<N; ++x)
                if ((f[x]&a)!=(((x&a)==a) ? a : 0U)) return false;
        }
        return true;
    }

    void test() {
        ++maps;
        U total=0, full=0;
        bool idempotent=true;
        for (U x=0; x<N; ++x) {
            require((x&f[x])==f[x]);
            for (U i=1; i<N; i*=2) require((f[x]&f[x|i])==f[x]);
            total+=std::popcount(f[x]);
            full|=1U<<f[x];
            if (f[f[x]]!=f[x]) idempotent=false;
        }
        if (!idempotent) ++other;
        // t=2*total/N. P=2^k*(1+t-k) where k=floor(t).
        const U k=2*total/N;
        const L Pnum=(L(1)<<k)*(N+2*total-k*N);
        const L size=std::popcount(full);
        if (size*N==Pnum) ++linear;
        const bool equality=(2*total==k*N && size==(1U<<k));
        require(equality==blocks());
        if (equality) ++rigid;
        for (U a: families) {
            U mask=0;
            for (U b=a; b; b&=b-1) mask|=1U<<f[std::countr_zero(b)];
            const L lhs=L(std::popcount(mask))*N*N;
            const L rhs=Pnum*std::popcount(a);
            require(lhs>=rhs);
            ++comparisons;
            if (a && lhs==rhs) ++upper_ties;
        }
    }

    void visit(U i) {
        if (i==N) {test(); return;}
        // Coordinate i is zero off its own one-section, and any
        // increasing Boolean function of the other bits on that section.
        for (U g: gates) {
            U j=0;
            for (U x=0; x<N; ++x) if (x&i) {
                f.at(x)=(f.at(x)&~i)|(((g>>j)&1U) ? i : 0U);
                ++j;
            }
            visit(i*2);
        }
    }
    void run() {
        visit(1);
        std::cout << n << ' ' << maps << ' ' << other << ' ' << comparisons
                  << ' ' << upper_ties << ' ' << linear << ' ' << rigid << '\n';
    }
};

int main() {
    std::cout<<"bits maps nonidempotent restrictions nonempty_ties linear_ties exponential_ties\n";
    for (U n=0; n<=4; ++n) Census(n).run();
}
