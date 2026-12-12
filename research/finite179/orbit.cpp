// Rebuild the seven-point table by intersection closure on complements.
// Use the entire permutation group on four-set systems, checking orbit sizes.
#include <bits/stdc++.h>
using namespace std;
using Mask=uint64_t;
using V=array<int,13>;
map<array<int,4>,vector<V>> minimal;
int bits[128],idx[128];
vector<int> co4;
vector<pair<int,int>> co3;
struct Family {
    int len=0, a[128];
    bool have[128]={};
    void append(int x) { if(!have[x]) { a[len++]=x; have[x]=true; } }
    void add(int x) { int n=len; append(x); for(int i=0;i<n;i++) append(x&a[i]); }
    void record(){
        int h[8][8]={};
        for(int i=0;i<len;i++) for(int j=0;j<len;j++) if(!(a[i]&a[j])) h[7-bits[a[i]]][7-bits[a[j]]]++;
        if(h[5][7]>13) return;
        V p={h[3][7],h[3][4],h[4][7],h[4][4],h[5][7],h[6][7],h[4][5],h[4][6],h[5][5],h[5][6],h[6][6],h[3][5],h[3][6]};
        auto &vs=minimal[{p[0],p[1],p[2],p[3]}];
        auto le=[](const V&x,const V&y){for(int i=4;i<13;i++) if(x[i]>y[i])return false; return true;};
        for(auto &q:vs) if(le(q,p))return;
        erase_if(vs,[&](const V&q){return le(p,q);});
        vs.push_back(p);
    }
};
int main(){
    for(int b=0;b<128;b++){
        bits[b]=popcount(unsigned(b));
        if(bits[b]==3){idx[b]=co4.size();co4.push_back(b);}
        if(bits[b]==4){
            co3.emplace_back(b,0);
            for(int c=0;c<b;c++)if(bits[c]==4 && (b|c)==127)co3.emplace_back(b,c);
        }
    }
    co3.emplace_back(0,0);
    assert(co4.size()==35 && co3.size()==106);
    vector<array<Mask,35>> perm;
    array<int,7> order={0,1,2,3,4,5,6};
    do{
        array<Mask,35> p;
        for(int i=0;i<35;i++){
            int b=0;
            for(int j=0;j<7;j++) if(co4[i]>>j&1)b|=1<<order[j];
            p[i]=Mask(1)<<idx[b];
        }
        perm.push_back(p);
    }while(next_permutation(order.begin(),order.end()));
    unordered_set<Mask> stage={0};
    long long choose=1;
    for(int d=0;d<=9;d++){
        unordered_set<Mask> next;
        long long total=0,count=0;
        while(!stage.empty()){
            Mask v=*stage.begin();
            int stab=0;
            for(auto &p:perm){
                Mask u=0;
                for(Mask t=v;t;t&=t-1)u|=p[countr_zero(t)];
                stab+=u==v;
                stage.erase(u);
            }
            assert(stab && 5040%stab==0);
            total+=5040/stab;
            count++;
            Family R;
            R.add(0);
            for(int i=0;i<35;i++) if(v>>i&1)R.add(co4[i]); else if(d<9)next.insert(v|(Mask(1)<<i));
            for(auto [b,c]:co3){Family S=R;S.add(b);S.add(c);S.record();}
        }
        assert(total==choose);
        cerr<<d<<" fours, "<<count<<" orbits covering "<<total<<" labelled systems\n";
        choose=choose*(35-d)/(d+1);
        stage.swap(next);
    }
    for(auto &[k,vs]:minimal)for(auto &p:vs){for(int x:p)cout<<x<<' ';cout<<'\n';}
}
