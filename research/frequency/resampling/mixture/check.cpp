// Integer replay for the two experiments in proof.md.
// The entropy comparison, signal and trial-point strategy build on Mira-Cult.
// All bounds use integer arithmetic. Floating point only suggests trial priors.
#include <algorithm>
#include <array>
#include <bit>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <limits>
#include <numeric>
#include <vector>

namespace {
using Z = std::int64_t;
using Big = __int128_t;
using std::array;
using std::vector;
using std::min;
using std::max;
constexpr Z S = Z(1) << 45, U = Z(1) << 40, G = 100000000;

// For either experiment kappa = A/(4 B), beta = B/A.
struct Stage { Z A,B; };
constexpr Stage first{382,125}, second{17,5};
#ifdef PREDICTABLE_CERTIFICATE
#define ANCHOR_CERTIFICATE
#endif
#ifdef ANCHOR_CERTIFICATE
#define GRAM_CERTIFICATE
#ifdef PREDICTABLE_CERTIFICATE
constexpr Z qnum = 59819600, eps = 3300, anchor_num = 35;
#else
constexpr Z qnum = 59823200, eps = 2000, anchor_num = 26;
#endif
constexpr Z mix_num = 16, mix_den = 1000;
#elif defined(ORDERED_CERTIFICATE)
#define GRAM_CERTIFICATE
constexpr Z qnum = 59831950, eps = 25;
constexpr Z mix_num = 23, mix_den = 1000;
#else
constexpr Z mix_num = 11, mix_den = 500;
#ifdef GRAM_CERTIFICATE
constexpr Z qnum = 59832370, eps = 25;  // denominator G
#else
constexpr Z qnum = 59834000, eps = 500;  // denominator G
#endif
#endif
void insist(bool ok, const char* message) {
    if (!ok) {
        std::cerr << "FAIL " << message << '\n';
        std::exit(1);
    }
}
Z input(Z least, Z most) {
    Z a = 0;
    insist(bool(std::cin >> a) && least <= a && a <= most, "input out of range");
    return a;
}
Z narrow(Big a) {
    insist(-(Big(1)<<61) <= a && a <= (Big(1)<<61), "arithmetic range");
    return Z(a);
}
Z down(Big a, Big d) {
    insist(d>0, "positive denominator");
    return narrow(a/d - (a%d < 0));
}
Z up(Big a, Big d) { return -down(-a,d); }
struct I { Z l=0, u=0; };  // endpoints in units of 1/S
I pt(Z a) { return {a,a}; }
I rat(Z a,Z b) { return {down(Big(a)*S,b),up(Big(a)*S,b)}; }
const I one=pt(S), q=rat(qnum,G), mix=rat(mix_num,mix_den);
I twice(Stage s) { return rat(s.A,2*s.B); }
I kappa(Stage s) { return rat(s.A,4*s.B); }
I operator+(I x,I y) { return {narrow(Big(x.l)+y.l),narrow(Big(x.u)+y.u)}; }
I operator-(I x,I y) { return {narrow(Big(x.l)-y.u),narrow(Big(x.u)-y.l)}; }
I operator*(I x,I y) {
    Big a=Big(x.l)*y.l, b=Big(x.l)*y.u, c=Big(x.u)*y.l, d=Big(x.u)*y.u;
    return {narrow(min({a,b,c,d}) >> 45),narrow(-((-max({a,b,c,d})) >> 45))};
}
I operator*(Z n,I x) {
    insist(n>=0, "multiplier");
    return {narrow(Big(x.l)*n),narrow(Big(x.u)*n)};
}
I operator/(I x,Z n) { return {down(x.l,n),up(x.u,n)}; }
const I target=one+kappa(first)+mix*(one+kappa(second))+rat(eps,G);
// log(1+j/4096), with a positive remainder below one unit.
// 2*v^41 / (41*(1-v^2)) < 2^-45 for 0 <= v <= 1/3.
array<I,4097> logs;
void make_logs() {
    for (int j=0;j<=4096;j++) {
        I v=rat(j,8192+j), term=v, sum{};
        for (int i=1;i<40;i+=2) {
            sum=sum+term/i;
            term=term*v*v;
        }
        logs[j]=2*sum+I{0,1};
    }
}
// Normalize to [1,2). The residual 2*atanh(v) has v <= 1/8192.
// In units of 2^-45 the discarded terms sum to less than 44.
I log_at(Z a,int bits=45) {
    insist(a>0,"log domain");
    using Uns = std::uint64_t;
    int b=std::bit_width(Uns(a))-1, e=b-bits;
    Uns x=Uns(a)<<(62-b), y=(x>>50)<<50;
    Z h=Z((Big(2)*S*(x-y))/(x+y));  // x+y < 2^64
    I z=logs[(y>>50)-4096]+I{h,h+45};
    return e>=0 ? z+e*logs[4096] : z-(-e)*logs[4096];
}
I ln(I x) { return {log_at(x.l).l,log_at(x.u).u}; }
I root(I x) {
    insist(x.u>=0,"negative radicand");
    auto isqrt=[](Big a) {
        Z lo=0, hi=Z(1)<<54;
        insist(Big(hi)*hi>a,"root range");
        while (hi-lo>1) {
            Z mid=(lo+hi)/2;
            (Big(mid)*mid<=a ? lo : hi)=mid;
        }
        return lo;
    };
    return {isqrt(Big(max(Z(0),x.l))*S),isqrt(Big(x.u)*S)+1};
}
I h(I x) {
    if (x.u==0 || x.l==S) return {};
    return I{}-x*ln(x)-(one-x)*ln(one-x);
}

using Grid = vector<Z>;
Grid read_grid() {
    Grid g(input(2,1000));
    for (auto& x:g) x=input(0,G);
    insist(g.front()==0 && g.back()==G,"grid endpoints");
    for (size_t i=1;i<g.size();i++) insist(g[i]>g[i-1],"grid order");
    return g;
}
Grid knots(const Grid& g) {
    Grid idx{0};
    for (Z n=input(0,g.size()-2);n>0;n--) idx.push_back(input(idx.back()+1,g.size()-2));
    idx.push_back(g.size()-1);
    return idx;
}
I coefficient(bool nonnegative=false) {
    return rat(input(nonnegative ? 0 : -10000000000000LL,10000000000000LL),10000000000LL);
}
using Table = vector<I>;
Table linear(const Grid& g,const Grid& idx,bool nonnegative=false) {
    Table f(g.size());
    for (size_t i=1;i+1<idx.size();i++) f[idx[i]]=coefficient(nonnegative);
    for (size_t i=1;i<idx.size();i++) {
        Z a=idx[i-1],b=idx[i];
        for (Z j=a+1;j<b;j++)
            f[j]=f[a]+rat(g[j]-g[a],g[b]-g[a])*(f[b]-f[a]);
    }
    return f;
}
struct Basis {
    I x,y,u,v;
    I base(const array<I,6>& c) const {
        return c[0]+c[1]*(x+y)+c[2]*x*y+c[3]*(u+v)+c[4]*(x*v+y*u)+c[5]*u*v;
    }
};
struct Mesh {
    Grid g=read_grid();
    Table x,H;
    Mesh() {
        for (Z a:g) {
            x.push_back(rat(a,G));
            H.push_back(h(x.back()));
        }
    }
    Basis at(int i,int j) const { return {x[i],x[j],H[i],H[j]}; }
    int n() const { return int(g.size()); }
};
#ifdef ORDERED_CERTIFICATE
#include "ordered/bands.hpp"
#endif
array<I,6> base_weights() {
    array<I,6> c;
    for (I& a:c) a=coefficient();
    insist(c[5].u<=0,"concavity in average entropy");
    return c;
}
void report(bool ok,const char* label,Z range,int i,int j,Z margin) {
    if (!ok) {
        std::cerr << "range " << range << ", indices " << i << " and " << j
                  << ", margin in units of 2^-45 = " << margin << '\n';
        insist(false,label);
    }
}

Z trial(double p,Z scale) {
    insist(std::isfinite(p) && 0<=p && p<=1,"trial probability");
    return std::clamp(Z(p*scale),Z(1),scale-1);
}

#ifdef ANCHOR_CERTIFICATE
#include "anchor/anchor.hpp"
#endif

// The following bisections just propose a constant prior in each rectangle.
// The trial masses and all ensuing comparisons are checked separately.
template<class D> double search(D derivative) {
    double a=1e-13,b=1-a;
    for (int j=0;j<45;j++) {
        double x=(a+b)*.5;
        (derivative(x)>0 ? a : b)=x;
    }
    return (a+b)*.5;
}
struct Prior { I l1,l2,l3,gain; };
Prior suggest(Stage stage,double x,double y,Z lam) {
    using std::sqrt;
    double a=x*(1-y),b=y*(1-x),u=(a+b)/(1-x*y),v=a/(a+b);
    double w=double(lam)/G/(double(stage.A)/(2*stage.B));
    auto C=[](double s) {
        double a=1-s*s,b=1-s*(1-s),c=s*(2-s);
        return (a*sqrt(a)+2*b*sqrt(b)+c*sqrt(c))/3;
    };
    auto ratio=[w](double t,double c) {
        double a=1-t*t,b=t*c,p=a*sqrt(a)+b*b*b;
        return 3*w*t/(p*sqrt(max(1.e-26,-2*std::log(p))));
    };
    double t0=u,s0=v;
    for (int round=0;round<3;round++) {
        double c=C(s0);
        t0=search([=](double t) {
            return u-t+t*(1-t)*ratio(t,c)*(sqrt(1-t*t)-t*c*c*c);
        });
        s0=search([=](double s) {
            double d=(1-s)*sqrt(s*(2-s))+(2*s-1)*sqrt(1-s*(1-s))-s*sqrt(1-s*s);
            double r=C(s);
            return u*(v-s)-s*(1-s)*ratio(t0,r)*t0*t0*r*r*d;
        });
    }
    I t=pt(trial(t0,S)),s=pt(trial(s0,S)),l=rat(lam,G);
    auto p32=[](I a){return a*root(a);};
    I d=(p32(one-s*s)+2*p32(one-s*(one-s))+p32(one-(one-s)*(one-s)))/3;
    I r=t*d, rad=I{}-2*ln(p32(one-t*t)+r*r*r);
    I f=pt(root(rad).l);
    return {ln(t)+ln(s),ln(t)+ln(one-s),ln(one-t),l*(f-l)};
}

// C(x,y) = c(x) + c(y) + v(x)v(y). All knots include the endpoints.
struct Comparison {
    Table c,v;
    explicit Comparison(int n) : c(n),v(n) {
        for (I& x:c) x=coefficient();
        for (I& x:v) x=coefficient();
    }
    I at(int i,int j) const { return c[i]+c[j]+v[i]*v[j]; }
};

I small_score(Stage stage,const Prior& a,Basis w) {
    auto [x,y,hx,hy]=w;
    I g=x*y,hg{};
    if (g.u!=0 && g.l<S) hg=I{}-g*(ln(x)+ln(y))-(one-g)*ln(one-g);
    I z=x*(one-y)*a.l1+(one-x)*y*a.l2+(one-x)*(one-y)*a.l3;
    return twice(stage)*(hx+hy+z)+(rat(3,4)-kappa(stage))*hg+(one-g)*a.gain;
}
#ifdef PREDICTABLE_CERTIFICATE
// Bound the correction psi from golden/tail.md by nine times the
// piecewise-linear auxiliary function. Check both sides at each break.
void predictable_loss(const Mesh& m,const Table& s) {
    insist((15*ln(rat(200,199))).u<=rat(76,1000).l,"tangent intercept");
    insist((15*ln(rat(199,1))).u<=(80*one).l,"tangent slope");
    for (int i=0;i+1<m.n();++i) {
        Z l=m.g[i],r=m.g[i+1];
        for (Z x:{l,r,Z(99000000),Z(99980000)}) {
            if (x<l || x>r) continue;
            I value=9*(s[i]+rat(x-l,r-l)*(s[i+1]-s[i]));
            if (x<=99000000)
                insist(value.l>=(rat(846,1000)*rat(x,G)).u,"low forecast loss");
            if (x>=99000000 && x<=99980000)
                insist(value.l>=(rat(76,1000)+80*rat(G-x,G)).u,"high forecast loss");
        }
    }
}
#endif
void low_entropy() {
    Mesh m;
    I low_target=target;
#ifdef ORDERED_CERTIFICATE
    low_target=low_target+all_charges();
#endif
    Table s;
    insist(input(0,1000)==m.n(),"sigma length");
    for (int i=0;i<m.n();i++) {
        s.push_back(rat(input(0,G),G));
        insist(10*s.back().u<=(9*m.H[i]+m.x[i]).l,"sigma envelope");
    }
#ifdef PREDICTABLE_CERTIFICATE
    predictable_loss(m,s);
#endif
#ifdef ANCHOR_CERTIFICATE
    const I start=rat(1,8000);
#else
    const I start=rat(1,4000);
#endif
    const I stop=rat(366,1000),cap=kappa(first)+rat(3,4);
    insist((9*stop+q).u<=10*rat(39,100).l,"mean sigma range");
    auto idx=knots(m.g);
    vector<double> mid;
    auto angle=[](Z a){return std::asin(std::sqrt(double(a)/G));};
    for (int i=1;i<m.n();i++) {
        double t=std::sin(.5*(angle(m.g[i-1])+angle(m.g[i])));
        mid.push_back(t*t);
    }
    Grid ends{0};
#ifdef ANCHOR_CERTIFICATE
    const Anchor anchor(m);
#endif
    Z n=input(1,1000), checks=0, slack=S;
    for (int p=0;p<n;p++) {
        Z left=input(ends.back(),ends.back()), right=input(left+1,G),lam=input(0,G);
        ends.push_back(right);
        I limit=cap;
#ifdef ANCHOR_CERTIFICATE
        bool active=left>=18000000;
        low_target=anchor_target;
        if (active) limit=limit+3*anchor_weight/2;
        else {
#ifdef PREDICTABLE_CERTIFICATE
            if (right<=1500000) low_target=low_target-rat(2846,1000)*q*anchor_weight;
            else
#endif
                low_target=low_target-rat(2618,1000)*q*anchor_weight;
        }
#endif
        auto c=base_weights();
        I a=coefficient(),b=coefficient(),d=coefficient(),f=coefficient();
        auto v=linear(m.g,idx);
        Comparison aux(m.n());
        insist(f.u<=0,"concavity in sigma");
        auto plane=[&](Basis w,I r,I t) {
            auto [x,y,hx,hy]=w;
            return w.base(c)+a*(r+t)+b*(r*y+t*x)+d*(r*hy+t*hx)+f*r*t;
        };
        for (I e:{start,stop}) for (I r:{rat(left,G),rat(right,G)}) {
            I gap=plane({q,q,e,e},r,r)-low_target*e;
#ifdef PREDICTABLE_CERTIFICATE
            if (right<=1500000) gap=gap-9*anchor_weight*r*e;
#endif
            report(gap.l>=0,"low mean",left,0,0,gap.l);
        }
        for (int i=0;i<m.n();i++) {
            I t=c[3]+c[4]*m.x[i]+c[5]*m.H[i]+d*s[i];
            insist(t.u<=limit.l,"low curvature");
        }
        for (int i=0;i+1<m.n();i++) for (int j=0;j<=i;j++) {
            Prior a0=suggest(first,mid[i],mid[j],lam);
            Prior a1=suggest(second,mid[i],mid[j],lam);
            for (int r:{i,i+1}) for (int t:{j,j+1}) {
                Basis w=m.at(r,t);
                I z=aux.at(r,t);
                I lhs=small_score(first,a0,w)+mix*z;
#ifdef ANCHOR_CERTIFICATE
                if (active) lhs=lhs+anchor.at(i,j,r,t);
#endif
                I rhs=plane(w,s[r],s[t])+v[r]*(w.y-q)+v[t]*(w.x-q);
                Z g0=lhs.l-rhs.u, g1=small_score(second,a1,w).l-z.u;
                report(g0>=0,"low corner 0",left,i,j,g0);
                report(g1>=0,"low corner 1",left,i,j,g1);
                slack=min({slack,g0,g1});
                ++checks;
            }
        }
    }
    insist(ends.back()>=39000000,"low coverage");
    std::cout<<"Low entropy: "<<n<<" planes, "<<checks<<" corners per experiment, minimum gap "
             <<slack<<"/2^45"<<std::endl;
}

struct Cell {
    array<Z,4> z;
    Z cut,amp,feature;
    Grid price;
};
Cell read_cell() {
    Cell x;
    for (Z& a:x.z) a=input(1,2*U);
    x.cut=input(0,U-1);
    x.amp=input(0,1024);
    x.feature=input(-100,100);
    insist(x.amp==0 || x.cut>0,"signal denominator");
    return x;
}
// The all-omitting term, the empty pattern, and four one-point patterns.
// All six are rounded upwards in units 2^-40, before the feature correction.
using Six = array<Z,6>;
Six majorants(const Cell& a,const Cell& b) {
    Z d=a.amp*b.amp;
    auto combine=[d](Z x,Z y,Big num,Big den) {
        Big v=Big(x)*y;
        Z flat=up(v,U);
        if (d==0) return flat;
        return up(Big(1048576-d)*flat+Big(d)*up(v*num,den),1048576);
    };
    auto mixed=[&](const Cell& u,const Cell& v) {
        return combine(u.z[1]+u.z[2],v.z[3],max(Z(0),u.cut-v.cut),Big(u.cut)*(U-v.cut));
    };
    Six c{};
    c[0]=up(Big(a.z[0])*b.z[0],U);
    c[1]=narrow(Big(combine(a.z[3],b.z[3],1,U-min(a.cut,b.cut)))+mixed(a,b)+mixed(b,a));
    for (int i=0;i<4;i++) c[2+i]=combine(a.z[1+i/2],b.z[1+i%2],1,max(a.cut,b.cut));
    for (Z v:c) insist(v>0,"strictly positive majorants");
    return c;
}

Z entropy_floor(Z a) {
    if (a==0 || a==U) return 0;
    return down(-Big(a)*log_at(a,40).u-Big(U-a)*log_at(U-a,40).u,U);
}
using Prior4 = array<double,4>;
struct Test {
    Z A,B;
    Six mass;
    Six log_upper;
    Z limit,add;
    int depth=0;
    Z nodes=0;
    Test(Stage s,const Cell& a,const Cell& b) : A(s.A), B(s.B), mass(majorants(a,b)) {
        Z best=std::numeric_limits<Z>::max();
        for (size_t i=0;i<a.price.size();i++) best=min(best,a.price[i]+b.price[i]);
        limit=narrow(Big(2*B)*best);
        add=rat(A*a.feature*b.feature,10000).u;
        for (int i=0;i<6;i++) log_upper[i]=A*log_at(mass[i],40).u;
    }
    // Iterate a stationarity equation only to find a useful trial vector.
    // The interval test below applies to any positive rational vector.
    Prior4 guess(Prior4 p,Z odds,int n) const {
        for (int j=0;j<n;j++) {
            for (int i=0;i<4;i++) {
                double r=(double(odds)/U+p[i])/max(1.-p[i],1.e-15);
                p[i]=mass[2+i]*std::pow(r,double(B)/A);
            }
            double total=std::accumulate(p.begin(),p.end(),double(mass[1]));
            for (double& a:p) a/=total;
        }
        return p;
    }
    bool box(Z l,Z r,Z h0,Z h1,Prior4 p,int n=0) {
        depth=max(depth,n);
        ++nodes;
        Z t=(l+r)/2;
        Z odds=down(Big(t)*U,U-t);
        insist(odds>0 && odds<=(Z(1)<<61),"odds range");
        p=guess(p,odds,n<4 ? 4 : n<10 ? 7 : n<14 ? 12 : 28);
        Z available=U, sa=log_upper[0]-4*B*log_at(odds,40).l, sb=add;
        Z largest=std::numeric_limits<Z>::min();
        for (int i=0;i<4;i++) {
            Z v=min(available-(4-i),trial(1.e-9+(1.-8.e-9)*p[i],U));
            insist(v>0 && v<U,"positive prior");
            available-=v;
            I den=log_at(U-v,40);
            Z val=log_at(odds+v,40).u;
            sa+=B*val;
            sb+=B*den.u;
            Z score=log_upper[2+i]-A*log_at(v,40).l+B*(val-den.l);
            largest=max(largest,score);
        }
        insist(available>0,"positive prior remainder");
        sb+=max(largest,log_upper[1]-A*log_at(available,40).l);
        auto holds=[&](Z x,Z entropy) {
            return Big(x)*sa+Big(U-x)*sb<=Big(U)*(limit+(4*B-A)*entropy);
        };
        if (holds(l,h0) && holds(r,h1)) return true;
        if (n==20) {
            std::cerr<<"failed interval "<<l<<' '<<r<<" / 2^40, limit "<<limit<<'\n';
            return false;
        }
        Z hm=entropy_floor(t);
        return box(l,t,h0,hm,p,n+1) && box(t,r,hm,h1,p,n+1);
    }
    bool pass() { return box(0,U,0,0,{.15,.15,.15,.15}); }
};

#ifdef GRAM_CERTIFICATE
// For higher entropies only, see gram/README.md. The entries on the grid
// extend linearly. Each list therefore gives a separately affine kernel.
struct Gram {
    Table c;
    vector<Table> correction,transfer;
    explicit Gram(int n) : c(n) {
        for (I& x:c) x=coefficient();
        for (auto* group:{&correction,&transfer}) {
            Z count=input(0,128);
            group->resize(count,Table(n));
            for (auto& f:*group) for (I& x:f) x=coefficient();
        }
    }
    static I dot(const vector<Table>& group,int i,int j) {
        I z{};
        for (const auto& f:group) z=z+f[i]*f[j];
        return z;
    }
    I at(int i,int j) const { return c[i]+c[j]+dot(transfer,i,j); }
    I bonus(int i,int j) const { return dot(correction,i,j); }
};
#else
using Gram = Comparison;
#endif

struct Plane {
    array<I,6> c;
    Table w,v,cost;
    Gram aux;
#ifdef ANCHOR_CERTIFICATE
    Anchor anchor;
#endif
#ifdef ORDERED_CERTIFICATE
    Adjustment adj;
#endif
    Plane(const Mesh& m,Z low,Z high) : aux(m.n())
#ifdef ANCHOR_CERTIFICATE
        , anchor(m)
#endif
#ifdef ORDERED_CERTIFICATE
        , adj(m,low,high)
#endif
    {
        I l=rat(low,1000), r=rat(high,1000);
        auto idx=knots(m.g);
        c=base_weights();
        w=linear(m.g,idx);
        Table pos=linear(m.g,idx,true),neg=linear(m.g,idx,true);
        for (int j=0;j<m.n();j++) {
            v.push_back(pos[j]-neg[j]);
            cost.push_back(l*pos[j]-r*neg[j]);
            I t=c[3]+c[4]*m.x[j]+c[5]*m.H[j]+v[j];
            I limit=twice(first);
#ifdef ANCHOR_CERTIFICATE
            limit=limit+3*anchor_weight/2;
#endif
            insist(t.u<=limit.l,"high curvature");
        }
        for (I e:{l,r}) {
            I delta=Basis{q,q,e,e}.base(c)-target*e;
#ifdef ANCHOR_CERTIFICATE
            delta=delta-2*anchor_weight*e;
#endif
#ifdef ORDERED_CERTIFICATE
            delta=delta-adj.charge*e-adj.cost;
#endif
            report(delta.l>=0,"high mean",l.l,0,0,delta.l);
        }
    }
    I value(Basis z,int i,int j) const {
        auto [x,y,hx,hy]=z;
        I plane=z.base(c)+w[i]*(y-q)+w[j]*(x-q)+v[i]*hy+v[j]*hx-cost[i]-cost[j];
#ifdef ORDERED_CERTIFICATE
        plane=plane-adj.bonus[i]-adj.bonus[j];
#endif
        return plane;
    }
};

// For the second experiment g=xy + rho b(x)b(y)/(a(1-a)).
// The extra kink a is a grid point. All label masses are separately affine.
constexpr Z pivot=62000000;
I amplitude(Z x) { return x<=pivot ? rat(x,G)*rat(G-pivot,G) : rat(G-x,G)*rat(pivot,G); }
I large_score(Stage stage,Basis w,I increment,const array<I,4>& logz) {
    auto [x,y,hx,hy]=w;
    array<I,4> pi{x*y+increment, x*(one-y)-increment,
                  (one-x)*y-increment,(one-x)*(one-y)+increment};
    I score{};
    for (int j=0;j<4;j++) {
        // The exact probability is in [0,1]. At an endpoint we may
        // lower-bound the entropy term by zero, even if the enclosure
        // touches that endpoint because of rounding.
        I p{max(Z(0),pi[j].l),min(S,pi[j].u)};
        insist(p.l<=p.u,"label probability");
        score=score+p*logz[j];
        if (p.l>0 && p.u<S) score=score-p*ln(p);
    }
    return twice(stage)*score;
}
void verify(const Mesh& m,const vector<Plane>& planes,Z start,Z end,Z rho,bool correlated) {
    Stage stage=correlated ? second : first;
    I rate=rat(rho*G, pivot*(G-pivot));
    vector<Cell> cells;
    for (int i=0;i+1<m.n();i++) for (int j=0;j<=i;j++) {
        Cell a=read_cell();
        array<I,4> logz{};
        for (int b=0;b<4;b++) logz[b]=log_at(a.z[b],40);
        a.price.assign(planes.size(),std::numeric_limits<Z>::max());
        for (int u:{i,i+1}) for (int v:{j,j+1}) {
            Basis z=m.at(u,v);
            I inc=correlated ? rate*amplitude(m.g[u])*amplitude(m.g[v]) : I{};
            I val=large_score(stage,z,inc,logz);
            for (size_t b=0;b<planes.size();b++) {
                I c=planes[b].aux.at(u,v);
                I gap=correlated ? val-c : val+mix*c-planes[b].value(z,u,v);
#ifdef ANCHOR_CERTIFICATE
                if (!correlated) gap=gap+planes[b].anchor.at(i,j,u,v);
#endif
#ifdef GRAM_CERTIFICATE
                if (!correlated) gap=gap-planes[b].aux.bonus(u,v);
#endif
                a.price[b]=min(a.price[b],gap.l);
            }
        }
        cells.push_back(a);
    }
    Z pairs=0,nodes=0;
    int depth=0,n=int(cells.size());
    #ifdef _OPENMP
    #pragma omp parallel for schedule(dynamic) reduction(+:pairs,nodes) reduction(max:depth)
    #endif
    for (int i=0;i<n;i++) for (int j=0;j<=i;j++) {
        Test test(stage,cells[i],cells[j]);
        report(test.pass(),"pair norm",start,i,j,test.limit);
        ++pairs;
        nodes+=test.nodes;
        depth=max(depth,test.depth);
    }
    insist(pairs==Z(n)*(n+1)/2,"pair coverage");
    std::cout<<"Experiment "<<int(correlated)<<", entropy "<<start<<".."<<end<<" / 1000: "<<planes.size()
             <<" planes, "<<n<<" cells, "<<pairs<<" pairs, "<<nodes
             <<" interval tests, max depth "<<depth<<std::endl;
}
Z block(Z start) {
    Mesh m;
    Z rho=input(0,G);
    insist(std::binary_search(m.g.begin(),m.g.end(),pivot),"pivot");
    vector<Plane> planes;
    Z end=start;
    for (Z n=input(1,1000);n>0;n--) {
        Z a=input(end,end);
        end=input(a+1,1000);
        planes.emplace_back(m,a,end);
    }
    verify(m,planes,start,end,rho,false);
    verify(m,planes,start,end,rho,true);
    return end;
}
} // namespace

int main() {
    for (Stage s:{first,second}) insist(3*s.B<=s.A && s.A<=4*s.B,"kappa range");
    make_logs();
    low_entropy();
    Z last=366;
    for (Z n=input(1,1000);n>0;n--) last=block(last);
    insist(h(q).u<=rat(last,1000).l,"entropy coverage");
    std::cin>>std::ws;
    insist(std::cin.eof(),"trailing input");
#ifdef ANCHOR_CERTIFICATE
    std::cout<<"Fixed-parent weight "<<anchor_num<<"/1000, low cutoff 1/8000"<<'\n';
#endif
    std::cout<<"PASS  q = "<<qnum<<"/"<<G<<", kappa = "<<first.A<<"/"<<4*first.B
             <<" and "<<second.A<<"/"<<4*second.B<<", mixing weight = "<<mix_num<<"/"<<mix_den
             <<", epsilon = "<<eps<<"/"<<G<<'\n';
}
