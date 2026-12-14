from newforest import *
cutoff=685*S//100000
def test():
    for b in [per(33),per(420)]:
        assert mul(mul(per(381),b),Q-up(b*S,f(per(125))))>cutoff
    assert Q-up(per(33)*S,f(per(125)))>per(548)
    for d in [per(74),per(521)]:
        assert mul(mul(per(381),d),mul(Q-d,f(per(223))))>cutoff
    common=Q-2*per(74)-4*up(per(33)*S,f(per(125)))
    gain=mul(mul(common,ratio(per(223))),f(per(125)))
    assert gain>per(33)
    assert f(per(334))>per(305)
    assert mul(mul(per(381),per(521)),per(35))>cutoff
    print('Light pair checks',common,gain)
if __name__=='__main__':test()
