// Exhaustive Next-Closure enumeration of union-closed families containing empty.
// A failure is a counterexample to the proposed retraction lemma, not Frankl.
#include <cstdint>
#include <iostream>
#include <vector>
#include <chrono>
#include <cstdlib>
#include <fstream>

uint64_t close_family(uint64_t seed, int universe) {
    seed |= 1;
    std::vector<int> members;
    for (int i=0;i<universe;++i) if(seed>>i&1) members.push_back(i);
    for(size_t i=0;i<members.size();++i) {
        for(size_t j=0;j<i;++j) {
            int u=members[i]|members[j];
            if(!(seed>>u&1)) {seed|=uint64_t(1)<<u;members.push_back(u);}
        }
    }
    return seed;
}

int main(int argc,char**argv) {
    int n=argc>1?std::atoi(argv[1]):4;
    if(n<1||n>5) return 2;
    int universe=1<<n;
    std::ofstream masks;
    if(argc>2) masks.open(argv[2]);
    uint64_t family=1, families=0, checked=0;
    auto start=std::chrono::steady_clock::now();
    do {
        ++families;
        if(masks.is_open()) masks<<family<<'\n';
        std::vector<int> F;
        for(int A=0;A<universe;++A) if(family>>A&1) F.push_back(A);
        int M=F.size();
        for(int x=0;x<n;++x) {
            int d=0;
            std::vector<int> G;
            for(int A:F) if(A>>x&1) ++d; else G.push_back(A);
            if(d==0||2*d>=M) continue;
            ++checked;
            int degrees[5]={};
            for(int B:F) {
                int pi=0;
                for(int A:G) if((A&B)==A) pi|=A;
                if(!(family>>pi&1)||(pi>>x&1)) return 3;
                for(int j=0;j<n;++j) degrees[j]+=(pi>>j&1);
            }
            bool abundant=false, nontrivial=false;
            for(int j=0;j<n;++j) {abundant|=2*degrees[j]>=M;nontrivial|=degrees[j]>0;}
            if(nontrivial&&!abundant) {
                std::cout<<"{\"counterexample\":true,\"n\":"<<n<<",\"x\":"<<x<<",\"family\":[";
                for(size_t j=0;j<F.size();++j) std::cout<<(j?",":"")<<F[j];
                std::cout<<"],\"families_visited\":"<<families<<"}\n";
                return 0;
            }
        }
        bool found=false;
        for(int i=universe-1;i>=1;--i) {
            if(family>>i&1) continue;
            uint64_t prefix=(uint64_t(1)<<i)-1;
            uint64_t candidate=close_family((family&prefix)|(uint64_t(1)<<i),universe);
            if((candidate&prefix)==(family&prefix)) {family=candidate;found=true;break;}
        }
        if(!found) break;
    } while(true);
    double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::cout<<"{\"counterexample\":false,\"n\":"<<n<<",\"families\":"<<families
             <<",\"rare_coordinate_retractions\":"<<checked<<",\"seconds\":"<<elapsed<<"}\n";
}
