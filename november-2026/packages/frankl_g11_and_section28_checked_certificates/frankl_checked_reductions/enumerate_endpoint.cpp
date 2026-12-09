// Exact degree-constrained completion of the endpoint prefix orbits.
#include <algorithm>
#include <array>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
const vector<int> pairs={3,12,48,192};
vector<int> triples,allowed;
array<int,11> rem;
long long completions=0,actual=0;
int best=2049; vector<int> witness;
map<int,long long> histogram;
bool has(int T,int i){return (T>>i)&1;}
void complete(){
 completions++;
 vector<int> types={1,3,12,48,192};types.insert(types.end(),triples.begin(),triples.end());
 vector<int> gs(11,0);
 for(int i=0;i<11;i++)for(int j=0;j<13;j++)if(has(types[j],i))gs[i]|=1<<j;
 set<int> distinct(gs.begin(),gs.end());if(distinct.size()!=11)return;
 for(int G:gs){int below=0;for(int R:gs)if(R!=G&&(R&G)==R)below|=R;if(below==G)return;}
 actual++;
 // Direct closure of original generators, independent of the SAT dual closure.
 set<int> F={0};for(int G:gs){vector<int> old(F.begin(),F.end());for(int A:old)F.insert(A|G);}
 histogram[F.size()]++;
 if((int)F.size()<best){best=F.size();witness=types;}
}
void search();
void choose(int pivot,const vector<int>& c,int start,int need){
 if(need==0){search();return;}
 for(int k=start;k+need<=(int)c.size();k++){
  int T=c[k];bool ok=true;
  for(int i=0;i<11;i++)if(has(T,i)&&rem[i]==0)ok=false;
  if(!ok)continue;
  for(int i=0;i<11;i++)if(has(T,i))rem[i]--;
  triples.push_back(T);choose(pivot,c,k+1,need-1);triples.pop_back();
  for(int i=0;i<11;i++)if(has(T,i))rem[i]++;
 }
}
void search(){
 int p=-1;for(int i=0;i<11;i++)if(rem[i]){p=i;break;}
 if(p<0){if(triples.size()==8)complete();return;}
 if(triples.size()>=8)return;
 vector<int> c;
 for(int T:allowed){
  if(!has(T,p))continue;bool ok=true;
  for(int i=0;i<11;i++)if(has(T,i)&&rem[i]==0)ok=false;
  if(ok)c.push_back(T);
 }
 if((int)c.size()<rem[p])return;
 choose(p,c,0,rem[p]);
}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 for(int T=1;T<2048;T++)if(__builtin_popcount((unsigned)T)==3){bool ok=true;for(int P:pairs)if((T&P)==P)ok=false;if(ok)allowed.push_back(T);}
 ifstream in(argv[1]);int a,b,c,d,index=0;
 cout<<"{\"prefix_orbits\":[";
 while(in>>a>>b>>c>>d){
  if(index)cout<<",";
  triples={a,b,c,d};rem={1,2,2,2,2,2,2,2,3,3,3};
  for(int T:triples)for(int i=0;i<11;i++)if(has(T,i))rem[i]--;
  long long old=actual,oldc=completions;search();
  cout<<"{\"id\":"<<index++<<",\"completions\":"<<completions-oldc<<",\"actual\":"<<actual-old<<"}"<<flush;
 }
 cout<<"],\"completions\":"<<completions<<",\"actual\":"<<actual<<",\"minimum_members\":"<<best<<",\"witness_types\":[";
 for(int i=0;i<(int)witness.size();i++)cout<<(i?",":"")<<witness[i];
 cout<<"],\"histogram\":{";int j=0;for(auto [n,count]:histogram)cout<<(j++?",":"")<<"\""<<n<<"\":"<<count;cout<<"}}\n";
}
