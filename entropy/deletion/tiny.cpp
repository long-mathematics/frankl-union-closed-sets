// Integer exclusion for 25 <= N <= 121 and N <= 5n.
// Adapted from sparse/finite.cpp. No minimality assumption or odd-size restriction.
// Compile with g++ -std=c++17 -O3 tiny.cpp -o tiny
#ifdef NDEBUG
#error "Assertions required"
#endif
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <cstring>
#include <iostream>
using namespace std;
constexpr int Amax=121, B=128;
using ll=long long;
ll H[B],L[B],V[B]; // upper log, lower Phi log, diagonal loss
using wide = __int128_t;
constexpr ll unit = 1000000000LL;
constexpr ll golden = 1618033988LL;
static_assert(wide(golden)*golden < wide(unit)*(unit+golden));
static_assert(wide(golden+1)*(golden+1) > wide(unit)*(unit+golden+1));
// Logarithm lower bound scaled by 10^9, upper bound obtained by adding 2.
ll series(ll x,ll y) {
  constexpr ll A=1LL<<50;
  ll t=wide(A)*(x-y)/(x+y),t2=wide(t)*t/A,z=t,v=0;
  for(int j=1;j<=35;j+=2){
    v+=2*(z/j);
    z=wide(z)*t2/A;
  }
  return v;
}
ll lowerLog(int x){
  assert(0<x && x<=16384);
  int j=0;while((2<<j)<=x)j++;
  return wide(unit)*(series(x,1<<j)+j*series(2,1))/(1LL<<50);
}

int m,n,N,k;
ll tried[10],passed[10];
int P[10][B];

constexpr int MAXD=4;

ll M[B];
const ll scale=unit;
ll more(int a){
 int q=N-k;
 if(k < (1<<a))return 0;
 return 529000000LL*k*(q-k);
}
// Greedy frequency lower bound in an avoiding union-closed family.
int minimum(int S,int a){
 assert(2<=S && S<=Amax);
 int half=(S+1)/2;
 if(S<=50 || n-a<=12)return half;
 return min(half,S-1-int((S-14)*H[S]/L[S-14]));
}
void setup(){

 for(int i=1;i<=N;i++){
   V[i]=-i*i*H[i];
   for(int j=1;j<=i;j++)V[i]+=(2*j-1)*lowerLog(2*j-1);
 }
}
// Full profile check. Compute OR counts by the subset zeta transform,
// pointwise squaring, and Mobius inversion. Apply diagonal, suffix,
// and (when available) zero-cell conditional divergence corrections.
bool calc(int a,int *R){
 int b=1<<a,J[B],X[B]; ll lhs=0,rhs=0;
 for(int i=0;i<b;i++){
   int f=R[i]+(i==b-1?n+1-a:(__builtin_popcount(i)==a-1));
   X[i]=R[i];J[i]=f;
   lhs+=R[i]*L[R[i]];
 }
 for(int d=1;d<b;d*=2)for(int i=0;i<b;i++)if(i&d)X[i]+=X[i-d];
 for(int i=0;i<b;i++)X[i]*=X[i];
 for(int d=1;d<b;d*=2)for(int i=0;i<b;i++)if(i&d)X[i]-=X[i-d];
 for(int i=0;i<b;i++){
   if(!J[i]&&X[i])return false;
   rhs+=X[i]*H[J[i]];
 }

 for(int i=0;i<b;i++) if(R[i]){

  if(J[i]==R[i])rhs-=V[R[i]];
 }
 ll delta=rhs-(N-k)*lhs-more(a);
 if(delta<0)return false;
 if(a>=2 && R[0]>=2 && R[0]<=50){
  ll z=(N-k-R[0]/2)*(scale/2);
  for(int i=1;i<b;i++)if(R[i]&&J[i]>R[i])z-=(R[i]*(J[i]-R[i])*scale+J[i]-1)/J[i];
  if(z>0 && (__int128)4*R[0]*z*z > (__int128)delta*(N-R[0])*scale)return false;
 }
 return true;
}
bool run(int a);
ll ph[B][B];

ll loss[Amax*Amax+1][B],diag[B][B];
int f0[9][64],f1[9][64];
// Integer multiplicity loss. Use the stronger diagonal rank loss
// only for a cell with equal input and output sizes.
void inittab(){
 constexpr int maxpairs=Amax*Amax;
 ll logs[maxpairs+2]={};
 for(int i=1;i<=maxpairs+1;i++)logs[i]=lowerLog(i);
 for(int s=1;s<=Amax;s++){
   ll q=-s*s*H[s];
   for(int j=1;j<=s;j++)q+=(2*j-1)*lowerLog(2*j-1);
   diag[s][s]=max(0LL,q);
 }
 for(int s=1;s<B;s++)for(int x=0;x<=s;x++){
   ph[s][x]=(wide(golden+1)*(s*H[s]-x*M[x]-(s-x)*M[s-x])+unit-1)/unit;
 }
 for(int u=1;u<=maxpairs;u++){
    ll high=logs[u]+2;
    for(int f=1;f<B;f++){
      int v=u/f,r=u%f;
      loss[u][f]=max(0LL,u*(M[f]-high)+(v+1)*r*logs[v+1]+(v?(f-r)*v*logs[v]:0));
    }
 }
}
// Lower bound on the refinement cost. Distinct masks include both orders.
// f,g are the zero and one child capacities in the output mask.
ll cost(int a,int i,int j,int x,int y){
  int *R=P[a],c=i|j;
  int f=f0[a][c],g=f1[a][c],s=R[i]-x,t=R[j]-y;
  int d=s*t,w=x*y,h=x*t,e=s*y;
  if((d&&!f)||((w+h+e)&&!g))return 10000000000000000LL;
  assert(f+g<B && s>=0 && t>=0);
  ll v=R[i]*R[j]*M[f+g]-d*H[f]-(w+h+e)*H[g];
  ll u=ph[R[i]][s]*t+ph[R[j]][t]*s;
  if(i!=j)return 2*(v+loss[d][f]+loss[w][g]+loss[h][g]+loss[e][g])-u;
  return v-u/2+diag[s][f]+diag[x][g]+2*loss[h][g];
}
int order[9][64],tot[9];
ll pre[9][64][256],restcost[9][64];
// Split cell 0, then nonempty cells in decreasing popcount order.
// At the split of i every OR with a previous nonzero mask has its
// capacity fixed. For all future masks reserve their best diagonal
// plus zero-pair cost. Other unprocessed costs are nonnegative.
bool split(int a,int pos,int rem,ll val){
  int b=1<<a,*R=P[a],*T=P[a+1];
  if(pos==tot[a])return run(a+1);
  int i=order[a][pos];
  int low=i?0:minimum(R[0]+(a==1),a)-(a==1);
  int up=min(rem,R[i]);
  for(int u=1;u<a;u++)if(i% (1<<u)==0){
    int t=P[u+1][1<<u];
    for(int j=0;j<pos;j++)if(order[a][j]%(1<<u)==0)t-=T[b+order[a][j]];
    up=min(up,t);
  }
  for(int x=low;x<=up;x++){
    T[i]=R[i]-x; T[i+b]=x;
    f0[a][i]=T[i]+(i==b-1);f1[a][i]=x+(i==b-1?n-a:(__builtin_popcount(i)==a-1));
    ll v=val;
    if(pos==0){
      v-=cost(a,0,0,x,x);if(v<0)continue;
      restcost[a][tot[a]]=0;
      for(int r=tot[a]-1;r>0;r--){
        int j=order[a][r];
        ll best=10000000000000000LL;
        for(int y=0;y<=R[j];y++){
          f0[a][j]=R[j]-y+(j==b-1);f1[a][j]=y+(j==b-1?n-a:(__builtin_popcount(j)==a-1));
          ll u=max(0LL,cost(a,j,j,y,y)+cost(a,j,0,y,x));
          pre[a][j][y]=u;best=min(best,u);
        }
        restcost[a][r]=restcost[a][r+1]+best;
      }
    }
    else{
      v-=pre[a][i][x];
      for(int r=1;r<pos&&v>=restcost[a][pos+1];r++){
        int j=order[a][r];
        v-=max(0LL,cost(a,i,j,x,T[b+j]));
      }
    }
    if(v>=restcost[a][pos+1]&&split(a,pos+1,rem-x,v))return true;
  }
  return false;
}
bool run(int a){
 tried[a]++;
 int b=1<<a,*R=P[a];
 if(!calc(a,R))return false;
 passed[a]++;
 if(a==MAXD){cout<<"UNRESOLVED "<<N<<" "<<n<<" "<<k<<endl;return true;}
 if((a>=2&&R[0]<2)){
   cout<<"UNRESOLVED n="<<n<<" m="<<m<<" depth="<<a<<" P=";
   for(int i=0;i<b;i++)cout<<R[i]<<' ';
   cout<<endl; return true;
 }
 ll v=0;
 tot[a]=0;
 for(int i=0;i<b;i++){
   f0[a][i]=i==b-1;f1[a][i]=i==b-1?n-a:(__builtin_popcount(i)==a-1);
   P[a+1][i]=P[a+1][b+i]=0;
   v-=(N-k)*R[i]*L[R[i]];
 }
 for(int i=0;i<b;i++)if(R[i]){
   for(int j=0;j<b;j++){
     int c=i|j;
     v+=R[i]*R[j]*H[R[c]+f0[a][c]+f1[a][c]];
   }
 }
 order[a][tot[a]++]=0;
 for(int i=b-1;i>0;--i)if(R[i])order[a][tot[a]++]=i;
 sort(order[a]+1,order[a]+tot[a],[R](int i,int j){int p=__builtin_popcount(i),q=__builtin_popcount(j);return p>q||(p==q&&R[i]>R[j]);});
 return split(a,0,k,v-more(a+1));
}
int main(){
 for(int i=1;i<B;i++){
   M[i]=lowerLog(i);
   H[i]=M[i]+2;
   L[i]=wide(M[i])*golden/unit;
 }
 inittab();
 ll starts=0;
 for(N=25;N<=Amax;N++){
  setup();
  for(n=max(13,(N+4)/5);n<=N-2;n++){
   m=N+n+1;
   if(m<51)continue;
   for(k=(N-n)/2;k>0;k--){
    starts++;
    P[1][0]=N-k;P[1][1]=k;
    if(run(1))return 1;
   }
  }
 }
 cout<<"PASS N=25.."<<Amax<<", (N,n,k) triples "<<starts<<endl;
 for(int a=1;a<=MAXD;a++)
    cout<<"depth "<<a<<" checked "<<tried[a]<<" retained "<<passed[a]<<endl;
}
