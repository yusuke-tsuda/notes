---
title: "素因数の個数と一般化von Mangoldt関数"
date: "06/16/2020 00:42:12"
status: "Publish"
categories:
  - "ゼータ関数"
  - "素数"
  - "解析的整数論"
source_basename: "generalized_von_Mangoldt_function"
---

# 素因数の個数と一般化von Mangoldt関数

自然数 $n$に対して、$n$を割り切る素数 $p|n$の個数について考えます。

- [参考文献](#参考文献)
- [von Mangoldt関数](#von-mangoldt関数)
- [リーマンのゼータ関数とvon Mangoldt関数](#リーマンのゼータ関数とvon-mangoldt関数)
- [一般化von Mangoldt関数](#一般化von-mangoldt関数)
- [おわりに](#おわりに)

## 参考文献

**The Riemann Zeta-Function: Theory and Applications**

- [The Riemann Zeta-Function: Theory and Applications (Dover Books on Mathematics) (English Edition)](https://www.amazon.co.jp/dp/B00A736KTU)

## von Mangoldt関数

自然数 $n$に対して**von Mangoldt関数** $\Lambda (n)$を

$$
\Lambda (n)=
\begin{cases}
\log p \quad &(n=p^k ) \\
0 \quad &(\mathrm{その他})
\end{cases}
$$

と定めます。ここで $p$は素数、$k$は自然数とします。いくつか具体的に計算してみると

$$
\begin{aligned}
&\Lambda (2)=\log 2 \\
&\Lambda (9)=\log 3 \\
&\Lambda (10)=0
\end{aligned}
$$

というようになります。この関数は素数分布論の基礎となる関数で、たとえば素数定理は

$$
\sum_{n \le x} \Lambda (n) \sim x \quad (x\to \infty )
$$

と同値です。
今回は素数分布の話には触れずに冒頭の**素因数の個数**について考えたいと思います。この観点から von Mangoldt関数を見てみると

$n$が二つ以上の素因数を持つ $\Rightarrow$ $\Lambda (n)=0$

が成り立っています。待遇をとれば

$\Lambda (n) \neq 0$ $\Rightarrow$ $n$の素因数は高々1つ

となるので、つまり $\Lambda (n)$の値から $n$の素因数の個数に関する情報が取り出せることがわかります。
以降、これを一般化して $\Lambda_k (n)$を

$n$が $k+1$個以上の素因数を持つ $\Rightarrow$ $\Lambda_k(n)=0$　　(☆)

が成り立つような関数の構成を目指します[^1]。

## リーマンのゼータ関数とvon Mangoldt関数

もう少しvon Mangoldt関数を観察して、von Mangoldt関数とリーマンゼータ関数の関係を見つけます。リーマンゼータ関数は素数に渡る積であるEuler積

$$
\zeta (s) =\sum_{n=1}^\infty \frac{1}{n^s} = \prod_{p}(1-p^{-s})^{-1}
$$

を持っています[^2]。両辺の対数を取れば

$$
\log \zeta (s)= -\sum_{p} \log \Big{(}1-\frac{1}{p^s} \Big{)}
$$

となりますが、 $\log (1-z)$のTaylor展開

$$
\log (1-z) = - \sum_{n=1}^{\infty}\frac{z^n}{n}
$$

を用いることで、さらに

$$
\log \zeta (s) = \sum_p \sum_{n=1}^{\infty} \frac{1}{np^{ns}}
$$

と書くことができます。この両辺を微分すれば、右辺を項別微分できて

$$
\frac{\zeta'(s)}{\zeta (s)} =- \sum_{p} \sum_{n=1}^{\infty} \frac{\log p}{p^{ns}}
$$

右辺の和は分母が素数 $p$の冪であるときに分子に $\log p$が現れ、それ以外は0であるようなDirichlet級数になっています。したがってvon Mangoldt関数を用いて

$$
\frac{\zeta'(s)}{\zeta (s)} =-\sum_{n=1}^{\infty}\frac{\Lambda (n)}{n^s}
$$

（式1）

と書き下すことができます。リーマンゼータ関数とvon Mangoldt関数をつなげることができました。
Dirichlet畳み込み積を用いれば[^3]

$$
\frac{1}{\zeta (s)}=\sum_{n=1}^{\infty}\frac{\mu (n)}{n^s}, \; \zeta'(s)=-\sum_{n=1}^{\infty}\frac{\log n}{n^s}
$$

であることより、式(1)の両辺の係数を比較することで

$$
\Lambda (n)=\mu \ast \log (n)
$$

（式2）

が成り立つことがわかります。ここで $\log$は対数関数の定義域を自然数に制限した数論的関数とします。

## 一般化von Mangoldt関数

それでは式(1)をモチベーションにvon Mangoldt関数を一般化を試みます。どこを一般化するかというと式(1)における**左辺の微分回数を一般化**します。自然数$k$に対して式(2)のときと同様に

$$
\frac{\zeta^{(k)}(s)}{\zeta (s)} = (-1)^k \sum_{n=1}^{\infty}\frac{ \mu \ast \log^k (n)}{n^s}
$$

と計算できます。ここで数論的関数 $\log^{k}$は

$$
\log^k(n) = (\log n)^k
$$

です。そこで**一般化von Mangoldt関数** $\Lambda_k(n)$を

$$
\Lambda_k(n):= \mu \ast \log^k (n)
$$

というように定義します。$k=1$のときは von Mangoldt関数に一致します。以下 $\Lambda _k (n)$が目標の(☆)を満たす関数であることを証明します。

> **補題**
>
> 自然数 $k$に対して
>
> $$
> \Lambda_{k+1}(n) = \Lambda_k(n)\log n +\Lambda_k \ast \Lambda (n)
> $$
>
> が成立。

**証明**

$$
\Big{(}\frac{\zeta^{(k)}(s)}{\zeta (s)} \Big{)}'= \frac{\zeta^{(k+1)}(s)}{\zeta (s)}- \frac{\zeta^{(k)}(s)}{\zeta (s)} \cdot \frac{\zeta'(s)}{\zeta (s)}
$$

（式3）

であり、各項をDirichlet級数で表すと

$$
\Big{(}\frac{\zeta^{(k)}(s)}{\zeta (s)} \Big{)}'= (-1)^{k+1}\sum_{n=1}^{\infty} \frac{\Lambda_k(n) \log n}{n^s}
$$

$$
\frac{\zeta^{(k+1)}(s)}{\zeta (s)}=(-1)^{k+1}\sum_{n=1}^{\infty}\frac{\Lambda_{k+1}(n)}{n^s}
$$

$$
\frac{\zeta^{(k)}(s)}{\zeta (s)} \cdot \frac{\zeta'(s)}{\zeta (s)}=(-1)^{k+1} \sum_{n=1}^{\infty} \frac{\Lambda_k \ast \Lambda (n)}{n^s}
$$

であるから式(3)の両辺の係数を比較すれば所望の式が得られる。(QED)

> **定理**
>
>

$\Lambda_k (n)$は(☆)を満たす。

**証明**  $k$に関する帰納法で示す。$k=1$のときはvon Mangoldt関数なので(☆)が成立している。以下 $k$で成り立つと仮定して $k+1$の場合を示す。自然数$n$が $k+1$個より多くの素因数を持つと仮定。このとき帰納法の仮定より補題の右辺第一項は消えて

$$
\Lambda_{k+1} (n)=\Lambda_k \ast \Lambda (n) =\sum_{d|n}\Lambda_k (d)\Lambda \Big{(}\frac{n}{d}\Big{)}
$$

（式4）

が成立。右辺の約数に渡る和において、$d$の素因数が $k$個より多い部分は帰納法の仮定より0になるから $d$の素因数の個数は $k$個以下としてよい。しかし $d$の素因数の個数が $k$個以下なら $n/d$の素因数の個数は2個以上であるから、やはりこの部分の影響も0である。したがって式(4)の右辺は0になり $k+1$のときも証明できた。以上より任意の$k$に対して $\Lambda_k(n)$は(☆)を満たす。(QED)

## おわりに

高々二つの素数の積で表される数は概素数と呼ばれますが、こういうタイプの数の扱いは一般化von Mangoldt関数に帰着されます。

[^1]: もちろん(☆)を満たす関数はいくらでも作れて、たとえば(☆)という命題の指示関数なども挙げられる。ここではより数論色の濃い関数の構成を目指し、特にリーマンゼータ関数と関連するような関数を構成する。
[^2]: 以降の計算は収束性等の議論を無視して形式的に計算している。実際にここでの計算は $\Re (s) >1$で成立する。
[^3]: Dirichlet畳み込み積については[数論的関数に対するDirichletの畳み込み積 - プライムス](2020-04-05_Dirichlet-convolution-product.md)を参照。
