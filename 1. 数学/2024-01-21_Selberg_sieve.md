---
title: "Selbergの篩"
date: "01/21/2024 12:41:29"
status: "Publish"
categories:
  - "篩法"
  - "素数"
  - "解析的整数論"
source_basename: "Selberg_sieve"
---

# Selbergの篩

Selbergの篩について解説します。
応用として双子素数の個数を計算します。

- [参考文献](#参考文献)
- [篩法の問題設定](#篩法の問題設定)
- [Selbergの上界篩](#selbergの上界篩)
- [双子素数への応用](#双子素数への応用)

## 参考文献

- [Sieve Methods (Dover Books on Mathematics) (English Edition)](https://www.amazon.co.jp/dp/B00F0WWKNS)

- [Sieves in Number Theory (Ergebnisse der Mathematik und ihrer Grenzgebiete. 3. Folge / A Series of Modern Surveys in Mathematics, 43)](https://www.amazon.co.jp/dp/3642074952)

- [解析的整数論〈1〉素数分布論 (朝倉数学大系)](https://www.amazon.co.jp/dp/425411821X)

## 篩法の問題設定

$\mathcal{A}$を整数列とし

$$
\mathcal{A}_d =\lbrace a \in \mathcal{A} \; | \; a \equiv 0 \; (\text{mod} \; d ) \rbrace
$$

とします。さらにパラメータ $z \ge 2$に対し

$$
P(z) = \prod_{ p < z } p \quad (p \text{は素数})
$$

とし $S(\mathcal{A}, z) = \sharp \lbrace a \in \mathcal{A} \; | \; (a,P(z))=1 \rbrace$とします。

目標は $S(\mathcal{A},z)$の評価です。今回はSelbergによって導入された $S(\mathcal{A},z)$の上からの評価の方法を紹介します。

もちろん $\mathcal{A}$に対してなんら仮定なしに計算することはできないので、任意の $d|P(z)$に対して

$$
{|}\mathcal{A}_d |= \frac{\rho(d)}{d} X +R_d
$$

（式1）

と書けるものと仮定して計算を行います。ここで $\rho(d)$は $0<\rho(p) < p$を満たす乗法的関数とし、$X>0$かつ $|R_d| \le \rho(d)$が成り立っているものとします。

なぜ $S(\mathcal{A}, z)$を、またなぜこのような設定で計算するかは以下の記事にて詳しく解説しています。
[Legendreの篩と篩法入門](2021-07-09_Sieve_of_Legendre.md)

注意として[Möbius関数](https://ja.wikipedia.org/wiki/%E3%83%A1%E3%83%93%E3%82%A6%E3%82%B9%E9%96%A2%E6%95%B0) $\mu(d)$の基本公式

$$
\sum_{d|n} \mu(d) =
\begin{cases}
1 \quad &(n=1) \\
0 \quad &(n\neq 1)
\end{cases}
$$

を用いると

$$
S(\mathcal{A},z) = \sum_{\substack{a \in \mathcal{A} \\ (a,P(z))=1}} 1 =\sum_{a \in \mathcal{A}} \sum_{d| (a, P(z))} \mu(d)
$$

（式2）

と書くことが出来ます。

## Selbergの上界篩

Selbergの篩はそれ単体では $S(\mathcal{A},z)$の上界のみを与えますが、特徴はその簡明さにあります。実際、Selbergの篩は次の(ほぼ)自明な不等式を基礎としています。

> **Lemma1**
>
> $\lambda_d$を $\lambda_1=1$を満たす任意の実数列とする。このとき
>
> $$
> \sum_{d|n} \mu(d) \le \left( \sum_{d|n} \lambda_d \right)^2
> $$
>
> が成立する。

**証明** $n=1$のときは両辺1となり、$n\neq 1$のときはMöbiusの基本公式から左辺が0なので自明に成立する。(QED)

Lemma1から $S(\mathcal{A},z)$を計算する方法がSelbergの篩です。$S(\mathcal{A},z)$の計算に入る前に一つ有用な反転公式を用意しておきます。

> **Lemma2**
>
> $z>0$とし数論的関数$f(d)$は $f(d)=0 \; (d\ge z)$を満たすとする。このとき
>
> $$
> g(d)=\sum_{d|n} f(n) \; \Rightarrow \; f(d) = \sum_{d|n} \mu\left(\frac{n}{d} \right) g(n)
> $$
>
> が成立する。

**証明** 整数 $d$に対して

$$
\begin{aligned}
\sum_{d|n}\mu\left( \frac{n}{d} \right) g(n) &= \sum_{d|n}\mu \left( \frac{n}{d} \right) \sum_{n|m} f(m) \\
&= \sum_{d|m}f(m) \sum_{d|n, n|m} \mu \left( \frac{n}{d} \right) \\
&= \sum_{l} f(ld) \sum_{d|n , n|ld}\mu \left(\frac{n}{d} \right) \\
&= \sum_{l}f(ld) \sum_{m|l} \mu(m)
\end{aligned}
$$

ここで3行目の和において $m=dl$、4行目の和において $n=dm$と変数変換した。最後の和はMöbius関数の基本公式から $l=1$のとき1となりそれ以外は0なので最後の行は $f(d)$に一致する。(QED)

> **Theorem3 (Selbergの篩)**
>
> $g(d) , G(z)$を
>
> $$
> g(d) = \prod_{p |d} \frac{\rho(p)}{p-\rho(p)}, \; G(z) = \sum_{\substack{d|P(z) \\ d {<}z}} g(d)
> $$
>
> と定める。このとき式(1)の下で
>
> $$
> S(\mathcal{A},z) \le \frac{X}{G(z)} + \sum_{\substack{d_1,d_2 | P(z) \\ d_1,d_2 {<} z}} \rho([d_1,d_2])
> $$
>
> が成立する。

**証明** Lemma1と式(2)から $\lambda_1=1, \lambda_d=0 \; (d\ge z \; \text{or} \; \mu(d) =0)$を満たす任意の実数列 $\lambda_d$に対し

$$
\begin{aligned}
S(\mathcal{A},z) &\le \sum_{a\in \mathcal{A}} \left(\sum_{d|a,P(z)} \lambda_d \right)^2 \\
& = \sum_{d_1, d_2} \lambda_{d_1}\lambda_{d_2} |\mathcal{A}_{[d_1,d_2]}| \\
&= XS + R
\end{aligned}
$$

（式3）

が成立。ここで

$$
S = \sum_{d_1,d_2} \lambda_{d_1}\lambda_{d_2}\frac{\rho([d_1,d_2])}{[d_1,d_2]}
$$

$$
R=\sum_{d_1,d_2} \lambda_{d_1} \lambda_{d_2} R_{[d_1,d_2]}
$$

とおいた。$\rho(d)$は乗法的関数なので

$$
\begin{aligned}
S &= \sum_{d_1,d_2} \frac{\lambda_{d_1}\rho(d_1)}{d_1} \frac{\lambda_{d_2}\rho(d_2)}{d_2} \frac{(d_1,d_2)}{\rho({(}d_1,d_2){)}} \\
&= \sum_{d_1,d_2}  \frac{\lambda_{d_1}\rho(d_1)}{d_1} \frac{\lambda_{d_2}\rho(d_2)}{d_2} \prod_{p|d_1,d_2} \left( 1+g(p)^{-1} \right) \\
&= \sum_{d_1,d_2}  \frac{\lambda_{d_1}\rho(d_1)}{d_1} \frac{\lambda_{d_2}\rho(d_2)}{d_2}\sum_{d|d_1,d_2} g(d)^{-1} \\
&= \sum_{\substack{d|P(z) \\ d{<}z}} g(d)^{-1} \left( \sum_{d|e} \frac{\lambda_{e} \rho(e)}{e} \right)^2
\end{aligned}
$$

が成立。そこで

$$
\xi_d= \sum_{d|e} \frac{\lambda_e \rho(e)}{e}
$$

とおくとLemma2から

$$
\frac{\lambda_d \rho (d)}{d} = \sum_{d|e} \mu \left( \frac{e}{d} \right) \xi_e
$$

（式4）

が成立する。したがって $\lambda_d$を決めるためには式(4)の下で

$$
S= \sum_{\substack{d|P(z)\\ d {<} z}} \frac{\xi_d^2}{g(d)}
$$

を最小にする $\xi_d$を決定すればよい。式(4)で $d=1$のときの場合にコーシー・シュワルツの不等式を用いると

$$
\begin{aligned}
1&= \left( \sum_{e}\mu (e) \xi_e \right)^2 =  \left( \sum_{e} \frac{\mu(e) \xi_e}{\sqrt{g(e)}} \sqrt{g(e)} \right)^2 \\
& \le \left(\sum_{\substack{e|P(z) \\ e {<}z }}\frac{\xi_e^2}{g(e)} \right) \left(\sum_{\substack{e|P(z) \\ e {<} z}}g(e) \right) = SG(z)
\end{aligned}
$$

したがって $\xi_d$の選び方に依らず $S \ge G(z)^{-1}$が成立するが、この不等式が等式になるように $\xi_d$を選べば最良になる。再び式(4)の $d=1$のときを用いると

$$
\begin{aligned}
S - G(z)^{-1} &= G(z)^{-1} \left(G(z) \sum_{d{<}z} \frac{\xi_d^2}{g(d)} -1 \right)\\
&= G(z)^{-1} \left(G(z) \sum_{d{<}z} \frac{\xi_d^2}{g(d)} -\sum_{d{<}z} \mu(d)\xi_d \right) \\
&= \sum_{d{<}z} \frac{\xi_d}{g(d)} \left( \xi_d - \frac{\mu(d)g(d)}{G(z)} \right)
\end{aligned}
$$

したがって $d|P(z), d{<}z$に対し

$$
\xi_d = \frac{\mu(d)g(d)}{G(z)}
$$

すなわち

$$
\begin{aligned}
\lambda_d &= \frac{d}{\rho(d)}\sum_{ \substack{e {<} z \\ d|e }} \mu\left( \frac{e}{d} \right) \frac{\mu(e)g(e)}{G(z)} \\
&= \frac{\mu(d)}{G(z)} \prod_{p|d} \frac{p}{p-\rho(p)} \sum_{\substack{m {<} z/d \\ (m,d)=1 }} \mu(m)^2 g(m)
\end{aligned}
$$

（式5）

とすれば式(3)から

$$
S(\mathcal{A},z) \le XS+R = \frac{X}{G(z)} + R
$$

が得られる。もし $|\lambda_d| \le 1$が成立すれば明らかに

$$
R \le \sum_{\substack{d_1,d_2 | P(z) \\ d_1,d_2 {<} z}} \rho ([d_1,d_2])
$$

が成立しTheorem3が成り立つことが確かめられるので、以下 $|\lambda_d| \le 1$を示す。
$\mu(d) \neq 0, d{<}z$に対し

$$
\begin{aligned}
G(z) &= \sum_{n{<}z} \mu(n)^2 g(n) \\
&= \sum_{l|d}  \sum_{\substack{n {<} z \\ (n,d)=l}}\mu(n)^2 g(n)\\
&= \sum_{l|d} \mu(l)^2 g(l) \sum_{\substack{ m{<}z/l \\ (m,d)=1}}\mu(m)^2 g(m) \\
& \ge \sum_{l|d} \mu(l)^2 g(l) \sum_{\substack{ m{<}z/d \\ (m,d)=1}}\mu(m)^2 g(m) \\
& = \prod_{p|d} \frac{p}{p-\rho(p)} \sum_{\substack{m{<}z/d \\ (m,d)=1}} \mu(m)^2 g(m)
\end{aligned}
$$

となるが最後の式は式(5)から $G(z) |\lambda_d|$に一致する。すなわち $|\lambda_d| \le 1$が得られる。(QED)

## 双子素数への応用

Selbergの篩の応用として(ちょっと一般化して)正整数 $a$に対して

$$
\pi_{2a}(x)= \sharp \lbrace p\le x-2a \; | \; p+2a : \text{素数} \rbrace
$$

の上からの評価を計算してみます[^1]。もちろん $a=1$の場合が双子素数問題に対応します。

以前、当ブログにてBrunの純正篩を紹介しました。
[Brunの純正篩](2021-08-29_Brun's_pure_sieve.md)

この記事ではBrunの純正篩を用いて

$$
\pi_2(x) \ll \frac{x}{(\log x)^2} \log \log x \quad (x\to \infty)
$$

を証明しましたが、同様の手順で

$$
\pi_{2a}(x) \ll H(a) \frac{x}{(\log x)^2} \log \log x
$$

を示すことができます。ここで $H(a)$は

$$
H(a)= \prod_{2{<}p|a} \frac{p-1}{p-2}
$$

と定義されます。[Hardy-Littlewood予想](https://ja.wikipedia.org/wiki/%E5%8F%8C%E5%AD%90%E7%B4%A0%E6%95%B0)によると任意の $a$に対して

$$
\pi_{2a}(x) = \frac{x}{(\log x)^2} \left( {\frak{S}}(a)+o(1)\right) \quad (x\to \infty)
$$

が特異級数と呼ばれる定数

$$
{\frak{S}}(a)=2H(a)\prod_{p>2} \left(1-\frac{1}{(p-1)^2} \right)
$$

に対して成り立つと予想されています。
Selbergの篩を用いるとBrunの純正篩を用いるよりも強い $\pi_{2a}(x)$の上界を導くことが出来ます。

> **Theorem4**
>
> $a {>}0$について一様に
>
> $$
> \pi_{2a}(x) \ll H(a) \frac{x}{(\log x)^2} \quad (x\to \infty)
> $$

Hardy-Littlewood予想を鑑みるとこれはOrder不等式としては最良の評価[^2]です。

Theorem4を証明するために

$$
\mathcal{A} = \lbrace n(n+2a) \; | \; n \le x -2a \rbrace
$$

とします。$2a \ge x$のとき$\pi_{2a}(x)=0$よりTheorem4は自明なので $2a < x$とします。$z\le x$ に対して $S(\mathcal{A},z)$で数えられる元は $n,n+2a$のどちらも $z$より大きい素数になるものを含むので

$$
\pi_{2a}(x) \le S(\mathcal{A},z) + \pi (z) \le S(\mathcal{A},z) +z
$$

（式6）

が成立します。またこのとき式(1)が

$$
X=x-2a, \; \rho(p)=
\begin{cases}
1 \quad (p\; | \; 2a) \\
2 \quad (p\nmid 2a)
\end{cases}
$$

で成立することが簡単に確かめられます。この設定でTheorem3を用いれば式(6)から $z\le x$に対して

$$
\pi_{2a}(x) \le \frac{X}{G(z)} + \sum_{\substack{d_1,d_2 | P(z) \\ d_1,d_2 {<} z}}\rho([d_1,d_2]) +z
$$

（式7）

なので以下右辺を計算していきます。

> **Lemma5**
>
> $$
> \sum_{\substack{d_1,d_2 | P(z) \\ d_1,d_2 {<} z}}\rho([d_1,d_2]) \ll z^2(\log z)^2
> $$

**証明** $\tau(d)$を約数個数関数、$\nu(d)$を $d$の素因数の個数としたとき $\mu(d) \neq 0$なら $\tau(d) = 2^{\nu(d)}$が成立する。従って $d_1,d_2|P(z)$のとき

$$
\rho([d_1,d_2]) \le 2^{\nu( [d_1,d_2])} \le 2^{\nu(d_1)+\nu(d_2)} =\tau(d_1) \tau(d_2)
$$

が得られる。これより

$$
\sum_{\substack{d_1,d_2 | P(z) \\ d_1,d_2 {<} z}}\rho([d_1,d_2]) \le \left( \sum_{d{<} z} \mu(d)^2\tau(d)\right)^2
$$

となるが[約数個数関数の平均値評価](2020-04-07_the-number-of-product-expression.md)より右辺は $\ll z^2(\log z)^2$である。(QED)

$G(z)$の評価のために一つ補題を用意します。

> **Lemma6**
>
> ある定数 $A{>}0$が存在して任意の自然数 $n \ge 1$に対して
>
> $$
> \sum_{p{<}z} \frac{\rho(p)}{p} (\log p)^n \le \frac{2}{n}(\log z)^n +A (\log z)^{n-1}
> $$
>
> が成立する。

**証明**  $n=1$のとき $2 \ge w \ge z$に対して

$$
\sum_{w\le p {<} z} \frac{\rho(p)}{p}\log p \le 2\sum_{w \le p {<} z} \frac{\log p}{p}
$$

であるが[Mertensの第一定理](https://ja.wikipedia.org/wiki/%E3%83%A1%E3%83%AB%E3%83%86%E3%83%B3%E3%82%B9%E3%81%AE%E5%AE%9A%E7%90%86)から右辺は

$$
=2\log z - 2\log w +O(1) = 2\log \frac{z}{w} +O(1)
$$

となる。特にある定数 $A>0$が存在して

$$
\sum_{w\le p {<} z} \frac{\rho(p)}{p}\log p \le 2\log \frac{z}{w} +A
$$

（式8）

が成立する。$w=2$とすれば $n=1$の場合が得られる。
$n\ge 2$のとき[Abelの公式](https://ja.wikipedia.org/wiki/%E3%82%A2%E3%83%BC%E3%83%99%E3%83%AB%E3%81%AE%E7%B7%8F%E5%92%8C%E5%85%AC%E5%BC%8F)を適用すると

$$
\begin{aligned}
\sum_{p {<} z} \frac{\rho(p)}{p}(\log p)^n & = \left( \sum_{p {<} z} \frac{\rho(p)}{p}\log p \right) (\log z)^{n-1} \\
& \quad - \int_1^z \left(\sum_{ p {<} t } \frac{\rho(p)}{p} \log p \right) \frac{d(\log t)^{n-1}}{dt}\; dt \\
&= \int_1^z \left( \sum_{t \le p {<} z} \frac{\rho(p)}{p}\log p \right) \frac{d (\log t)^{n-1}}{dt} \; dt
\end{aligned}
$$

と書ける。従って式(8)を用いれば

$$
\begin{aligned}
\sum_{p {<} z} \frac{\rho(p)}{p}(\log p)^n & \le \int_1^z \left( 2\log \frac{z}{t} +A \right) \frac{d (\log t)^{n-1}}{dt} \; dt \\
& = \frac{2}{n}(\log z)^n +A (\log z)^{n-1}
\end{aligned}
$$

が得られる。(QED)

> **Lemma7**
>
> $z\ge2$に対して
>
> $$
> W(z) = \prod_{p{<}z} \left(1-\frac{\rho(p)}{p}\right)
> $$
>
> と定める。このとき
>
> $$
> \frac{1}{G(z)} \ll W(z)
> $$
>
> が成立する。

**証明** $2\le  z \le x$[^3]に対し

$$
G(x,z)=\sum_{\substack{d|P(z) \\ d {<} x}}g(d)
$$

とする[^4]。定義から

$$
\frac{1}{W(z)} = \prod_{p {<} z} \left( 1+g(p) \right) =\sum_{d|P(z)} g(d)
$$

なので

$$
\frac{1}{W(z)} - G(x,z) = \sum_{\substack{d \ge x  \\ d|P(z)}} g(d)
$$

が得られるがパラメータ $0 {<} s {<} 1$に対して右辺の和において $(d/x)^{1-s} \ge 1$が成り立つことに注意して右辺を

$$
\le  \sum_{d|P(z)} g(d) \left(\frac{d}{x}\right)^{1-s} = x^{s-1} \prod_{p {<} z} \left( 1+ g(p)p^{1-s} \right)
$$

と評価する。得られた不等式の両辺に $W(z)$をかけて整理すれば

$$
\begin{aligned}
1-W(z)G(x,z) &\le x^{s-1}W(z) \prod_{p {<} z} \left( 1+ g(p)p^{1-s} \right) \\
&=x^{s-1} \prod_{p {<} z} \left(1-\frac{\rho(p)}{p} + \frac{\rho(p)}{p^s} \right) \\
&=\text{exp} \left( -(s-1)\log x +\sum_{p{<} z} \log \left( 1+\frac{\rho(p)}{p^s} - \frac{\rho(p)}{p} \right) \right)\\
&\le \text{exp} \left( -(s-1)\log x +\sum_{p{<} z}\rho (p) \left( \frac{1}{p^s}-\frac{1}{p}\right) \right)
\end{aligned}
$$

（式9）

と評価できる。ただし最後の行で不等式 $\log (1+x) \le x \; (x>0)$を用いた。ここで指数関数のマクローリン展開を用いて

$$
\begin{aligned}
\frac{1}{p^s} -\frac{1}{p} &= \frac{1}{p} \left( \text{exp} \left( (1-s)\log p \right) -1 \right) = \frac{1}{p} \sum_{n=1}^{\infty} \frac{(1-s)^n (\log p)^n}{n!}
\end{aligned}
$$

と書けることとLemma6を用いると

$$
\begin{aligned}
\sum_{p {<} z} \rho(p) \left( \frac{1}{p^s} - \frac{1}{p} \right) &= \sum_{n=1}^{\infty} \frac{(1-s)^n }{n!} \sum_{p {<} z} \frac{\rho(p)}{p}(\log p)^n \\
&\le \sum_{n=1}^{\infty} \frac{(1-s)^n }{n!}\left( \frac{2}{n} (\log z)^n + A (\log z)^{n-1} \right)
\end{aligned}
$$

さらに $1-s = (\log z)^{-1}$とすると最後の式は

$$
\begin{aligned}
&\le 2 \sum_{n=1}^{\infty} \frac{1}{n!n} + \frac{A}{\log z} \sum_{n=1}^{\infty} \frac{1}{n!} \\
&\le 4 \sum_{n=1}^{\infty} \frac{1}{(n+1)!} + \frac{A}{\log 2} \sum_{n=1}^{\infty} \frac{1}{n!} \\
&\le 4 \sum_{n=0}^{\infty} \frac{1}{n!} + \frac{A}{\log 2} \sum_{n=0}^{\infty} \frac{1}{n!} =4e +\frac{Ae}{\log 2}
\end{aligned}
$$

と評価できる。ただし二行目で不等式 $n^{-1} \le 2(n+1)^{-1}$を用いた。この不等式を式(9)に代入すれば $2\le z \le x$で

$$
1-W(z)G(x,z) \le \text{exp} \left( -\frac{\log x}{\log z} +4e +\frac{Ae}{\log 2} \right)
$$

が得られる[^5]。この評価において

$$
c= 4e +\frac{Ae}{\log 2} + \log 2 ,  \; x= z^c
$$

とすれば

$$
W(z)G\left( z^c, z\right) \ge \frac{1}{2} \gg 1
$$

（式10）

が成立する。
ここから$G(z)^{-1}$を評価する。自明に $G(z) \ge G(z,z^{1/c})$なので式(10)を用いれば

$$
\frac{1}{G(z)} \le \frac{1}{W(z^{1/c})G(z.z^{1/c})}\frac{W(z^{1/c})}{W(z)}W(z) \ll \frac{W(z^{1/c})}{W(z)}W(z)
$$

が成立。$\rho(p) \le 2$に注意して

$$
\begin{aligned}
\frac{W(z^{1/c})}{W(z)} &\le \prod_{z^{1/c} \le p {<} z} \left(1-\frac{2}{p} \right)^{-1} \ll \prod_{z^{1/c} \le p {<} z}  \left(1-\frac{1}{p}\right)^{-2}
\end{aligned}
$$

と評価できるが最後の積は[Mertensの第三定理](https://ja.wikipedia.org/wiki/%E3%83%A1%E3%83%AB%E3%83%86%E3%83%B3%E3%82%B9%E3%81%AE%E5%AE%9A%E7%90%86)から $O(1)$である。したがって

$$
\frac{1}{G(z)} \ll W(z)
$$

が得られる。(QED)

以上で準備完了です。Theorem4を証明します。

**Theorem4の証明** 不等式(7)及びLemma5とLemma7から

$$
\pi_{2a}(x) \ll XW(z)+z^2(\log z)^2
$$

が成立。$W(z)$は定義から

$$
\begin{aligned}
W(z) &=\frac{1}{2} \prod_{\substack{2{<} p {<} z \\ p|2a}} \frac{p-1}{p-2} \prod_{2 {<}p {<} z} \left(1-\frac{2}{p}\right) \\
&\ll \prod_{2 {<} p|2a}\frac{p-1}{p-2} \prod_{2 {<} p {<} z} \left(1-\frac{1}{p}\right)^2
\end{aligned}
$$

なので再びMertensの第三定理より $W(z)\ll H(a)(\log z)^{-2}$と評価できる。すなわち

$$
\pi_{2a}(x) \ll H(a)\frac{X}{(\log z)^2} +z^2(\log z)^2
$$

が得られる。$z=x^{1/4}$とすれば

$$
\pi_{2a}(x) \ll H(a) \frac{X}{(\log x)^2} +x^{1/2}(\log x)^2 \ll H(a) \frac{x}{(\log x)^2}
$$

となりTheorem4が示される。(QED)

[^1]: 計算する内容は双子素数の場合とほぼ同じだが、例えば以下のような応用が効く。 [双子素数予想に関するErdősの結果](2024-01-21_small_gap_of_Erdos.md)
[^2]: Order不等式なので特異級数 ${\frak{S}}(a)$に現れる絶対収束する無限積の部分は無視して考える。
[^3]: ここの $x$は既出の $\pi_{2a}(x)$に出てきた $x$とは違うもの
[^4]: $G(z)=G(z,z)$では無く $G(x,z)$を評価するのは、後述するようにここでの方法では $x$が $z$と比較して大きいときにしか有効な不等式を導けないから
[^5]: 自明に $W(z)G(x,z) \ge 0$なのでこの評価において右辺が1以上だと自明な結果しか得られない。従って $x$を $z$より大きくとる必要がある
