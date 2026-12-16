# 连续底数的幂和能否为完全幂

[MO 518465 原题](https://mathoverflow.net/questions/518465) · 研究记录，OpenAI Codex 推导并编写程序，尚未独立评审。

令 $S(n)=n^{n+1}+(n+1)^{n+2}$。当 $n=1$ 时只有 $9=3^2$。下设 $n>1$，且 $S(n)=y^k$，其中 $k\ge2$。对任意素因子 $p\mid k$，令 $Y=y^{k/p}$，便有 $S(n)=Y^p$。

## 一、完全排除偶数指数

设 $N$ 是 $n,n+1$ 中的偶数，$M$ 是奇数。写 $E=N+1$ 和 $B=M^{(M+1)/2}$。若 $S(n)=Y^2$，则

$$
(Y-B)(Y+B)=N^E.
$$

因为 $Y,B$ 为互素奇数，两因子最大公约数为 2，且恰有一个因子只含一个因数 2。每个奇素数的全部幂次只能进入其中一个因子，所以两因子可按某种次序写作 $2a^E,b^E/2$，其中 $ab=N$，$a,b$ 互素，$b$ 为偶数。令 $L=\max(a,b)$，则 $a\ne b$，从而 $L^2-N=L|a-b|\ge\sqrt N$。

由 $(1+1/N)^{N+2}\le e^2<8$，有 $Y^2<9N\,N^E$。又 $L^E/2\le Y+B<2Y$，故

$$
12\sqrt N>(L^2/N)^{E/2}
\ge (1+1/\sqrt N)^{(N+1)/2}
\ge \exp((\sqrt N-1)/2).
$$

末步用到 $\log(1+x)\ge x/(1+x)$。若 $\sqrt N\ge12$，则 $e^{11/2}>144$，且 $e^{t/2}/t$ 在 $t>2$ 时递增，矛盾。剩下的 $2\le n\le143$ 逐一用整数平方根检验，均非平方。于是 $k$ 必为奇数。

## 二、奇素数指数的分解

若 $Y^p-B^p=N^E$，其中 $p$ 是奇素数，$E\ge2$，$Y>B>0$，$\gcd(N,B)=1$，写 $D=Y-B$ 和 $Q=N^E/D$。因 $Q\equiv pB^{p-1}\pmod D$，两因子至多共用素因子 $p$。若 $p\mid N$，则由费马小定理 $p\mid D$，再展开 $(B+D)^p$ 并除以 $D$，得 $Q\equiv pB^{p-1}\pmod{p^2}$。若 $q\ne p$ 是 $Q$ 的素因子，则 $Y/B$ 模 $q$ 的乘法阶恰为 $p$，所以 $q\equiv1\pmod p$。

故可写成
$$
N=ab,\quad D=a^E/\eta,\quad Q=\eta b^E,
\qquad \eta=\begin{cases}p,&p\mid N,\\1,&p\nmid N.\end{cases}
$$
这里 $a,b$ 为互素正整数，$b$ 为奇数且 $b\equiv1\pmod p$。若 $p\mid N$ 则 $p\mid a$。

## 三、完全排除整除 $n+1$ 的指数素因子

若 $p\mid n+1$，令 $N=n+1$，$E=N+1$，$B=(N-1)^{N/p}$。由第二节，$D=a^E/p$ 且 $p\mid a$。又由 $Y^p=B^p+N^E$ 得
$$
N^{E/p}-B<D<N^{E/p}.
$$

若 $a^p\le N$，则 $N\ge p^p$，故 $B<N^{E/p}/p$ 且 $D\le N^{E/p}/p$，与左端矛盾。

若 $a^p>N$，则正整数 $a^{p-1}-b\equiv-1\pmod p$ 至少为 $p-1$。所以 $a^p-N\ge p(p-1)$。由伯努利不等式，
$$
(a^p/N)^{E/p}\ge 1+E(a^p-N)/(pN)>p,
$$
与右端矛盾。综上 $\gcd(k,n+1)=1$。

## 四、整除 $n$ 的指数素因子

若 $p\mid n$，由 $Y^p\equiv1\pmod p$ 得 $Y\equiv1\pmod p$，因而 $Y^p\equiv1\pmod{p^2}$。另一方面 $S(n)\equiv1+2n\pmod{p^2}$，故 $p^2\mid n$。

## 五、整除 $n+2$ 的指数素因子

设 $p\mid n+2$，令 $E=n+1$，$B=(n+1)^{(n+2)/p}$。此时 $p\nmid n$。第二节给出 $n=ab$，$D=a^E$。由 $D^p<Y^p-B^p=n^E$ 得 $b>a^{p-1}$。又 $a\equiv-2\pmod p$，$b\equiv1\pmod p$。因此存在正整数 $j,h$ 使

$$
a=pj-2,\quad b=a^{p-1}+ph,\quad n=a^p+aph.
$$

因 $b$ 为奇数，$a,h$ 不能同为奇数。由 $n^E\le a^E pY^{p-1}$ 和 $Y^p<2B^p$ 得
$$
(n/a^p)^E<(2p)^p n^{p-1}(1+1/n)^{(n+2)(p-1)}
<(16p)^p n^{p-1}.
$$
又 $E\log(n/a^p)\ge E(n-a^p)/n>aph$。取 $p$ 次方根得 $e^{ah}<16pn\le32p^2a^ph$。由于 $\log h\le h/2$ 且 $\log(32p^2)<2p$，
$$
ah/2<2p+p\log a\le p(1+\log(4p))+a/4.
$$
最后一步用 $\log(a/(4p))\le a/(4p)-1$。于是
$$
ah<4p(1+\log(4p))<4p(1+\operatorname{bitlength}(4p)).
$$

这给每个 $p$ 留下有限多个整数对。程序逐一验证必要条件 $S(n)^p\equiv S(n)\pmod{p^2}$，它由欧拉定理或 $p\mid Y$ 直接推出。对剩余候选寻找素数 $q=tp+1$，若 $S(n)$ 模 $q$ 非零且 $S(n)^t\not\equiv1\pmod q$，即排除该候选。程序只需求 $n$ 对模数及其欧拉函数的余数，无需展开天文数字。底数与模数不互素时利用指数至少为 2 单独处理。

**核验记录**　运行 python verify.py 1000000，遍历 78,497 个奇素数，共 21,760,351 组候选 $(p,a,h)$。仅 311 组通过模 $p^2$ 检验，全部被辅助素数排除。因此若素数 $p$ 同时整除 $k$ 与 $n+2$，则 $p>10^6$，且 $n>(p-2)^p>10^{6000000}$。

**结论范围**　任意偶数指数、与 $n+1$ 不互素的指数已排除。若 $9\mid n$，以上论证仍不能一般性地排除立方。这是原题的部分解，未证明唯一性，也未证明序列有无穷多个素数。
