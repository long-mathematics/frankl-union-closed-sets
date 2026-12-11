// Exact necessary conditions for an eight-cube violation, with total singleton
// imbalance zero or two. The marked coordinate (when present) is bit seven.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <string>
#include <vector>

using Word=std::uint64_t;
using Profile=std::array<int,18>;  // 9 levels inside each of two classes
int pop(Word s){return __builtin_popcountll(s);}
int digit_sum[257]{};
int choose[9][9]{};
constexpr int penalty[9]={0,0,0,0,4,8,8,16,12};
int residue(int s){int r=(s%8+8)%8;return std::min(r,8-r);}

std::set<Profile> graph_profiles(bool report){
    std::array<std::array<int,6>,6> edge{};
    int count=0;
    for(int j=0;j<6;++j) for(int i=0;i<j;++i) edge[i][j]=edge[j][i]=count++;
    std::array<Word,64> character{};
    std::array<Word,9> level{};
    std::array<Word,15> edge_sets{};
    for(int x=0;x<64;++x){
        Word b=Word(1)<<x;
        level[pop(x)]|=b;
        for(int u=0;u<64;++u) if(pop(u&x)%2)character[u]|=b;
        for(int i=0;i<6;++i) for(int j=i+1;j<6;++j)
            if((x>>i&1)&&(x>>j&1))edge_sets[edge[i][j]]|=b;
    }
    std::array<bool,1<<15> seen{};
    std::set<Profile> result;
    int reps=0;
    for(int g=0;g<(1<<15);++g){
        if(seen[g])continue;
        ++reps;
        std::array<int,6> p{0,1,2,3,4,5};
        do {
            int image=0;
            for(int i=0;i<6;++i) for(int j=i+1;j<6;++j)
                if((g>>edge[i][j])&1)image|=1<<edge[p[i]][p[j]];
            seen[image]=true;
        } while(std::next_permutation(p.begin(),p.end()));
        Word core=0;
        for(int i=0;i<15;++i) if(g>>i&1)core^=edge_sets[i];
        for(int a=0;a<64;++a) for(int b=0;b<128;++b){
            // For each subset of the first six vertices, append zero, either
            // or both final vertices and evaluate its induced edge parity.
            Word quarters[4]={core,core^character[a],core^character[b&63],
                core^character[a]^character[b&63]^(b>>6?~Word(0):0)};
            Profile h{};
            for(int q=0;q<4;++q) for(int l=0;l<=6;++l)
                h[9*(q>>1)+l+pop(q)]+=pop(quarters[q]&level[l]);
            result.insert(h);
        }
    }
    assert(reps==156);
    if(report) std::cout<<"Six-vertex graph representatives "<<reps<<", marked parity histograms "<<result.size()<<"\n";
    return result;
}

int main(int argc, char **argv){
    // Downstream joint spectrum check needs only the unmarked level counts.
    const bool unmarked = argc==2 && std::string(argv[1])=="--unmarked";
    if(argc!=1 && !unmarked) return 2;
    for(int s=0;s<256;++s) digit_sum[s+1]=digit_sum[s]+pop(s);
    choose[0][0]=1;
    for(int n=1;n<=8;++n) for(int i=0;i<=n;++i)
        choose[n][i]=choose[n-1][i]+(i?choose[n-1][i-1]:0);
    auto profiles=graph_profiles(!unmarked);
    if(unmarked){
        std::set<std::array<int,9>> combined;
        for(const auto &profile:profiles){
            std::array<int,9> counts{};
            for(int j=0;j<=8;++j) counts[j]=profile[j]+profile[9+j];
            combined.insert(counts);
        }
        for(const auto &row:combined){
            for(int j=0;j<=8;++j) std::cout<<(j?" ":"")<<row[j];
            std::cout<<'\n';
        }
        return 0;
    }
    for(int B:{0,2}){
        std::vector<int> scalar,modulus,pair_test,open;
        std::array<int,8> min_cost{};
        for(int k=2;k<=128;k+=2){
            const int U=128, V=k*(256-k), H=9*k-2*digit_sum[k];
            const int W=H-B-2; // boundary upper bound for a strict violation
            const int needed=(8*k-W)/2;
            const int w=B ? digit_sum[k+B]+digit_sum[k-B]-2*digit_sum[k]+std::max(0,k+B-128) : 0;
            const int budget=2*U*H-4*V+8*B*B+(w-10*B-20)*U;
            int ceilings[2][2]; // marked pair? parity of its two-coordinate intersection?
            for(int marked=0;marked<2;++marked)for(int parity=0;parity<2;++parity){
                int &best=ceilings[marked][parity];best=-1;
                for(int s=-k;s<=k;++s){
                    int one=B*marked;
                    if(residue(s+k-one-4*parity)!=0)continue;
                    std::array<int,4> x={k+one+s,k-one-s,k+one-s,k-one+s};
                    bool valid=true;
                    for(int &y:x){if(y<0 || y>256 || y%4)valid=false; y/=4;}
                    if(!valid)continue;
                    int edges=0;
                    for(int i=0;i<4;++i){
                        edges+=digit_sum[x[i]];
                        for(int j:{1,2})if(!(i&j))edges+=std::min(x[i],x[i+j]);
                    }
                    if(edges>=needed)best=std::max(best,s*s);
                }
            }
            bool modulus_ok=false,pair_ok=false;
            int minpen=10000000;
            for(const auto &h:profiles){
                int cost=0,low2=3*V-2*B*B-U*W;
                int high2=0; bool possible=true;
                for(int marked=0;marked<2;++marked)for(int l=2;l<=8;++l){
                    const int total=l>=marked ? choose[7][l-marked] : 0;
                    int odd=h[9*marked+l];
                    for(int parity=0;parity<2;++parity){
                        int num=parity?odd:total-odd;
                        if(!num)continue;
                        int r=residue(k*(1-l)+B*marked+4*parity);
                        if(l>=4){cost+=penalty[l]*num*r*r;low2+=(l-3)*num*r*r;}
                        if(l==2){
                            int cap=ceilings[marked][parity];
                            if(cap<0)possible=false;
                            else high2+=num*cap;
                        }
                    }
                }
                minpen=std::min(minpen,cost);
                if(cost>budget)continue;
                modulus_ok=true;
                if(possible && low2<=high2)pair_ok=true;
            }
            min_cost[k%8]=minpen;
            if(budget<0)scalar.push_back(k);
            else if(!modulus_ok)modulus.push_back(k);
            else if(!pair_ok)pair_test.push_back(k);
            else open.push_back(k);
        }
        std::cout<<"Total absolute singleton imbalance "<<B<<"\n";
        std::cout<<"Minimum weighted high-level residue cost at k=0,2,4,6 mod 8:";
        for(int i:{0,2,4,6})std::cout<<' '<<min_cost[i];
        std::cout<<"\n";
        auto show=[](const char* label, const auto &v){std::cout<<label<<" ("<<v.size()<<"):";for(int x:v)std::cout<<' '<<x;std::cout<<'\n';};
        show("Scalar",scalar);show("Additional via residues",modulus);
        show("Additional via two-coordinate sections",pair_test);show("Unresolved by these tests",open);
    }
}
