// Integer checker. Compile with assertions enabled and C++17 or later.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <sstream>
#include <string>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
using Mask = uint64_t;
using Vec = vector<int>;
Mask bit(int i) { assert(0<=i && i<64); return Mask(1)<<i; }
int size_of(Mask v) { return __builtin_popcountll(v); }
int first(Mask v) { assert(v); return __builtin_ctzll(v); }

struct Pair {
    int n, top;
    Mask generators, points[6]{}, lift[64]{};
    vector<Vec> prices;
    Pair(int a, int b, int n): n(n), top(a|b), generators(bit(0)|bit(a)|bit(b)|bit(top)) {
        assert(top==(1<<n)-1 && n<=6);
        for(int i=0;i<=top;i++) {
            lift[i]=bit(i)|bit(i|a)|bit(i|b)|bit(top);
            for(int j=0;j<n;j++) if(i>>j&1) points[j]|=bit(i);
        }
        ifstream src("prices.txt");
        assert(src);
        for(string line;getline(src,line);){
            istringstream ss(line);
            Vec w;
            for(int j;ss>>j;){ assert(0<=j && j<=100000); w.push_back(j); }
            assert(!w.empty() && *max_element(w.begin(),w.end())>0);
            if(int(w.size())==n) prices.push_back(w);
        }
    }
    int score(Mask h, const Vec& w) const {
        int s=0;
        for(int i=0;i<n;i++) s+=w[i]*(2*size_of(h&points[i])-size_of(h));
        return s;
    }
    // Try omitting or including the next trace. All unions with previously
    // present traces, and additions of either triple, are inserted immediately.
    bool check(Mask choices, Mask h, const Vec& w) const {
        choices &= ~h;
        if(!choices) return score(h,w)>=0;
        int x=first(choices);
        choices &= choices-1;
        if(!check(choices,h,w)) return false;
        Mask g=h|lift[x];
        for(Mask t=h;t;t&=t-1) g |= bit(first(t)|x);
        return check(choices,g,w);
    }
    void certify(const Vec& extra) const {
        Mask choices=bit(0);
        for(int x:extra) {
            assert(x>=0 && x<=top);
            for(Mask u=choices;u;u&=u-1) choices|=bit(x|first(u));
        }
        for(const auto& w:prices) if(check(choices,0,w)) return;
        for(int x:extra) cerr<<x<<" ";
        cerr<<"no certificate"<<endl;
        abort();
    }

    // All nonempty union-closed trace families stable under both triples.
    // In descending mask order a new union must already have been admitted.
    int mass(int x, Mask h) const {
        if(x<0) {
            if(!h) return 0;
            int s=size_of(h), impure=(h&1)?0:s, base=size_of(generators&h);
            int more=base;
            for(int y=0;y<=top;y++)
                more=max(more,size_of(h&(generators|lift[y])));
            if(n==4){
                assert(28*impure<=6*s+score(h,{93,93,72,72}));
                assert(7*more<=5*s+score(h,{5,5,5,5}));
                // A missing singleton in any global support permits common weights.
                for(int j=0;j<4;j++) if(!(h&bit(1<<j)))
                    assert(score(h,j<2?Vec{1,1,1,1}:Vec{1,1,0,0})>=0);
            } else {
                assert(n==5);
                assert(46*impure<=22*s+score(h,{135,135,204,135,135}));
                assert(2*base<=s+score(h,{1,1,3,1,1}));
                assert(28*more<=19*s+score(h,{16,16,45,16,16}));
            }
            return 1;
        }
        int count=mass(x-1,h);
        Mask g=h|bit(x);
        if(lift[x]&~g) return count;
        for(Mask t=h;t;t&=t-1) if(!(g&bit(x|first(t)))) return count;
        return count+mass(x-1,g);
    }
};

// Flow from negative-score rows to positive-score rows forced by them.
// An augmenting path moves integral units, one at a time.
struct Transfer {
    int n;
    Vec base, rows, available, cost;
    vector<Vec> dest, used;
    vector<int> seen;
    int stamp=0;
    static Vec closure(const Vec& a) {
        Vec v={0};
        for(int x:a) {
            int k=v.size();
            for(int j=0;j<k;j++) v.push_back(x|v[j]);
            sort(v.begin(),v.end());
            v.erase(unique(v.begin(),v.end()),v.end());
        }
        return v;
    }
    Transfer(int n,const Vec& edges,Vec extra): n(n),base(closure(edges)),
            available(1<<n),cost(1<<n),dest(1<<n),used(1<<n),seen(1<<n) {
        extra.insert(extra.end(),edges.begin(),edges.end());
        rows=closure(extra);
        assert(rows.back()==(1<<n)-1);
        for(int x:rows) for(int y:base) dest[x].push_back(x|y);
    }
    bool augment(int x) {
        for(int y:dest[x]) if(cost[y]>0 && seen[y]!=stamp) {
            seen[y]=stamp;
            if(int(used[y].size())<cost[y]) {used[y].push_back(x);return true;}
            for(int& z:used[y]) if(augment(z)){z=x;return true;}
        }
        return false;
    }
    bool test(const Vec& w){
        assert(int(w.size())==n && *min_element(w.begin(),w.end())>=0);
        assert(*max_element(w.begin(),w.end())>0 && *max_element(w.begin(),w.end())<=2000);
        int total=0;
        for(int x:rows) {
            int s=0;
            for(int j=0;j<n;j++) s+=w[j]*((x>>j&1)?1:-1);
            total+=s;
            cost[x]=s;
            used[x].clear();
        }
        if(total<0) return false;
        for(int x:rows) for(int j=0;j<-cost[x];j++){stamp++;if(!augment(x))return false;}
        // Directly audit the resulting allocation.
        for(int x:rows) available[x]=min(cost[x],0);
        for(int y:rows) {
            assert(int(used[y].size())<=max(cost[y],0));
            for(int x:used[y]){
                assert(find(dest[x].begin(),dest[x].end(),y)!=dest[x].end());
                available[x]++;
            }
        }
        for(int x:rows) assert(available[x]==0);
        return true;
    }
    bool simple(){
        for(int k:{1,2}) for(int m=1;m<1<<n;m++) if(size_of(m)==k) {
            Vec w(n);
            for(int i=0;i<n;i++)w[i]=m>>i&1;
            if(test(w))return true;
        }
        return false;
    }
};
int main(){
    Pair d(7,11,4),p(7,28,5),iso(7,56,6);
    int a=d.mass(15,0),b=p.mass(31,0);
    assert(a==2216 && b==808154);
    cout<<"All local mass inequalities passed for "<<a<<" D2 and "<<b<<" P2 fibres.\n";
    vector<Vec> large={{7,11,52},{7,28,112},{7,11,52,224},{7,28,112,448}};
    int counts[10]{}, hard=0;
    for(int family;cin>>family;){
        if(!family) break;
        assert(family==1 || family==2 || family==4 || family==5 || (family>=6 && family<=9));
        int length;
        cin>>length;assert(length>=0 && length<=6);
        Vec t(length);
        for(auto &x:t){cin>>x;assert(cin && x>=0 && x<(1<<(family==4 || family==5 ? family+3 : max(6,family))));}
        counts[family]++;
        if(family==1) p.certify(t);
        else if(family==2) iso.certify(t);
        else if(family==4 || family==5){
            Vec w(family+3);
            for(auto &x:w){cin>>x;assert(cin);}
            Transfer tr(family+3, family==4 ? Vec{7,11,112} : Vec{7,28,224},t);
            assert(tr.test(w));
        } else {
            Transfer tr(family,large[family-6],t);
            if(!tr.simple()){
                assert(family==8);
                vector<Vec> weights={{230,202,46,298,34,278,57,3},{314,1552,198,192,28,1035,876,125},
                  {19,16,20,2,14,23,4,12},{59,33,8,0,18,36,0,16},{46,56,8,6,32,44,19,9},
                  {35,81,2,32,50,52,0,32},{275,428,271,307,0,296,117,72},{108,66,60,128,77,93,155,91}};
                bool ok=false;
                for(const auto& w:weights) if(tr.test(w)){ok=true;break;}
                assert(ok);
                hard++;
            }
        }
    }
    assert(cin && counts[1]==6472 && counts[2]==428);
    assert(counts[4]==1771 && counts[5]==77);
    assert(counts[6]==4 && counts[7]==7 && counts[8]==15641 && counts[9]==4549);
    cout<<"Mixed components: "<<counts[4]+counts[5]<<" transfers passed.\n";
    cout<<"P2 trace systems certified: "<<counts[1]<<". Isolated pairs: "<<counts[2]<<".\n";
    for(int i=6;i<=9;i++)cout<<"Connected systems on "<<i<<" points: "<<counts[i]<<".\n";
    cout<<"Weighted transfers beyond singletons or pairs: "<<hard<<".\n";
    Transfer three(9,{7,56,448},{72,144,65,258,36});
    assert(three.test({5,9,30,6,28,10,44,26,26}));
    cout<<"Three isolated triples: weighted transfer passed.\n";
}
