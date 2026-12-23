from scalar import *
# c,k scaled by 1000 for a(r^2)/a(r) >= phi+c-k*a(r)
lines=[(44,50),(75,100),(97,150),(114,200),(128,250),(138,300),(147,350),(154,400),(166,500),(175,600),(182,700),(188,800),(193,900),(197,1000),(204,1200)]
def prove():
    assert at(62*S//100)[0]>106*S//100 and ln2+10000<694*S//1000
    assert all(0<=c<=204 and k>=0 for c,k in lines)
    # On r<=.62, a>=1.06; all affine corrections nonpositive.
    assert all(100*c<=106*k for c,k in lines)
    # On r>=.9999: L>9.2, log2<.694, 1-r^2<=.001
    assert 2*(1000-69)>1619+204 and 12*ln2+logpart(10000,8192)+ln2>92*S//10
    todo=[(62*S//100,9999*S//10000)]
    leaves=0
    while todo:
        l,h=todo.pop()
        a=at(l)[1];b=at(h)[0]
        d=max(c*S-k*b for c,k in lines)
        if d<=0 or at(up(h*h,S))[0]*1000*S>=a*(1000*phi+d):
            leaves+=1
            continue
        assert h>l+1,(l,h)
        k=(l+h)//2
        todo.extend([(l,k),(k,h)])
    print('Affine scalar intervals',leaves)
if __name__=='__main__':prove()
