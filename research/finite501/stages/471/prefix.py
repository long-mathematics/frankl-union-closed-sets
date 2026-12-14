"""Check entropy at the vertices of the polygon used for the first two bits."""
from bounds import S,step,eta,logbot
def test():
    assert __debug__
    assert logbot(499*S)+10000<6213*step
    for p in (370,416):
        for d in (150,p):
            P=[p-d,d,d,1000-p-d]
            n=sum(eta(x*step) for x in P if x)
            print('Prefix',p,d,n)
            assert n>1029*step
    import check
    assert all(item[3]>=15000 for item in check.rates if item[1]>=370 and item[0]<=416)
if __name__=='__main__':test()
