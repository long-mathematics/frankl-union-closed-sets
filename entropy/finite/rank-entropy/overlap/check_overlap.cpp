// Exact local enumeration for overlap.md. Requires C++17.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <cstdio>
#ifdef NDEBUG
#error Compile with assertions enabled.
#endif
using Bits = std::uint64_t;
constexpr Bits bit(int i) { return Bits(1) << i; }
int size(int i) { int n=0; for (;i;i&=i-1) ++n; return n; }
struct Check {
    const int S=7;
    int k,T,U,a,b,z,ell,s,L;
    int delta[32], chosen[32];
    Bits small=0, fixed[32], cubes[2][4]={};
    int count=0, minD=10000, minG=10000, base=10000, impure=10000;
    int minima[2][2]={{10000,10000},{10000,10000}};
    Check(int overlap): k(overlap), T(k==1?25:11), U(S|T),
        a(k==1?41:31), b(k==1?25:24), z(k==1?69:54),
        ell(k==1?6:7), s(k==1?5:3), L(k==1?72:28) {
        assert(size(S&T)==k && size(U)==6-k);
        for (int x=0;x<=U;++x) {
            delta[x]=a*size(x&S&T)+b*size(x&~(S&T))-z;
            if (size(x)==1 || size(x)==2) small |= bit(x);
            fixed[x]=(bit(x|S)|bit(x|T)) & ~bit(x);
        }
        for (int i=0;i<2;++i) {
            int A=i?T:S, j=0;
            for (int y=0;y<=U;++y) if (!(y&A)) {
                for (int x=0;x<=U;++x) if ((x&~A)==y) cubes[i][j]|=bit(x);
                ++j;
            }
            assert(j==(1<<(3-k)));
        }
    }
    void visit(int limit,Bits family,int w,int D) {
        ++count;
        int g=s*D+L*(w-ell);
        minD=std::min(minD,D);
        minG=std::min(minG,g);
        if (!(family&1)) impure=std::min(impure,D);
        if ((family&bit(S)) && (family&bit(T)) && !(family&small))
            base=std::min(base,D);
        int types=0;
        for (int i=0;i<2;++i)
            for (Bits C:cubes[i]) if (C && (family&C)==C) { ++types; break; }
        if (types) {
            int& m=minima[types-1][!(family&1)];
            m=std::min(m,g);
        }
        // Choose the next included mask. Larger unchosen masks stay absent.
        for (int x=limit-1;x>=0;--x) {
            if (fixed[x]&~family) continue;
            int j=0;
            while (j<w && (family&bit(x|chosen[j]))) ++j;
            if (j<w) continue;
            chosen[w]=x;
            visit(x,family|bit(x),w+1,D+delta[x]);
        }
    }
    void run() {
        chosen[0]=U;
        visit(U,bit(U),1,delta[U]);
        int W=k*a+(6-2*k)*b;
        int G=std::min({minima[1][0],minima[1][1],
                        minima[0][1]+std::min(minima[0][0],minima[0][1])});
        std::printf("k=%d  families=%d  min D,g=%d,%d  base=%d  impure=%d  "
                    "one=%d,%d  both=%d,%d  G=%d\n",k,count,minD,minG,
                    base,impure,minima[0][0],minima[0][1],
                    minima[1][0],minima[1][1],G);
        assert(minD>=0 && minG>=0);
        assert(count==(k==1?808154:2216));
        assert(base==(k==1?47:66) && impure==(k==1?69:50));
        assert(minima[0][0]==(k==1?432:84) && minima[0][1]==(k==1?1067:340));
        assert(minima[1][0]==(k==1?1224:289) && minima[1][1]==(k==1?1497:423));
        assert(G==(k==1?1224:289));
        int c=s*W+L;
        int d=(k==1?1:2);
        int A=c-2*s*z, B=2*L*ell, C=2*(G+s*base)+c-B*(6-k);
        assert(A==d*(k==1?87:17) && B==d*(k==1?864:196));
        assert(C==d*(k==1?-625:-118));
        assert(A*141<B*15+C);
        // When the score budget reaches r times the impure minimum.
        for (int q:{15,16}) {
            int direct=2*impure*(q-6+k)+W+2*base;
            assert(A*direct >= (W-2*z)*(B*q+C));
        }
        assert(A*2*impure >= (W-2*z)*B);
    }
};
int main() {
    Check(1).run();
    Check(2).run();
    std::puts("Overlap checks passed.");
}
