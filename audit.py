from verify import prime, passes
from math import isqrt
checks=0
for p in [3,5,7,11,13,17,19,23,29,31]:
    q=next(j*p+1 for j in range(2,200,2) if prime(j*p+1))
    for mod,base,phi in [(p*p,p,p*(p-1)),(q,q,q-1)]:
        residues={pow(x,p,mod) for x in range(mod)}
        for a in range(1,18):
            for h in range(1,13):
                n=a**p+a*p*h
                z=(pow(n,n+1,mod)+pow(n+1,n+2,mod))%mod
                assert (z in residues)==passes(a,h,p,base,mod,phi)
                checks+=1
for n in range(2,2001):
    s=n**(n+1)+(n+1)**(n+2)
    assert isqrt(s)**2!=s
print('Direct residue checks:',checks,'; direct square tests:',1999)
