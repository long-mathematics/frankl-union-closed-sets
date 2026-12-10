// g++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=all Sharp.cpp -o Sharp
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <cassert>
using namespace std;

using I=long long;
using W=__int128_t;
constexpr I Q=1LL<<28, R=1LL<<47;
I down(W x,I y) {
    assert(y>0);
    W r=x/y-(x%y<0);
    assert(-((W)1<<62)<r && r<((W)1<<62));
    return I(r);
}
I up(W x,I y){return -down(-x,y);}
I lowerProduct(I x,I y){return down(W(x)*y,Q);}
I upperProduct(I x,I y){return up(W(x)*y,Q);}
I series(I x,I y){
    // x/y between 1 and 2. Return a lower approximation to R log(x/y).
    I t=down(W(R)*(x-y),x+y),sq=down(W(t)*t,R),v=t,ans=0;
    for(I j=1;j<=35;j+=2){
        ans+=2*(v/j);
        v=down(W(v)*sq,R);
    }
    return ans;
}
I lowerLog(I x){
    // lowerLog(x) <= Q log(x/Q) <= lowerLog(x)+2.
    static const I log2=series(2,1);
    I y=Q,k=0;
    assert(x>0);
    while(x<y)x*=2,--k;
    while(x>2*y)y*=2,++k;
    assert(k>=-32 && k<=32);
    return down(series(x,y)+k*log2-8192,R/Q);
}

struct Box{I l[8],u[8];};
int M[8][8]; // Mobius inverse from avoidance probabilities to cells
I lnN,lnN8,eLo,eHi,phi=down(W(161803398)*Q,100000000);
I nodes,rangeStart,upperLn;
bool coupled;
I maxAvoidance(I t){
    // For t a normalized size, subtract a guaranteed lower bound on presence.
    I usual=upperProduct(up(W(61804)*Q,100000),t)-down(W(56)*eLo,10);
    if(t<=50000*eLo){
        auto line=[&](I a,I b){ return upperProduct(up(W(a)*Q,1000),t)-down(W(b)*eLo,1000); };
        usual=max({line(606,5000),line(610,7000),line(613,17500)});
    }
    return coupled ? upperProduct(up(W(2468459)*Q,4000000),t) : max(up(t,2),usual);
}
bool constrain(Box& b) {
    auto l=b.l,u=b.u;
    for(int iter=0;iter<4;iter++){
        l[2]=max(l[2],l[1]);l[4]=max(l[4],l[1]);
        u[1]=min({u[1],u[2],u[4]});
        u[3]=min(u[3],maxAvoidance(u[1]+eHi));
        u[7]=min(u[7],maxAvoidance(u[3]));
        l[5]=max(l[5],l[3]);u[3]=min(u[3],u[5]);
        for(int i=0;i<8;i++){
            I hi=0;
            for(int j=0;j<8;j++){
                int v=M[i][j];
                hi+=v==1?u[j]:v==-1?-l[j]:0;
            }
            if(hi<0)return false;
            for(int j=1;j<8;j++){
                int v=M[i][j];
                if(v==1)l[j]=max(l[j],u[j]-hi);
                if(v==-1)u[j]=min(u[j],l[j]+hi);
            }
        }
        for(int i=1;i<8;i++)if(l[i]>u[i])return false;
    }
    return true;
}
I bound(Box& b){
    auto l=b.l,u=b.u;
    I w=lowerProduct(phi,l[1]);

    I ans=lowerProduct(w-Q,w<Q?upperLn:lnN);
    if(!coupled && rangeStart>=35)
       ans+=down(W(529)*89*Q,1000000);
    I top=Q;
    for(int j=1;j<8;j++) top+=M[7][j]*(M[7][j]>0?u[j]:l[j]);
    top=min(top,Q-l[1]);
    if(top<0)return 1;
    I diag=max(I(0),down(W(Q-top)*(Q-top),56*Q)-up(3*eHi,4));
    I squares=lowerProduct(l[7],l[7])+down(W(max(I(0),Q-top-u[7]))*max(I(0),Q-top-u[7]),6*Q);
    diag=max(diag,down(W(193)*squares,1000)-2*eHi);
    I gain=0;
    if(l[7]>=2*eHi){
       I beta=coupled?down(W(1531541)*Q,4000000):down(W(38196)*Q,100000);
       I gap=lowerProduct(beta,l[1]-top-upperProduct(Q-beta,u[7]))-3*eHi;
       I topMin=Q;
       for(int j=1;j<8;j++)topMin+=M[7][j]*(M[7][j]>0?l[j]:u[j]);
       I den=Q-l[7]-max(I(0),topMin);
       if(gap>0&&den>0) gain=down(W(4)*l[7]*gap*gap,Q*den);
    }
    ans+=coupled?down(W(81)*diag,100)+gain-up(11*Q,10000):diag+gain;
    I D[8]={},C[8]={};
    for(int i=0;i<8;i++){
        I pm=0,pM=0,zm=0,zM=0;
        for(int j=0;j<8;j++){
            int v=M[i][j];
            if(!v)continue;
            I x=v>0?l[j]:u[j],y=v>0?u[j]:l[j];
            pm+=v*x;pM+=v*y;
            zm+=down(W(v)*x*x,Q);
            zM+=up(W(v)*y*y,Q);
        }
        pm=max(0LL,pm);pM=min(Q,pM);
        zm=max(zm,lowerProduct(pm,pm));zM=min(Q,zM);
        if(pm>pM || zm>zM)return 1;
        zM=max(zm+1,zM);
        I s=i==7?2*u[1]-Q-2*eLo:i==3||i==5||i==6?eHi:0;
        assert(s>=0);
        // Real arithmetic here only suggests arbitrary parameters L and x.
        double pc=max(1.e-6,(pm+pM)/(2.*Q)),zc=(zm+zM)/(2.*Q);
        I L=I(w*(1+log(pc))-Q*zc/(pc+double(s)/Q));
        auto row=[&](I z){
            double lo=max(1.e-6,double(pm)/Q),hi=max(lo,double(pM)/Q);
            for(int it=0;it<10;it++){
                double x=(lo+hi)*.5;
                if(w*(1+log(x))-L-z/(x+double(s)/Q)>0)hi=x;else lo=x;
            }
            I x=I((lo+hi)*.5*Q);
            assert(x>0);
            I lx=lowerLog(x),lf=s?lowerLog(x+s)+2:lx+2;
            auto tangent=[&](I p){
                return down(W(w)*p*(lx+Q)-W(w)*x*Q-W(z)*lf*Q-W(L)*p*Q,Q*Q)
                       -up(W(z)*(p-x),x+s);
            };
            return min(tangent(pm),tangent(pM));
        };
        I yl=row(zm),yu=row(zM),slope=down(W(yu-yl)*Q,zM-zm);
        ans+=yl-upperProduct(slope,zm);
        for(int j=0;j<8;j++){
            D[j]+=L*M[i][j];C[j]+=slope*M[i][j];
        }
    }
    D[1]+=lowerProduct(phi,lnN8);
    ans-=upperProduct(lowerProduct(phi,lnN8),l[1]);
    for(int j=0;j<8;j++){
        I x=l[j],y=u[j],d=D[j],c=C[j];
        auto val=[&](I t){return down(W(t)*(W(d)*Q+W(c)*t),Q*Q);};
        I m=min(val(x),val(y));
        if(c>0 && -W(d)*Q>=W(2)*c*x && -W(d)*Q<=W(2)*c*y)
            m=down(-W(d)*d,4*c);
        ans+=m;
    }
    return ans;
}
void check(Box b){
    if(!constrain(b))return;
    ++nodes;
    I val=bound(b);
    if(val>0)return;
    int j=1;I width=0;
    for(int i=1;i<8;i++){
        I d=(b.u[i]-b.l[i])*(i==1?8:i==7?5:4);
        if(d>width)width=d,j=i;
    }
    if(width<=8){
        printf("Fail at %lld\n",nodes);
        for(int i=1;i<8;i++)printf("[%.8f, %.8f] ",double(b.l[i])/Q,double(b.u[i])/Q);
        puts("");exit(1);
    }
    Box b1=b,b2=b;b1.u[j]=b2.l[j]=(b.l[j]+b.u[j])/2;
    if(j==3||j==7)swap(b1,b2);
    check(b1);check(b2);
}
int main(){
    constexpr int bits=50;
    for(I T=51;T<=50000;T++){
        I d=max({606*T-5000,610*T-7000,613*T-17500});
        I a=down(W(d-1000)*Q,1000*(T-14));
        I r=down(W(d)*Q,1000*T);
        I diff=r-upperProduct(a+1,a+1);
        assert(diff>=0);
        I lower=lowerProduct(lowerProduct(phi,a),lowerLog((T-14)*Q))+2*lowerProduct(diff,diff);
        if(lower<=lowerLog(T*Q)+2){printf("failed T=%lld\n",T);exit(1);}
    }
    for(int i=0;i<8;i++)for(int j=0;j<8;j++)
        M[i][j]=(i|j)==7?(__builtin_popcount(i&j)%2?-1:1):0;
    I cuts[]={25,27,29,31,33,35,40,50,64,85,125,160,220,300,400,550,750,1000,1500,2500,4500,8000,15000,30000,50000,100000,300000,1000000,0};
    I total=0;
    for(int idx=0;cuts[idx];idx++){
        I low=cuts[idx],high=cuts[idx+1];rangeStart=low;
        eLo=high?down(Q,high):0;eHi=up(Q,low);
        lnN=lowerLog(low*Q);lnN8=lowerLog(low*Q/8);
        upperLn=high?lowerLog(high*Q)+2:bits*(lowerLog(2*Q)+2);
        I A=Q/2+max(down(W(468459)*(Q+eLo),4000000),13*eLo/2);
        Box b{{Q,A,A,0,A,0,0,0},{Q,up(77*Q,100),Q,Q,Q,Q,Q,Q}};
        nodes=0;
        check(b);
        printf("[%lld,%lld] %lld nodes\n",low,high?high:1LL<<bits,nodes);
        total+=nodes;fflush(stdout);
    }
    printf("Verified independent band in %lld nodes\n",total);
    // Unbounded band. Replace log N by log(2^bits) before rounding,
    // using that the exact coefficient of log N is nonnegative.
    coupled=true;
    lnN=bits*lowerLog(2*Q);
    lnN8=(bits-3)*lowerLog(2*Q);
    phi=down(W(4000000)*Q,2468459);
    eLo=0;eHi=up(Q,1LL<<bits);
    I A=Q/2+down(W(468459)*Q,4000000);
    upperLn=lnN+2*bits;
    Box b{{Q,A,A,0,A,0,0,0},{Q,up(77*Q,100),Q,Q,Q,Q,Q,Q}};
    nodes=0;
    check(b);
    printf("Verified coupled band in %lld nodes\n",nodes);
}
