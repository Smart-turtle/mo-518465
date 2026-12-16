"""Finite checks for the proof of the density bound. Python 3.9+, no dependencies."""
from math import gcd,isqrt,lcm
from collections import Counter
from itertools import combinations

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def S(n,a,m):
    return (pow(n,n+a,m)+pow(n+1,n+a+1,m))%m

def generators(p):
    factors=[d for d in range(2,p) if prime(d) and (p-1)%d==0]
    return {u for u in range(2,p) if all(pow(u,(p-1)//d,p)!=1 for d in factors)}

def verify(a):
    periods={}
    lifts=pair_count=divisors=0
    for p in range(3,150,2):
        if not prime(p) or a%p==0:continue
        G=generators(p)
        m=p*(p-1)
        roots={n%m for n in range(1,m+1) if (n+1)%p and n*pow(n+1,-1,p)%p in G and S(n,a,p)==0}
        assert len(roots)==sum(gcd(k,p-1)==1 for k in range(1,p))
        bylogs=set()
        for u in G:
            x=u*pow(1-u,-1,p)%p
            ee=[r for r in range(p-1) if pow(u,r,p)*(u-1)%p==1]
            assert len(ee)==1
            bylogs.add(x+p*((ee[0]-a-x)%(p-1)))
        assert bylogs==roots
        for r in roots:
            n=r or m
            assert sum(S(n+t*m,a,p*p)==0 for t in range(p))==1
            lifts+=1
        for d in range(1,p):
            if (p-1)%d:continue
            c=Counter(n%d for n in roots)
            tau=sum((p-1)%j==0 for j in range(1,p))
            assert all((d*c[j]-len(G))**2<=d*d*tau*tau*p for j in range(d))
            divisors+=1
        periods[p]=roots
    for p,q in combinations(periods,2):
        m=p*(p-1)
        k=q*(q-1)
        g=gcd(m,k)
        C=Counter(y%g for y in periods[q])
        predicted=sum(C[x%g] for x in periods[p])
        actual=sum(x%k in periods[q] for r in periods[p] for x in range(r,lcm(m,k),m))
        assert predicted==actual
        assert g==gcd(p-1,q-1)*(p if (q-1)%p==0 else 1)
        pair_count+=1
    print('shift',a,'primes',len(periods),'roots lifted',lifts,'divisor checks',divisors,'prime pairs',pair_count)
for a in (1,2,3,5):
    verify(a)
