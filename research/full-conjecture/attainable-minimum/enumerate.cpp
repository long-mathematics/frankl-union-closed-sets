// Enumerate all union-closed families on five labelled points containing 0.
// The two low bits are the marks. Export distinct count profiles, with multiplicity.
#include <array>
#include <cstdlib>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
using Mask = std::uint32_t;
using Key = std::array<int,8>;
std::map<Key,int> profiles;
int total = 0;

Mask singleton(int i) { return Mask(1) << i; }
Mask join(Mask a, Mask b) {
    Mask out = 0;
    for (; a; a &= a-1)
        for (Mask y=b; y; y &= y-1)
            out |= singleton(std::countr_zero(a) | std::countr_zero(y));
    return out;
}
void visit(int r, Mask f) {
    if (r == 0) {
        ++total;
        f |= 1;
        Mask U=f & 0x11111111u, A=f & 0x22222222u;
        Mask B=f & 0x44444444u, C=f & 0x88888888u;
        int u=std::popcount(U), a=std::popcount(A);
        int b=std::popcount(B), c=std::popcount(C);
        if (!c || !a || !b || a+c>u+b || b+c>u+a || a*b<u*c) return;
        Mask R=join(A,B), X=join(A,C), Y=join(B,C), T=join(R,C);
        if ((T != (X & Y)) || (R & ~T)) std::abort();
        ++profiles[{u,a,b,c,std::popcount(R),std::popcount(X),
                    std::popcount(Y),std::popcount(T)}];
        return;
    }
    visit(r-1,f);
    // Every union of r with an earlier mask has already been decided.
    for (Mask h=f; h; h &= h-1)
        if (!(f & singleton(r | std::countr_zero(h)))) return;
    visit(r-1, f | singleton(r));
}
int main() {
    visit(31,0);
    std::cout << total << '\n';
    for (const auto &[key,v] : profiles) {
        for (int x : key) std::cout << x << ' ';
        std::cout << v << '\n';
    }
}
