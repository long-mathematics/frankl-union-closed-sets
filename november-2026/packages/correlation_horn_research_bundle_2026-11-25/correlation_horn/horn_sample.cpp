// Seeded sampling of Horn systems; every selected system is evaluated exactly.
// This is NOT exhaustive coverage of the specified ground-set sizes.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
using U=uint64_t;
struct Rule{int p,h;};
struct Hit{int n=0,M=100000,x=-1,y=-1;std::vector<int> F;std::vector<Rule> rules;U count=0;};
int main(int argc,char**argv){
 int trials=argc>1?std::stoi(argv[1]):15000;U seed=2026112503;std::mt19937_64 rng(seed);
 Hit hits[4],benchmark;int benchmark_max=100000;U total=0,rarechecks=0,mutual_total=0,planted_survivors=0,nonproduct=0;std::cout<<"{\"seed\":"<<seed<<",\"trials_per_n\":"<<trials<<",\"per_n\":[";
 for(int n=7;n<=12;++n){
  int N=1<<n,W=N/64;U rare_n=0,mutual_n=0,planted_n=0,nonproduct_n=0;
  std::vector<std::vector<U>> var(n,std::vector<U>(W));
  for(int a=0;a<N;++a)for(int i=0;i<n;++i)if(a>>i&1)var[i][a/64]|=U(1)<<(a%64);
  for(int t=0;t<trials;++t){
   std::vector<Rule> rules;
   auto premise=[&](int h,int size,int avoid=0){int p=0;while(__builtin_popcount((unsigned)p)<size){int i=rng()%n;if(i!=h&&!(avoid>>i&1))p|=1<<i;}return p;};
   if(t%3==0){
    for(int h=0;h<n;++h){int k=2+rng()%std::min(3,n-4);int p=premise(h,k);int l=2+rng()%std::min(3,n-1-k-1);int q=premise(h,l,p);rules.push_back({p,h});rules.push_back({q,h});}
   }else if(t%3==1){
    int count=n/2+rng()%(3*n);for(int j=0;j<count;++j){int h=rng()%n;int k=1+rng()%std::min(4,n-1);rules.push_back({premise(h,k),h});}
   }else{
    rules={{4,0},{8,1},{9,2},{6,3}};
    int count=1+rng()%(2*n);
    for(int j=0;j<count;++j){int h=rng()%n;int k=1+rng()%std::min(4,n-1);rules.push_back({premise(h,k),h});}
   }
   std::vector<U> models(W);int M=0;
   for(int a=0;a<N;++a){bool ok=true;for(auto r:rules)if((a&r.p)==r.p&&!(a>>r.h&1)){ok=false;break;}if(ok){models[a/64]|=U(1)<<(a%64);++M;}}
   int q[12]={},d[12]={},joint[12][12]={};unsigned rare=0,abundant=0,edges[12]={};
   for(int i=0;i<n;++i){for(int w=0;w<W;++w)q[i]+=__builtin_popcountll(models[w]&var[i][w]);d[i]=M-q[i];if(2*d[i]<M)rare|=1u<<i;else abundant|=1u<<i;}
   for(int i=0;i<n;++i)for(int j=0;j<n;++j){for(int w=0;w<W;++w)joint[i][j]+=__builtin_popcountll(models[w]&var[i][w]&var[j][w]);if(i!=j&&2*joint[i][j]<=q[i])edges[i]|=1u<<j;}
   ++total;rarechecks+=__builtin_popcount(rare);rare_n+=__builtin_popcount(rare);
   if(t%3==2&&(rare&3)==3&&(edges[0]&2)&&(edges[1]&1)){
    ++planted_survivors;++planted_n;
    unsigned core=0;std::vector<bool> extra(N/16);int extras=0;
    for(int a=0;a<N;++a)if(models[a/64]>>(a%64)&1){core|=1u<<(a&15);if(!extra[a>>4]){extra[a>>4]=true;++extras;}}
    if(__builtin_popcount(core)*extras>M){
     ++nonproduct;++nonproduct_n;int maximum=*std::max_element(d,d+n);
     if(!benchmark.n || maximum*benchmark.M<benchmark_max*M){
      benchmark.n=n;benchmark.M=M;benchmark.x=0;benchmark.y=1;benchmark.rules=rules;benchmark.F.clear();benchmark_max=maximum;
      for(int a=0;a<N;++a)if(models[a/64]>>(a%64)&1)benchmark.F.push_back(N-1-a);std::sort(benchmark.F.begin(),benchmark.F.end());
     }
    }
   }
   auto hit=[&](int k,int x,int y=-1){auto&r=hits[k];++r.count;if(M<r.M){r.M=M;r.n=n;r.x=x;r.y=y;r.rules=rules;r.F.clear();for(int a=0;a<N;++a)if(models[a/64]>>(a%64)&1)r.F.push_back(N-1-a);std::sort(r.F.begin(),r.F.end());}};
   bool failed[3]={};
   for(int i=0;i<n;++i)if(rare>>i&1){
    if(!(edges[i]&abundant)&&!failed[0]){hit(0,i);failed[0]=true;}
    unsigned reach=1u<<i,old=0;while(reach!=old){old=reach;for(int j=0;j<n;++j)if(reach>>j&1)reach|=edges[j];}
    if(!(reach&abundant)&&!failed[1]){hit(1,i);failed[1]=true;}
    for(int j=i+1;j<n;++j)if((rare>>j&1)&&(edges[i]>>j&1)&&(edges[j]>>i&1)){
     ++mutual_total;++mutual_n;
     int best=0;for(int z=0;z<n;++z)if(z!=i&&z!=j)best=std::max(best,d[z]);
     if(best<std::min(q[i],q[j])&&!failed[2]){hit(2,i,j);failed[2]=true;}
    }
   }
   if(!abundant)hit(3,-1);
  }
  if(n>7)std::cout<<',';std::cout<<"{\"n\":"<<n<<",\"presentations\":"<<trials<<",\"rare_coordinate_checks\":"<<rare_n<<",\"mutual_pair_checks\":"<<mutual_n<<",\"planted_pair_survivors\":"<<planted_n<<",\"planted_nonproduct\":"<<nonproduct_n<<'}';
 }
 const char* names[]={"one_step_escape","path_escape","mutual_pair_compensation","frankl"};
 std::cout<<"],\"presentations\":"<<total<<",\"rare_coordinate_checks\":"<<rarechecks<<",\"mutual_pair_checks\":"<<mutual_total<<",\"planted_pair_survivors\":"<<planted_survivors<<",\"planted_nonproduct\":"<<nonproduct<<",\"failures\":{";
 for(int k=0;k<4;++k){auto&r=hits[k];if(k)std::cout<<',';std::cout<<'"'<<names[k]<<"\":{\"count\":"<<r.count;
  if(r.count){std::cout<<",\"n\":"<<r.n<<",\"M\":"<<r.M<<",\"x\":"<<r.x<<",\"y\":"<<r.y<<",\"family\":[";for(size_t i=0;i<r.F.size();++i)std::cout<<(i?",":"")<<r.F[i];std::cout<<"],\"rules\":[";for(size_t i=0;i<r.rules.size();++i)std::cout<<(i?",":"")<<'['<<r.rules[i].p<<','<<r.rules[i].h<<']';std::cout<<']';}std::cout<<'}';
 }std::cout<<"},\"benchmark\":{\"n\":"<<benchmark.n<<",\"M\":"<<benchmark.M<<",\"maximum_degree\":"<<benchmark_max<<",\"family\":[";
 for(size_t i=0;i<benchmark.F.size();++i)std::cout<<(i?",":"")<<benchmark.F[i];std::cout<<"],\"rules\":[";
 for(size_t i=0;i<benchmark.rules.size();++i)std::cout<<(i?",":"")<<'['<<benchmark.rules[i].p<<','<<benchmark.rules[i].h<<']';std::cout<<"]}}\n";
}
