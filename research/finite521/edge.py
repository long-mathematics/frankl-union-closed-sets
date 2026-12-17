"""Last coordinate contribution. Positive quantities are rounded down."""
from functools import lru_cache
from bounds import S,step,mul,roof,L,K,phi0,el,eu,logbot,up
from math import isqrt
def binary(x):
    # H(1,x)=(1+x) log(1+x) - x log x
    return mul(S+x,logbot(S+x))-(roof(x,logbot(x)+10000) if x else 0)
G=1000
def table(f):
    return [0]+[f(i*step)for i in range(1,G+1)]
HB=table(binary)
def chord(a,b,tab):
    if a<b:a,b=b,a
    if a==b:return mul(a,tab[G])
    i,j=divmod(G*b,a)
    return ((a-j)*tab[i]+j*tab[i+1])//S
def nth(x,n):
    a=0;b=1<<((x.bit_length()+n-1)//n)
    while a+1<b:
        c=(a+b)//2
        if c**n<=x:a=c
        else:b=c
    return a
def saving(x):
    a=nth(x**10//S,9)+1
    return (S+x-nth((S+a)**9*S,10)-1)*965//1000
SV=table(saving)
@lru_cache(None)
def ratio(t):
    return el(-roof(L+2*K,t)+mul(K,mul(t,t)))
@lru_cache(None)
def f(t):return binary(ratio(t))
