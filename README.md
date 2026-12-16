# Perfect powers in a sequence of consecutive bases

**[Smart-turtle](https://github.com/Smart-turtle) · Research notes · 16 December 2026**

[Original question on MathOverflow](https://mathoverflow.net/questions/518465) · [中文摘要](#中文摘要) · [Report an error or an earlier reference](https://github.com/Smart-turtle/mo-518465/issues)

Can $S(n)=n^{n+1}+(n+1)^{n+2}$ be a perfect power other than $S(1)=9$? These notes give two partial results. **The uniqueness question remains open in this work.**

| Research note | English | 中文 |
| --- | --- | --- |
| Restrictions on the exponent | [PDF](proof-en.pdf) · [Markdown](proof-en.md) | [PDF](proof-zh.pdf) · [Markdown](proof-zh.md) |
| Density of exceptional inputs | [PDF](density/density-en.pdf) · [Markdown](density/density-en.md) | [PDF](density/density-zh.pdf) · [Markdown](density/density-zh.md) |

## Results and limits

1. If $n>1$ and $S(n)=y^k$ with integer $k\ge 2$, the first note shows that $k$ must be odd and coprime to $n+1$. Any prime dividing both $k$ and $n$ must divide $n$ at least twice. A finite calculation also rules out primes up to one million dividing **both** $k$ and $n+2$. This cutoff applies only to that last condition. For example, the argument leaves the general cube case with $9\mid n$ unresolved.
2. The second note treats $F_a(n)=n^{n+a}+(n+1)^{n+a+1}$ for each fixed positive integer $a$. It gives a bound of $O_a(N/\log\log N)$ on the number of inputs up to $N$ producing a prime or a perfect power. The proof counts prime divisors of multiplicity one and estimates the dependence between different primes. A set of density zero can still be infinite.

## 中文摘要

第一份研究稿排除了 $n>1$ 的所有平方解和偶数指数解，并给出奇素数指数的必要条件。百万上限只针对同时整除 $k$ 和 $n+2$ 的素数。第二份研究稿证明，对任意固定正整数 $a$，使 $F_a(n)$ 取素数值或完全幂值的输入集合均具有自然密度零。原题取 $a=1$。这些结果仍允许无限多个例外，尚未解决原题的唯一性猜想。

## Reproduce the checks

Use Python 3.9 or newer with assertions enabled. All scripts use the standard library. From the repository root run

~~~sh
python audit.py
python verify.py 10000
python density/check_density.py
~~~

For the full finite computation in the first note run

~~~sh
python verify.py 1000000
~~~

The full run checked 78,497 odd primes and 21,760,351 candidate triples. Of these, 311 passed the first modular test. Auxiliary primes excluded all 311. The audit compares the modular implementation with direct enumeration in small cases and tests squares for inputs from 2 through 2,000. The density script checks the residue classes, lifts and pairwise counting formulas for four shifts and primes below 150. These finite checks cannot establish the asymptotic theorem on their own.

The LaTeX sources are included alongside the PDFs. Run XeLaTeX on each source in its own directory. To regenerate the sources from Markdown, run the local typeset.py in each directory first. Chinese typesetting uses ctex and Fandol fonts.

## Attribution and review

Smart-turtle initiated the project and authorized publication. OpenAI Codex derived the mathematical arguments, wrote the notes and code, and ran the checks. Neither note has undergone independent peer review or formal proof verification. Corrections and references to prior work are welcome.

本项目由 Smart-turtle 发起并授权发布。OpenAI Codex 负责数学推导、撰稿、编程和计算核验。两份研究稿均未经独立同行评审或形式化证明验证，欢迎提出更正及已有文献。
