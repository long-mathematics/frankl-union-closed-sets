// Independent orbit coverage: connected graphs grow by edges, and canonical
// labels try every permutation (no degree/color partition pruning).
#include <algorithm>
#include <bit>
#include <cassert>
#include <functional>
#include <iostream>
#include <numeric>
#include <set>
#include <tuple>
#include <vector>
using Code=std::tuple<int,unsigned,unsigned>;
int nvertices(const Code& c){return std::get<0>(c);}
std::vector<std::pair<int,int>> edges(const Code& c){
  std::vector<std::pair<int,int>> e;int k=0,n=nvertices(c);
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++,k++)
    if(std::get<2>(c)&(1u<<k))e.push_back({i,j});
  return e;
}
Code canon(int n,const std::vector<std::pair<int,int>>& e,unsigned marks=0){
  bool adj[7][7]={};for(auto [i,j]:e)adj[i][j]=adj[j][i]=true;
  std::vector<int> p(n);std::iota(p.begin(),p.end(),0);
  Code best={n,~0u,~0u};
  do {
    unsigned m=0,b=0;int k=0;
    for(int i=0;i<n;i++){if(marks&(1u<<p[i]))m|=1u<<i;
      for(int j=i+1;j<n;j++,k++)if(adj[p[i]][p[j]])b|=1u<<k;}
    best=std::min(best,Code{n,m,b});
  }while(std::next_permutation(p.begin(),p.end()));
  return best;
}
int cost(const Code& c){return std::popcount(std::get<2>(c))+2*std::popcount(std::get<1>(c));}
int main(){
  std::set<Code> connected[7];connected[1].insert({2,0,1});
  for(int k=1;k<6;k++)for(auto c:connected[k]){
    int n=nvertices(c);auto es=edges(c);bool adj[7][7]={};
    for(auto [u,v]:es)adj[u][v]=adj[v][u]=true;
    for(int u=0;u<n;u++)for(int v=u+1;v<n;v++)if(!adj[u][v]){
      auto next=es;next.push_back({u,v});connected[k+1].insert(canon(n,next));}
    if(n<7)for(int u=0;u<n;u++){
      auto next=es;next.push_back({u,n});connected[k+1].insert(canon(n+1,next));}
  }
  std::set<Code> colored;colored.insert({1,1,0});int uncolored=0;
  for(int k=1;k<=6;k++)for(auto c:connected[k]){
    uncolored++;int n=nvertices(c);auto es=edges(c);
    for(unsigned marks=0;marks<(1u<<n);marks++)if(k+2*std::popcount(marks)<=6){
      bool independent=true;for(auto [u,v]:es)if((marks&(1u<<u))&&(marks&(1u<<v)))independent=false;
      if(independent)colored.insert(canon(n,es,marks));
    }
  }
  std::vector<Code> comps(colored.begin(),colored.end()),chosen;
  std::set<std::vector<Code>> generated;
  std::function<void(int,int,int)> visit=[&](int first,int used,int budget){
    generated.insert(chosen);
    for(int j=first;j<(int)comps.size();j++)if(used+nvertices(comps[j])<=11&&budget+cost(comps[j])<=6){
      chosen.push_back(comps[j]);visit(j,used+nvertices(comps[j]),budget+cost(comps[j]));chosen.pop_back();}
  };visit(0,0,0);
  int count;std::cin>>count;std::set<std::vector<Code>> observed;
  for(int t=0;t<count;t++){
    int b,c;std::cin>>b>>c;bool adj[11][11]={},mark[11]={},seen[11]={};
    for(int j=0;j<b;j++){unsigned mask;std::cin>>mask;assert(std::popcount(mask)==2);
      int u=std::countr_zero(mask);mask&=mask-1;int v=std::countr_zero(mask);adj[u][v]=adj[v][u]=true;}
    for(int j=0;j<c;j++){unsigned mask;std::cin>>mask;assert(std::popcount(mask)==1);mark[std::countr_zero(mask)]=true;}
    std::vector<Code> key;
    for(int v=0;v<11;v++)if(!seen[v]){
      std::vector<int> component={v};seen[v]=true;
      for(size_t i=0;i<component.size();i++)for(int w=0;w<11;w++)if(adj[component[i]][w]&&!seen[w]){seen[w]=true;component.push_back(w);}
      int n=component.size();if(n==1&&!mark[v])continue;assert(n<=7);
      std::vector<std::pair<int,int>> es;unsigned marks=0;
      for(int i=0;i<n;i++){if(mark[component[i]])marks|=1u<<i;
        for(int j=i+1;j<n;j++)if(adj[component[i]][component[j]])es.push_back({i,j});}
      key.push_back(canon(n,es,marks));
    }
    std::sort(key.begin(),key.end());assert(observed.insert(key).second);
  }
  assert(observed==generated);assert(generated.size()==184&&colored.size()==75);
  std::cout<<"{\"independently_reconstructed_all_orbits\":true,\"method\":\"Connected edge augmentation, all vertex permutations, component multisets\",\"uncolored_connected_graphs\":"<<uncolored<<",\"colored_components\":"<<colored.size()<<",\"complete_orbits\":"<<generated.size()<<"}\n";
}
