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
 int trials=argc>1?std::stoi(argv[1]):5000;U seed=2026112502;std::mt19937_64 rng(seed);
 Hit hits[4];U total=0,rarechecks=0,unions=0;std::cout<<"{\"seed\":"<<seed<<",\"trials_per_n\":"<<trials<<",\"per_n\":[";
 for(int n=7;n<=12;++n){
  int N=1<<n,W=N/64;U rare_n=0;
  std::vector<std::vector<U>> var(n,std::vector<U>(W));
  for(int a=0;a<N;++a)for(int i=0;i<n;++i)if(a>>i&1)var[i][a/64]|=U(1)<<(a%64);
  for(int t=0;t<trials;++t){
   std::vector<Rule> rules;
   auto premise=[&](int h,int size,int avoid=0){int p=0;while(__builtin_popcount((unsigned)p)<size){int i=rng()%n;if(i!=h&&!(avoid>>i&1))p|=1<<i;}return p;};
   if(t%2==0){
    for(int h=0;h<n;++h){int k=2+rng()%std::min(3,n-4);int p=premise(h,k);int l=2+rng()%std::min(3,n-1-k-1);int q=premise(h,l,p);rules.push_back({p,h});rules.push_back({q,h});}
   }else{
    int count=n/2+rng()%(3*n);for(int j=0;j<count;++j){int h=rng()%n;int k=1+rng()%std::min(4,n-1);rules.push_back({premise(h,k),h});}
   }
   std::vector<U> models(W);int M=0;
   for(int a=0;a<N;++a){bool ok=true;for(auto r:rules)if((a&r.p)==r.p&&!(a>>r.h&1)){ok=false;break;}if(ok){models[a/64]|=U(1)<<(a%64);++M;}}
   int q[12]={},d[12]={},joint[12][12]={};unsigned rare=0,abundant=0,edges[12]={};
   for(int i=0;i<n;++i){for(int w=0;w<W;++w)q[i]+=__builtin_popcountll(models[w]&var[i][w]);d[i]=M-q[i];if(2*d[i]<M)rare|=1u<<i;else abundant|=1u<<i;}
   for(int i=0;i<n;++i)for(int j=0;j<n;++j){for(int w=0;w<W;++w)joint[i][j]+=__builtin_popcountll(models[w]&var[i][w]&var[j][w]);if(i!=j&&2*joint[i][j]<=q[i])edges[i]|=1u<<j;}
   ++total;rarechecks+=__builtin_popcount(rare);rare_n+=__builtin_popcount(rare);
   auto hit=[&](int k,int x,int y=-1){auto&r=hits[k];++r.count;if(M<r.M){r.M=M;r.n=n;r.x=x;r.y=y;r.rules=rules;r.F.clear();for(int a=0;a<N;++a)if(models[a/64]>>(a%64)&1)r.F.push_back(N-1-a);std::sort(r.F.begin(),r.F.end());}};
   bool failed[3]={};
   for(int i=0;i<n;++i)if(rare>>i&1){
    if(!(edges[i]&abundant)&&!failed[0]){hit(0,i);failed[0]=true;}
    unsigned reach=1u<<i,old=0;while(reach!=old){old=reach;for(int j=0;j<n;++j)if(reach>>j&1)reach|=edges[j];}
    if(!(reach&abundant)&&!failed[1]){hit(1,i);failed[1]=true;}
    for(int j=i+1;j<n;++j)if((rare>>j&1)&&(edges[i]>>j&1)&&(edges[j]>>i&1)){
     int best=0;for(int z=0;z<n;++z)if(z!=i&&z!=j)best=std::max(best,d[z]);
     if(best<std::min(q[i],q[j])&&!failed[2]){hit(2,i,j);failed[2]=true;}
    }
   }
   if(!abundant)hit(3,-1);
  }
  if(n>7)std::cout<<',';std::cout<<"{\"n\":"<<n<<",\"presentations\":"<<trials<<",\"rare_coordinate_checks\":"<<rare_n<<'}';
 }
 const char* names[]={"one_step_escape","path_escape","mutual_pair_compensation","frankl"};
 std::cout<<"],\"presentations\":"<<total<<",\"rare_coordinate_checks\":"<<rarechecks<<",\"failures\":{";
 for(int k=0;k<4;++k){auto&r=hits[k];if(k)std::cout<<',';std::cout<<'"'<<names[k]<<"\":{\"count\":"<<r.count;
  if(r.count){std::cout<<",\"n\":"<<r.n<<",\"M\":"<<r.M<<",\"x\":"<<r.x<<",\"y\":"<<r.y<<",\"family\":[";for(size_t i=0;i<r.F.size();++i)std::cout<<(i?",":"")<<r.F[i];std::cout<<"],\"rules\":[";for(size_t i=0;i<r.rules.size();++i)std::cout<<(i?",":"")<<'['<<r.rules[i].p<<','<<r.rules[i].h<<']';std::cout<<']';}std::cout<<'}';
 }std::cout<<"}}\n";
}
