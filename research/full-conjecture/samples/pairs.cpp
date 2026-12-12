// Distinct pairs in every union-closed family with full union on n <= 6 points.
// No heuristic pruning. Only the top three ranks are quotiented by permutations.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <unordered_set>
#include <vector>
#ifdef NDEBUG
#error Keep assertions on.
#endif
namespace {
using U = std::uint64_t;
constexpr U bit(int x) {return U(1) << x;}
U column[6];
int n, top;
std::vector<int> high, low;
std::vector<std::array<int,64>> perms;
struct Job {U family; int multiplicity;};
std::vector<Job> jobs;
bool legal(U f, int x);
void divide(U f,int mult,unsigned k,unsigned cut) {
    if (k==cut) {jobs.push_back({f,mult});return;}
    divide(f,mult,k+1,cut);
    if (legal(f,low[k])) divide(f|bit(low[k]),mult,k+1,cut);
}

bool legal(U f, int x) {
    U v=f;
    for (int y=x;y;y&=y-1) {
        int i=std::countr_zero(unsigned(y));
        v=(v&column[i])|((v&~column[i])<<(1<<i));
    }
    return !(v & ~(f|bit(x)));
}

std::unordered_set<U> visited;
void prefixes(U f, unsigned k) {
    if (k==high.size()) {
        if (visited.contains(f)) return;
        auto old=visited.size();
        for (const auto &p:perms) {
            U image=0;
            for (U v=f;v;v&=v-1) image |= bit(p[std::countr_zero(v)]);
            visited.insert(image);
        }
        int mult=int(visited.size()-old);
        assert(mult>0 && perms.size()%mult==0);
        jobs.push_back({f,mult});
        return;
    }
    prefixes(f,k+1);
    if (legal(f,high[k])) prefixes(f|bit(high[k]),k+1);
}

struct Stats {
    U runs=0, count=0, equality=0, noncube=0;
    void test(U f) {
        int m=std::popcount(f);
        if (m<2) return;
        ++count;
        int degree[6],order[6];
        for (int i=0;i<n;++i) {
            degree[i]=std::popcount(f & column[i]);
            int j=i;
            while (j && degree[order[j-1]]<degree[i]) {
                order[j]=order[j-1];
                --j;
            }
            order[j]=i;
        }
        int score=0, rem=m*(m-1)/2;
        U parts[64]={f};
        int size=1;
        for (int j=0;j<n && rem;++j) {
            int i=order[j], c=2*degree[i]-m;
            // All unclassified pairs score at least as much as the last bit.
            if (score+rem*(2*degree[order[n-1]]-m)>0) return;
            if (c==2*degree[order[n-1]]-m) {
                score+=c*rem;
                rem=0;
                break;
            }
            int hits=0;
            for (int k=size-1;k>=0;--k) {
                U s=parts[k]&column[i], t=parts[k]^s;
                if (s && t) {
                    hits+=std::popcount(s)*std::popcount(t);
                    parts[k]=s;
                    parts[size++]=t;
                }
            }
            score+=c*hits;
            rem-=hits;
        }
        assert(rem==0 && score>=0);
        if (score==0) {
            ++equality;
            int distinct=0;
            for (int i=0;i<n;++i) {
                bool seen=false;
                for (int j=0;j<i;++j)
                    if ((f&column[i])==(f&column[j])) seen=true;
                distinct+=!seen && degree[i]!=m;
            }
            noncube+=m!=(1<<distinct);
        }
    }
    void visit(U f, unsigned k) {
        // Count f now, then recurse on the next included row.
        ++runs;
        test(f);
        test(f|1);
        for (unsigned j=k;j<low.size();++j)
            if (legal(f,low[j])) visit(f|bit(low[j]),j+1);
    }
};
void run() {
    top=(1<<n)-1;
    high.clear();low.clear();perms.clear();visited.clear();jobs.clear();
    for (int i=0;i<n;++i) {
        column[i]=0;
        for (int x=0;x<=top;++x) if (x&(1<<i)) column[i]|=bit(x);
    }
    for (int k=n-1;k>0;--k)
        for (int x=top-1;x>0;--x) if (std::popcount(unsigned(x))==k)
            (k>=n-2?high:low).push_back(x);
    int p[6]={};
    std::iota(p,p+n,0);
    do {
        std::array<int,64> a{};
        for (int x=1;x<=top;++x)
            a[x]=a[x&(x-1)]|(1<<p[std::countr_zero(unsigned(x))]);
        perms.push_back(a);
    } while (std::next_permutation(p,p+n));
    prefixes(bit(top),0);
    const auto prefixes_count=jobs.size();
    unsigned cut=n==6?12:0;
    if (cut) {
        std::vector<Job> queue;
        jobs.swap(queue);
        for (auto j:queue) divide(j.family,j.multiplicity,0,cut);
    }
    std::vector<Stats> stats(jobs.size());
    #pragma omp parallel for schedule(dynamic)
    for (int i=0;i<int(jobs.size());++i) stats[i].visit(jobs[i].family,cut);
    U reps=0,total=0,equal=0,extra=0;
    for (unsigned i=0;i<jobs.size();++i) {
        U k=jobs[i].multiplicity;
        reps+=stats[i].runs;
        total+=k*stats[i].count;
        equal+=k*stats[i].equality;
        extra+=k*stats[i].noncube;
    }
    std::cout<<n<<" "<<prefixes_count<<" "<<reps<<" "<<total<<" "<<equal<<" "<<extra<<std::endl;
}
}
int main() {
    std::cout<<"n prefixes visits labelled equality noncube_equalities\n";
    for (n=1;n<=6;++n) run();
}
