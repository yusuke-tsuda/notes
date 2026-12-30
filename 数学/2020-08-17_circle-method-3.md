---
title: "自然数の分割とHardy-Littlewoodの円周法③"
date: "08/17/2020 15:24:06"
status: "Publish"
categories:
  - "円周法"
  - "数学解説"
source_basename: "circle-method-3"
---

# 自然数の分割とHardy-Littlewoodの円周法③

引き続きHardy-Littlewoodの円周法を学びます。

前回の記事はこちら↓↓
[自然数の分割とHardy-Littlewoodの円周法②](2020-08-04_circle-method-2.md)

- [参考文献](#参考文献)
- [前回までの復習](#前回までの復習)
- [Major arc上での近似](#major-arc上での近似)
- [特異級数](#特異級数)
- [特異積分](#特異積分)
- [まとめ -Major arc上の漸近公式-](#まとめ--major-arc上の漸近公式)
- [おわりに](#おわりに)

## 参考文献

**The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)**

- [The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)](https://www.amazon.co.jp/dp/0521573475)

## 前回までの復習

自然数 $k\ge 2$は固定します。特に断りなくオーダー定数は $k$に依存することとします。またオーダー評価はすべて十分大きい $n$で成り立つこととします。

**・[第一回の記事](2020-08-01_circle-method-1.md)の内容**
考察対象は自然数 $n$を

$$
n=m_1^k+\cdots +m_s^k
$$

と $s$個の $k$乗数で表す方法についてです。自然数 $n,k,s$に対して $N=[n^{1/k}]$と置き

$$
\begin{aligned}
&f( \alpha )= \sum_{m=1}^N e(\alpha m^k) \\
&R(n)=\lbrace  (m_1,\dots ,m_s ) | n=m_1^k +\cdots +m_s^k \rbrace
\end{aligned}
$$

と定めると

$$
R(n)=\int_0^1f(\alpha )^s e(-\alpha n)d\alpha
$$

となることを確かめました。

**・[題二回の記事](2020-08-04_circle-method-2.md)の内容**
 十分小さい $\nu >0$を取り $1 \le a \le q \le N^{\nu}$に対して

$$
\mathfrak{M}(q,a) = \lbrace \alpha \; | \; |\alpha - a/q | \le N^{\nu -k} \rbrace
$$

と定め、$\mathfrak{M}(q,a)$の和集合 $\mathfrak{M}$ をMojor arcと定義しました。このとき次が成立することを証明しました。

> **Thm1**
>
> $k$のみに依存するある定数 $\delta=\delta_k>0$が存在して $s>2^k$に対し
>
> $$
> R(n)=\int_{\mathfrak{M}}f(\alpha )^se(-\alpha n) d\alpha +O_k(n^{s/k-1-\delta}) \quad (n\to \infty )
> $$
>
> が成り立つ。

今回はMajor arcの上での $f(\alpha )$の挙動を詳しく調べます。

## Major arc上での近似

まず最初に $f(\alpha )$をMajor arc上でどのような関数を用いて近似できるかを考えます。近似関数の見つけ方として

- 無限和を有限和で打ち切る(もしくはその逆)
- 値を平均値で打ち切る
- 確率を考える

などの方法が一般的です。この方針で $f(\alpha )$の漸近公式を見つけます。
$\chi_k(m)$を

$$
\chi_k(m)=
\begin{cases}
1 \quad &(m\mathrm{は}k\mathrm{乗数}) \\
0 \quad &(\mathrm{otherwise})
\end{cases}
$$

と定めておけば $f (\alpha )$の定義より

$$
f(\alpha )=\sum_{m=1}^n\chi_k(m)e(\alpha m)
$$

と書けます。 $\alpha \in \mathfrak{M}(q,a)$と仮定して $\alpha -a/q$を作り出すために

$$
=\sum_{m=1}^n \chi_k(m) e\Big{(}\big{(}\alpha -\frac{a}{q} \big{)}m\Big{)}e\Big{(}\frac{a}{q}m\Big{)}
$$

（式1）

と変形しておきます。
もし $k$乗数がmod $q$でどのように分布しているのかが分かれば $e(am/q)$の値を求めることができますが、残念ながら今そのような情報は持ち合わせていません。そこでこの値はmod $q$での平均値

$$
\frac{1}{q}\sum_{r=1}^q e\Big{(}\frac{a}{q}r^k\Big{)}
$$

（式2）

で置き換えることにします。
次に $\chi_k(m)$の方は $m$が $k$乗数である(ヒューリスティックな)確率で置き換えます。自然数 $l$に対してとなりあった $k$乗数

$$
(l-1)^k \; , l^k \; , (l+1)^k
$$

を考えるとその区間の平均はおよそ $kl^{k-1}$くらいの長さです。つまり $l^k$からみて大体 $kl^{k-1}$くらいの区間に1個は $k$乗数があります。同じことを $l^k$を 自然数 $m$で置き換えて考えれば $m$の付近 $km^{1-1/k}$くらいの長さの区間に一つは $k$乗数があると考えられます。したがって $m$が $k$乗数である確率は

$$
\frac{1}{k}m^{1/k-1}
$$

（式3）

くらいであると考えられます。式(1)の適切な部分を式(2)式(3)で置き換えることでだいたい

$$
f(\alpha ) \sim \frac{1}{q}\left(\sum_{r=1}^q e\left( \frac{a}{q}r^k \right) \right) \left( \sum_{m=1}^n \frac{1}{k}m^{1/k-1}e\left( \left( \alpha -\frac{a}{q} \right) m \right) \right)
$$

であろうと予想できます。実際に次の形でこの漸近公式を実現することができます。

> **Lem2**
>
> $1\le a \le q \le N^{\nu}, (a,q)=1$なる自然数 $a,q$に対し
>
> $$
> v(\beta )=\sum_{m=1}^n\frac{1}{k}m^{1/k-1}e(\beta m)
> $$
>
> $$
> S(q,a)=\sum_{m=1}^qe\left( \frac{a}{q}m^k \right)
> $$
>
> と定める。このとき $\alpha \in \mathfrak{M}(q,a)$に対し
>
> $$
> f(\alpha )=\frac{1}{q}S(q,a)v\left( \alpha -\frac{a}{q}\right) +O_k\left( N^{2\nu} \right)
> $$
>
> が成立。

**証明**  $\beta=\alpha -a/q$と置く。数列 $c_m$を

$$
c_m=\chi_k(m)e \left( \frac{a}{q}m \right) -\frac{1}{q}S(q,a)\frac{1}{k}m^{1/k-1}
$$

と置けば

$$
f(\alpha )-\frac{1}{q}S(q,a)v\left( \alpha -\frac{a}{q}\right) = \sum_{m=1}^nc_me(\beta m)
$$

（式4）

と書ける。この式にAbelの総和公式[^1]を用いるために $\sum c_m$を評価する。まず

$$
\begin{aligned}
\sum_{m=1}^N e\left( \frac{a}{q}m^k \right) &= \sum_{r=1}^q \sum_{\substack{m=1 \\ m\equiv r \; (\mathrm{mod} \; q) }}^N e\left( \frac{a}{q}m^k \right) \\
&=\sum_{r=1}^q e\left( \frac{a}{q}r^k \right) \sum_{\substack{m=1 \\  m\equiv r \; (\mathrm{mod} \; q) }}^N1 \\
&= \frac{N}{q}S(q,a) +O(q)
\end{aligned}
$$

が成立。一方でEuler-Maclaurinの和公式[^2][^3]を用いれば

$$
\begin{aligned}
\sum_{m=1}^n\frac{1}{k}m^{1/k-1}&=\int_1^{n}\frac{1}{k}x^{1/k-1}\; dx +O(1) \\
&=n^{1/k}+O(1) =N+O(1)
\end{aligned}
$$

（式5）

が得られる。従って

$$
\begin{aligned}
\sum_{m=1}^nc_m &=\sum_{m=1}^Ne\left( \frac{a}{q}m^k \right) -\frac{1}{q}S(q,a)\sum_{m=1}^{N^k} \frac{1}{k}m^{1/k-1} \ll q
\end{aligned}
$$

と評価される。
以上の議論よりAbelの和公式を用いることで、$q\le N^{\nu}, |\beta | \le N^{\nu -k}$に注意して

$$
\sum_{m=1}^nc_me(\beta m) \ll \left( 1+2\pi |\beta | n \right) q \ll N^{2\nu}
$$

を得る。これと式(4)より題意が従う。(QED)

Lem2で得られた評価をThm1における $R(n)$の公式に代入すると次の公式が得られます。

> **Lem3**
>
> $\mathfrak{S}^*(n),J^*(n)$を
>
> $$
> \begin{aligned}
> \mathfrak{S}^*(n) =\sum_{q\le N^{\nu}} \sum_{\substack{a=1\\ (a,q)=1}}^q \frac{1}{q^s}S(q,a)^s e\left( -\frac{a}{q}n \right)
> \end{aligned}
> $$
>
> $$
> J^*(n)=\int_{-N^{\nu-k}}^{N^{\nu-k}}v(\beta )^s e(-\beta n)d\beta
> $$
>
> と定めると、ある定数 $\delta =\delta_ {>}0$が存在して $s>2^k$に対し
>
> $$
> R(n)=\mathfrak{S}^*(n)J^*(n)+O\left( n^{s/k-1-\delta} \right)
> $$
>
> が成立。

**証明** Thm1よりMajor arc上の積分に対して

$$
\int_{\mathfrak{M}}f(\alpha )^se(-\alpha n) d\alpha = \mathfrak{S}^*(n)J^*(n)+O\left( n^{s/k-1-\delta} \right)
$$

（式6）

を示せば主張が従う。

$$
V(\alpha ;q,a)=\frac{1}{q}S(q,a)v\left( \alpha -\frac{a}{q} \right)
$$

と定義する。このとき式(5)より

$$
V(\alpha ;q,a) \ll N
$$

が従う。$1\le a \le q \le N^{\nu},(q,a)=1, \alpha \in \mathfrak{M}(q,a)$ならLem2より、因数分解[^4]をすることで

$$
f(\alpha )^s-V( \alpha ;q,a)^s \ll N^{2\nu}N^{s-1} = N^{s-1+2\nu }
$$

が得られる。区間$\mathfrak{M}(q,a)$の長さが $2N^{\nu-k}$であることに注意すれば

$$
\begin{aligned}
&\int_{\mathfrak{M}(q,a)} f(\alpha )^s e(-\alpha n) \; d\alpha \\ &=\int_{\mathfrak{M}(q,a)}V(\alpha ;q,a)^s e(-\alpha n) \; d\alpha +O\left( N^{s-k-1+3\nu} \right)
\end{aligned}
$$

 が成立。したがって $a,q$に渡って足し合わせれば

$$
\begin{aligned}
\int_{\mathfrak{M}}f(\alpha )^s e(-\alpha n) \; d\alpha &=R^*(n)+O\left( N^{s-k-1+5\nu} \right) \\
&=R^*(n) +O\left( n^{s/k-1 - \delta }\right)
\end{aligned}
$$

が得られる。ここで

$$
\begin{aligned}
&R^*(n)=\sum_{q\le N^{\nu}} \sum_{\substack{a=1 \\ (q,a)=1}}^q \int_{\mathfrak{M}(q,a)}V(\alpha ;q,a)^s e(-\alpha n) \; d\alpha \\
\end{aligned}
$$

であり、 $\delta = (1-5\nu )/k$である。$\nu$が小さければ $\delta>0$となる。容易に

$$
R^*(n)=\mathfrak{S}^*(n)J^*(n)
$$

と分解できるので式(6)が得られた。したがって主張が示された。(QED)

## 特異級数

Lem3で得られた $R(n)$の漸近公式で現れた $\mathfrak{S}^*(n),J^*(n)$をもう少しだけ単純化していきます。ここでは $\mathfrak{S}^*(n)$について考えます。定義式を再掲しておくと

$$
\begin{aligned}
\mathfrak{S}^*(n)=\sum_{q\le N^{\nu}}\sum_{\substack{a=1\\ (q,a)=1}}^q \frac{1}{q^s}S(q,a)^s e\left( -\frac{a}{q}n \right)
\end{aligned}
$$

$$
S(q,a)=\sum_{m=1}^qe\left( \frac{a}{q}m^k \right)
$$

です。

> **Lem4**
>
> 任意の $n$と $s {>}2^k$に対して
>
> $$
> \begin{aligned}
> \mathfrak{S}(n):=\sum_{q=1}^{\infty}\sum_{\substack{a=1\\ (q,a)=1}}^q \frac{1}{q^s}S(q,a)^s e\left( -\frac{a}{q}n \right)
> \end{aligned}
> $$
>
> は $n$に関して一様に絶対収束する。

**証明** まず $S(q,a)$はWeylの不等式[^5]により任意の $\varepsilon>0$に対して

$$
S(a,q) \ll q^{1+\varepsilon -1/2^{k-1}} \quad ( \forall (a,q)=1 )
$$

と評価できる。したがって

$$
\begin{aligned}
\sum_{\substack{a=1\\ (q,a)=1}}^q \frac{1}{q^s}S(q,a)^s e\left( -\frac{a}{q}n \right)\ll q^{s\left( \varepsilon -1/2^{k-1}\right) +1}
\end{aligned}
$$

となる。 $\varepsilon$が十分小さければ $\varepsilon -1/2^{k-1}{<}0$なので

$$
\ll q^{-1-1/2^{k-1}+\varepsilon}
$$

（式7）

が成立[^6]。十分小さい $\varepsilon$に対して $1+1/2^{k-1}-\varepsilon >1$なので $\mathfrak{S}(n)$は絶対収束する。(QED)

$\mathfrak{S}(n)$をWaringの問題に関する**特異級数**と呼びます。$\mathfrak{S}^*(n)$との関係は次の通りです。

> **Lem5**
>
> $s{>}2^k$とする。このときある定数 $\delta =\delta_k {>}0$が存在して
>
> $$
> \mathfrak{S}^*(n)=\mathfrak{S}(n)+O\left( \frac{1}{n^{\delta}}\right)
> $$
>
> が成立。

**証明**式(7)において $\varepsilon =1/2^k$と取れば

$$
\begin{aligned}
\mathfrak{S}(n)-\mathfrak{S}^*(n)&\ll \sum_{q>N^{\nu}}\frac{1}{q^{1+1/2^k}} \\
&\ll \int_{N^{\nu}}^{\infty} \frac{1}{x^{1+1/2^k}}\; dx \ll N^{-\nu /2^k}
\end{aligned}
$$

を得る。よって$N^k =[n^{1/k}]^k \gg n$に注意して

$$
\begin{aligned}
\mathfrak{S}(n)-\mathfrak{S}^*(n)&\ll n^{-\nu /k2^k}
\end{aligned}
$$

 $\delta =\nu /k2^k$と置けば題意が成立。(QED)

## 特異積分

次は $J^*(n)$の方の議論します。まず$J^*(n)$の定義中の被積分関数に対して一つ補題を用意します。

> **Lem6**
>
> Lem2で定義した関数
>
> $$
> v(\beta )=\sum_{m=1}^n\frac{1}{k}m^{1/k-1}e(\beta m)
> $$
>
> に対して
>
> $$
> v(\beta )\ll \min \left\lbrace n^{1/k} , |\beta |^{-1/k} \right\rbrace \quad \left( |\beta |\le \frac{1}{2} \right)
> $$
>
> が成立。

**証明** 二つに場合分けして考える。

( $n \le 1/|\beta|$のとき) このとき

$$
\min \left\lbrace n^{1/k} , |\beta |^{-1/k} \right\rbrace= n^{1/k}
$$

であるから $v (\beta ) \ll n^{1/k}$を示せばよい。これは式(5)を用いれば

$$
v(\beta ) \le n^{1/k} + O(1) \ll n^{1/k}
$$

となり従う。

( $1/n \le |\beta| \le 1/2$のとき) このときは $v(\beta )\ll |\beta |^{-1/k}$を示せばよい。$M=[|\beta|^{-1}]$と置いて

$$
\begin{aligned}
v(\beta )=&\sum_{m=1}^M \frac{1}{k}m^{1/k-1}e(\beta m) \\
&+ \sum_{m=M+1}^n\frac{1}{k}m^{1/k-1}e(\beta m)
\end{aligned}
$$

と和を分ける。第一項は三角不等式および式(5)によって

$$
\sum_{m=1}^M\frac{1}{k}m^{1/k-1}e(\beta m) \ll M^{1/k} \le |\beta |^{-1/k}
$$

と評価できる。第二項は

$$
A_{i,j} =\sum_{m=i}^je(\beta m)
$$

$$
c_j=\frac{1}{k}j^{1/k-1}
$$

と定めればAbel変形[^7]により

$$
\sum_{m=M+1}^n\frac{1}{k}m^{1/k-1}e(\beta m)= \sum_{j=M+1}^nA_{M+1,j}(c_j-c_{j+1} )+ A_{M+1,n}c_{n+1}
$$

と変形できる。今、$|\beta|\le 1/2$より $\| \beta \|=|\beta|$である[^8]。したがって[指数和に関するWeylの不等式 - プライムス](2020-07-21_wyle's_inequality.md)のProp3と $|\beta|^{-1} \le n$より

$$
A_{M+1,j} \ll \min \lbrace n, |\beta|^{-1} \rbrace = |\beta|^{-1} \quad (j \le n)
$$

が成立。$c_j$が単調減少列であることに注意して $v(\beta)$の第二項は

$$
\begin{aligned}
\sum_{m=M+1}^n\frac{1}{k}m^{1/k-1}e(\beta m) &\ll |\beta|^{-1} \sum_{j=M+1}^n (c_j-c_{j+1}) + |\beta|^{-1}c_{M+1} \\
&\ll |\beta|^{-1}c_{M+1} \\
&\le |\beta |^{-1}c_M \le |\beta |^{-1/k}
\end{aligned}
$$

と評価できる。以上より主張が示された。(QED)

十分大きい $n$に対して $[-N^{\nu-k},N^{\nu-k}] \subset [-1/2,1/2]$となるので、Lem6より$J^*(n)$の積分区間を $[-1/2,1/2]$に置き換えたときの誤差を次のように計算することができます。

> **Lem7**
>
> $J(n)$を
>
> $$
> J(n)=\int_{-1/2}^{1/2} v(\beta)^se(-\beta n)\; d\beta
> $$
>
> と置くと、ある定数 $\delta =\delta_k >0$が存在して $s>k$に対して
>
> $$
> J^*(n)=J(n)+O\left( n^{s/k-1-\delta} \right)
> $$
>
> が成立。

**証明** $n$が十分大きければ

$$
J(n)-J^*(n) \ll \int_{N^{\nu-k}}^{1/2}\left| v(\beta)^s \right| \; d\beta
$$

が成立。Lem6を用いれば 、$s/k>1$に注意して

$$
\ll \int_{N^{\nu-k}}^{1/2} \beta ^{-s/k} \; d\beta \le  \int_{N^{\nu-k}}^{\infty} \beta ^{-s/k} \; d\beta \ll n^{s/k-1 +\nu/k -\nu s/k^2}
$$

$s\ge k+1$より

$$
\ll n^{s/k-1-\nu/k^2}
$$

したがって $\delta =\nu/k^2$とすれば主張が成立。(QED)

$J(n)$はWaringの問題に関する**特異積分**と呼ばれます。

## まとめ -Major arc上の漸近公式-

Lem5及びLem7で得られた特異級数と特異積分の漸近式をLem3の $R(n)$の漸近式に代入すると次の漸近公式が得られます。

> **Thm8**
>
> ある $\delta=\delta_k>0$が存在して $s>2^k$に対し
>
> $$
> R(n)=\mathfrak{S}(n)J(n)+O\left( n^{s/k-1-\delta} \right)
> $$
>
> が成立。

※以下の証明では先のLem中で示した様々な $\delta$をすべて同じ記号 $\delta$で表します。

**証明**  $s>2^k$ならLem4より $\mathfrak{S}(n)=O(1)$が成立。またLem6を用いれば

$$
\begin{aligned}
J(n) &\ll \int_{-1/2}^{1/2}\min \left\lbrace n^{s/k}, |\beta|^{-s/k} \right\rbrace \; d \beta \\
&\ll \int_{0}^{1/2}\min \left\lbrace n^{s/k}, \beta^{-s/k} \right\rbrace \; d \beta \\
&=\int_{0}^{1/n}n^{s/k}\; d\beta +\int_{1/n}^{1/2} \beta^{-s/k}\; d\beta
\ll n^{s/k-1}
\end{aligned}
$$

と評価できる。したがってLem5とLem7の公式をLem3に代入すれば $s>2^k$のとき

$$
R(n)=\mathfrak{S}(n)J(n)+O\left( n^{s/k-1-\delta} \right)
$$

が得られる。(QED)

## おわりに

なかなか計算がハードでした。次回「[特異積分と特異級数](2020-09-02_circle-method-4.md)」に続く。

[^1]: 参照:[アーベルの総和公式 - Wikipedia](https://ja.wikipedia.org/wiki/%E3%82%A2%E3%83%BC%E3%83%99%E3%83%AB%E3%81%AE%E7%B7%8F%E5%92%8C%E5%85%AC%E5%BC%8F)
[^2]: 参照:[オイラーの和公式 - Wikipedia](https://ja.wikipedia.org/wiki/%E3%82%AA%E3%82%A4%E3%83%A9%E3%83%BC%E3%81%AE%E5%92%8C%E5%85%AC%E5%BC%8F)
[^3]: 追記:Euler-Maclaurinの和公式でも導けるが、[積分判定法](https://ja.wikipedia.org/wiki/%E7%A9%8D%E5%88%86%E5%88%A4%E5%AE%9A%E6%B3%95)を用いるとより容易に導ける。
[^4]: 参照:[因数分解公式（n乗の差，和） | 高校数学の美しい物語](https://mathtrain.jp/factorization2)
[^5]: 参照: [指数和に関するWeylの不等式 - プライムス](2020-07-21_wyle's_inequality.md)
[^6]: $\varepsilon$は適当に置き換えた。
[^7]: 参照:[部分和分 - Wikipedia](https://ja.wikipedia.org/wiki/%E9%83%A8%E5%88%86%E5%92%8C%E5%88%86)
[^8]: ここで $\| \beta \|=\min_{m \in \mathbb{Z}} |\beta -m|$
