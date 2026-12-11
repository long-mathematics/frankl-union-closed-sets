// Exhaust all possible exterior partitions of five generator slots.
// Compile with C++17 and assertions enabled.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Bits = uint64_t;
Bits bit(int x) { return Bits(1) << x; }
int first(Bits m) { return __builtin_ctzll(m); }
int countbits(Bits m) { return __builtin_popcountll(m); }

struct Template {
    array<Bits,32> trace{};
    vector<Bits> point;
    long long outside=0;
    Template(int n, const vector<int>& triples, const vector<int>& slots): point(n,0) {
        assert(slots.size()==5 && n<=6);
        for (int x=0;x<(1<<n);++x)
            for (int j=0;j<n;++j) if (x>>j&1) point[j]|=bit(x);
        for (int s=0;s<32;++s) {
            int x=0;
            for(int i=0;i<5;++i) if(s>>i&1) x|=slots[i];
            Bits h=bit(x);
            for(int t:triples) for(Bits k=h;k;k&=k-1) h|=bit(first(k)|t);
            trace[s]=h;
        }
        assert(trace[31] & bit((1<<n)-1));
    }
    void test(const array<int,32>& close, Bits sets, Bits essential) {
        if (sets==bit(31) && point.empty()) return;  // empty union
        Bits fibre[32]{};
        for (int s=0;s<32;++s) fibre[close[s]] |= trace[s];
        int m=0;
        for(Bits t=sets;t;t&=t-1) m+=countbits(fibre[first(t)]);
        for(Bits p:point) {
            int d=0;
            for(Bits t=sets;t;t&=t-1) d+=countbits(p&fibre[first(t)]);
            if(2*d>=m)return;
        }
        assert(point.empty());
        assert(point.empty());
        ++outside;
        // A meet-irreducible closed slot set a is an actual avoidance set.
        for(Bits k=essential;k;k&=k-1) {
            int a=first(k), omit=0;
            for(Bits t=sets;t;t&=t-1) if((first(t)&a)==first(t))
                omit+=countbits(fibre[first(t)]);
            if(2*omit<=m)return;
        }
        assert(false);
    }
};

vector<Template> cases;
int tested=0;
void check(Bits sets){
    ++tested;
    array<int,32> close;
    close.fill(31);
    Bits essential=0;
    for(Bits t=sets;t;t&=t-1) {
        int a=first(t), meet=31;
        for(Bits k=sets;k;k&=k-1) if(first(k)!=a && (a&first(k))==a) meet&=first(k);
        if(meet!=a)essential|=bit(a);
        for(int j=a;;j=(j-1)&a) {
            close[j]&=a;
            if(j==0)break;
        }
    }
    for(auto& c:cases)c.test(close,sets,essential);
}

void enumerate(int x,Bits sets) {
    if(x==31){check(sets);return;}
    enumerate(x+1,sets);
    for(Bits k=sets;k;k&=k-1) {
        int meet=x&first(k);
        if(meet!=x && !(sets&bit(meet)))return;
    }
    enumerate(x+1,sets|bit(x));
}

int main(){
    // No triple, one isolated triple, two isolated triples, D2, P2.
    cases.emplace_back(0,vector<int>{},vector<int>(5,0));
    for(int i=0;i<8;++i)for(int j=0;j<=i;++j)
        cases.emplace_back(3,vector<int>{7},vector<int>{1,2,4,i,j});
    for(vector<int> t:vector<vector<int>>{{1,2,8,16,36},{1,8,10,16,36},
                              {1,8,16,34,36},{8,9,16,34,36}})
        cases.emplace_back(6,vector<int>{7,56},t);
    for(int i=0;i<16;++i)
        cases.emplace_back(4,vector<int>{7,11},vector<int>{1,2,4,8,i});
    cases.emplace_back(5,vector<int>{7,28},vector<int>{1,2,4,8,16});
    enumerate(0,bit(31));
    assert(tested==1385552 && cases.size()==58);
    long long total=0;
    for(auto& c:cases)total+=c.outside;
    assert(total==tested-1);
    cout<<tested<<" exterior partitions, "<<cases.size()<<" templates, "
        <<total<<" tests needing an exterior witness.\n";
}
