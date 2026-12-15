from mid import *
cutoff=785*S//100000
def test():
    for b in [per(39),per(395)]:
        assert mul(mul(per(381),b),Q-up(b*S,f(per(143))))>cutoff
    assert Q-up(per(39)*S,f(per(143)))>per(541)
    for t,lo in [(250,92),(223,79),(200,70)]:
        for d in (lo,595-lo):
            assert mul(mul(per(381),per(d)),mul(Q-per(d),f(per(t))))>cutoff
    common=Q-per(92+79)-3*up(per(39)*S,f(per(143)))
    for j in range(143):
        r=mul(ratio(per(223)),el(mul(2*K,mul(per(223),per(j)))))
        assert mul(mul(common,r),f(per(j+1)))>per(39)
    assert mul(mul(per(381),per(525)),per(40))>cutoff
    common=Q-per(70+55)-2*up(per(39)*S,f(per(125)))
    assert mul(mul(common,ratio(per(200))),f(per(200)))>per(40)
    common=Q-per(2*55+4*70)
    assert 2*mul(mul(common,ratio(per(273))),f(per(112)))>per(40)
    assert f(per(300))>per(354)
    for q,g,d,j in [(590,561,526,570),(595,580,530,575)]:
        assert mul(mul(per(381),per(d)),mul(per(q-d),f(per(250))))>g*S//100000
        assert mul(mul(per(381),per(d)),mul(per(2*(q-j)),f(per(143))))>g*S//100000
    print('Central matched pairs and three-coordinate tests checked')
if __name__=='__main__':test()
