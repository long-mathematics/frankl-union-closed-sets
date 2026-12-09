// Independent checker: integer bitset counts instead of member-loop counts.
// Also tests every proper principal ideal larger than half the family.
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
using U=uint64_t;
int main(int argc,char**argv){
 if(argc!=2)return 2;std::ifstream in(argv[1]);U f,var[6]={},subsets[64]={};
 for(int a=0;a<64;++a){for(int i=0;i<6;++i)if(a>>i&1)var[i]|=U(1)<<a;for(int b=0;b<64;++b)if((b&a)==b)subsets[a]|=U(1)<<b;}
 U families=0,ideal_checks=0,rarechecks=0,comp_checks=0;
 while(in>>f){
  int M=__builtin_popcountll(f),d[6]={};
  for(int a=0;a<64;++a)if(f>>a&1)for(int b=0;b<64;++b)if(f>>b&1)if(!(f>>(a|b)&1))return 3;
  bool abundant=false;
  for(int i=0;i<6;++i){d[i]=__builtin_popcountll(f&var[i]);abundant|=2*d[i]>=M;}
  if(!abundant)return 4;
  for(int x=0;x<6;++x)if(2*d[x]<M){
   ++rarechecks;U g=f&~var[x];int a=__builtin_popcountll(g);bool escape=false;
   for(int y=0;y<6;++y)escape|=2*d[y]>=M&&2*__builtin_popcountll(g&var[y])>=a;
   if(!escape)return 5;
   for(int y=x+1;y<6;++y)if(2*d[y]<M){
    int bothabs=__builtin_popcountll(f&~var[x]&~var[y]);
    if(2*bothabs<=M-d[x]&&2*bothabs<=M-d[y]){
     ++comp_checks;bool compensated=false;for(int z=0;z<6;++z)if(z!=x&&z!=y)compensated|=d[z]>=std::min(M-d[x],M-d[y]);
     if(!compensated)return 6;
    }
   }
  }
  for(int c=0;c<64;++c)if(f>>c&1){U ideal=f&subsets[c];int size=__builtin_popcountll(ideal);if(2*size<=M||size==M)continue;
   ++ideal_checks;bool witness=false;
   for(int y=0;y<6;++y)witness|=2*d[y]>=M&&2*__builtin_popcountll(ideal&var[y])>=size;
   if(!witness){std::cout<<"{\"majority_ideal_failure\":true,\"family_mask\":"<<f<<",\"ideal_top\":"<<c<<"}\n";return 0;}
  }
  ++families;
 }
 std::cout<<"{\"passed\":true,\"families\":"<<families<<",\"rare_coordinate_checks\":"<<rarechecks<<",\"mutual_pair_checks\":"<<comp_checks<<",\"majority_principal_ideal_checks\":"<<ideal_checks<<",\"majority_ideal_failure\":false}\n";
}
