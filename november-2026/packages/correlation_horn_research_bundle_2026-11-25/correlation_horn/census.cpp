// Exact integer census. No floating point decisions; no SAT solver required.
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using U = uint64_t;
struct Record { U failures=0; int size=100000; U mask=0; int x=-1,y=-1; };
const char* names[]={"rare_negative_graph_has_isolated_vertex","rare_witness_graph_has_sink",
 "one_step_escape_to_abundant","path_escape_to_abundant","mutual_pair_compensation","frankl"};
struct Census {
 int n; U families=0, rare_coordinates=0; std::array<Record,6> rec{};
 Census(int n):n(n){}
 void check(U family) {
  int M=__builtin_popcountll(family), d[6]={}, q[6]={}, joint[6][6]={};
  for(int a=0;a<(1<<n);++a) if((family>>a)&1) {
   for(int i=0;i<n;++i) { d[i]+=(a>>i)&1;
    if(!((a>>i)&1)) for(int j=0;j<n;++j) joint[i][j]+=!((a>>j)&1);
   }
  }
  unsigned rare=0, abundant=0, active=0, edge[6]={}, negative[6]={};
  for(int i=0;i<n;++i) { q[i]=M-d[i]; if(d[i]) {active|=1u<<i; if(2*d[i]<M) rare|=1u<<i;else abundant|=1u<<i;} }
  ++families; rare_coordinates+=__builtin_popcount(rare);
  for(int i=0;i<n;++i) if(active>>i&1) for(int j=0;j<n;++j) if(i!=j&&(active>>j&1)) {
   if(2*joint[i][j]<=q[i]) edge[i]|=1u<<j;
   if(M*joint[i][j]<q[i]*q[j]) negative[i]|=1u<<j;
  }
  auto failure=[&](int k,int x=-1,int y=-1) {
   auto &r=rec[k]; ++r.failures;
   if(M<r.size || (M==r.size&&family<r.mask)) {r.size=M;r.mask=family;r.x=x;r.y=y;}
  };
  bool isolated=false,sink=false,one_fail=false,path_fail=false,comp_fail=false;
  int ox=-1,px=-1,cx=-1,cy=-1;
  for(int i=0;i<n;++i) if(rare>>i&1) {
   isolated|=!(negative[i]&rare); sink|=!(edge[i]&rare);
   if(!(edge[i]&abundant)) {one_fail=true;ox=i;}
   unsigned reached=1u<<i,old=0;
   while(old!=reached) {old=reached;for(int j=0;j<n;++j)if(reached>>j&1) reached|=edge[j];}
   if(!(reached&abundant)) {path_fail=true;px=i;}
   for(int j=i+1;j<n;++j)if((rare>>j&1)&&(edge[i]>>j&1)&&(edge[j]>>i&1)) {
    int best=0;for(int z=0;z<n;++z)if(z!=i&&z!=j)best=std::max(best,d[z]);
    if(best<std::min(q[i],q[j])) {comp_fail=true;cx=i;cy=j;}
   }
  }
  if(rare&&!isolated)failure(0);
  if(rare&&!sink)failure(1);
  if(one_fail)failure(2,ox);
  if(path_fail)failure(3,px);
  if(comp_fail)failure(4,cx,cy);
  if(active&&!abundant)failure(5);
 }
 void print() const {
  std::cout<<"{\"n\":"<<n<<",\"families\":"<<families<<",\"rare_coordinates\":"<<rare_coordinates<<",\"candidates\":{";
  for(int k=0;k<6;++k) { const auto&r=rec[k]; if(k)std::cout<<',';
   std::cout<<'"'<<names[k]<<"\":{\"failing_families\":"<<r.failures;
   if(r.failures) {std::cout<<",\"M\":"<<r.size<<",\"mask\":"<<r.mask<<",\"x\":"<<r.x<<",\"y\":"<<r.y<<",\"family\":[";
    bool first=true;for(int a=0;a<(1<<n);++a)if(r.mask>>a&1){if(!first)std::cout<<',';std::cout<<a;first=false;}std::cout<<']';}
   std::cout<<'}';
  }std::cout<<"}}\n";
 }
};
U close_family(U seed,int universe) {
 seed|=1; std::vector<int> members;
 for(int a=0;a<universe;++a)if(seed>>a&1)members.push_back(a);
 for(size_t i=0;i<members.size();++i)for(size_t j=0;j<i;++j){int u=members[i]|members[j];if(!(seed>>u&1)){seed|=U(1)<<u;members.push_back(u);}}
 return seed;
}
#ifndef CENSUS_LIBRARY
int main(int argc,char**argv) {
 int n=argc>1?std::stoi(argv[1]):4;
 if(n<1||n>5)return 2;
 Census c(n); int universe=1<<n; U family=1;
 do {
  c.check(family); bool found=false;
  for(int i=universe-1;i>=1;--i)if(!(family>>i&1)){
   U prefix=(U(1)<<i)-1,candidate=close_family((family&prefix)|(U(1)<<i),universe);
   if((candidate&prefix)==(family&prefix)){family=candidate;found=true;break;}
  }
  if(!found)break;
 }while(true);
 c.print();
}
#endif
