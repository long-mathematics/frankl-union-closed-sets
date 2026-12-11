// Exhaustive comparison on five points. See README.md for the arithmetic bounds.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <unordered_map>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>
#ifdef NDEBUG
#error Enable assertions
#endif

namespace {
using boost::multiprecision::cpp_rational;
using boost::multiprecision::cpp_int;
using u32 = std::uint32_t;
using i64 = std::int64_t;
using large = __int128;
constexpr int n = 5, N = 1 << n, D = 8640;
constexpr int primes[] = {2,3,5,7,11,13,17,19,23,29,31};
constexpr int P = std::size(primes);
using Powers = std::array<int,P>;
using Vector = std::array<Powers,n>;

struct Family {
    i64 approx[n];                 // dot(D |A| w_i, short logs), in prime coordinates
    u32 mask, id;
    int count;
    unsigned char missing[n];
};

std::vector<Family> families;
std::vector<Vector> exact;
std::unordered_map<u32,u32> ids;
Powers powers[N+1];
large fine[P];
i64 coarse[P], log_count[N+1];

std::pair<cpp_rational,cpp_rational> log_interval(int a, int b) {
    assert(0 < b && b <= a && a <= 2*b);
    cpp_rational x = cpp_rational(a-b)/(a+b);
    cpp_rational t = x, y = 0;
    for (int j=1;j<101;j+=2) {
        y += 2*t/j;
        t *= x*x;
    }
    return {y,y+2*t/(101*(1-x*x))};
}

void constants() {
    auto [lo,hi] = log_interval(2,1);
    for (int j=0;j<P;++j) {
        int p = primes[j], k = std::bit_width(unsigned(p))-1;
        auto [a,b] = log_interval(p,1<<k);
        cpp_rational l = (a+k*lo)*(cpp_int(1)<<76);
        cpp_rational u = (b+k*hi)*(cpp_int(1)<<76);
        cpp_int z = numerator(l)/denominator(l);
        assert(z <= l && u < z+1);
        fine[j] = z.convert_to<large>();
        assert(fine[j] > 0 && fine[j] < (large(4)<<76));
        coarse[j] = fine[j]>>48;
    }
    for (int k=1;k<=N;++k) {
        int x = k;
        for (int j=0;j<P;++j) while (x%primes[j]==0) {
            x /= primes[j];
            ++powers[k][j];
            log_count[k] += coarse[j];
        }
        assert(x==1);
    }
}

void record(u32 a) {
    Family f{};
    f.mask = a;
    f.id = exact.size();
    f.count = std::popcount(a);
    u32 yes[n]{};
    int best=0, ties=0;
    for (int i=0;i<n;++i) {
        for (int x=0;x<N;++x) if (x&(1<<i)) yes[i] |= a&(1u<<x);
        int y=std::popcount(yes[i]);
        f.missing[i]=f.count-y;
        if (y < f.count && y > best) best=y;
    }
    Vector w{};
    if (f.count>1) {
        assert(best>0 && 2*best>=f.count);
        for (int i=0;i<n;++i) if (std::popcount(yes[i])==best) {
            ++ties;
            const auto &v = exact[ids.at(yes[i])];
            const auto &u = exact[ids.at(a^yes[i])];
            for (int k=0;k<n;++k) for (int j=0;j<P;++j)
                w[k][j] += v[k][j] + u[k][j];
            for (int j=0;j<P;++j)
                w[i][j] += D*(f.count*powers[f.count][j]-best*powers[best][j]
                          -(f.count-best)*powers[f.count-best][j]);
        }
        assert(ties>=1);
        for (auto &v:w) for (int &q:v) {
            assert(q%ties==0);
            q/=ties;
        }
    }
    int norm=0;
    for (int j=0;j<P;++j) {
        int sum=0;
        for (int i=0;i<n;++i) {
            sum+=w[i][j];
            norm+=std::abs(w[i][j]);
            f.approx[i]+=w[i][j]*coarse[j];
        }
        assert(sum==D*f.count*powers[f.count][j]);
    }
    assert(norm<=50*D*f.count);
    bool added = ids.emplace(a,f.id).second;
    assert(added);
    exact.push_back(w);
    families.push_back(f);
}

// Decreasing masks, skipping before including. All nonempty proper
// subfamilies that are union-closed have been visited before the parent.
void enumerate(u32 a, int k) {
    if (k<0) {
        if (a) record(a);
        return;
    }
    enumerate(a,k-1);
    for (u32 rest=a;rest;rest&=rest-1) {
        int j=std::countr_zero(rest);
        if (!(a&(1u<<(k|j)))) return;
    }
    enumerate(a|(1u<<k),k-1);
}

bool canonical(u32 a) {
    int p[n]={0,1,2,3,4};
    do {
        u32 other=0;
        for (u32 rest=a;rest;rest&=rest-1) {
            int x=std::countr_zero(rest), y=0;
            for (int i=0;i<n;++i) if (x&(1<<i)) y|=1<<p[i];
            other|=1u<<y;
        }
        if (other<a) return false;
    } while (std::next_permutation(p,p+n));
    return true;
}

// Logarithmic residual after multiplication by D |A||B|.
// Return true only for an exact equality, fail on any unresolved sign.
bool refine(const Family &a,const Family &b,int count) {
    large sum=0;
    i64 norm=0;
    const auto &v=exact[a.id], &w=exact[b.id];
    for (int j=0;j<P;++j) {
        i64 q=D*a.count*b.count*powers[count][j];
        for (int i=0;i<n;++i) q-= v[i][j]*b.missing[i]+w[i][j]*a.missing[i];
        sum+=q*fine[j];
        norm+=std::abs(q);
    }
    if (!norm) return true;
    assert(sum>norm);
    return false;
}

void table_for(u32 a,u32 (&tab)[4][256]) {
    for (int y=0;y<N;++y) for (u32 rest=a;rest;rest&=rest-1)
        tab[y/8][1<<(y%8)] |= 1u<<(y|std::countr_zero(rest));
    for (auto &block:tab) for (int m=1;m<256;++m)
        block[m]=block[m&(m-1)]|block[m&-m];
}
} // namespace

int main() {
    constants();
    families.reserve(2800000);
    exact.reserve(2800000);
    ids.reserve(2800000);
    enumerate(0,N-1);
    ids.clear();
    ids.rehash(0);
    std::sort(families.begin(),families.end(),[](const auto &a,const auto &b){
        return a.count<b.count;
    });
    std::cout<<"Nonempty union-closed systems "<<families.size()<<std::endl;
    i64 reps=0, tests=0, fine_tests=0, equal=0;
    #pragma omp parallel for schedule(dynamic,32) reduction(+:reps,tests,fine_tests,equal)
    for (int k=0;k<int(families.size());++k) {
        const auto &a=families[k];
        if (!canonical(a.mask)) continue;
        ++reps;
        u32 tab[4][256]{};
        table_for(a.mask,tab);
        for (const auto &b:families) {
            if (b.count>a.count) break;
            u32 y=b.mask;
            int t=std::popcount(tab[0][y&255]|tab[1][(y>>8)&255]|
                                tab[2][(y>>16)&255]|tab[3][y>>24]);
            i64 l=log_count[t]*(D*a.count*b.count);
            for (int i=0;i<n;++i)
                l-=a.approx[i]*b.missing[i]+b.approx[i]*a.missing[i];
            ++tests;
            if (l<=105*D*a.count*b.count) {
                ++fine_tests;
                equal+=refine(a,b,t);
            }
        }
    }
    std::cout<<"First-factor representatives "<<reps<<"\nPair checks "<<tests
             <<"\nRefinements "<<fine_tests<<"\nZero residual vectors "<<equal
             <<"\nPASS\n";
}
