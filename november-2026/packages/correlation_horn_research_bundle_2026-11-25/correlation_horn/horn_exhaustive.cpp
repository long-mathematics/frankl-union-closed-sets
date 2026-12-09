// Enumerate all systems having exactly two disjoint binary premises per head.
// Dynamic programming keeps every distinct model set after each head.
#define CENSUS_LIBRARY
#include "census.cpp"
#include <set>

int main(int argc,char**argv) {
 int n=argc>1?std::stoi(argv[1]):6;
 if(n<5||n>6)return 2;
 int N=1<<n; U all=N==64?~U(0):(U(1)<<N)-1;
 std::set<U> states{all}; U presentations=1;
 for(int head=0;head<n;++head) {
  std::vector<int> pairs;
  for(int p=1;p<N;++p)if(!(p>>head&1)&&__builtin_popcount((unsigned)p)==2)pairs.push_back(p);
  std::vector<U> options;
  for(size_t i=0;i<pairs.size();++i)for(size_t j=i+1;j<pairs.size();++j)if(!(pairs[i]&pairs[j])) {
   U allowed=0;
   for(int a=0;a<N;++a) {
    bool violates=!(a>>head&1)&&(((a&pairs[i])==pairs[i])||((a&pairs[j])==pairs[j]));
    if(!violates)allowed|=U(1)<<a;
   }
   options.push_back(allowed);
  }
  presentations*=options.size(); std::set<U> next;
  for(U s:states)for(U o:options)next.insert(s&o);
  states.swap(next);
  std::cerr<<"head="<<head<<" options="<<options.size()<<" states="<<states.size()<<'\n';
 }
 Census c(n);std::set<U> families;
 for(U models:states) {
  U family=0;for(int a=0;a<N;++a)if(models>>a&1)family|=U(1)<<(N-1-a);
  families.insert(family);c.check(family);
 }
 if(argc>2){std::ofstream out(argv[2]);for(U f:families)out<<f<<'\n';}
 std::cerr<<"presentations="<<presentations<<" distinct_families="<<families.size()<<'\n';
 c.print();
}
