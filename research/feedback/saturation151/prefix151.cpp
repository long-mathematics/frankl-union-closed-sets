// Certify necessary conditions for a counterexample minimizing (m,n).
// Usage: ./finite_plus n_min n_max m_min_odd m_max 5 [shard total_shards]
// Every shard is needed for a complete exclusion. Exit 1 reports a profile,
// not a counterexample. See the accompanying note for the inequalities.
#include <algorithm>
#include <cassert>
#include <cstdlib>
#include <cstring>
#include <iostream>
using namespace std;
const int B=256;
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

int m,n,N,k,shard=0,parts=1;
ll tried[10],passed[10];
int P[10][B];

int MAXD=4;

ll M[B],prj[B][B];
const ll scale=1000000000;
void prep(){
 for(int s=1;s<B;s++){
  M[s]=lowerLog(s);
  for(int f=1;f<B;f++)prj[s][f]=prj[s][f-1]+max(0LL,M[s]-H[f]);
 }
}
// Fix a partner row and use the support of the revealed projection.
bool projection(int b,int *R,int *J){
 for(int i=0;i<b;i++){
   int s=R[i];if(s<2)continue;
   ll h=k*H[s];
   for(int j=0;j<b;j++)if(R[j]){
     int c=i|j;
     h-=c==j?prj[s][J[j]]-prj[s][J[j]-R[j]]:R[j]*max(0LL,M[s]-H[J[c]]);
     if(h<0)return false;
   }
 }
 return true;
}

// Reverse deletion DP. j counts previously merged rows.
// The table caches depth, edge offset C and two-bit capacity L2.
// If parent=true, use the coarser known profile one level up.
int Vedge[256],side[256];
ll table[9][768][152];
ll more(int a,bool parent=false){
 int *R=P[a-parent];
 int C=0,L2=0;
 for(int i=0;i<(1<<(a-parent));i++){
   C+=side[R[i]]; L2+=min(R[i],4<<parent);
 }
 assert(C>=-256 && C<512 && L2<152);
 ll& res=table[a][256+C][L2];
 if(res)return res;
 int q=N-k, minK=N-(1<<a);
 ll dp[256]={},next[256]={};
 for(int j=0;j<q;j++)if(j<minK)dp[j]=1000000000000000LL;
 for(int s=1;s<=n-a;s++){
  for(int j=0;j<q;j++){
   ll ans=1000000000000000LL;
   int u=min({k,(N-j)/2,(N-j+C)/s});
   if((s==2&&N-j>L2)||(s==1&&N-j>(2<<a)))u=0;
   for(int d=(j<2?2:1);d<=u;d++){
     int b=min(q,j+d-(d==1));
     ll h1=2*d*M[2],h2=2*(d-1)*M[2]+(b-d+2)*M[b-d+2]-(b-d+1)*H[b-d+1];
     if(d==1){ h1=4*M[2]; h2=(b+2)*M[b+2]-b*H[b]-2*H[2]; }
     ll val=ll(wide(min((q-max(2,d))*h1,(q-b)*h2))*381966/1000000);
     ans=min(ans,val+dp[j+d]);
   }
   next[j]=ans;
  }
  copy(next,next+q,dp);
 }
 return res=dp[0];
}
void setup(){
 memset(table,0,sizeof(table));
 for(int i=1;i<=N;i++){
   Vedge[i]=0;
   for(int j=1;2*j<=i;j++)Vedge[i]=max(Vedge[i],Vedge[j]+Vedge[i-j]+j);
   side[i]=max(i==1?-1:side[i-1],Vedge[i]-i);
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
 int num=0;
 for(int i=0;i<b;i++) if(R[i]){
  num++;
  if(J[i]==R[i])rhs-=V[R[i]];
 }
 ll delta=rhs-(N-k)*lhs-more(a);
 if(delta<0)return false;
 if(a>=2 && R[0]>=2){
  ll z=(N-k-R[0]/2)*(scale/2);
  for(int i=1;i<b;i++)if(R[i]&&J[i]>R[i])z-=(R[i]*(J[i]-R[i])*scale+J[i]-1)/J[i];
  if(z>0 && (__int128)4*R[0]*z*z > (__int128)delta*(N-R[0])*scale)return false;
 }
 return projection(b,R,J);
}
bool run(int a);
ll ph[256][256];

ll loss[14401][152],diag[76][152];
int f0[9][64],f1[9][64];
// Minimum entropy losses for uniform inputs with integer multiplicities.
// diag also uses the order and parity constraints for identical cells.
void inittab(){
 ll logs[14402]={};for(int i=1;i<=14401;i++)logs[i]=lowerLog(i);

 for(int f=1;f<=151;f++)for(int s=1;s<=min(f,75);s++){
   int count[256]={}; for(int i=0;i<s;i++)count[i]=1;
   for(int ct=s;ct<s*s;ct+=2){
     int z=-1;
     for(int i=0;i<f;i++)if((i>=s||count[i]<2*i+1)&&(z<0||count[i]<count[z]))z=i;
     assert(z>=0); count[z]+=2;
   }
   ll q=s*s*(M[f]-2*H[s]);
   for(int i=0;i<f;i++)q+=count[i]*M[count[i]];
   diag[s][f]=max(0LL,q);
 }

 for(int s=1;s<B;s++)for(int x=0;x<=s;x++){
   ph[s][x]=(wide(golden+1)*(s*H[s]-x*M[x]-(s-x)*M[s-x])+unit-1)/unit;
 }
 for(int u=1;u<=14400;u++){
    ll high=logs[u]+2;
    for(int f=1;f<=151;f++){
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
  ll v=R[i]*R[j]*M[f+g]-d*H[f]-(w+h+e)*H[g];
  ll u=ph[R[i]][s]*t+ph[R[j]][t]*s;
  if(i!=j)return 2*(v+loss[d][f]+loss[w][g]+loss[h][g]+loss[e][g])-u;
  return v-u/2+diag[s][f]+diag[x][g]+2*loss[h][g];
}
int order[9][64],tot[9];
ll pre[9][64][136],restcost[9][64];
// Split cell 0, then nonempty cells in decreasing popcount order.
// At the split of i every OR with a previous nonzero mask has its
// capacity fixed. For all future masks reserve their best diagonal
// plus zero-pair cost. Other unprocessed costs are nonnegative.
// At depths three and four we also reserve the minima for each
// remaining distinct positive pair, given only its target split.
const int K=28;
constexpr ll inf=10000000000000000LL;
ll pairmin[2][K][K][K][K]; // c=i or c!=i, P_i, P_j, f, g
// For c=i, the cache determines t=g if f+g=P_i, t=g-1 if
// f+g=P_i+1 and t=P_i-f+1 in the remaining (top) case.
ll adv(int a,int i,int j,int t){
 int *R=P[a],c=i|j;
 if(c==j)swap(i,j);
 int f=f0[a][c],g=f1[a][c];
 if(max({R[i],R[j],f,g})>=K)return 0;
 ll& res=pairmin[c==i][R[i]][R[j]][f][g];
 if(res)return res-1;
 ll lower=inf;
 int lo=c==i?t:0,up=c==i?t:R[i];
 for(int x=lo;x<=up;x++)
  for(int y=0;y<=R[j];y++)lower=min(lower,max(0LL,cost(a,i,j,x,y)));
 res=lower+1;return lower;
}

ll added[9][64][136],base[9];
ll lm[9];
bool split(int a,int pos,int rem,ll val){
  int b=1<<a,*R=P[a],*T=P[a+1];
  if(pos==tot[a])return run(a+1);
  int i=order[a][pos];
  int low=i?0:((R[0]+(a>1))/2);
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
      v+=lm[a]*(rem-x)-cost(a,0,0,x,x)-base[a];if(v<0)continue;
      restcost[a][tot[a]]=0;
      for(int r=tot[a]-1;r>0;r--){
        int j=order[a][r];
        ll best=10000000000000000LL;
        for(int y=0;y<=R[j];y++){
          f0[a][j]=R[j]-y+(j==b-1);f1[a][j]=y+(j==b-1?n-a:(__builtin_popcount(j)==a-1));
          ll u=lm[a]*y+added[a][j][y]+max(0LL,cost(a,j,j,y,y)+cost(a,j,0,y,x));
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
        if(a>=3)v+=adv(a,i,j,T[b+(i|j)]);
      }
    }
    if(v>=restcost[a][pos+1]&&split(a,pos+1,rem-x,v))return true;
  }
  return false;
}
// Preliminary filter at depth four. For each pair, relax the target
// to any allowed split. The caches Q and QQ are specific to n and m.
const int W=22;
ll Q[4][2][W][W][W], QQ[4][W][W][W];
ll qcost(int a,int i,int j){
 int *R=P[a],c=i|j,top=(1<<a)-1;
 if(c==j)swap(i,j);
 int type=c==top?2:(__builtin_popcount(c)==a-1);
 ll& z=Q[type][c==i][R[i]][R[j]][R[c]];
 if(z)return z-1;
 ll best=inf;
 for(int t=0;t<=R[c];t++){
   f0[a][c]=R[c]-t+(c==top); f1[a][c]=t+(c==top?n-a:(__builtin_popcount(c)==a-1));
   best=min(best,adv(a,i,j,t));
 }
 z=1+best;return best;
}
bool quick(int a,ll val){
 int *R=P[a],b=1<<a,top=b-1;
 if(*max_element(R,R+b)>=W)return true;
 const ll lm=12*unit;
 ll base=0;
 for(int i=1;i<b;i++)if(R[i])for(int j=1;j<i;j++)if(R[j])base+=qcost(a,i,j);
 for(int x=(R[0]+1)/2;x<=R[0];x++){
   f0[a][0]=R[0]-x; f1[a][0]=x;
   ll total=cost(a,0,0,x,x)+base-lm*(k-x);
   for(int i=1;i<b;i++)if(R[i]){
     int type=i==top?2:(__builtin_popcount(i)==a-1);
     ll &v=QQ[type][R[0]][x][R[i]];
     if(!v){
       ll best=inf;
       for(int t=0;t<=R[i];t++){
        f0[a][i]=R[i]-t+(i==top); f1[a][i]=t+(i==top?n-a:(__builtin_popcount(i)==a-1));
        ll u=max(0LL,cost(a,i,i,t,t)+cost(a,i,0,t,x));
        best=min(best,u+lm*t);
       }
       v=best+1;
     }
     total+=v-1;
   }
   if(total<=val)return true;
 }
 return false;
}
bool run(int a){
 tried[a]++;
 int b=1<<a,*R=P[a];
 if(!calc(a,R))return false;
 passed[a]++;
 // Prefixes of length three are uniquely partitioned by their serial number.
 if(a==3 && (passed[a]-1)%parts!=shard)return false;
 if(a==MAXD|| (a>=2&&R[0]<2)){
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
 v-=more(a+1,true);
 if(a==4&&!quick(a,v))return false;
 lm[a]=a>=3?12*unit:0;
 base[a]=0;
 if(a>=3){
   for(int c=1;c<b;c++)for(int t=0;t<=R[c];t++){
     f0[a][c]=R[c]-t+(c==b-1); f1[a][c]=t+(c==b-1?n-a:(__builtin_popcount(c)==a-1));
     ll u=0;
     for(int i=1;i<b;i++)if(R[i]&&(i|c)==c)
      for(int j=1;j<i;j++)if(R[j]&&(i|j)==c)u+=adv(a,i,j,t);
     added[a][c][t]=u;
     if(!R[c])base[a]+=u;
   }
 }
 return split(a,0,k,v);
}
int main(int argc,char**argv){
 if(argc!=6&&argc!=8)return 2;
 int low=atoi(argv[1]),hi=atoi(argv[2]),mn=atoi(argv[3]),mx=atoi(argv[4]);
 MAXD=atoi(argv[5]);
 if(argc==8){shard=atoi(argv[6]);parts=atoi(argv[7]);}
 if(low<16||low>hi||hi>75||mn<151||mn>mx||mx>151||!(mn%2)||
    MAXD!=5||shard<0||shard>=parts)return 2;
 for(int i=1;i<B;i++){
    H[i]=lowerLog(i)+2;
    L[i]=wide(lowerLog(i))*golden/unit;
 }
 prep();inittab();
 for(n=low;n<=hi;n++)for(m=mn;m<=mx;m+=2){
   N=m-n-1; k=m/2-n;
   if(k<1)continue; // N>=n and k=0 cannot distinguish even two rows
   P[1][0]=N-k;P[1][1]=k;
   memset(tried,0,sizeof(tried));memset(passed,0,sizeof(passed));
   setup(); memset(Q,0,sizeof(Q));memset(QQ,0,sizeof(QQ));
   if(run(1))return 1;
   if(tried[3]){
     cout<<"n="<<n<<" m="<<m;
     for(int a=1;a<=MAXD;a++) cout<<" "<<tried[a]<<"/"<<passed[a];
     cout<<endl;
   }
 }
 cout<<"PASS "<<low<<" "<<hi<<" "<<mn<<" "<<mx<<" "<<MAXD<<" "<<shard<<" "<<parts<<endl;
}

