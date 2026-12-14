"""Gram correction for a signed three-bit inequality."""
from tangent import affine, HERE, ProcessPoolExecutor, json, S, step, up
from math import isqrt
def verify(item):
    assert all(type(i)==int for i in item)
    l,h,b,c,t,left,right,r0,r1,eps=item
    assert 365<=l<h<=449 and 0<c<l*100 and b>0 and t>0 and 0<left<=right
    assert h<2*r0<=2*r1<=494 and t*r1<200000 and eps>=0
    loP=l*step;hiP=h*step
    B=b*step;C=c*(S//100000);t*=S//100
    r0*=step;r1*=step;eps*=S//10**6
    b=2*S-t*r1//S
    V=hiP*(S-hiP)//S
    assert V>r0 and C>=V
    # L(d)-d
    def gap(x):
        a=2*V-x
        return a-isqrt(2*a*(V-r0))-1
    assert gap(hiP)>0
    base=left*(S//10**8)
    slope=(right-left)*(S//10**8)*S//(hiP-loP)
    def check(lo,hi):
        res=affine(lo,hi)
        if res is None:return True
        mid,rad,const,lin=res
        P=mid[0]
        # A lower affine bound T0 + sum Ai * delta_i, with T0 and Ai scaled by S.
        top=const+base*S**3+slope*(P-loP)*S*S
        lin[0]+=slope*S*S
        A=[z//(B*S) for z in lin]
        T=top//(B*S*S)-5
        R=up(sum(abs(a)*r for a,r in zip(A,rad)),S)
        lowT=(base*S+slope*(lo[0]-loP))//B
        if T<=lowT:T=lowT;R=0;A=[0]*5
        Tlo=max(lowT,T-R)
        ds=mid[1:4];rs=rad[1:4]
        ll=lo[1:4];hh=hi[1:4]
        def g(x):return x*max(0,x-C)
        fl=[g(x)//S for x in ll];fh=[up(g(x),S) for x in hh]
        Ds=[up(max(0,sum(hh)-hh[i]-ll[i])*S,gap(hh[i])) for i in range(3)]
        q=sum(fl)
        # Discarded negative part of d(d-C), concave before truncation.
        neg=sum(max(0,min(x*(C-x),y*(C-y)))//S for x,y in zip(ll,hh))
        pay=(2*S+t*r1//S)*Tlo*neg//S
        # If the shortest edge is short, discard part of each negative U
        # on the two long edges. Otherwise subtract a square-root payment.
        b0=S-(98*max(0,V-ll[2])*S//(100*V)+1) if ll[2]<V else S
        low_sq=[]
        # Units S^2. Ordered f1>=f2>=f3.
        u0=2*(fh[0]+fh[1])*fh[2]-fl[2]**2-max(0,fl[0]-fh[1])**2-eps*q
        for i in range(3):
            U=fh[i]*(fh[i]+eps)-(b*fl[i]*Tlo)//S-(t*ll[i]*Tlo*Tlo)//(S*S)
            low_sq.append(max(0,-U))
            u0+=up(max(0,U)*Ds[i]+min(0,U)*(b0 if i!=2 else S),S)
        if ll[2]>V:
            for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:
                w=V*(ll[k]-V)+(ll[i]-V)*(ll[j]-V)
                pay+=196*w*isqrt(low_sq[i]*low_sq[j])//(100*V*V)
        if u0<=pay:return True
        # At a fixed T the expression is nonincreasing in each R_i.
        # Evaluate at the affine lower bound, if nonnegative throughout.
        if T<R:return False
        # Phi=sum g_i (g_j+g_k-g_i-eps); upper tangent plus box error.
        F=[(x+y)//2 for x,y in zip(fl,fh)]
        dr=[y-x for x,y in zip(F,fh)]
        total=sum(F)
        a=total*(total-eps)-2*sum(z*z for z in F)+sum(dr)**2
        gf=[(2*total-4*z-eps)*S for z in F]
        gd=[0,0,0];gt=0
        a*=S
        for i in range(3):
            f=F[i];d=ds[i]
            # Upper affine bound on U_i=g_i(g_i+eps)-b*T*g_i-t*T^2*d.
            # Units S^3 with coefficients in S^2
            u=f*(f+eps)*S-b*T*f-(t*d*T*T)//S
            u+=S*dr[i]**2+b*R*dr[i]+up(2*t*T*R*rs[i],S)
            vf=(2*f+eps)*S-b*T
            vd=-(t*T*T//S)
            vt=-b*f-(2*t*d*T//S)
            u+=R+rs[i]
            rho=abs(vf)*dr[i]+abs(vd)*rs[i]+abs(vt)*R
            # psi(u)=min(u,0)+D max(u,0), D <= Ds[i]
            D=Ds[i];s0=b0 if i!=2 else S;z=D if u>0 else s0
            if D>s0 and abs(u)<rho:
                z=s0+(D-s0)*(u+rho)//(2*rho)
                a+=up((z-s0)*(rho-u)+2*rho,S)
            a+=up(z*u,S)+dr[i]+rs[i]+R
            gf[i]+=z*vf//S;gd[i]+=z*vd//S;gt+=z*vt//S
        # T is affine. For g_i use chord when positive price and tangent otherwise.
        a+=sum(abs(gt*A[i])*rad[i] for i in (0,4))//S+1
        for i in range(3):
            x=gf[i];d=ds[i]
            if x>=0:
                if hh[i]>ll[i]:
                    k=(fh[i]-fl[i])*S//(hh[i]-ll[i])
                    m=fh[i]-k*(hh[i]-d)//S
                else:k=0;m=fh[i]
            else:k=max(0,2*d-C) if d>C else 0;m=g(d)//S
            a+=x*(m-F[i])+up(abs(gd[i]*S+x*k+gt*A[i+1])*rs[i],S)
        return a<=pay*S
    todo=[([loP,C,0,0,0],[hiP,hiP,hiP,hiP,hiP-C])]
    count=0
    while todo:
        lo,hi=todo.pop()
        # d >= e >= f, d <= e+f.
        hi[1]=min(hi[1],hi[2]+hi[3],hi[0]-lo[4])
        hi[2]=min(hi[1],hi[2])
        hi[3]=min(hi[2],hi[3])
        lo[2]=max(lo[3],lo[2],lo[1]//2,lo[1]-hi[3])
        lo[3]=max(lo[3],lo[1]-hi[2])
        lo[1]=max(lo[1],lo[2])
        lo[4]=max(lo[4],lo[0]-hi[2]-hi[3])
        hi[4]=min(hi[4],hi[0]-lo[1],S-sum(lo[1:4]))
        if any(x>y for x,y in zip(lo,hi)):continue
        count+=1
        if check(lo,hi):continue
        widths=[(y-x)*w for x,y,w in zip(lo,hi,(3,4,4,4,4))]
        j=widths.index(max(widths))
        assert widths[j]>=10**10,(item,lo,hi,count)
        left,right=lo.copy(),hi.copy()
        left[j]=right[j]=(lo[j]+hi[j])//2
        todo.extend([(lo,right),(left,hi)])
    return (*item,count)
def replay(workers=1):
    cases=json.loads((HERE/'gram.json').read_text())
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(verify,cases):print(*result,flush=True)
if __name__=='__main__':replay(10)
