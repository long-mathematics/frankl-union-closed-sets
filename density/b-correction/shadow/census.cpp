#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
using Bits = std::uint64_t;
struct Census {
    int n, N, all, ambient[33]{}, active[33]{}, allroots[33]{}, minweight[33]{}, fullmin[33]{}, J[33]{};
    Bits ones[5]{}, subsets[32]{};
    int families=0, rareBest=-1; Bits example=0;
    explicit Census(int dim):n(dim),N(1<<n),all(N-1) {
        for(int m=0;m<=N;++m) {
            ambient[m]=active[m]=allroots[m]=-1;
            minweight[m]=fullmin[m]=N*n+1;
            if(m) J[m]=J[m-1]+cnt(m-1);
        }
        for(int s=0;s<N;++s) {
            for(int i=0;i<n;++i) if(s>>i&1) ones[i]|=Bits(1)<<s;
            for(int t=s;;t=(t-1)&s) { subsets[s]|=Bits(1)<<t; if(!t)break; }
        }
    }
    static int cnt(Bits b){return __builtin_popcountll(b);}
    void record(Bits F) {
        ++families;
        int m=cnt(F),e=0,fall=0,weight=0,allclasses=1,rare=0;
        Bits R=0; std::array<Bits,5> root{};
        for(int i=0;i<n;++i){
            Bits lo=F&~ones[i], hi=F&ones[i];
            Bits up=(lo<<(1<<i))&~F;
            Bits dn=(hi>>(1<<i))&~F;
            assert(!(R&up)); R|=up; root[i]=up;
            int z=cnt(up),w=cnt(dn),d=cnt(hi);
            assert(z-w==m-2*d);
            e+=z; fall+=w; weight+=d;
            allclasses &= z>0; rare += z>w;
        }
        assert(e<=N/2 && e-fall==n*m-2*weight);
        ambient[m]=std::max(ambient[m],e);
        if(F&(Bits(1)<<all))active[m]=std::max(active[m],e);
        if(allclasses && (F&(Bits(1)<<all)))allroots[m]=std::max(allroots[m],e);
        minweight[m]=std::min(minweight[m],weight);
        if(F&(Bits(1)<<all))fullmin[m]=std::min(fullmin[m],weight);
        if(allclasses && (F&(Bits(1)<<all)) && m==(n==4?4:10) && e==N/2 && rare>rareBest) {
            rareBest=rare; example=F;
        }
        if(n>4)return;
        int two=0,upper=0,toF=0,toMulti=0,internal=0,rankSum=0;
        for(int s=1;s<N;++s){
            if(F&(Bits(1)<<s))continue;
            Bits contained=F&subsets[s];
            int b=0;
            for(int i=0;i<n;++i) if(contained&ones[i]) b|=1<<i;
            int miss=s^b;
            assert(miss!=0);
            two += __builtin_popcount((unsigned)miss)==2;
            if(!(R&(Bits(1)<<s)))continue;
            rankSum+=__builtin_popcount((unsigned)s);
            for(int j=0;j<n;++j)if(!(s&(1<<j))){
                int t=s|(1<<j);
                if(R&(Bits(1)<<t)) {
                    bool same=false;
                    for(int i=0;i<n;++i) if((root[i]&(Bits(1)<<s)) && (root[i]&(Bits(1)<<t))) same=true;
                    assert(same); ++internal; continue;
                }
                ++upper;
                if(F&(Bits(1)<<t))++toF; else ++toMulti;
            }
        }
        assert(e*n-rankSum-internal==upper && upper==toF+toMulti);
        assert(toF<=fall && toMulti<=2*two);
        int maxInternal=0;
        for(int i=0;i<n;++i)maxInternal+=J[cnt(root[i])];
        assert(internal<=maxInternal && n*e-rankSum-maxInternal<=fall+2*two);
    }
    // Every proper union is a strictly larger integer than either parent.
    void visit(int a,Bits F){
        if(a<0){record(F);return;}
        visit(a-1,F);
        for(Bits c=F;c;c&=c-1){
            int b=__builtin_ctzll(c),u=a|b;
            if(u!=a && !(F&(Bits(1)<<u)))return;
        }
        visit(a-1,F|(Bits(1)<<a));
    }
    void run(){
        visit(all,0);
        std::cout<<"n="<<n<<" all union-closed subfamilies including empty family="<<families<<"\n";
        std::cout<<"m,unrestricted,full-ground,full-ground-and-all-classes\n";
        for(int m=N/4;m<=N/2;++m) std::cout<<m<<","<<ambient[m]<<","<<active[m]<<","<<allroots[m]<<"\n";
        for(int m=N/4;m<=N/2;++m) {
            assert(4*minweight[m]==2*n*m-2*N+(n*m-2*J[m])*2);
            if(3*m>=N)assert(2*fullmin[m]>(n-1)*m);
        }
        std::cout<<"example half-shadow, all directions, strict signs "<<rareBest<<", members:";
        for(int i=0;i<N;++i) if(example & (Bits(1)<<i))std::cout<<" "<<i;
        std::cout<<"\n";
    }
};
int main(){Census(4).run(); Census(5).run();}
