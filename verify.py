"""Integer-only certificate. Invoke as python verify.py [prime_limit]."""
import sys
from math import isqrt
from collections import Counter

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def passes(a,h,p,q,mod,phi):
    # n = a^p + aph. Reduce both the bases and the exponents.
    b=(pow(a,p,mod)+a*p*h)%mod
    e=(pow(a,p,phi)+a*p*h)%phi
    def term(t):
        x=(b+t)%mod
        if x%q==0: return 0  # every exponent is >= 2, mod is q or q^2
        return pow(x,(e+1+t)%phi,mod)
    s=(term(0)+term(1))%mod
    if mod==p*p:
        return pow(s,p,mod)==s
    return s==0 or pow(s,phi//p,mod)==1

def check(limit):
    for n in range(2,144):
        z=n**(n+1)+(n+1)**(n+2)
        assert isqrt(z)**2!=z
    cnt=Counter()
    pending=[]
    for p in range(3,limit+1,2):
        if not prime(p):continue
        cnt['odd primes']+=1
        L=4*p*(1+(4*p).bit_length())
        for a in range(p-2,L,p):
            for h in range(1,(L-1)//a+1):
                if a%2 and h%2:continue # b=a^(p-1)+ph is odd
                cnt['candidates']+=1
                if not passes(a,h,p,p,p*p,p*(p-1)):continue
                cnt['survive p^2']+=1
                for t in range(2,1002,2):
                    q=t*p+1
                    if prime(q) and not passes(a,h,p,q,q,q-1):
                        cnt['excluded by auxiliary prime']+=1
                        break
                else:pending.append((p,a,h))
    print(limit,cnt,len(pending),pending[:12])
    assert not pending

if __name__=='__main__':check(int(sys.argv[1]) if len(sys.argv)>1 else 10000)
