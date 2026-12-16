# 连续底数幂和中恰好出现一次的素因子

[原题 MO 518465](https://mathoverflow.net/questions/518465) 的部分结果。OpenAI Codex 推导并编写核验程序，未经独立评审。

**定理**　固定整数 $a\ge1$，令 $F(n)=n^{n+a}+(n+1)^{n+a+1}$。存在常数 $c>0$，使得在 $1\le n\le N$ 中，除至多 $O_a(N/\log\log N)$ 个例外，均有
$$
\#\{p\le N^{1/8}:p\text{ 为素数},\ p\mid F(n),\ p^2\nmid F(n)\}\ge c\log\log N.
$$

因此使 $F(n)$ 为完全幂的输入集合和使其为素数的输入集合都具有自然密度零。前者只需一个恰好出现一次的素因子即可排除，后者有两个不同的素因子即可排除。密度零仍允许无限多个例外。原题对应 $a=1$。

## 一、选取周期事件

只用满足 $p\nmid a$ 的奇素数。令 $m_p=p(p-1)$。当 $n\not\equiv0,-1\pmod p$ 时，取 $u=n/(n+1)\in\mathbb F_p$。除以 $(n+1)^{n+a}$ 可得
$$
p\mid F(n)\quad\Longleftrightarrow\quad u^{n+a}(u-1)=1.
$$
令 $A_p$ 表示这个等式成立且 $u$ 为原根的事件。每个原根唯一确定 $n\equiv u/(1-u)\pmod p$，又由离散对数唯一确定 $n\bmod(p-1)$。故它对应模 $m_p$ 的一个剩余类。记这些剩余类为 $R_p$，其个数为 $r_p=\varphi(p-1)$，密度为 $\delta_p=r_p/m_p$。

令 $M(X)=\sum_{p\le X}\delta_p$。证明 $M(X)\asymp\log\log X$。对 $Y<p\le2Y$ 的素数，考虑 $W(p)=\sum_{\ell\mid p-1,\ \ell\text{ 为素数}}1/\ell$。当 $\ell\le\sqrt Y$ 时，Brun–Titchmarsh 不等式 [1] 给出
$$
\pi(2Y;\ell,1)\ll Y/((\ell-1)\log Y).
$$
由素数定理 [2]，这部分对 $W$ 的平均贡献为 $O(\sum_\ell 1/(\ell(\ell-1)))=O(1)$。更大的素因子至多有两个。因此至少一半的素数满足 $W(p)$ 有统一上界，进而 $\varphi(p-1)/(p-1)\ge\exp(-2W(p))\gg1$。此区间贡献至少为常数乘以 $1/\log Y$。由 $\delta_p\le1/p$ 和素数定理也得同阶上界。取 $Y$ 为连续的 2 的幂求和即可，略去有限个素数不影响结论。

## 二、指数的剩余类分布

记 $\tau$ 为正因数个数函数。对任意 $d\mid q-1$ 及任意剩余类 $b\bmod d$，有一致估计
$$
\#\{n\in R_q:n\equiv b\bmod d\}
=\frac{r_q}{d}+O(\tau(q-1)\sqrt q). \tag{1}
$$
事实上，对原根 $u$，有 $u^{b+a}(u-1)=u^{b-n}$。所以所求条件等价于左边为 $d$ 次幂。将 $\chi(u^{b+a}(u-1))$ 对满足 $\chi^d=1$ 的 $d$ 个乘法特征取平均。平凡特征给出主项。对于其余各项，利用
$$
1_{\operatorname{ord}(u)=q-1}=\sum_{h\mid q-1}\mu(h)1_{u^{(q-1)/h}=1},
\qquad
1_{u^{(q-1)/h}=1}=\frac1h\sum_{\psi^h=1}\psi(u).
$$
对 $u\ne0,1$ 求和得到由 $\psi\chi^{b+a}$ 和 $\chi$ 构成的 Jacobi 和，另乘模为 1 的因子。由于第二个特征非平凡，即使第一个特征或两者之积平凡，绝对值也至多为 $\sqrt q$ [3]。对 $h$ 求和即得式 (1)。

## 三、两个素数之间的相关性

若 $p<q$，则 $q\nmid m_p$。故 $g=\gcd(m_p,m_q)=\gcd(m_p,q-1)$，特别是 $g\mid q-1$。这也包括 $p\mid q-1$ 的情形。由式 (1)，$R_p$ 的每个剩余类在 $R_q$ 中有 $r_q/g+O(\tau(q-1)\sqrt q)$ 个相容的类。每一对相容的类唯一确定模 $m_pm_q/g$ 的一个类。故联合密度 $D_{pq}$ 满足
$$
|D_{pq}-\delta_p\delta_q|\ll \frac{g\,\tau(q-1)}{p\,q^{3/2}}. \tag{2}
$$

式 (2) 的右边对全部素数对可求和。固定 $p<2Q$，由 $g=\sum_{d\mid g}\varphi(d)$，把 $q$ 的计数放宽到 $2$ 至 $2Q$ 的所有整数可得
$$
\sum_{Q<q\le2Q,\ q>p}g
\le\sum_{d\mid m_p}\varphi(d)\left\lfloor\frac{2Q-1}{d}\right\rfloor
\le2Q\tau(m_p).
$$
对任意 $\epsilon>0$ 有 $\tau(t)\ll_\epsilon t^\epsilon$，因为对充分大的素数 $\ell$ 有 $j+1\le\ell^{j\epsilon}$，有限个小素数分别补上常数即可。对 $\tau(q-1)$ 和 $\tau(m_p)$ 取 $\epsilon=1/12$，并用 $m_p<4Q^2$ 及 $\sum_{p<2Q}1/p=O(\log(2Q))$。该区间的总误差为 $O(Q^{-1/4}\log(2Q))$。对 $Q$ 取 2 的幂求和，级数收敛。

## 四、排除被平方整除的情形

每个 $R_p$ 中的类在模 $pm_p$ 的 $p$ 个提升中恰有一个使 $p^2\mid F(n)$。事实上，平移量 $s=tm_p$ 不会改变指数模 $\varphi(p^2)$ 的值，两个底数又均为单位。先把指数还原，再作二项式展开得
$$
F(n+s)\equiv F(n)+s\left((n+a)n^{n+a-1}+(n+a+1)(n+1)^{n+a}\right)\pmod{p^2}.
$$
代入 $F(n)\equiv0\bmod p$，括号内的系数模 $p$ 为 $-a(n+1)^{n+a}/n\ne0$。于是 $t\bmod p$ 唯一，故 $A_p$ 与 $p^2\mid F(n)$ 同时发生的密度为 $\delta_p/p$。

## 五、从周期密度到有限区间

在 $1,\dots,N$ 上均匀取 $n$，取 $X=N^{1/8}$。令 $T=\sum_{p\le X}1_{A_p}$，令 $U$ 只计其中还满足 $p^2\mid F(n)$ 的项。周期为 $m$ 的事件，其有限区间概率与周期密度相差至多 $m/N$。因此
$$
\mathbb ET=M(X)+O(X^3/N),\qquad
\mathbb EU\le\sum_{p\le X}\delta_p/p+O(X^4/N)=O(1).
$$
每对事件的联合周期至多为 $X^4$，每个协方差换成周期密度的对应式产生 $O(X^4/N)$ 的误差。对角项方差不超过各自的期望。因此由式 (2) 得
$$
\operatorname{Var}(T)\le\mathbb ET+O(1)+O(X^6/N)=O(M(X)).
$$
分别对 $T<M(X)/2$ 和 $U>M(X)/4$ 应用切比雪夫不等式与马尔可夫不等式，例外概率合计为 $O(1/M(X))$。其余情形均有 $T-U\ge M(X)/4$，即得定理。

## 参考资料

[1] [Brun–Titchmarsh 不等式](https://en.wikipedia.org/wiki/Brun%E2%80%93Titchmarsh_theorem)。

[2] [素数定理](https://mathworld.wolfram.com/PrimeNumberTheorem.html)。

[3] K. Conrad, [Gauss and Jacobi sums on finite fields and Z/mZ](https://kconrad.math.uconn.edu/blurbs/gradnumthy/Gauss-Jacobi-sums.pdf)，第 2 节。
