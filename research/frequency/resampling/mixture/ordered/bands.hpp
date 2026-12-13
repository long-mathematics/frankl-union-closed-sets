// Projection charges in the ordered resampling experiment.
// Included by ../check.cpp inside its local namespace.
// Entropy endpoints are in thousandths of a nat. The rate, peak
// and multiplier have denominator G. See README.md for the proof.
struct Band { Z left, right, rate, peak, multiplier; };
constexpr array<Band,2> bands{{
    {580,605,60000000,65000000,3800},
    {470,490,46000000,72000000,24500}
}};

I all_charges() {
    I result{};
    for (auto [l,r,t,c,m]:bands) {
        insist(366 <= l && l < r && r <= 1000,"ordered interval");
        insist(0 < m && m <= G && 0 < t && t < G && G/2 < c && c < G,"ordered constants");
        insist((ln(rat(c,G))+rat(t,G)*ln(rat(2,1))).u <= 0,"peak under cutoff");
        result=result+rat(m,G)*rat(t,G);
    }
    return result;
}

struct Adjustment {
    I charge{}, cost{};
    Table bonus;
    Adjustment(const Mesh& mesh,Z low,Z high) : bonus(mesh.n()) {
        for (auto [l,r,t,c,m]:bands) {
            I amount=rat(m,G), rate=rat(t,G);
            if (high<=l) {
                charge=charge+amount*rate;
                continue;
            }
            if (low>=r) continue;
            insist(l<=low && high<=r,"no plane cuts across a band edge");
            charge=charge-amount;
            cost=cost+amount*rat(r,1000);
            // Start the affine lower bound at the first mesh point
            // no earlier than (peak+1/2)/2. Interpolate the node values.
            Z start=*std::lower_bound(mesh.g.begin(),mesh.g.end(),(c+G/2+1)/2);
            insist(start<c,"tent width");
            I y=rat(c-G/2,G);
            I half_height=amount*rate*y*y;
            for (int i=0;i<mesh.n();++i) {
                Z x=mesh.g[i];
                if (x<=start) continue;
                I fraction=x<=c ? rat(x-start,c-start) : rat(G-x,G-c);
                bonus[i]=bonus[i]+half_height*fraction;
            }
        }
    }
};
