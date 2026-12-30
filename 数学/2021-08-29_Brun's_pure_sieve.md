---
title: "Brunの純正篩"
date: "08/29/2021 13:09:52"
status: "Publish"
categories:
  - "整数論"
  - "篩法"
  - "素数"
  - "解析的整数論"
source_basename: "Brun's_pure_sieve"
---

# Brunの純正篩

以前の記事で篩法の根底にある考え方を紹介しました。
[Legendreの篩と篩法入門](2021-07-09_Sieve_of_Legendre.md)

今回はEratosthenesの篩を用いて初めて非自明な結果を導くことに成功したViggo Brunによる方法を紹介し、**Brunの定理**(双子素数の逆数和が収束すること)の証明を与えます。

この記事の4,5,6節(目次で☆のついてるところ)ではBrunの純正篩の計算を詳しく解説しました。特に6節では篩法を用いて **$n,n+2$の素因数の個数を評価する方法**について紹介します。
一方で細かい計算や応用はさておいてBrunの定理の証明を手早く読みたかったり忙しくて細かいところが追えない人向けに**7節では3節の結果から直接Brunの定理を導く方法**を紹介します。

- [参考文献](#参考文献)
- [篩の問題設定](#篩の問題設定)
- [Brunの純正篩](#brunの純正篩)
- [応用ための準備☆](#応用ための準備)
- [双子素数の個数の上からの評価☆](#双子素数の個数の上からの評価)
- [n,n+2の素因数の個数について☆](#nn2の素因数の個数について)
- [Brunの定理の別証明](#brunの定理の別証明)
- [おわりに](#おわりに)

## 参考文献

この記事の大筋は(1)を、7節におけるBrunの定理の証明は(2)を参考にしました。

**(1) Sieve Methods**
**kindle版**

- [Sieve Methods (Dover Books on Mathematics) (English Edition)](https://www.amazon.co.jp/dp/B00F0WWKNS)

**ペーパーバック版**

- [Sieve Methods (Dover Books on Mathematics)](https://www.amazon.co.jp/dp/0486479390)

**(2) 解析的整数論〈1〉素数分布論 (朝倉数学大系)**

- [解析的整数論〈1〉素数分布論 (朝倉数学大系)](https://www.amazon.co.jp/dp/425411821X)

## 篩の問題設定

$\mathcal{A}$を任意の有限な長さの整数列とし、$z\ge 2$に対し $P(z)$を $z$以下の素数積とします。このとき

$$
S(\mathcal{A},z)=\sharp \lbrace a \in \mathcal{A} | (a,P(z))=1\rbrace
$$

を評価することが篩法の目標です。$S(\mathcal{A},z)$が双子素数問題などに関わる様子は[以前の記事](2021-07-09_Sieve_of_Legendre.md)で紹介しました。Legendreの篩とは$d|P(z)$に対して

$$
\mathcal{A}_d=\lbrace a\in \mathcal{A}| a \equiv 0 \; (\mathrm{mod} \; d) \rbrace
$$

とすると

$$
S(\mathcal{A},z)=\sum_{d|P(z)}\mu (d) |\mathcal{A}_d|
$$

が成りたつというものでした。

なんの仮定もなしに $S(\mathcal{A},z)$を計算することはできないので、何らかしらの乗法的関数 $\rho(d)$と $X>0$に対して

$$
| \mathcal{A}_d|=\frac{\rho (d)}{d} X +R_d \quad (|R_d|\le \rho (d), d|P(z))
$$

（式1）

が成り立つことを仮定します。

この仮定のもとでLegendreの篩から

$$
S(\mathcal{A},z)=X\sum_{d|P(z)}\frac{\mu(d)\rho(d)}{d}+O\left( \sum_{d|P(z)}|R_d|\right)
$$

が得られるわけですが、このままでは**残余項の和が長すぎて有効な結果が得られない**ことがこれまでの問題点でした。

## Brunの純正篩

Legendreの篩における難点を解消した史上初の方法が**Brunの純正篩**[^1]です。

> **Theorem1(Brunの純正篩)**
>
> 任意の整数 $s,n\ge 1$に対して
>
> $$
> \sum_{\substack{d|n \\ \nu (d) \le 2s-1}} \mu(d) \le \sum_{d|n} \mu(d) \le \sum_{\substack{d|n \\ \nu (d) \le 2s}} \mu (d)
> $$
>
> が成立する。ここで $\nu(d)$は $d$の相異なる素因数の個数を表す。

パッと見でこの不等式が $S(\mathcal{A},z)$に与える影響はわかりづらいですが、それは後で説明することにしてまず不等式を証明します。

**証明**　$n=1$のときは全て1になるから $n>1$とする。Möbius関数の基本公式から

$$
\sum_{d|n}\mu(d)=0 \quad (n>1)
$$

なので $\sigma^{(k)} (n)$を

$$
\sigma^{(k)}(n)=\sum_{\substack{d|n \\ \nu (d) \le k-1}}\mu(d)
$$

（式2）

とすると目標の不等式は

$$
(-1)^k\sigma^{(k)}(n)\le 0
$$

（式3）

と同値である。
次に$n>1$を固定して $k$に関する数学的帰納法により

$$
\sigma^{(k)}(n)=(-1)^{k-1}\binom{\nu(n)-1}{k-1} \quad (k \le \nu(n))
$$

（式4）

を示す。$k=1$のときは両辺1となるのでok。$k < \nu(n)$で成立していると仮定する。このとき二項係数に関する公式

$$
\binom{\nu(n)}{k}=\binom{\nu(n)-1}{k-1}+\binom{\nu(n)-1}{k}
$$

を用いると

$$
\begin{aligned}
\sigma^{(k+1)}(n)&=\sigma^{(k)}+\sum_{\substack{d|n \\ \nu(d)=k}} \mu(d) \\
&=(-1)^{k-1}\binom{\nu(n)-1}{k-1}+(-1)^k\binom{\nu(n)}{k} \\
&=(-1)^k\binom{\nu(n)-1}{k}
\end{aligned}
$$

となる。したがって全ての $k$で式(4)が示された。
$\nu(n) < k$ときはMöbius関数の基本公式と式(2)より $\sigma^{(k)}(n)=0$である。$\nu(n) \ge k$のときは式(4)より

$$
(-1)^k\sigma^{(k)}(n)=-\binom{\nu(n)-1}{k-1} <0
$$

したがって式(3)が成立する。(QED)

Theorem1を $S(A,z)$の評価とつなげる方法を紹介します。任意の $a\in \mathcal{A}$に対して $n=(a,P(z))$と定めてTheorem1を用いると

$$
\sum_{\substack{d|(a,P(z)) \\ \nu(d)\le 2s-1}}\mu(d) \le \sum_{d|(a,P(z))} \mu(d) \le \sum_{\substack{d|(a,P(z)) \\ \nu(d) \le 2s}}\mu(d)
$$

が得られます。この不等式を $a\in \mathcal{A}$の元全体に渡って足し合わせて和の順序を交換することにより

$$
\sum_{\substack{d|P(z) \\ \nu(d) \le 2s-1}}\mu(d) |\mathcal{A}_d|
\le \sum_{d|P(z)} \mu(d) |\mathcal{A}_d|
\le \sum_{\substack{d|P(z) \\ \nu(d) \le 2s }} \mu(d) |\mathcal{A}_d|
$$

不等式の真ん中はLegendreの篩により $S(\mathcal{A},z)$と一致することがわかるのでTheorem1の系として次が得られます。

> **Corollary2**
>
> 任意の整数列 $\mathcal{A}$、$z\ge 2$と 整数 $s\ge 1$に対して
>
> $$
> \sum_{\substack{d|P(z) \\ \nu(d) \le 2s-1}}\mu(d) |\mathcal{A}_d|
> \le S(\mathcal{A},z)
> \le \sum_{\substack{d|P(z) \\ \nu(d) \le 2s }} \mu(d) |\mathcal{A}_d|
> $$
>
> が成立する。

## 応用ための準備☆

Corollary2より $S(\mathcal{A},z)$の上下からの評価は

$$
S_r(\mathcal{A},z)=\sum_{\substack{d|P(z) \\ \nu(d)\le r-1}}\mu(d) |\mathcal{A}_d| \quad (r \in \mathbb{Z}_>1)
$$

の評価に帰着されます。ここでは具体的な問題に取り組むための準備として $S_r(\mathcal{A},z)$を計算します。式(1)を用いて

$$
\begin{aligned}
S_r(\mathcal{A},z) &=X\sum_{\substack{d|P(z) \\ \nu(d) \le r-1}}\frac{\mu(d) \rho (d)}{d}+O\left( \sum_{\substack{d|P(z)\\ \nu(d) \le r-1}}|R_d| \right) \\
&=: XS_r^{(1)}(\mathcal{A},z)+O\left( \sum_{\substack{d|P(z)\\ \nu(d) \le r-1}}|R_d| \right)
\end{aligned}
$$

という形に分解しておきます。

まず二つほど基礎的な不等式を用意します。

> **Lemma3**
>
> $\sigma^{(k)}(n)$を式(2)で定義したものとする。このとき
>
> $$
> | \sigma^{(k)}(n) | \le \binom{\nu(n)}{k} \quad (n>1, k \le \nu(n))
> $$
>
> が成立する。

**証明**式(4)を用いれば

$$
| \sigma^{(k)}(n) | \le \binom{\nu(n)-1}{k-1} \le \binom{\nu(n)}{k}
$$

となる。(QED)

> **Lemma4**
>
> 正整数$r\ge1$に対して
>
> $$
> \frac{1}{r!} \le \left( \frac{e}{r} \right)^r
> $$
>
> が成立。

**証明** 目標の不等式の対数をとって

$$
\sum_{k=1}^r \log k \ge r\log r-r
$$

を示せばよい。これは積分を用いて

$$
\sum_{k=1}^r\log k \ge \int_1^r \log t \; dt \ge r\log r-r
$$

とすれば得られる。(QED)

つづいて$S_r^{(1)}(\mathcal{A},z)$について考えていきます。[Legendreの篩の解説](2021-07-09_Sieve_of_Legendre.md)でみたように、$S(\mathcal{A},z)$の主要項は

$$
X \prod_{p\le z} \left( 1-\frac{\rho(p)}{p}\right)=: XW(z)
$$

で与えられる(と考えられる)ことがわかります。そこでこの素数に渡る積が0にならないように新たに

$$
0\le \frac{\rho(p)}{p} <1 \quad (p \le z)
$$

（式5）

を仮定して計算します。

> **Lemma5**
>
> $\sigma^{(r)}(n)$を式(2)で定義した関数とし、さらに式(5)を仮定する。このとき
>
> $$
> S_r^{(1)}(\mathcal{A},z)=W(z)\left( 1+ \sum_{\substack{\delta|P(z)\\ \delta > 1}}\sigma^{(r)}(\delta) g(\delta) \right)
> $$
>
> が成立する。ここで
>
> $$
> g(\delta)=\prod_{p|\delta} \frac{\rho(p)}{p-\rho(p)} \quad (\delta| P(z))
> $$
>
> とする。

※仮定(5)より $g(\delta)$はwell-defined

**証明**　$\chi^{(r)}(n)$を

$$
\chi^{(r)}(n)=
\begin{cases}
1\quad &(\nu(n)\le r-1) \\
0\quad &(\nu(n)\ge r)
\end{cases}
$$

と定めると $\sigma^{(r)}(n)=\sum_{d|n}\mu(d)\chi^{(r)}(d)$なので[Möbiusの反転公式](2020-04-05_Dirichlet-convolution-product.md)から

$$
\mu(n)\chi^{(r)}(n)=\sum_{d|n} \mu\left( \frac{n}{d}\right) \sigma^{(r)}(d)
$$

が得られる。これを用いると

$$
\begin{aligned}
S_r^{(1)}(\mathcal{A},z)&=\sum_{d|P(z)}\mu (d)\chi^{(r)}(d) \frac{\rho(d)}{d} \\
&=\sum_{d|P(z)} \frac{\rho(d)}{d} \sum_{\delta |d}\mu \left(\frac{d}{\delta}\right) \sigma^{(r)}(\delta) \\
&=\sum_{\delta|P(z)} \sigma^{(r)}(\delta) \sum_{\substack{d|P(z) \\ \delta|d}} \mu\left(\frac{d}{\delta} \right)\frac{\rho(d)}{d}
\end{aligned}
$$

$d=t\delta\; (t|P(z)/\delta)$と置けば

$$
\begin{aligned}
&=\sum_{\delta|P(z)} \frac{\sigma^{(r)}(\delta)\rho(\delta)}{\delta} \sum_{t|P(z)/\delta} \frac{\mu(t)\rho(t)}{t} \\
&=\sum_{\delta|P(z)}  \frac{\sigma^{(r)}(\delta)\rho(\delta)}{\delta} \prod_{p|P(z)/\delta} \left(1-\frac{\rho(p)}{p}\right)
\end{aligned}
$$

が得られる。さらに $\delta|P(z)$に対し

$$
\begin{aligned}
\frac{\rho(\delta)}{\delta}\prod_{p|P(z)/\delta} \left(1-\frac{\rho(p)}{p}\right)&＝W(z) \prod_{p|\delta}\frac{\rho(p)}{p}\cdot \frac{p}{p-\rho(p)}\\
&=W(z)g(\delta)
\end{aligned}
$$

であるから

$$
\begin{aligned}
S_r^{(1)}(\mathcal{A},z)&=W(z)\sum_{\delta|P(z)}\sigma^{(r)}(\delta) g(\delta) \\
&=W(z)\left( 1+ \sum_{\substack{\delta|P(z)\\ \delta > 1}}\sigma^{(r)}(\delta) g(\delta) \right)
\end{aligned}
$$

が得られる。(QED)

Lemma5で現れた和

$$
\sum_{\substack{\delta|P(z)\\ \delta > 1}}\sigma^{(r)}(\delta) g(\delta)
$$

を評価します。

> **Lemma6**
>
> Lemma5と同じ条件のもとで
>
> $$
> \sum_{\substack{\delta|P(z)\\ \delta > 1}}\sigma^{(r)}(\delta) g(\delta) =O\left(\frac{1}{r!} \left(\sum_{p\le z}g(p)\right)^r \mathrm{exp}\left(\sum_{p\le z}g(p) \right) \right)
> $$

**証明** Lemma3を用いれば

$$
\begin{aligned}
\left| \sum_{1 < \delta|P(z)}\sigma^{(r)}(\delta)g(\delta) \right| &\le \sum_{\substack{1<\delta|P(z) \\ \nu(\delta) \ge r}}\binom{\nu(\delta)}{r}g(\delta) \\
&=\sum_{m=r}^{\nu (P(z))}\binom{m}{r}\sum_{\substack{\delta|P(z) \\ \nu(\delta)=m}}g(\delta) \\
&\le \sum_{m=r}^{\nu (P(z))}\binom{m}{r} \frac{1}{m!} \left(\sum_{p\le z} g(p)\right)^m \\
&\le \sum_{m=r}^{\infty}\binom{m}{r} \frac{1}{m!} \left(\sum_{p\le z} g(p)\right)^m \\
&=\sum_{m=r}^{\infty}\frac{1}{r!(m-r)!}\left(\sum_{p\le z}g(p)\right)^{m-r+r} \\
&=\frac{1}{r!}\left( \sum_{p\le z} g(p) \right)^r \sum_{k=0}^{\infty}\frac{1}{k!}\left(\sum_{p\le z}g(p) \right)^k \\
&=\frac{1}{r!} \left(\sum_{p\le z}g(p)\right)^r \mathrm{exp}\left(\sum_{p\le z}g(p) \right)
\end{aligned}
$$

と計算できる。(QED)

最後にCorollary2を偶奇を分けずに用いることができる形に書き直しておきます。

> **Theorem7**
>
> 条件(1)及び式(5)を仮定する。このとき任意の正整数 $r$に対して
>
> $$
> \begin{aligned}
> S(\mathcal{A},z)=XS_r^{(1)}(\mathcal{A},z)&+O\left( \frac{X}{r!}\left( \sum_{p\le z}\frac{\rho(p)}{p} \right)^r \right)\\
> &+O\left( \left( 1+\sum_{p\le z}\rho(p) \right)^r \right)
> \end{aligned}
> $$
>
> が成立。ここで $S_r^{(1)}(\mathcal{A},z)$は
>
> $$
> S_r^{(1)}(\mathcal{A},z)=W(z)\left(1+O\frac{1}{r!} \left(\sum_{p\le z}g(p)\right)^r \mathrm{exp}\left(\sum_{p\le z}g(p) \right) \right)
> $$
>
> を満たす。

**証明**　$r$が偶数のときはCorollary2から

$$
S_r(\mathcal{A},z)+\sum_{\substack{d|P(z) \\ \nu(d)=r}} \mu(d)|\mathcal{A}_d|
=S_{r+1}(\mathcal{A},z) \le S(\mathcal{A},z) \le S_r (\mathcal{A},z)
$$

$r$が奇数のときも同様に

$$
S_r(\mathcal{A},z) \le S(\mathcal{A},z)\le S_r(\mathcal{A},z)+\sum_{\substack{d|P(z)\\ \nu(d)=r}}\mu(d)|\mathcal{A}_d|
$$

したがって任意の $r$に対して

$$
\begin{aligned}
S(\mathcal{A},z)&=S_r(\mathcal{A},z)+O\left( \sum_{\substack{d|P(z)\\ \nu(d)=r }}|\mathcal{A}_d| \right) \\
&=XS_r^{(1)}(\mathcal{A},z) +O\left(X\sum_{\substack{d|P(z) \\ \nu(d)=r}}\frac{\rho(d)}{d} \right) +O\left(\sum_{\substack{d|P(z) \\ \nu(d)\le r}}|R_d| \right)
\end{aligned}
$$

となる。これと不等式

$$
\sum_{\substack{d|P(z) \\ \nu(d) =r}} \frac{\rho(d)}{d} \le \frac{1}{r!} \left(\sum_{p \le z}\frac{\rho(p)}{p} \right)^r
$$

$$
\sum_{\substack{d|P(z) \\ \nu(d) \le r}}|R_d| \le \sum_{\substack{d|P(z) \\ \nu(d) \le r}}\rho(d) \le \left(1+\sum_{p\le z} \rho(p) \right)^r
$$

を用いれば所望の漸近公式が得られる。$S_r^{(1)}(\mathcal{A},z)$の漸近公式はLemma5及び6から得られる。(QED)

## 双子素数の個数の上からの評価☆

ここではTheorem7において $\mathcal{A}$を具体的に定めることで、双子素数の個数の上からの評価を与えます。

[Legendreの篩と篩法入門 - プライムス](2021-07-09_Sieve_of_Legendre.md)で考えたように双子素数の個数

$$
\pi_2(x)=\sharp \lbrace p\le x | p+2 :\mathrm{素数} \rbrace
$$

の評価を与えるためには

$$
\mathcal{A} = \lbrace n(n+2) |n\le x \rbrace
$$

と定めます。必要な条件が成立することを補題としてまとめておきましょう。

> **Lemma8**
>
> 上記の $\mathcal{A}$に対して条件(1)と式(5)が
>
> $$
> X=x,\quad \rho(p)=
> \begin{cases}
> 1 \quad (p=2) \\
> 2 \quad (p\ge 3)
> \end{cases}
> $$
>
> に対して成立する。さらに $2\le z\le x$に対して
>
> $$
> \pi_2(x) \le S(\mathcal{A},z) +z
> $$
>
> が成立する。

**証明** [Legendreの篩と篩法入門 - プライムス](2021-07-09_Sieve_of_Legendre.md#双子素数の場合)を参照(QED)

この $\mathcal{A}$でTheorem7を用いると $S(\mathcal{A},z)$は次のように展開することができます。

> **Lemma9**
>
> $\lambda>0$を任意の実数とし、正整数 $r\ge1$を
>
> $$
> 6(\log \log z +1)\le \lambda r
> $$
>
> を満たすようにとる。このとき
>
> $$
> S(\mathcal{A},z)=xW(z)\left(1+O\left(\left(\lambda e^{1+\lambda} \right)^r \right) \right) +O\left(z^r\right)
> $$
>
> が成立する。

**証明** Theorem7における一つ目のオーダー項は $S_r^{(1)}(\mathcal{A},z)$のオーダー項に吸収されることが簡単に分かるので予め無視する。Lemma8から

$$
\frac{\rho (p)}{p} \le \frac{2}{3}　\quad (\forall p)
$$

が成立。[Mertensの第二定理](https://ja.wikipedia.org/wiki/%E3%83%A1%E3%83%AB%E3%83%86%E3%83%B3%E3%82%B9%E3%81%AE%E5%AE%9A%E7%90%86)

$$
\sum_{p\le z} \frac{1}{p} \le \log \log z+1 \quad (z\to \infty)
$$

を用いれば

$$
\sum_{p\le z} g(p) = \sum_{p\le z} \frac{\rho(p)/p}{1-\rho(p)/p} \le 6(\log \log z+1)
$$

したがって仮定から

$$
\sum_{p\le z} g(p) \le \lambda r
$$

が得られる。$z$以下の素数の個数 $\pi(z)$に対して $1+2\pi(z) \le z$が成立することに注意してTheorem7を用いれば、Lemma4より

$$
\begin{aligned}
S(\mathcal{A},z) &=xW(z)\left( 1+O\left( \left(\frac{e}{r}\right)^r (\lambda r)^r e^{\lambda r} \right) \right)+O\left( (1+2\pi(z))^r \right)\\
&=xW(z)\left(1+O\left(\left(\lambda e^{1+\lambda} \right)^r \right) \right) +O\left(z^r\right)
\end{aligned}
$$

となる。(QED)

パラメーター$\lambda$の導入により $S(\mathcal{A},z)$が非常に見やすくなりました。最終的な評価を得るためにはLemma9において $x$に依存する形で $z,\lambda,r$を選ぶ必要があります。

以下では$\lambda,r$の選び方に関するモチベーションの説明をします。結論だけ先に述べると

$$
\lambda= \frac{1}{4} , \quad r=\lfloor 24(\log \log z +1) \rfloor +1
$$

（式6）

と定めることでLemma9の条件を満たしていることがわかります。説明不要の場合は読み飛ばしてTheorem10を読み始めても大丈夫です。

**モチベの説明** Lemma9における $O(z^r)$の項は比較的小さいことが期待されるので $O((\lambda e^{1+\lambda})^r)$を小さくするように選びます。特に$S(\mathcal{A},z)$の主要項は $xW(z)$になると期待しているので

$$
\left( \lambda e^{1+\lambda} \right)^r =o(1) \quad (z\to \infty)
$$

（式7）

を満たすことが求められます。一方でLemma9において条件

$$
6(\log \log z+1) \le \lambda r
$$

（式8）

が課されているため、固定した $\lambda>0$に対して $r$はそれなりに大きくとる必要があります。以上の考察を実現するためのもっとも簡単な方法は $\lambda$に条件

$$
0 < \lambda e^{1+\lambda} <1
$$

（式9）

を課せすことです。条件(9)のもとで条件(8)を満たす $r$は全て式(7)を満たしますが、 $O(z^r)$の項の影響を最小にするためには式(8)を満たす最小の $r$を取る必要があります。すなわち $r$は

$$
r=\left\lfloor \frac{6}{\lambda} (\log \log z+1) \right\rfloor+1
$$

と定めます。最後に具体的な $\lambda$の選び方ですが、今回は双子素数という具体的な問題を扱っていることもあり $\lambda$の選び方による大きな影響はありません。したがって適当な値として $\lambda =1/4$と定めておきます。もちろん

$$
\frac{1}{4}e^{1+1/4} =0.8725\dots <1
$$

ということで条件(9)を満たしています。以上の考察によって式(6)の取り方が定まります。

> **Theorem10**
>
> $z\ge2$を
>
> $$
> \log z=\frac{\log x}{26\log \log x}
> $$
>
> で定める。このとき $x\to \infty$で
>
> $$
> S(\mathcal{A},z)=e^{-2\gamma} \mathfrak{S}_2 \frac{x}{(\log z)^2} (1+o(1) )+O\left(x^{25/26} \right)
> $$
>
> が成立。ここで $\gamma$は[Euler-Mascheroni定数](https://ja.wikipedia.org/wiki/%E3%82%AA%E3%82%A4%E3%83%A9%E3%83%BC%E3%81%AE%E5%AE%9A%E6%95%B0#%E7%A9%8D%E5%88%86%E8%A1%A8%E7%A4%BA)で
>
> $$
> \mathfrak{S}_2=2\prod_{p\ge 3} \left(1-\frac{1}{(p-1)^2}\right)
> $$
>
> とする。

**証明** $\lambda,r$を式(6)で定める。このとき

$$
\frac{1}{4}e^{1+1/4} =0.8725\dots <1
$$

に注意してLemma9から

$$
S(\mathcal{A},z)=xW(z)(1+o(1) )+O\left( z^r \right)
$$

が成立。$W(z)$については[Mertensの定理](https://ja.wikipedia.org/wiki/%E3%83%A1%E3%83%AB%E3%83%86%E3%83%B3%E3%82%B9%E3%81%AE%E5%AE%9A%E7%90%86)から

$$
\begin{aligned}
W(z) &=\frac{1}{2} \prod_{3\le p\le z}\left(1-\frac{2}{p}\right) \\
&=\frac{1}{2}\prod_{3\le p \le z} \left(1-\frac{1}{(p-1)^2}\right) \left(1-\frac{1}{p}\right)^2\\
&\sim \mathfrak{S}_2 \prod_{p\le z}\left(1-\frac{1}{p}\right)^2 \sim \frac{e^{-2\gamma} \mathfrak{S}_2}{(\log z)^2} \quad (z\to \infty)
\end{aligned}
$$

と計算できる。一方 $z^r$は

$$
\begin{aligned}
z^r&\le z^{24(\log \log z +1)+1} \\
&=z^{24\log \log z} \cdot z^{25}
\end{aligned}
$$

であり $z$の定義から

$$
\begin{aligned}
z^{24\log \log z}&=\mathrm{exp}\left(24\log z \log \log z\right) \\
&\le \mathrm{exp} \left(\frac{24}{26}\log x \right)=x^{24/26}
\end{aligned}
$$

$$
\begin{aligned}
z^{25}&=\mathrm{exp}\left(\frac{25\log x}{26\log \log x} \right) \\
&=x^{25/ (26\log \log x)} \le x^{1/26} \quad (x\to \infty)
\end{aligned}
$$

なので

$$
z^r \le x^{25/26}
$$

が得られる。以上から所望の公式が得られる。(QED)

Theorem10の系としてBrunの定理が得られます。

> **Corollary11(Brunの定理)**
>
> $$
> \pi_2(x) =O \left( \frac{x}{(\log x)^2 } (\log \log x)^2 \right)
> $$
>
> が成立。特に
>
> $$
> \sum_{\substack{p \\ p+2:\mathbf{素数}}} \frac{1}{p}
> $$
>
> は収束する。

**証明**　$\pi_2(x)$の評価はLemma8とTheorem10から容易に得られる。逆数和は[Abelの和公式](https://ja.wikipedia.org/wiki/%E3%82%A2%E3%83%BC%E3%83%99%E3%83%AB%E3%81%AE%E7%B7%8F%E5%92%8C%E5%85%AC%E5%BC%8F)から

$$
\begin{aligned}
\sum_{\substack{p\le x\\ p+2:\mathbf{素数}}}\frac{1}{p} &=\frac{\pi_2(x)}{x} +\int_3^x \frac{\pi_2(t)}{t^2} \; dt \\
&\ll \left( \frac{\log \log x}{\log x} \right)^2 +\int_3^x \frac{1}{t}\left(\frac{\log \log t}{\log t} \right)^2 \; dt\\
&\ll \int_{\log 3}^{\log x} \left( \frac{\log u}{u} \right)^2\; du \ll 1
\end{aligned}
$$

と評価できる。(QED)

## n,n+2の素因数の個数について☆

$\mathcal{A}$を前節と少しだけ変えて

$$
\mathcal{A}=\lbrace n(n+2) | x< n \le 2x \rbrace
$$

としておきます。この $\mathcal{A}$に対してもLemma8と同様なことが成立します。したがってTheorem10も全く同様に成立します。このとき $S(\mathcal{A},z)$は

$$
S(\mathcal{A},z)=\sharp \lbrace x < n \le 2x  | (n(n+2),P(z) )=1 \rbrace
$$

と定義されます。もし $n$が $S(\mathcal{A},z)$で数えられる自然数だったとすると、定義から明らかに

$n,n+2$はどちらも $z$以下の素因数を持たない　　　(☆)

ことがわかります。ここで関数 $\Omega (n)$を

$$
\Omega(n)=\sum_{p|n} \sum_{p^{\alpha}||n} \alpha
$$

で定めます。記号 $p^{\alpha}||n$は $p^{\alpha}$が $n$を割り切る最大の冪であることを表しています。つまり $\Omega(n)$は $n$の重複込みの素因数の個数です。条件(☆)が成立しているなら簡単に

$$
2x \ge n \ge z^{\Omega(n)},\;  2x \ge n+2 \ge z^{\Omega (n+2)}
$$

が得られます。この不等式において $z=x^{1/u}$と置き、対数を取って整理すると

$$
\Omega (n) ,\Omega (n+2) \ll u
$$

が成立することがわかります。

以上の議論をTheorem10と合わせることで系として次のような結果が得られます。

> **Corollary12**
>
> 無限に多くの自然数 $n$で
>
> $$
> \Omega(n),\Omega (n+2) \ll \log \log n
> $$
>
> が成立する。

**証明** Theorem10における $z$を $x^{1/u}$の形に書き換えると

$$
u=26 \log \log x
$$

となる。この $z$に対してTheorem10の漸近公式から

$$
S(\mathcal{A},z) \to \infty \quad (x \to \infty)
$$

が従う。すなわち任意に大きい $x$に対して $x < n \le 2x$で(☆)を満たすものが取れる。この $n$に対して上述の議論から

$$
\Omega (n), \Omega(n+2) \ll u \ll \log \log x \ll \log \log n
$$

が成り立つ。すなわちこの不等式を満たす $n$が無限に存在する。(QED)

この評価が良いのか悪いのかという話ですが、一般に無条件では

$$
\Omega(n) \le \sum_{p|n}\frac{\log n}{\log p} \ll \log n \sum_{p|n} \log p\ll (\log n)^2
$$

しか言えません。これと比べるとはるかに因数の少ないペア $n,n+2$が無限に得られており、双子素数予想に多少近づいているように思えます。一方で $\log \log n$は緩やかながら発散する評価です。双子素数予想の解決には $u\ll 1$が欲しいところですが、これを導くためにはBrunの純正篩を凌ぐより良い篩法が必要になります。

Corollary11が $S(\mathcal{A},z)$の上からの評価から得られる結果であり、Corollary12は下からの評価から得られる結果です。Brunの定理は非常に有名ですが、双子素数予想の解決のためには下からの評価も大切です。

## Brunの定理の別証明

4節から6節において細かい計算を行ったのは、Brunの純正篩を用いて $S(\mathcal{A},z)$の漸近公式を導出するためです。それはすなわち $S(\mathcal{A},z)$の上下からの評価を同時に扱うことを意味します。一方で**Brunの定理(上述のCorollary11)を証明するためには $S(\mathcal{A},z)$の上からの評価だけで十分**です。ここではCorollary2の不等式の上からの評価だけを用いてBrunの定理を証明します。

4~6節を飛ばした人に向けて改めて記号を定義します。まず数列 $\mathcal{A}$を

$$
\mathcal{A}=\lbrace n(n+2)| n \le x \rbrace
$$

と置きます。この数列に対して次が成立します。

> **Lemma13**
>
> 上記の $\mathcal{A}$に対して条件(1)が
>
> $$
> X=x,\quad \rho(p)=
> \begin{cases}
> 1 \quad (p=2) \\
> 2 \quad (p\ge 3)
> \end{cases}
> $$
>
> に対して成立する。さらに $\pi_2(x)=\sharp \lbrace p\le x | p+2 :\mathrm{素数} \rbrace$とすると $2\le z\le x$に対して
>
> $$
> \pi_2(x) \le S(\mathcal{A},z) +z
> $$
>
> が成立する。

**証明** [Legendreの篩と篩法入門 - プライムス](2021-07-09_Sieve_of_Legendre.md#双子素数の場合)を参照(QED)

次が有名なBrunの定理です。

> **Theorem14(Brunの定理)**
>
> $$
> \pi_2(x) =O \left( \frac{x}{(\log x)^2 } (\log \log x)^2 \right)
> $$
>
> が成立。特に
>
> $$
> \sum_{\substack{p \\ p+2:\mathbf{素数}}} \frac{1}{p}
> $$
>
> は収束する。

**証明** Corollary2とLemma13より任意の正整数 $r$と $z\le x$に対して

$$
\begin{aligned}
\pi_2(x) &\le S(\mathcal{A},z)+z \\
&\le \sum_{\substack{d|P(z) \\ \nu(d) \le 2r }} |\mathcal{A}_d| +z \\
&=x\sum_{\substack{d|P(z) \\ \nu(d) \le 2r}} \frac{\mu(d) \rho(d)}{d} + \sum_{\substack{d|P(z) \\ \nu(d) \le 2r}} R_d +z
\end{aligned}
$$

二つ目の和は $|R_d| \le \rho(d)$より

$$
\begin{aligned}
\le \sum_{\substack{d|P(z) \\ \nu(d) \le 2r}} \rho(d) &\le (1+\sum_{p\le z}\rho(p) )^{2r} \\
&\le (1+2\sum_{p\le z}1)^{2r} \le z^{2r}
\end{aligned}
$$

と評価できるので

$$
\pi_2(x) \ll x\sum_{\substack{d|P(z) \\ \nu(d) \le 2r}} \frac{\mu(d) \rho(d)}{d} +z^{2r}
$$

が得られる。ここで和の項について

$$
W(z)=\sum_{d|P(z)} \frac{\mu(d)\rho(d)}{d} =\prod_{p\le z} \left(1-\frac{\rho(p)}{p}\right)
$$

と置くと

$$
\begin{aligned}
W(z)-\sum_{\substack{d|P(z) \\ \nu(d) \le 2r}} \frac{\mu(d) \rho(d)}{d}\ll \sum_{\substack
{d|P(z) \\ \nu(d)>2r}}\frac{\rho(d)}{d}
\end{aligned}
$$

が成立。 $\nu(d)>2r$のとき $2^{\nu(d)}2^{-2r} >1$であること及び、$\rho(d)\le 2^{\nu(d)}$に注意すると最後の和は

$$
\ll 2^{-2r} \sum_{d|P(z)} \frac{2^{2\nu(d)}}{d}=2^{-2r}\prod_{p\le z} \left(1+\frac{4}{p}\right)
$$

[Mertensの定理](https://ja.wikipedia.org/wiki/%E3%83%A1%E3%83%AB%E3%83%86%E3%83%B3%E3%82%B9%E3%81%AE%E5%AE%9A%E7%90%86)より

$$
\sum_{p\le z}\frac{1}{p}\le \log \log z+1
$$

が成立すること及び $\log (1+x) \le x$を用いれば

$$
\sum_{p\le z}\log \left(1+\frac{4}{p}\right) \le 4\log \log z+4
$$

すなわち

$$
\prod_{p\le z}\left(1+\frac{4}{p}\right) \ll (\log z)^4
$$

が得られる。これを先の不等式に代入すると

$$
\sum_{\substack{d|P(z) \\ \nu(d) \le 2r}} \frac{\mu(d) \rho(d)}{d} =W(z)+O\left( 2^{-2r}(\log z)^4 \right)
$$

となる。したがって $W(z)\ll (\log z)^{-2}$を用いると $\pi_2(x)$は

$$
\begin{aligned}
\pi_2(x) &\ll xW(z)+x2^{-2r}(\log z)^4 +z^{2r} \\
&\ll \frac{x}{(\log z)^2}+x2^{-2r}(\log z)^4 +z^{2r}
\end{aligned}
$$

と評価できる。ここで

$$
r=\left\lfloor \frac{6}{\log 4}\log \log z \right\rfloor,\; \log z=\frac{\log x}{13\log \log x}
$$

と定めると

$$
2^{-2r} \ll \mathrm{exp}(-6\log \log z) = \frac{1}{(\log z)^6}
$$

及び

$$
z^{2r} \ll z^{12\log \log z} =\mathrm{exp}\left(12\log z \log \log z\right) \le x^{12/13}
$$

が成立。これらの不等式を $\pi_2(x)$の評価に代入して

$$
\pi_2(x) \ll \frac{x}{(\log z )^2} +x^{12/13} \ll \frac{x}{(\log x)^2}(\log \log x)^2
$$

が得られる。逆数和の収束性についてはCorollary11の証明を参照。(QED)

## おわりに

Brunの純正篩は"組み合わせ論的篩"と呼ばれる手法の一つです。Brunの純正篩を発展させた先にBrunの篩及びRosserの篩という手法があります。これらを用いるとBrunの定理における $(\log \log z)^2$を落とすことができる、すなわち $z$を $x$の冪まで取ることができるようになります。Brunの篩およびRosserの篩はこの記事の議論と比較してやや複雑な計算が必要になります。興味があったら参考文献(1)などを読んでみてください。

[^1]: "純正"がつく理由は純正篩をより発展させたBrunの篩が別にあるから。
