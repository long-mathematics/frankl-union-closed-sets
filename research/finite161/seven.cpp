#include <array>
#include <vector>
#include <iostream>
#include <set>
#include <algorithm>
using namespace std;
int f[35],qty=0;
int row[128],cnt[7],sizes[128];
set<array<int,13>> records;
void emit(int d,int x,int y) {
    int len=d;
    if(x)row[len++]=x;
    if(y)row[len++]=y;
    bool has[128]={};
    for(int i=0;i<len;i++)has[row[i]]=true;
    for(int i=0;i<len;i++)
        for(int j=0;j<i;j++){
            int z=row[i]|row[j];
            if(z!=127&&!has[z]){has[z]=true;row[len++]=z;}
        }
    int s[8][8]={};
    for(int i=0;i<len;i++){
        int a=sizes[row[i]];
        s[a][7]++;
        for(int j=0;j<len;j++) if((row[i]|row[j])==127)s[a][sizes[row[j]]]++;
    }
    if(s[5][7]<=13) records.insert({s[3][7],s[3][4],s[4][7],s[4][4],s[5][7],s[6][7],s[4][5],s[4][6],s[5][5],s[5][6],s[6][6],s[3][5],s[3][6]});
}
void dfs(int start,int d) {
    if(d==0||is_sorted(cnt,cnt+7)){
        emit(d,0,0);
        for(int a=0;a<qty;a++){
            int x=127^f[a];emit(d,x,0);
            for(int b=0;b<a;b++) if(!(x&(127^f[b]))) emit(d,x,127^f[b]);
        }
    }
    if(d<9)for(int i=start;i<qty;i++){
        row[d]=f[i];
        for(int j=0;j<7;j++)cnt[j]+=f[i]>>j&1;
        dfs(i+1,d+1);
        for(int j=0;j<7;j++)cnt[j]-=f[i]>>j&1;
    }
}
int main(){
    for(int i=0;i<128;i++)if((sizes[i]=__builtin_popcount(i))==4)f[qty++]=i;
    dfs(0,0);
    for(auto v:records){
        for(int i=0;i<13;i++) cout<<(i?" ":"")<<v[i];
        cout<<"\n";
    }
}
