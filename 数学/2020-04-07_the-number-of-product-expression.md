---
title: "自然数をいくつかの自然数の積で表す方法の数について"
date: "04/07/2020 19:50:11"
status: "Publish"
categories:
  - "整数論"
  - "解析的整数論"
source_basename: "the-number-of-product-expression"
---

# 自然数をいくつかの自然数の積で表す方法の数について

問題です！$\;$

6を三つ自然数の積で表す方法はいくつあるでしょうか？(積の順番も考慮してください)

正解は

$$
\begin{aligned}
6=&1\cdot 1 \cdot 6,\; 1\cdot 2 \cdot 3,\; 1 \cdot 3 \cdot 2 \\
&1\cdot 6 \cdot 1, \; 2 \cdot 1 \cdot 3, \; 2 \cdot 3 \cdot 1 \\
& 3 \cdot 1 \cdot 2, \; 3 \cdot 2 \cdot 1,\; 6\cdot 1 \cdot 1
\end{aligned}
$$

の9通りでした！合ってましたか？ということで今回は

自然数 $n$を $k$個の自然数の積で表示する方法の数

について考えていきたいと思います。

- [参考文献](#参考文献)
- [和を用いた表現](#和を用いた表現)
- [上からの評価](#上からの評価)
- [約数和関数について](#約数和関数について)
- [おわりに](#おわりに)

## 参考文献

**(1) 数論入門 I (シュプリンガー数学クラシックス)**

- [数論入門 I (シュプリンガー数学クラシックス 第)](https://www.amazon.co.jp/dp/4621062263)

**(2) 解析的整数論〈1〉素数分布論 (朝倉数学大系)**

- [解析的整数論〈1〉素数分布論 (朝倉数学大系)](https://www.amazon.co.jp/dp/425411821X)

## 和を用いた表現

上述の問題を考えるために次の数論的関数を導入します。

> **定義**
>
> 数論的関数 $\tau_k(n)$を$k=1$に対しては
>
> $$
> \tau_1(n)=1(n):=1 \quad (\forall n \in \mathbb{N})
> $$
>
> とし、 $k\ge 2$に対しては
>
> $$
> \tau_k(n)=\sum_{e_1\cdots e_k=n}1
> $$
>
> と定める。

あきらかに $\tau_k(n)$は自然数 $n$を $k$個の自然数の積で表す方法の数を表しています。先の問題は $\tau_3(6)=9$を意味しています。
定義より $k\ge 2$なら

$$
\tau_k(n)=\sum_{e_1\cdots e_{k-1}|n}1
$$

が成り立ちます。特に $k=2$の場合は $\tau_2(n)=d(n)$となります( $d(n)$は約数個数関数)ので $\tau_k(n)$は約数個数関数の一般化にもなっています。[^1]

以前このブログでDirichletの畳み込み積を紹介しました。
[数論的関数に対するDirichletの畳み込み積](2020-04-05_Dirichlet-convolution-product.md)

Dirichletの畳み込み積を用いると $\tau_k(n)$は簡単に

$$
\tau_k(n)=\underbrace{1\ast \cdots \ast 1}_{k\mathrm{個}}(n)
$$

と表すことができます。畳み込み積は乗法性を保つので、この表示より $\tau_k(n)$が乗法的な関数であることもわかります。さらにDirichletの畳み込み積の定義より$k\ge 2$なら

$$
\tau_k(n)=1\ast (1\ast \cdots \ast 1)(n)=\sum_{e|n}\tau_{k-1}(e)
$$

（式1）

と帰納的に表すこともできます。

Dirichletの畳み込み積とDirichlet級数の関係を考えればリーマンゼータ関数のべき乗を

$$
\zeta (s)^k=\sum_{n=1}^{\infty} \frac{\tau_k(n)}{n^s}
$$

（式2）

と表すことができます。したがって $\tau_k(n)$はリーマンゼータ関数ともかかわってくる重要な数論的関数なのです。

## 上からの評価

$\tau_k(n)$の上からの評価を与えることができるので紹介します。まず一つ補題を証明します。次の補題が証明できれば式(1)より帰納的に $\tau_k(n)$の評価を得ることができます。

> **補題**
>
> 任意の $\varepsilon>0$に対し約数個数関数 $d(n)=\tau_2(n)$は
>
> $$
> d(n) \ll_{\varepsilon}n^{\varepsilon}
> $$
>
> を満たす。

**証明** 自然数 $n$が

$$
n=p_1^{a_1}\cdots p_t^{a_t}
$$

と因数分解されているとする。このとき

$$
d(n)=\prod_{i=1}^t (a_i+1)
$$

であるから

$$
\frac{d(n)}{n^{\varepsilon}} = \prod_{i=1}^t \Big{(}\frac{a_i+1}{p^{\varepsilon a_i}}\Big{)}
$$

と表せる。
ここで積を $p_i<2^{1/\varepsilon}$であるところと $p_i \ge 2^{1/\varepsilon}$であるところで分割して

$$
\frac{d(n)}{n^{\varepsilon}} = \prod_{p_i<2^{1/\varepsilon}}\Big{(}\frac{a_i+1}{p_i^{\varepsilon a_i}}\Big{)}\cdot \prod_{p_i\ge 2^{1/\varepsilon}}\Big{(}\frac{a_i+1}{p_i^{\varepsilon a_i}}\Big{)}
$$

と表す。 $p \ge 2^{1/\varepsilon},a\ge 1$なら

$$
\frac{a+1}{p^{\varepsilon a}}\le \frac{a+1}{2^a} \le 1
$$

であるから

$$
\frac{d(n)}{n^{\varepsilon}} \le \prod_{p_i<2^{1/\varepsilon}}\Big{(}\frac{a_i+1}{p^{\varepsilon a_i}}\Big{)}
$$

と評価できる。任意の素数 $p$と $a\ge 1$に対し

$$
p^{\varepsilon a} \ge 2^{\varepsilon a} =e^{\varepsilon a \log 2}\ge \varepsilon a \log 2
$$

となるから

$$
\frac{a+1}{p^{\varepsilon a}}\le \frac{a}{p^{\varepsilon a}}+1 \le \frac{1}{\varepsilon \log 2}+1
$$

と評価できる。$p <2^{1/\varepsilon}$を満たす素数の個数は $2^{1/\varepsilon}$以下だから

$$
\frac{d(n)}{n^{\varepsilon}} = \prod_{p_i<2^{1/\varepsilon}}\Big{(}\frac{1}{\varepsilon \log 2}+1\Big{)} \le \Big{(}\frac{1}{\varepsilon \log 2}+1\Big{)}^{2^{1/\varepsilon}} \ll_{\varepsilon} 1
$$

となり題意が示された。(QED)

この補題より次のような $\tau_k(n)$の評価が導けます。

> **定理**
>
> 任意の $\varepsilon>0$に対して
>
> $$
> \tau_k(n)\ll_{\varepsilon} n^{\varepsilon}
> $$
>
> が成立。

**証明** 帰納法で示す。$k=1$のときは明らかで $k=2$のときは補題である。$k\ge 2$で題意が成立していると仮定する。$e|n$なら

$$
\tau_k(e) =\sum_{e_1 \cdots e_{k-1}|e}1 \le \sum_{e_1 \cdots e_{k-1}|n}1=\tau_k(n)
$$

が成立。したがって式(1)と帰納法の仮定より

$$
\tau_{k+1}(n) =\sum_{e|n}\tau_k(e) \le \tau_k(n)d(n) \ll_{\varepsilon} n^{\varepsilon}
$$

となる。(QED)

## 約数和関数について

つづいて約数関数の平均値について考察します。

> **定義(約数和関数)**
>
> $\Delta_{k,l}(x)$を
>
> $$
> \Delta_{k,l}(x)=\sum_{n\le x}\tau_k(n)^l
> $$
>
> と定義する。これを約数和関数と呼ぶ。

一般に数論的関数 $a(n)$のDirichlet母関数として定義されるDirichlet級数

$$
L(s,a)=\sum_{n=1}^{\infty}\frac{a(n)}{n^s}
$$

と $a(n)$の和

$$
\sum_{n\le x}a(n)
$$

には深い関係があります。[^2]

リーマンゼータ関数の理論に関連して約数和関数 $\Delta_{k,l}(x)$の挙動を調べる問題は一般に約数問題といわれており、特に $k=2,l=1$の場合はDirichletの約数問題と呼ばれます。
ここではリーマンゼータ関数と $\tau_k(n)$の関係式(2)を応用して約数和関数の評価を証明してみましょう。まずは次の補題を証明します。この補題はそれ自身重要なものです。

> **補題**
>
> 任意の $k,l\ge 1$に対して
>
> $$
> \sum_{n\le x}\frac{\tau_k(n)^l }{n}\ll (\log x)^{k^l} \quad (x\to \infty )
> $$
>
> が成り立つ。

**証明** 和を変形していくと $\tau_k(n)$の定義式より

$$
\begin{aligned}
\sum_{n\le x}\frac{\tau_k(n)^l}{n}=\sum_{n\le x}\Big{(}\sum_{e_1\cdots e_k=n}1\Big{)}\frac{\tau_k(n)^{l-1}}{n}=\sum_{\substack{e_1,\dots ,e_k \\ n=e_1 \cdots e_k \le x}}\frac{\tau_k(n)^{l-1}}{n}
\end{aligned}
$$

（式3）

とかける。ここで任意の $k$個の自然数 $n_1,\dots ,n_k$に対し

$$
\tau_k(n_1\cdots n_k) =\sum_{e_1\cdots e_k=n_1 \cdots n_k}1 \le \prod_{i=1}^k \Big{(}\sum_{e_1\cdots e_k=n_i}1\Big{)}=\prod_{i=1}^k\tau_k(n_i)
$$

が成り立つから式(3)より

$$
\begin{aligned}
\sum_{n\le x}\frac{\tau_k(n)^l}{n} \le \sum_{\substack{e_1,\dots ,e_k \\ n=e_1 \cdots e_k \le x}}\prod_{i=1}^k\frac{\tau_k(e_i)^{l-1}}{e_i} \le \Big{(}\sum_{n\le x}\frac{\tau_k(n)^{l-1}}{n}\Big{)}^k
\end{aligned}
$$

（式4）

と評価できる。不等式(4)を繰り返し用いれば

$$
\sum_{n\le x}\frac{\tau_k(n)^l}{n} \le \Big{(}\sum_{n\le x}\frac{1}{n}\Big{)}^{k^l} \ll (\log x)^{k^l}
$$

を得る。(QED)

約数和関数に関しては以下の評価が成立します。

> **定理**
>
> 任意の $k,l\ge 1$に対して
>
> $$
> \Delta_{k,l} (x) \ll x(\log x)^{k^l-1} \quad (x\to \infty )
> $$
>
> が成立。

**証明**
( $l=1$のとき) このとき定義より

$$
\Delta_{k,1}(x)=\sum_{n\le x}\tau_k(n)=\sum_{n\le x}\sum_{e|n}\tau_{k-1}(e)
$$

となるので和の順序を変更することで

$$
\begin{aligned}
=\sum_{e\le x}\sum_{\substack{e|n \\ n\le x}}\tau_{k-1}(e) \ll x\sum_{e\le x}\frac{\tau_{k-1}(e)}{e}
\end{aligned}
$$

とできる。最後の式は先の補題の $l=1$の場合から評価できて

$$
\ll x(\log x)^{k-1}
$$

となる。

( $l>1$のとき) 数論的関数 $\tau_k(n)^l$のDirichlet母関数を

$$
L(s,\tau_k^l)=\sum_{n=1}^{\infty}\frac{\tau_k(n)^l}{n^s} \quad (s >1)
$$

と置く。先の定理より任意の $\varepsilon >0$に対して $\tau_k(n)^l \ll n^{\varepsilon}$であるからこの級数は $s>1$で広義一様収束する。係数は乗法的であるから $L(s,\tau_k^l)$はEuler積表示を持っていて、素数 $p$に対して $\tau_k(p)=k$となることに注意すれば

$$
\begin{aligned}
L(s,\tau_k^l)&=\prod_{p:\mathrm{素数}}\Big{(}1+\frac{\tau_k(p)^l}{p^s}+\frac{\tau_k(p^2)^l}{p^{2s}}+\cdots \Big{)} \\
&= \prod_{p:\mathrm{素数}}\Big{(}1+\frac{\tau_k(p)^l}{p^s}+\sum_{j=2}^{\infty}\frac{\tau_k(p^j)^l}{p^{js}} \Big{)}　\\
&= \prod_{p:\mathrm{素数}}\Big{(}1+\frac{k^l}{p^s}+\sum_{j=2}^{\infty}\frac{\tau_k(p^j)^l}{p^{js}} \Big{)}
\end{aligned}
$$

とかける。この表示から $\zeta (s)^{k^l}$のEuler積をくくりだすと

$$
=\zeta (s)^{k^l} \prod_{p:\mathrm{素数}}\Big{(}1-\frac{1}{p^s}\Big{)}^{k^l}\Big{(}1+\frac{k^l}{p^s}+\sum_{j=2}^{\infty}\frac{\tau_k(p^j)^l}{p^{js}} \Big{)}
$$

（式5）

とかける。このとき式(5)の無限積の部分が $s>1/2$で絶対収束することが以下のように示せる。

(無限積の収束性) まず任意の $a,b>0$に対して

$$
a\log \Big{(}1-\frac{1}{x} \Big{)} +\log \Big{(}1+\frac{a}{x}+b\Big{)}
$$

$$
\to \log (1+b) >0 \quad (x\to \infty)
$$

であるから、素数 $p$が十分大きければ

$$
k^l \log \Big{(}1-\frac{1}{p^s}\Big{)}+\log \Big{(}1+\frac{k^l}{p^s}+\sum_{j=2}^{\infty}\frac{\tau_k(p^j)^l}{p^{js}} \Big{)} >0
$$

（式6）

である。式(5)の無限積が絶対収束することと(6)の素数 $p$にわたる無限和が絶対収束することは同値であり、式(6)は不等式

$$
\begin{aligned}
\log (1-x) &\le -x \quad &&(-1{<}x{<}1)
\end{aligned}
$$

$$
\begin{aligned}
\log (1+x) &\le x \quad  &&(x\ge 0)
\end{aligned}
$$

を用いれば、式(6)より 十分大きい$p$に対し

$$
\Big{|}k^l \log \Big{(}1-\frac{1}{p^s}\Big{)}+\log \Big{(}1+\frac{k^l}{p^s}+\sum_{j=2}^{\infty}\frac{\tau_k(p^j)^l}{p^{js}} \Big{)}\Big{|} \le \sum_{j=2}^{\infty}\frac{\tau_k(p^j)^l}{p^{js}}
$$

が成り立つ。先の定理 $\tau_k(n)^l \ll n^{\varepsilon}$より

$$
\sum_{p}\sum_{j=2}^{\infty}\frac{\tau_k(p^j)^l}{p^{js}}
$$

は $s>1/2$で収束する。したがって式(5)の無限積は $s>1/2$で収束することがわかる。式(5)の無限積を展開すればなんらかしらの $h(n)$を用いて $s>1/2$で絶対収束するDirichlet級数

$$
L(s,h)=\sum_{n=1}^{\infty}\frac{h(n)}{n^s} \quad (s>\frac{1}{2})
$$

となり、式(5)は

$$
L(s,\tau_k^l )=\zeta (s)^{k^l}L(s,h)
$$

とかける。Dirichlet級数の積はDirichletの畳み込み積でかけるので、この等式と式(2)より

$$
\tau_k(n)^l=\tau_{k^l}\ast h(n)=\sum_{m|n}h(m)\tau_{k^l}\Big{(}\frac{n}{m}\Big{)}
$$

が成り立つ。したがって $l=1$の場合の評価を用いれば

$$
\begin{aligned}
\Delta_{k,l}(x) &\le \sum_{n\le x}\sum_{m|n}|h(m)|\tau_{k^l}\Big{(}\frac{n}{m}\Big{)} \\
& =\sum_{m\le x}|h(m)|\sum_{\substack{m|n \\ n\le x}}\tau_{k^l}\Big{(}\frac{n}{m}\Big{)}  \\
&=\sum_{m\le x}|h(m)|\sum_{n'\le x/m} \tau_{k^l}(n') \quad (\because n=mn')  \\
&\ll \sum_{m\le x}|h(m)|\frac{x}{m}\Big{(}\log \frac{x}{m} \Big{)}^{k^l-1} \\
&\le x(\log x)^{k^l-1}\sum_{m\le x}\frac{|h(m)|}{m} \\
& \ll x(\log x)^{k^l-1}
\end{aligned}
$$

と評価できる。ただし最後は $L(s,h)$が $s=1$で絶対収束することを用いた。したがって定理の評価が示された。(QED)

## おわりに

約数問題は現在も活発に研究されている問題です。最後は少し複雑になりましたがEuler積の応用として興味深い手法になっていると感じます。

[^1]: このことより $\tau_k(n)$は一般約数関数と呼ばれることもあり、著者によっては $\tau_k(n)$の代わりに $d_k(n)$を用いることもある。
[^2]: たとえば [ペロンの公式 - Wikipedia](https://ja.wikipedia.org/wiki/%E3%83%9A%E3%83%AD%E3%83%B3%E3%81%AE%E5%85%AC%E5%BC%8F) など。
