# Simple prime divisors of consecutive moving powers

Research note for [MathOverflow 518465](https://mathoverflow.net/questions/518465). OpenAI Codex developed the argument and checks. This is an unreviewed partial result.

**Theorem.** Fix an integer $a\ge1$. Put $F(n)=n^{n+a}+(n+1)^{n+a+1}$ for $n\ge1$. There is a constant $c>0$ such that, for all but $O_a(N/\log\log N)$ integers $1\le n\le N$,
$$
\#\{p\le N^{1/8}:p\text{ prime},\ p\mid F(n),\ p^2\nmid F(n)\}\ge c\log\log N.
$$
In particular both prime values and perfect powers with any exponent at least two occur on sets of natural density zero. This does not establish finiteness of either set. The original sequence has $a=1$.

## 1. Select a periodic event

Use only odd primes $p\nmid a$. Put $m_p=p(p-1)$. For $n\not\equiv0,-1\bmod p$ set $u=n/(n+1)$ in $\mathbb F_p$. Dividing by $(n+1)^{n+a}$ shows
$$
p\mid F(n)\quad\Longleftrightarrow\quad u^{n+a}(u-1)=1.
$$
Define $A_p$ to be this event with the extra requirement that $u$ generate $\mathbb F_p^\times$. Each generator determines $n=u/(1-u)\bmod p$ and exactly one $n\bmod(p-1)$. Thus the residue set $R_p$ modulo $m_p$ has size $r_p=\varphi(p-1)$ and density $\delta_p=r_p/m_p$.

Write $M(X)=\sum_{p\le X}\delta_p$. Then $M(X)\asymp\log\log X$. Here and below the finitely many omitted primes do not affect the asymptotics. For the lower bound, average $W(p)=\sum_{\ell\mid p-1,\ \ell\ {\rm prime}}1/\ell$ over primes in $(Y,2Y]$. For $\ell\le\sqrt Y$, the Brun–Titchmarsh inequality [1] gives
$$
\pi(2Y;\ell,1)\ll Y/((\ell-1)\log Y).
$$
By the prime number theorem [2], the mean contribution is $O(\sum_{\ell}1/(\ell(\ell-1)))=O(1)$. At most two larger prime factors can occur for large $Y$. Consequently at least half the primes have bounded $W(p)$, hence $\varphi(p-1)/(p-1)\ge\exp(-2W(p))\gg1$. Each dyadic interval therefore contributes $\gg1/\log Y$, and the matching upper bound follows from $\delta_p\le1/p$ and [2]. Sum over dyadic intervals.

## 2. Distribution of exponents

For $d\mid q-1$ and any residue $b\bmod d$ we have, uniformly,
$$
\#\{n\in R_q:n\equiv b\bmod d\}
=\frac{r_q}{d}+O(\tau(q-1)\sqrt q), \tag{1}
$$
where $\tau$ counts divisors. Indeed, for a generator $u$ the congruence is equivalent to $u^{b+a}(u-1)$ being a $d$-th power. Average $\chi(u^{b+a}(u-1))$ over all $d$ multiplicative characters satisfying $\chi^d=1$. The trivial character gives the main term. To bound the remaining sums use
$$
1_{\operatorname{ord}(u)=q-1}
=\sum_{h\mid q-1}\mu(h)1_{u^{(q-1)/h}=1},
\qquad
1_{u^{(q-1)/h}=1}=\frac1h\sum_{\psi^h=1}\psi(u)
$$
for $u\ne0$. For each nontrivial $\chi$ the resulting sums over $u\ne0,1$ are Jacobi sums up to a factor of modulus one, with characters $\psi\chi^{b+a}$ and $\chi$. Their absolute values are at most $\sqrt q$ [3], including the cases where the first character or the product is trivial. This proves (1).

## 3. Dependence between two primes

Let $p<q$ and $g=\gcd(m_p,m_q)=\gcd(m_p,q-1)$. In particular $g\mid q-1$, even when $p\mid q-1$. Each of the $r_p$ residues for $p$ has $r_q/g+O(\tau(q-1)\sqrt q)$ compatible residues for $q$ by (1). Each compatible pair gives one class modulo $m_pm_q/g$. Writing $D_{pq}$ for the joint density yields
$$
|D_{pq}-\delta_p\delta_q|\ll \frac{g\,\tau(q-1)}{p\,q^{3/2}}. \tag{2}
$$

The errors in (2) are absolutely summable. For $Q<q\le2Q$ and fixed $p<2Q$, use $\sum_{d\mid g}\varphi(d)=g$. Counting all integers $q\ge2$ up to $2Q$ instead of primes gives
$$
\sum_{Q<q\le2Q,\ q>p}g
\le \sum_{d\mid m_p}\varphi(d)\left\lfloor\frac{2Q-1}{d}\right\rfloor
\le 2Q\tau(m_p).
$$
The elementary bound $\tau(t)\ll_\epsilon t^\epsilon$ follows by bounding each prime-power factor $j+1$ by $\ell^{j\epsilon}$ for large primes $\ell$ and absorbing the finitely many remaining constants. Taking $\epsilon=1/12$ in both divisor bounds, the total error on this block is $O(Q^{-1/4}\log(2Q))$. Summing over dyadic $Q$ proves the assertion.

## 4. Remove repeated prime factors

In each class in $R_p$ exactly one of its $p$ lifts modulo $pm_p$ satisfies $p^2\mid F(n)$. In fact a shift $s=t m_p$ leaves the exponents unchanged modulo $\varphi(p^2)$, and both bases are units. Taylor expansion modulo $p^2$ gives
$$
F(n+s)\equiv F(n)+s\left((n+a)n^{n+a-1}+(n+a+1)(n+1)^{n+a}\right)\pmod{p^2}.
$$
Using $F(n)\equiv0\bmod p$, the coefficient of $s$ reduces to $-a(n+1)^{n+a}/n\not\equiv0\bmod p$. Thus $A_p$ together with $p^2\mid F(n)$ has density $\delta_p/p$.

## 5. Finite intervals

Choose $n$ uniformly from $1,\ldots,N$ and set $X=N^{1/8}$. Write $T=\sum_{p\le X}1_{A_p}$ and let $U$ count those terms of $T$ for which $p^2\mid F(n)$. For any event of period $m$ the difference between its sample probability and period density is at most $m/N$. Hence
$$
\mathbb ET=M(X)+O(X^3/N),\qquad
\mathbb EU\le\sum_{p\le X}\delta_p/p+O(X^4/N)=O(1).
$$
For a pair, the period is at most $X^4$. Replacing each covariance by its periodic counterpart costs $O(X^4/N)$, including the marginal errors. The diagonal variances are bounded by the corresponding means. By (2),
$$
\operatorname{Var}(T)\le\mathbb ET+O(1)+O(X^6/N)=O(M(X)).
$$
Chebyshev's inequality for $T<M(X)/2$ and Markov's inequality for $U>M(X)/4$ give a combined exceptional probability $O(1/M(X))$. Elsewhere $T-U\ge M(X)/4$. This proves the theorem.

## References

[1] [Brun–Titchmarsh inequality](https://en.wikipedia.org/wiki/Brun%E2%80%93Titchmarsh_theorem), applied with modulus at most $\sqrt Y$.

[2] [Prime number theorem](https://mathworld.wolfram.com/PrimeNumberTheorem.html).

[3] K. Conrad, [Gauss and Jacobi sums on finite fields and Z/mZ](https://kconrad.math.uconn.edu/blurbs/gradnumthy/Gauss-Jacobi-sums.pdf), Section 2.
