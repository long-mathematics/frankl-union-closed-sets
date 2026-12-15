from newforest import *
cutoff=735*S//100000
def test():
    for b in [per(36),per(395)]:
        assert mul(mul(per(381),b),Q-up(b*S,f(per(143))))>cutoff
    assert Q-up(per(36)*S,f(per(143)))>per(540)
    for t,lo in [(250,86),(223,74),(200,66)]:
        for d in (lo,590-lo):
            assert mul(mul(per(381),per(d)),mul(Q-per(d),f(per(t))))>cutoff
    common=Q-per(86+74)-3*up(per(36)*S,f(per(143)))
    assert mul(mul(common,ratio(per(223))),f(per(143)))>per(36)
    assert mul(mul(per(381),per(516)),per(38))>cutoff
    common=Q-per(74+55)-2*up(per(36)*S,f(per(125)))
    assert mul(mul(common,ratio(per(200))),f(per(223)))>per(38)
    common=Q-per(2*55+4*66)
    assert 2*mul(mul(common,ratio(per(273))),f(per(112)))>per(38)
    assert f(per(334))>per(305)
    print('Matched pairs and three-coordinate tests checked')
if __name__=='__main__':test()
