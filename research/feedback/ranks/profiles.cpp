// Enumerate possible nonempty rank counts of union-closed traces with a top.
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>

#include <cstdlib>
using namespace std;
using U=uint64_t;
constexpr U bit(int x){return U(1)<<x;}
inline int low(U x){return __builtin_ctzll(x);}
inline int pop(U x){return __builtin_popcountll(x);}
int n,top;
int c[7],d[7];
U level[7];
int best[16][21][16][7];long long visits[7];
// Singletons must form a clique in the selected pairs. Only the maximum
// size matters since all smaller sizes occur by deletion.
void small(U available,int t){
 int &b=best[c[2]][c[3]][c[4]][c[5]];
 if(t>b)b=t;
 if(t+pop(available)<=b)return;
 while(available){
  int i=low(available);
  available&=available-1;
  U cand=0;
  for(U u=available;u;u&=u-1){
   int j=low(u);if(level[2]&bit(i|j))cand|=bit(j);
  }
  small(cand,t+1);
  if(t+pop(available)<=b)return;
 }
}
void explore(int r,U selected,U allowed);
// Each call can end this rank or include a further compatible mask.
// Check the ordering only on the branch which ends the rank.
void choose(int r,U selected,U below,U cand){
 ++visits[r];
 if(r>=3){
  bool sorted=true;
  for(int i=1;i<n;i++)if(d[i-1]>d[i]){sorted=false;break;}
  if(sorted){
   if(r>=4)for(int i=0;i<n;i++)d[i]*=16;
   explore(r-1,selected,below);
   if(r>=4)for(int i=0;i<n;i++)d[i]/=16;
  }
 }else{
  if(best[c[2]][c[3]][c[4]][c[5]]<pop(below))small(below,0);
 }
 while(cand){
  int i=low(cand);cand&=cand-1;
  U nxt=cand;
  for(U v=cand;v;v&=v-1)if(!(selected&bit(i|low(v))))nxt^=bit(low(v));
  U good=below;
  for(U v=below;v;v&=v-1)if((i|low(v))!=i && !(selected&bit(i|low(v))))good^=bit(low(v));
  if(r>=3)for(int z=i;z;z&=z-1)d[low(z)]++;
  c[r]++; level[r]|=bit(i);
  choose(r,selected|bit(i),good,nxt);
  c[r]--; level[r]^=bit(i);
  if(r>=3)for(int z=i;z;z&=z-1)d[low(z)]--;
 }
}
// Unions with masks at higher ranks must already be present.
U filt(int r,U selected){
 U ok=0;
 for(int i=1;i<top;i++)if(pop(i)==r){
   U s=selected;for(;s;s&=s-1)if(!(selected&bit(i|low(s))))break;
   if(!s)ok|=bit(i);
 }
 return ok;
}
void explore(int r,U selected,U allowed){
 U good=filt(r-1,selected);
 choose(r,selected,good,allowed);
}
int main(int argc,char**argv){
 if(argc!=2)return 1;
 n=atoi(argv[1]);if(n<3||n>6)return 1;
 top=(1<<n)-1;
 for(auto &x:best)for(auto &y:x)for(auto &z:y)fill_n(z,7,-1);
 c[n]=1;level[n]=bit(top);explore(n-1,bit(top),filt(n-1,bit(top)));
 int a=0;
 for(c[2]=0;c[2]<=15;c[2]++)for(c[3]=0;c[3]<=20;c[3]++)for(c[4]=0;c[4]<=15;c[4]++)for(c[5]=0;c[5]<=6;c[5]++)
 for(int k=0;k<=best[c[2]][c[3]][c[4]][c[5]];k++){
  a++;printf("%d",k);for(int i=2;i<=n;i++)printf(" %d",c[i]);puts("");
 }
 fprintf(stderr,"n=%d profiles %d vis %lld %lld %lld %lld\n",n,a,visits[5],visits[4],visits[3],visits[2]);
}
