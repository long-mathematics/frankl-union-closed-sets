// One fixed parent, a second union, and a binary signal. See README.md.
// Included by the two-experiment verifier after the interval primitives.
const I anchor_weight=rat(anchor_num,1000);
const I anchor_target=target+2*anchor_weight;

struct Anchor {
    // Read a separate predictor for each union-forecast interval and
    // each interval of the fixed parent's forecast. The radius can also
    // depend on which side of one threshold contains the other forecast.
    using Quad = array<I,4>;
    struct Radius {
        I r,t;
        Radius() : r(pt(input(1,U-1)*32)), t(root(one-r*r)) {
            insist(t.l>0,"anchor radius");
        }
    };
    struct Rule {
        Radius low,high;
        I logp,logq;
        Rule() {
            Z p=input(1,U-1);
            logp=log_at(p,40)/2;
            logq=log_at(U-p,40)/2;
        }
    };
    vector<Quad> score;
    static Quad orientation(const Rule& rule,bool small,I cost,double u,double x) {
        const Radius& a=small ? rule.low : rule.high;
        // Numerical proposals are allowed to be suboptimal. Check every
        // proposed weight using integer intervals before taking its log.
        double r=double(a.r.l)/S, t=std::sqrt(1-r*r);
        double lo=0,hi=.999999997*min(1.,t/r);
        for (int n=0;n<26;n++) {
            double d=(lo+hi)/2;
            double g=(1-u)*(x/d-(1-x)*(1-t)/(r-(1-t)*d))
                      -u*((1-x)*r/(t-r*d)+x*d/(1-d*d));
            (g>=0 ? lo : hi)=d;
        }
        I d=pt(trial((lo+hi)/2,U)*32);
        I b=a.r-(one-a.t)*d, c=a.t-a.r*d;
        insist(b.l>0 && c.l>0 && d.l>0 && d.u<S,"anchor reflection");
        return {ln(b)+cost,ln(d)+cost,ln(c)+cost+rule.logq,
                ln(one-d*d)/2+cost+rule.logp};
    }
    explicit Anchor(const Mesh& m) {
        int n=m.n()-1;
        vector<double> mid;
        for (int i=0;i<n;i++) mid.push_back(double(m.g[i]+m.g[i+1])/(2*G));
        int tilt=input(0,n),cut=input(0,n);
        I z=pt(input(0,U)*32);
        I high_cost=I{}-ln(one+z*z)/2;
        I low_cost=high_cost+ln(one+z)-logs[4096]/2;

        // One valid affine lower bound for h(w) on every chord interval.
        Grid g=read_grid();
        vector<I> intercept,slope;
        vector<vector<Rule>> trial_rows;
        for (size_t k=1;k<g.size();k++) {
            I l=rat(g[k-1],G),r=rat(g[k],G);
            I b=rat(G,g[k]-g[k-1])*(h(r)-h(l));
            slope.push_back(b);
            intercept.push_back(h(l)-l*b);
            trial_rows.emplace_back(n);
        }
        int count=int(slope.size());
        score.resize(n*(n+1)/2);
        #ifdef _OPENMP
        #pragma omp parallel for schedule(dynamic)
        #endif
        for (int i=0;i<n;i++) for (int j=0;j<=i;j++) {
            Quad& result=score[i*(i+1)/2+j];
            Quad pi[4];
            for (int k=0;k<4;k++) {
                auto [a,b,ha,hb]=m.at(i+k/2,j+k%2);
                pi[k]={(one-a)*(one-b),(one-a)*b,a*(one-b),a*b};
            }
            for (int w=0;w<count;w++) {
                auto row=[&](int a,int b) {
                    bool small=a<tilt && b<cut;
                    I cost=a>=tilt ? I{} : small ? low_cost : high_cost;
                    return orientation(trial_rows[w][a],small,cost,mid[a],mid[b]);
                };
                Quad v=row(i,j), vt=row(j,i);
                std::swap(vt[1],vt[2]);
                for (int t=0;t<4;t++) v[t]=v[t]+vt[t];
                v[3]=v[3]+slope[w];
                for (int k=0;k<4;k++) {
                    I value=intercept[w];
                    for (int t=0;t<4;t++) value=value+pi[k][t]*v[t];
                    if (w==0 || value.l<result[k].l) result[k]=pt(value.l);
                }
            }
            for (int k=0;k<4;k++) {
                I entropy=m.H[i+k/2]+m.H[j+k%2];
                result[k]=anchor_weight*(result[k]+3*entropy/2);
            }
        }
    }
    I at(int i,int j,int a,int b) const {
        return score[i*(i+1)/2+j][2*(a-i)+(b-j)];
    }
};
