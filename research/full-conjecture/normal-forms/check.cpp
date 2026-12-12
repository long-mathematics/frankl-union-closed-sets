// Cross-check the normal form and boundary arguments, C++20.
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>

#ifdef NDEBUG
#error "Enable assertions for the replay"
#endif

using U = std::uint32_t;
U low(U x) { return x & -x; }
U top(U x) { return std::bit_floor(x); }
U bit(U x) { return U(1) << x; }
U omit[32]; // omit[x] indexes rows disjoint from x
U n, full;
struct Counts {
    U all=0, reduced=0, connected=0, averted=0, mismatch=0, tight=0, coarse=0, fine=0;
} count;

void test(U rows) {
    ++count.all;
    U norm[32]{}, K=0, rep[32];
    for (auto& r:rep) r=32;
    for (U s=0; s<=full; ++s) {
        U outside=rows & omit[s];
        // The union of all avoiding rows is the largest avoiding row.
        U r=std::bit_width(outside)-1;
        assert(outside & bit(r));
        if (rep[r]==32) rep[r]=s;
        norm[s]=rep[r];
        assert((rows & omit[norm[s]])==outside);
        assert((rows & omit[full^r])==outside);
        if (norm[s]==s) K |= bit(s);
    }
    int m=std::popcount(rows);
    assert(std::popcount(K)==m);
    for (U i=1; i<=full; i*=2) if (norm[i]!=i) return;
    ++count.reduced;
    // first is the smallest minimum letter at which some head is larger.
    U heads=0, first=full+1, edges=0;
    for (U e=1; e<=full; ++e) {
        U parts=e;
        for (; parts; parts-=low(parts)) if (norm[e^low(parts)]!= (e^low(parts))) break;
        if (e==norm[e]) {assert(!parts); continue;}
        if (parts) continue;
        edges |= bit(e);
        U h=top(e^norm[e]);
        assert(e&h);
        heads |= h;
        if (h!=low(e) && low(e)<first) first=low(e);
    }
    bool connected=true;
    U earlier=0, reducible=0;
    int needed[32]{};
    U possible[32]{}, simple_bound[32]{};
    for (U i=1; i<=full; i*=2) {
        // Store an edge e as bit number e. A vertex i is a one-bit mask.
        U link=0, simple=0;
        for (U g=edges; g; g-=low(g)) {
            U e=std::countr_zero(g);
            if (low(e)!=i) continue;
            link |= bit(e);
            if (top(e^norm[e])==i) simple |= bit(e);
        }
        U reached=low(link), pending=reached;
        while (pending) {
            U e=std::countr_zero(pending);
            pending-=low(pending);
            for (U g=link & ~reached; g; g-=low(g)) {
                U f=std::countr_zero(g);
                if (K & bit((e|f)^i)) {
                    pending |= bit(f);
                    reached |= bit(f);
                }
            }
        }
        if (link!=reached) connected=false;
        if (i==first && simple) {
            assert(link!=reached);
            ++count.mismatch;
            for (U g=simple; g; g-=low(g))
                for (U z=link & ~simple; z; z-=low(z))
                    assert(!(K & bit((std::countr_zero(g)|std::countr_zero(z))^i)));
        }
        // Store the unrestricted and refined choices separately.
        int boundary=0, wins=0;
        for (U g=K; g; g-=low(g)) {
            U s=std::countr_zero(g);
            if ((s&i) || (K & bit(s|i))) continue;
            ++boundary;
            simple_bound[i] |= bit(s|i);
            bool candidate=false, blocked=false;
            for (U z=edges; z; z-=low(z)) {
                U e=std::countr_zero(z), h=top(e^norm[e]);
                if ((e & ~(s|i))==0 && h>i) blocked=true;
                if (h==i && (e & ~(2*i-1) & ~s)==0) candidate=true;
            }
            if (candidate && !blocked) possible[i] |= bit(s|i);
            if (norm[s|i]!=s) continue;
            ++wins;
            assert(heads & i);
            assert(candidate && !blocked);
        }
        needed[i]=boundary/2+1;
        if (i<=first && !simple) assert(wins==0);
        assert(m-2*std::popcount(rows & omit[i])==boundary-2*wins);
        if (wins) reducible|=i;
        if (i<=first && !simple) earlier|=i;
    }
    if (connected) {
        assert(earlier && heads!=full);
        ++count.connected;
    }
    if (heads!=full) ++count.averted;
    assert(reducible==heads);
    if (heads!=full) return;
    ++count.tight;
    // Compare the demands with the number of distinct available sets.
    bool weak=true, strong=true;
    for (U s=1; s<=full; ++s) {
        int k=0;
        U a=0, b=0;
        for (U u=s;u;u-=low(u)) {
            k+=needed[low(u)];
            a|=simple_bound[low(u)];
            b|=possible[low(u)];
        }
        weak &= k<=std::popcount(a);
        strong &= k<=std::popcount(b);
    }
    count.coarse+=weak;
    count.fine+=strong;
}

void visit(U i,U chosen) {
    if (!i) {test(chosen|1); return;}
    visit(i-1,chosen);
    for (U g=chosen; g; g-=low(g)) {
        U u=i|std::countr_zero(g);
        if (!(chosen & bit(u))) return;
    }
    visit(i-1,chosen|bit(i));
}

int main() {
    std::cout<<"n labelled reduced connected head_gap split all_heads plain_left refined_left\n";
    for (n=1; n<=5; ++n) {
        full=bit(n)-1;
        for (U i=0; i<=full; ++i)
            for (U r=0; r<=full; ++r) if (!(r&i)) omit[i]|=bit(r);
        count={};
        visit(full-1,bit(full));
        std::cout<<n<<" "<<count.all<<" "<<count.reduced<<" "<<count.connected<<" "
                 <<count.averted<<" "<<count.mismatch<<" "<<count.tight<<" "<<count.coarse<<" "<<count.fine<<std::endl;
    }
}
