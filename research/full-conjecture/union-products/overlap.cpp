// Certify the stable-family comparison on up to five generators.
// g++ -O3 -std=c++20 -march=native overlap.cpp -o overlap
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>

#ifdef NDEBUG
#error Use assertions for verification
#endif

using namespace std;
using U = uint32_t;
using I = int64_t;
constexpr I scale = 16384;
constexpr int N = 32, K = 15;
I lg[N+1], upper[N+1];
U supersets[N];
int g, top;
vector<int> kinds;
long long count_patterns, singles, pairs_ok, fail;

void logs(){
    static_assert(has_single_bit(unsigned(scale)));
    for(int x=1;x<=N;++x){
        boost::multiprecision::cpp_int n=x;
        for(int r=1;r<scale;r*=2)n*=n;
        lg[x]=msb(n);
        upper[x]=lg[x]+!has_single_bit(unsigned(x));
    }
}

// Only the direct checks at the end of this function certify an inequality.
// Use a simplex tableau to find nonnegative multipliers for the tests.
bool pack(U P, int l, const I score[], int n) {
    I a[N][K+1];
    int row[N], col[K], m=0;
    for(int j=0;j<n;++j)col[j]=j;
    // Only inclusion-maximal masks are needed in the search.
    for(U p=P;p;p&=p-1){
        int x=countr_zero(p);
        if(popcount(P & supersets[x])>1)continue;
        row[m]=K+x;
        for(int j=0;j<n;++j)a[m][j]=popcount(unsigned(x & kinds[j]));
        a[m][n]=1;
        ++m;
    }
    for(int j=0;j<n;++j)a[m][j]=-score[j];
    a[m][n]=0;
    I den=1;
    const I target=upper[l]*l;
    for(int iter=0;a[m][n]<den*target;++iter){
        int s=-1, r=-1;
        for(int j=0;j<n;++j)
            if(a[m][j]<0 && (s<0 || a[m][j]<a[m][s]))s=j;
        if(s<0 || iter>50)return false;
        for(int i=0;i<m;++i)if(a[i][s]>0 &&
            (r<0 || a[i][n]*a[r][s]<a[r][n]*a[i][s]))r=i;
        if(r<0)return false;
        I pivot=a[r][s];
        for(int i=0;i<=m;++i)if(i!=r){
            for(int j=0;j<=n;++j)if(j!=s)
                a[i][j]=(a[i][j]*pivot-a[i][s]*a[r][j])/den;
            a[i][s]=-a[i][s];
        }
        a[r][s]=den;
        den=pivot;
        swap(row[r],col[s]);
    }
    // Recompute the value and all loads directly from the proposed weights.
    I v[K]={}, value=0;
    assert(den>0 && den<=1000000);
    for(int i=0;i<m;++i)if(row[i]<K)v[row[i]]=a[i][n];
    for(int j=0;j<n;++j){
        assert(v[j]>=0 && v[j]<=den);
        value+=score[j]*v[j];
    }
    assert(value>=den*target);
    for(U p=P;p;p&=p-1){
        int x=countr_zero(p);
        I load=0;
        for(int j=0;j<n;++j)load+=popcount(unsigned(x & kinds[j]))*v[j];
        assert(load<=den);
    }
    return true;
}

void test(U P){
    U G[5];
    for(int j=0;j<g;++j)G[j]=P & supersets[1<<j];
    U nodes=1;
    for(int z=0;z<g;++z){
        U edges=0;
        for(int j=0;j<g;++j)if(nodes>>j&1)edges|=G[j];
        for(int j=0;j<g;++j)if(G[j]&edges)nodes|=1u<<j;
    }
    if(nodes!=U(top))return;
    for(int j=0;j<g;++j){
        U others=0;
        for(int k=0;k<g;++k)if(j!=k && !(G[k]&~G[j]))others|=G[k];
        if(others==G[j])return;
    }
    ++count_patterns;
    U D=1;
    for(U p=P;p;p&=p-1){
        U e=D;
        for(int x=countr_zero(p);x;x&=x-1){
            int b=x&-x;
            e=(e&supersets[b]) | ((e&~supersets[b])<<b);
        }
        D|=e;
    }
    int l=popcount(D);
    auto miss=[&](U markers){
        int t=l;
        for(U p=markers;p;p&=p-1)t=min(t,popcount(D&supersets[countr_zero(p)]));
        return t;
    };
    I score[K];
    for(int j=0;j<g;++j)score[j]=l*(lg[l]-upper[miss(G[j])]);
    if(pack(P,l,score,g)){++singles;return;}
    for(int j=g;j<int(kinds.size());++j){
        U x=G[countr_zero(unsigned(kinds[j]))], y=G[bit_width(unsigned(kinds[j]))-1];
        score[j]= !(x&y) ? 0 :
             2*l*(scale+lg[l]-upper[miss(x&y)])-scale*(miss(x&~y)+miss(y&~x));
    }
    if(pack(P,l,score,int(kinds.size()))){++pairs_ok;return;}
    if(++fail<30)cout<<"FAIL "<<P<<" l "<<l<<endl;
}

// Enumerate the incidence masks of size at least two up to permutations.
// Under the stabilizer, keep a canonical choice of the singleton masks.
void enumerate(){
    top=(1<<g)-1;
    kinds.clear();
    vector<int> edges;
    for(int j=0;j<g;++j)kinds.push_back(1<<j);
    for(int i=1;i<top;++i){
        if(popcount(unsigned(i))==2)kinds.push_back(i);
        if(popcount(unsigned(i))>=2)edges.push_back(i);
    }
    vector<int> perm(g);
    iota(perm.begin(),perm.end(),0);
    vector<array<int,N>> perms;
    do{
        array<int,N> v{};
        for(int i=1;i<=top;++i)for(int j=0;j<g;++j)if(i>>j&1)v[i]|=1<<perm[j];
        perms.push_back(v);
    }while(next_permutation(perm.begin(),perm.end()));
    vector<bool> seen(1u<<edges.size());
    for(U e=0;e<seen.size();++e){
        if(seen[e])continue;
        U mask=0;
        for(U p=e;p;p&=p-1)mask|=1u<<edges[countr_zero(p)];
        vector<int> stab;
        for(int t=0;t<int(perms.size());++t){
            U x=0;
            for(U p=mask;p;p&=p-1)x|=1u<<perms[t][countr_zero(p)];
            if(x==mask)stab.push_back(t);
            U code=0;
            for(int j=0;j<int(edges.size());++j)if(x>>edges[j]&1)code|=1u<<j;
            seen[code]=true;
        }
        for(int j=0;j<=top;++j){
            bool ok=true;
            for(int t:stab)if(perms[t][j]<j){ok=false;break;}
            if(!ok)continue;
            U P=mask;
            for(int i=0;i<g;++i)if(j>>i&1)P|=1u<<(1<<i);
            test(P);
        }
    }
}

int main(){
    logs();
    for(int i=1;i<N;++i)for(int j=0;j<N;++j)if((j&i)==i)supersets[i]|=1u<<j;
    for(g=2;g<=5;++g){
        count_patterns=singles=pairs_ok=fail=0;
        enumerate();
        cout<<"Generators "<<g<<" patterns "<<count_patterns<<" single "<<singles
            <<" pair "<<pairs_ok<<" failures "<<fail<<endl;
        assert(fail==0 && count_patterns==singles+pairs_ok);
    }
    cout<<"PASS"<<endl;
}
