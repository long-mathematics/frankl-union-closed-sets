// Numerical stress test only. Keep extra types close to the thresholds.
// Deliberately avoid pruning on the promotion inequality or using zeta transforms.
#include <vector>
#include <cmath>
#include <cstdio>
#include <algorithm>
#include <cassert>
using namespace std;
double x[256],y[65536];
int N,k;
double score(int len,int* a,int deficits) {
  int b[8]={}; double v=-4.48*deficits;int total=0;
  for(int i=0;i<len;i++){
    total+=a[i];assert(a[i]>=0);
    for(int j=0;j<len;j++)b[i|j]+=a[i]*a[j];
    v-=x[a[i]];
  }
  assert(total==N);
  for(int i=0;i<len;i++)v+=y[b[i]];
  return v;
}
void run(int n,int m,bool cmp) {
 N=m-n+1;k=m/2-n;
 int D=cmp?12:((n==18||n==22)?8:10),P=cmp?1175:(D==8?760:820),H=P+145;
 for(int i=1;i<=N;i++)x[i]=i*log(double(N)/i)*1.618034*(N-k);
 for(int i=1;i<=N*N;i++)y[i]=i*log(double(N*N)/i);
 bool leaf[100]={},usable[100]={};vector<int> p[100][100],q[100][100];
 for(int a=2;a<=k;a++)for(int b=a;b<=k;b++)for(int i=0;i<=a;i++){
    if(a+b-2*i<(cmp?2:3))continue;
    int v[]={N-a-b+i,a-i,b-i,i};
    if(score(4,v,2*k-a-b)>P+0.000001)continue;
    p[a][b].push_back(i);
    if(cmp) {
        assert(b>k-9 && (b>k-4 || a+b-2*i<3));
        if(i==a && b>=a+4 && b<=2*a+n+1)leaf[a]=true;
    }
 }
 for(int a=2;a<=k;a++)for(int b=2;b<=k;b++)if(!cmp||leaf[a]||(leaf[b]&&!p[min(a,b)][max(a,b)].empty()))usable[a]=true;
 int lo=k;
 for(int a=2;a<=k;a++)for(int b=a;b<=k;b++)if(usable[a]&&usable[b]&&p[a][b].size())lo=min(lo,a);
 assert(lo>=k-6);
 auto low=[&](int a,int b,int c,int i,int j,int l,int z){
   int v[]={N-a-b-c+i+j+l-z,a-i-j+z,b-i-l+z,i-z,c-j-l+z,j-z,l-z,z};
   return score(8,v,3*k-a-b-c)<=H+0.0001;
 };
 int near=0,one=0,far=999;
 for(int a=lo;a<=k;a++)for(int b=a;b<=k;b++)if(usable[a]&&usable[b])for(int i:p[a][b]){
   bool keep=!cmp;
   for(int c=lo;c<=k&&!keep;c++)if(leaf[a]||leaf[b]||leaf[c]){
     for(int j:p[min(a,c)][max(a,c)])for(int l:p[min(b,c)][max(b,c)])
     for(int z=max({0,i+j-a,i+l-b,j+l-c});!keep&&z<=min({i,j,l,N-a-b-c+i+j+l});z++)
         keep=low(a,b,c,i,j,l,z);
   }
   if(!keep)continue;
   q[a][b].push_back(i);
   if(a+b-2*i<=D){near=max(near,a+b-2*i);one=max(one,b-i);}
   else far=min(far,a+b-2*i);
 }
 assert(one<=(cmp?6:5)&&far>24);
 long long checked=0;
 for(int a=lo;a<=k;a++)for(int b=a;b<=k;b++)for(int c=b;c<=k;c++)
 for(int i:q[a][b])for(int j:q[a][c])for(int l:q[b][c]){
   int u=a+b-2*i,v=a+c-2*j,w=b+c-2*l;
   bool distant=min({u,v,w})>24,close=max({u,v,w})<=D;
   if(!distant && !(close&&!cmp&&m>=175&&(max({u,v,w})>8||max({b-i,c-j,c-l})>4)))continue;
   for(int z=max({0,i+j-a,i+l-b,j+l-c});z<=min({i,j,l,N-a-b-c+i+j+l});z++){
     if(distant && a>i+j-z&&b>i+l-z&&c>j+l-z)continue;
     checked++;
     assert(!low(a,b,c,i,j,l,z));
   }
 }
 printf("%d %d %d minDegree=%d near=%d oneWay=%d far=%d tripleTests=%lld\n",m,n,cmp,lo,near,one,far,checked);
}
int main(){for(int m:{173,175,177})for(int n=18;n<=22;n++)for(bool c:{true,false})run(n,m,c);}
