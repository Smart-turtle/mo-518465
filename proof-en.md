# Consecutive powers and perfect powers

Research note for [MathOverflow 518465](https://mathoverflow.net/questions/518465). The [existing answer](https://mathoverflow.net/a/519605) treats finiteness under the abc conjecture. The following partial results are unconditional. OpenAI Codex derived the arguments and wrote the verification code. This is a working note for independent review.

Put $S(n)=n^{n+1}+(n+1)^{n+2}$. Suppose $n>1$ and $S(n)=y^k$ with $k\ge2$. Then

1. $k$ is odd.
2. $\gcd(k,n+1)=1$.
3. Every prime dividing both $k$ and $n$ divides $n$ at least twice.
4. For each odd prime $p$ dividing both $k$ and $n+2$, a finite test depending only on $p$ suffices. The accompanying calculation excludes all such $p\le 10^6$, with no bound on $n$.

Only prime exponents need be tested, since for $p\mid k$ one can replace $y$ by $y^{k/p}$.

## 1. Squares

Let $N$ be the even one of $n,n+1$ and $M$ the odd one. Set $E=N+1$ and $B=M^{(M+1)/2}$. If $Y^2=S(n)$, then
$$
(Y-B)(Y+B)=N^E.
$$
Both $Y,B$ are odd and coprime. The two factors have gcd 2, and exactly one has 2-adic valuation one. All odd prime powers go wholly to one factor. Thus the unordered pair of factors is $\{2a^E,b^E/2\}$ with $ab=N$, $\gcd(a,b)=1$, and $b$ even. In particular $a\ne b$. Write $L=\max(a,b)$. We have $L^2-N\ge L\ge\sqrt N$ and
$$
L^E/2\le Y+B<2Y.
$$
For $N\ge2$, $(1+1/N)^{N+2}\le e^2<8$, whence
$$
Y^2\le N^{N+1}+(N+1)^{N+2} <9N\,N^E.
$$
Combining these inequalities, and using $\log(1+x)\ge x/(1+x)$, gives
$$
12\sqrt N>(L^2/N)^{E/2}
\ge (1+1/\sqrt N)^{(N+1)/2}
\ge \exp((\sqrt N-1)/2).
$$
This fails for $\sqrt N\ge12$, since $e^{11/2}>144$ and $e^{(t-1)/2}/t$ increases for $t>2$. The remaining cases are covered by the following exact integer check.

    from math import isqrt
    for n in range(2,144):
        s = n**(n+1) + (n+1)**(n+2)
        assert isqrt(s)**2 != s

At $n=1$ the only solution is $9=3^2$.

## 2. A factorization lemma

Suppose $Y^p-B^p=N^E$ where $p$ is an odd prime, $Y>B>0$, $\gcd(B,N)=1$ and $E\ge2$. Write $D=Y-B$ and $Q=(Y^p-B^p)/D$. Since $Q\equiv pB^{p-1}\pmod D$, the only possible shared prime is $p$. If $p\mid N$, then $p\mid D$ by Fermat's theorem and $v_p(Q)=1$ by expanding $(B+D)^p$ (after division by $D$ all terms except the first are multiples of $p^2$). For each prime $q\ne p$ dividing $Q$, the order of $Y/B$ modulo $q$ is exactly $p$. Consequently there are positive coprime integers $a,b$ with
$$
N=ab,\qquad D=a^E/\eta,\qquad Q=\eta b^E,
\qquad\eta=\begin{cases}p & p\mid N,\\1 & p\nmid N.\end{cases}
$$
Every prime factor of $b$ is $1\bmod p$. In particular $b$ is odd and $b\equiv1\bmod p$. If $p\mid N$ then $p\mid a$.

## 3. Odd primes dividing $n+1$

Set $N=n+1$, $E=N+1$, $B=(N-1)^{N/p}$ and assume $p\mid N$. The lemma gives $D=a^E/p$ and $p\mid a$. Since $Y^p=B^p+N^E$, we have
$$
N^{E/p}-B<D<N^{E/p}.
$$
If $a^p\le N$ then $N\ge p^p$, so $B<N^{E/p}/p$ and $D\le N^{E/p}/p$, a contradiction.

If $a^p>N$, then $a^{p-1}-b\equiv-1\pmod p$ is positive. Thus $a^p-N\ge a(p-1)\ge p(p-1)$. Bernoulli's inequality gives
$$
(a^p/N)^{E/p}\ge1+\frac{E(a^p-N)}{pN}>p,
$$
contradicting $D<N^{E/p}$.

## 4. Odd primes dividing $n$

If $p\mid n$, then $Y^p\equiv1\bmod p$ forces $Y\equiv1\bmod p$, so $Y^p\equiv1\bmod p^2$. But $S(n)\equiv1+2n\bmod p^2$. Hence $p^2\mid n$.

## 5. Odd primes dividing $n+2$

Put $E=n+1$, $B=(n+1)^{(n+2)/p}$. Now $p\nmid n$, so the lemma gives $n=ab$ and $D=a^E$. Since $D^p<Y^p-B^p=n^E$, we have $b>a^{p-1}$. Also $a\equiv-2\bmod p$ and $b\equiv1\bmod p$. Hence
$$
b=a^{p-1}+ph,\quad n=a^p+aph,\quad a=pj-2,\qquad h,j\ge1.
$$
Here $b$ is odd, so $a,h$ cannot both be odd.

To bound this search, use $n^E=DQ\le a^E pY^{p-1}$ and $Y^p<2B^p$. Raising to the power $p$ and rearranging gives
$$
(n/a^p)^E < (2p)^p n^{p-1}(1+1/n)^{(n+2)(p-1)}
< (16p)^p n^{p-1}.
$$
On the other hand $E\log(n/a^p)\ge E(n-a^p)/n>aph$. Taking $p$-th roots gives $e^{ah}<16pn\le32p^2 a^p h$. Since $\log h\le h/2$ and $\log(32p^2)<2p$ for $p\ge3$, this implies
$$
ah/2<2p+p\log a\le p(1+\log(4p))+a/4,
$$
where the last step uses $\log x\le x-1$ at $x=a/(4p)$. Consequently
$$
ah<4p(1+\log(4p))<4p(1+\operatorname{bitlength}(4p)).
$$

For each remaining candidate test $S(n)$ first modulo $p^2$. A necessary condition is $S(n)^p\equiv S(n)\pmod{p^2}$, by Euler's theorem on units and direct divisibility otherwise. For auxiliary primes $q=tp+1$ one must have $S(n)\equiv0$ or $S(n)^t\equiv1\bmod q$. One failed test suffices. The program uses modular exponentiation on $a^p+aph$ to obtain $n$ modulo the modulus and its totient. Bases divisible by the underlying prime are handled separately, since both exponents are at least two.

**Computation.** Running python verify.py 1000000 tests 78,497 odd primes. Of 21,760,351 triples $(p,a,h)$, only 311 pass the first test. All 311 fail an auxiliary test. Thus if $p$ divides both $k$ and $n+2$, then $p>10^6$, so $n>(p-2)^p>10^{6000000}$.

## Limitations

For example a cube with $9\mid n$ is not ruled out in general. Neither the full conjecture nor the infinitude of primes in the sequence follows. The numerical cutoff in Section 5 is a cutoff on the exponent prime only. The square and $n+1$ arguments have no such cutoff.
