---
title: "Dirichlet L関数の基本性質と関数等式"
date: "12/05/2020 11:15:12"
status: "Publish"
categories:
  - "ゼータ関数"
  - "解析的整数論"
  - "素数"
source_basename: "the_funcitonal_equation_for_L-function"
---

# Dirichlet L関数の基本性質と関数等式

Dirichlet L関数についての簡単な性質を紹介し関数等式を証明します。
Dirichlet L関数は[算術級数の素数定理](2020-05-04_error_of_primes_in_arithmetic_progression.md)の証明にも用いられる非常に重要な複素関数のクラスです。

- [参考文献](#参考文献)
- [Dirichlet L関数の定義と性質](#dirichlet-l関数の定義と性質)
- [Euler積表示](#euler積表示)
- [関数等式の証明に必要な補題](#関数等式の証明に必要な補題)
- [Dirichlet L関数の関数等式](#dirichlet-l関数の関数等式)
- [一般化されたRiemann予想](#一般化されたriemann予想)
- [おわりに](#おわりに)

## 参考文献

**(1)素数とゼータ関数 (共立講座 数学の輝き)**

- [素数とゼータ関数 (共立講座 数学の輝き)](https://www.amazon.co.jp/dp/4320112008)

**(2)Multiplicative Number Theory (Graduate Texts in Mathematics 74)**

- [Multiplicative Number Theory (Graduate Texts in Mathematics 74) (Graduate Texts in Mathematics (74))](https://www.amazon.co.jp/dp/0387950974)

**(3) 解析的整数論〈1〉素数分布論 (朝倉数学大系)**

- [解析的整数論〈1〉素数分布論 (朝倉数学大系)](https://www.amazon.co.jp/dp/425411821X)

Dirichlet L関数は Dirichlet指標と密接に関係しています。Dirichlet指標については以下の記事の結果を引用します。
[Dirichlet指標について](2020-06-27_dirichlet_character_1.md)
[Dirichlet指標のGauss和について](2020-06-02_Gauss_sum_of_Dirichlet_character.md)

## Dirichlet L関数の定義と性質

Dirichlet指標 $\chi$に対して

$$
L(s,\chi)=\sum_{n=1}^\infty \frac{\chi(n)}{n^s}
$$

と定め、これを**指標 $\chi$に付随するDirichlet L関数**、もしくは単にDirichlet L関数と呼びます。$L(s,\chi)$の収束性については次が成立します。

> **Lem1**
>
> $\chi$が自明指標なら $L(s,\chi)$は $\Re(s)>1$で広義一様に収束して正則関数となる。$\chi$が非自明指標なら $L(s,\chi)$は $\Re(s)>0$で広義一様に収束して正則関数となる。

**証明**　まず $\chi$が自明指標のときは $\Re(s)>0$で広義一様に絶対収束することがわかるので、この範囲で $L(s,\chi)$が正則関数であることがわかる。一方 $\chi$が非自明指標の場合は[Dirichlet指標について - プライムス](2020-06-27_dirichlet_character_1.md)の定理4から

$$
\sum_{n=1}^N \chi(n) \le q \quad (\forall N \in \mathbb{N})
$$

（式1）

が成立。[Abel総和公式](https://ja.wikipedia.org/wiki/%E3%82%A2%E3%83%BC%E3%83%99%E3%83%AB%E3%81%AE%E7%B7%8F%E5%92%8C%E5%85%AC%E5%BC%8F)を用いることで

$$
\sum_{n\le x} \frac{\chi(n)}{n^s}=\frac{\sum_{n\le x}\chi(n)}{x^s}+s\int_1^{\infty}\frac{\sum_{n\le t}\chi(n)}{t^{s+1}} \; dt
$$

と表せるが、式(1)より $\Re(s)>0$ なら$x\to \infty$で第一項は 0に収束し第二項は広義一様に絶対収束することがわかる。したがって主張が示された。(QED)

従って $\chi$が非自明指標なら $L(s,\chi)$が $\Re(s)>0$で正則になるのでリーマンゼータ関数のような $s=1$での極は発生しません。つまりL関数の特殊値 $L(1,\chi)$を考えることができるのですが、**この値を正確に求める問題は解析数論における難問の一つ**として残っています[^1]。

## Euler積表示

Dirichlet L関数も素数にわたる無限積表示であるEuler積表示を持つことが知られています。

> **Thm2(Euler積表示)**
>
> 任意のDirichlet指標 $\chi$に対して
>
> $$
> L(s,\chi)=\prod_{p}\left( 1-\frac{\chi(p)}{p^s}\right)^{-1} \quad (\Re (s) >1)
> $$
>
> が成立。

**証明**　$2=p_1{<}p_2{<}\cdots$を昇順の全ての素数列とする。$L(s,\chi)$の定義級数は $\Re(s)>1$で絶対収束するので、$\chi$の完全乗法性に注意して $p_1=2$に対し

$$
L(s,\chi)-\frac{\chi(2)}{2^s}L(s,\chi)=1+\frac{\chi(3)}{3^s}+\frac{\chi(5)}{5^s}+\frac{\chi(7)}{7^s}+\cdots
$$

となる。同様に $p_2=3$に対し

$$
\begin{aligned}
&\left(1-\frac{\chi(2)}{2^s}\right)L(s,\chi)-\frac{\chi(3)}{3^s}\left(1-\frac{1}{2^s}\right)L(s,\chi) \\
&=\left(1-\frac{\chi(2)}{2^s}\right)\left(1-\frac{\chi(3)}{3^s}\right)L(s,\chi) \\
&=1+\frac{\chi(5)}{5^s}+\frac{\chi(7)}{7^s}+\frac{\chi(11)}{11^s}+\cdots
\end{aligned}
$$

と計算できる。この操作を $p_{N-1}$まで続けることで

$$
\prod_{n=1}^{N-1}\left(1-\frac{\chi(p_n)}{p_n^s}\right)L(s,\chi)=1+\frac{\chi(p_N)}{p_N^s}+\cdots
$$

が得られるが、この右辺の和は $\Re(s)>1$なら

$$
\left| \frac{\chi(p_N)}{p_N^s}+\cdots \right| < \sum_{n=N}^{\infty}\frac{1}{n^{\Re(s)}} \to 1 \quad (N\to \infty)
$$

となるから $N\to \infty$の極限を取ることで

$$
\prod_p\left(1-\frac{\chi(p)}{p^s}\right)L(s,\chi)=1
$$

が得られる。(QED)

法 $q$の指標 $\chi$が法 $q_1|q$の指標 $\chi_1$で生成されるとは

$$
\chi(n)=
\begin{cases}
\chi_1(n) \quad &((n,q)=1) \\
0 \quad &((n,q)>1)
\end{cases}
$$

が成立することを言います。$\chi$が $\chi_1$から生成されるとき、Euler積を用いることで付随するDirichlet L関数の間の関係式を導くことができます。

> **Cor3**
>
> $q_1|q$とし、$\chi$は法 $q$のDirichlet指標で $\chi_1$は $\chi$を生成する法 $q_1$のDirichlet指標とする。このとき
>
> $$
> L(s,\chi)=\prod_{p|q}\left( 1-\frac{\chi_1(p)}{p^s}\right) L(s,\chi_1)
> $$
>
> が成立する。

**証明**  Euler積表示を用いれば

$$
L(s,\chi)=\prod_{(p,q)=1}\left( 1-\frac{\chi_1(p)}{p^s}\right)^{-1}=\prod_{p|q}\left( 1-\frac{\chi_1(p)}{p^s}\right) L(s,\chi_1)
$$

となる。(QED)

特に法 $q$の自明指標 $\chi_0$に付随するDirichlet L関数は

$$
L(s,\chi_0)=\prod_{p|q} \left(1-\frac{1}{p^s} \right) \zeta(s)
$$

とリーマンゼータ関数を用いて書くことができます。またこの公式よりほとんどの場合 $\chi$が原始指標のときのみを考えればよいことがわかります。また関数等式を含むL関数に対する主張の多くが $\chi$が原始指標のときのみ成立します。さらに因子 $1-\chi(p){/}p^s$は虚軸上に零点を持つことが容易に分かるので、$\chi$が非原始指標なら $L(s,\chi)$(を解析接続したもの)が虚軸上に零点を持つことがわかります。

## 関数等式の証明に必要な補題

Dirichlet L関数の関数等式は概ねリーマンゼータ関数の関数等式の証明と同じ方法で示すことができます。ただし、Dirichlet指標に関する知識などが必要になるためここでまとめておきます。

> **Lem4(Gauss和の性質)**
>
> $\chi$を法 $q$の原始的Dirichlet指標とし
>
> $$
> \tau (\chi ):=\sum_{n=1}^q \chi(n) e^{2\pi i n /q}
> $$
>
> とする。この時、
>
> $$
> \chi(n) \tau (\bar{\chi})=\sum_{h=1}^q\bar{\chi}(h)e^{2\pi i n h /q} \quad (\forall n \in \mathbb{Z})
> $$
>
> （式2）
>
> 及び
>
> $$
> {|} \tau (\chi)|=q^{1/2}
> $$
>
> （式3）
>
> が成立する。

**証明**  [Dirichlet指標のGauss和について - プライムス](2020-06-02_Gauss_sum_of_Dirichlet_character.md)を参照。(QED)

> **Lem5**
>
> 任意の$x>0, \alpha \in \mathbb{R}$に対し
>
> $$
> \sum_{n=-\infty}^{\infty}e^{-n^2\pi x+2\pi i n \alpha}
> =x^{-1/2}\sum_{n=-\infty}^{\infty}e^{-(n+\alpha)^2\pi /x}
> $$
>
> （式4）
>
> が成立する。

**証明**  [Poissonの和公式とテータ関数のモジュラー関係式 - プライムス](2020-04-24_poisson_summation.md#テータ関数のモジュラー関係式)を参照。(QED)

> **Lem6**
>
> 任意の$x>0, \alpha \in \mathbb{R}$に対し
>
> $$
> \sum_{n=-\infty}^{\infty}ne^{-n^2\pi x+2\pi i n \alpha}
> =ix^{-3/2}\sum_{n=-\infty}^{\infty}(n+\alpha)e^{-(n+\alpha)^2\pi /x}
> $$
>
> （式5）
>
> が成立する。

**証明**  $x>0$を固定すると式(4)の両辺は変数 $\alpha$の関数と見ることができる。両辺ともに和は一様に絶対収束するので $\alpha$について項別に微分できて

$$
\sum2\pi i ne^{-n^2\pi x+2\pi i n \alpha}=-x^{-1/2}\sum2(n+\alpha)\frac{\pi}{x}e^{-(n+\alpha)^2\pi /x}
$$

が得られる。これを整理すれば式(5)が得られる。(QED)

## Dirichlet L関数の関数等式

まず関数等式の主張を見ていきます。Dirichlet L関数の関数等式の証明には $\chi(-1)$の値に関する場合分けが必要になります(理由は後述)。そこで $\epsilon_{\chi}$を

$$
\epsilon_{\chi}=
\begin{cases}
0 \quad &(\chi(-1)=1) \\
1 \quad &(\chi(-1)=-1)
\end{cases}
$$

と定めます。さらに簡単のため $L(s,\chi)$の代わりに

$$
\xi(s,\chi)=\left( \frac{\pi}{q}\right)^{-(s+\epsilon_{\chi})/2}\Gamma \left(\frac{s+\epsilon_{\chi}}{2} \right) L(s,\chi)
$$

という複素関数を用います。次がDirichlet L関数に対する関数等式です。

> **Thm7(関数等式)**
>
> $\chi$を法 $q$の原始指標とする。このとき $\xi(s,\chi)$は $\mathbb{C}$に解析接続され
>
> $$
> \frac{i^{\epsilon_{\chi}}q^{1/2}}{\tau(\chi)}\xi(s,\chi)=\xi(1-s,\bar{\chi})
> $$
>
> が任意の $s\in \mathbb{C}$で成立する。

リーマンゼータ関数の場合と比べて余計な因子 $i^{\epsilon_{\chi}}q^{1/2}/\tau (\chi)$がかかっていたり、変数 $s$を $s+\epsilon_{\chi}$とシフトしていたりと幾分複雑です。さらに関数等式は $\xi(s,\chi)$と $\xi(s,\bar{\chi})$という異なる関数の間に成立する関係式となっています。しかし証明自体の難易度はリーマンゼータ関数とほぼ同じです。

Thm5を証明するために、まずはガンマ関数とL関数を関係付ける次の補題を示します。

> **Lem8**
>
> 関数 $\omega(x,\chi)$を
>
> $$
> \omega(x,\chi)=\sum_{n=1}^{\infty}n^{\epsilon_{\chi}}\chi(n)e^{-n^2\pi x/q}
> $$
>
> と定める。このとき
>
> $$
> \xi(s,\chi)=\int_{0}^{\infty} x^{(s+\epsilon_{\chi})/2-1}\omega (x,\chi) \; dx
> $$
>
> （式6）
>
> が $\Re(s)>1$で成立する。

**証明**  ガンマ関数の定義式より

$$
\Gamma \left(\frac{s+\epsilon_{\chi}}{2}\right) =\int_0^{\infty}e^{-t}t^{(s+\epsilon_{\chi})/2-1} \;dt
$$

が $\Re(s)>0$で成立。積分変数を自然数 $n$に対して $t\to n^2\pi x/q$と変数変換すれば

$$
\left( \frac{\pi}{q}\right)^{-(s+\epsilon_{\chi})/2}\Gamma\left(\frac{s+\epsilon_{\chi}}{2} \right) n^{-s}=\int_0^{\infty} x^{(s+\epsilon_{\chi})/2-1}n^{\epsilon_{\chi}}e^{-n^2\pi x/q}\; dt
$$

が得られる。したがって両辺に $\chi(n)$をかけた後、$n$に関する和を取ることで

$$
\xi(s,\chi)=\sum_{n=1}^{\infty}\int_0^{\infty} x^{(s+\epsilon_{\chi})/2-1}n^{\epsilon_{\chi}}\chi(n)e^{-n^2\pi x/q}\; dt
$$

が得られる。最後の無限和と積分は

$$
\int_0^{\infty} \left( \sum_{n=1}^{\infty}\; x^{(\sigma+\epsilon_{\chi})/2-1}n^{\epsilon_{\chi}}e^{-n^2\pi x/q}\right) \; dt
$$

が $\sigma>1$で収束することから $\Re(s)>1$で和と積分の順序を交換することができ主張が従う。(QED)

次にLem4~Lem6を用いて $\omega(x,\chi)$の関数等式を証明します。

> **Lem9**
>
> $\chi$が法 $q$の原始的Dirichlet指標なら、任意の $x>0$に対して
>
> $$
> \tau(\overline{\chi})\omega(x,\chi)=\left(\frac{i}{x}\right)^{\epsilon_{\chi}}\left(\frac{q}{x}\right)^{1/2}\omega \left(\frac{1}{x},\overline{\chi}\right)
> $$
>
> （式7）
>
> が成立する。

**証明**  $\omega(x,\chi)$の定義から

$$
2\omega(x,\chi)=\sum_{n=-\infty}^{\infty}n^{\epsilon_{\chi}}\chi(n)e^{-n^2\pi x/q}
$$

が成立。この両辺に $\tau(\bar{\chi})$をかけてLem4の式(2)を適用すると

$$
2\tau(\bar{\chi})\omega(x,\chi)=\sum_{h=1}^q \bar{\chi}(h) \sum_{n=-\infty}^{\infty} n^{\epsilon_{\chi}}e^{-n^2\pi x/q+2\pi i nh/q}
$$

（式8）

が得られる。次にこの公式の $n$に関する和に対してLem5とLem6を適用する。$\epsilon_{\chi}=0$のときは式(4)を $x=x/q,\alpha=h/q$として適用することで

$$
\sum_{n=-\infty}^{\infty}e^{-n^2\pi x/q+2\pi i n h/q}=\left( \frac{q}{x} \right)^{1/2}\sum_{n=-\infty}^{\infty}e^{-(qn+h)^2\pi /qx}
$$

が得られる。一方で $\epsilon_{\chi}=1$のときは式(5)を $x=x/q,\alpha=h/q$として適用することで

$$
\sum_{n=-\infty}^{\infty}ne^{-n^2\pi x/q+2\pi i n h/q}=\left( \frac{i}{x}\right) \left( \frac{q}{x} \right)^{1/2} \sum_{n=-\infty}^{\infty} (qn+h)e^{-(qn+h)^2\pi /qx}
$$

が得られる。これらの結果はまとめて

$$
\begin{aligned}
&\sum_{n=-\infty}^{\infty}n^{\epsilon_{\chi}}e^{-n^2\pi x/q+2\pi i n h/q}\\
&=\left( \frac{i}{x}\right)^{\epsilon_{\chi}} \left( \frac{q}{x} \right)^{1/2} \sum_{n=-\infty}^{\infty} (qn+h)^{\epsilon_{\chi}}e^{-(qn+h)^2\pi /qx}
\end{aligned}
$$

と書くことができる。この式を式(8)に代入すれば

$$
\begin{aligned}
&2\tau(\bar{\chi})\omega(x,\chi) \\
&=\left( \frac{i}{x}\right)^{\epsilon_{\chi}} \left( \frac{q}{x} \right)^{1/2}\sum_{h=1}^q \sum_{n=-\infty}^{\infty} \bar{\chi}(h)(qn+h)^{\epsilon_{\chi}}e^{-(qn+h)^2\pi /qx}
\end{aligned}
$$

となるが、$\chi(h)=\chi(qn+h)\; (\forall n,h)$に注意すればこれは

$$
\begin{aligned}
&=\left( \frac{i}{x}\right)^{\epsilon_{\chi}} \left( \frac{q}{x} \right)^{1/2}\sum_{h=1}^q \sum_{n=-\infty}^{\infty} \bar{\chi}(qn+h)(qn+h)^{\epsilon_{\chi}}e^{-(qn+h)^2\pi /qx} \\
&=\left( \frac{i}{x}\right)^{\epsilon_{\chi}} \left( \frac{q}{x} \right)^{1/2}\sum_{n=-\infty}^{\infty}\bar{\chi}(n)n^{\epsilon_{\chi}}e^{-n^2\pi /qx} \\
&=2\left( \frac{i}{x}\right)^{\epsilon_{\chi}} \left( \frac{q}{x} \right)^{1/2} \omega\left(\frac{1}{x},\bar{\chi}\right)
\end{aligned}
$$

と書き直せる。したがって主張が示された。(QED)

以上で準備は終わりです。L関数の関数等式を証明します。

**Thm7の証明**  Lem8の式(6)の積分を $\int_0^1$の部分と $\int_1^{\infty}$の二つに分割し、$\int_0^1$の方の積分のみ $x \to 1/x$と変数変換すれば

$$
\begin{aligned}
\xi(s,\chi)=&\int_1^{\infty}x^{-(s+\epsilon_{\chi})/2-1}\omega \left( x^{-1},\chi \right) dx \\
&+\int_1^{\infty}x^{(s+\epsilon_{\chi})/2-1}\omega(x,\chi) \; dx
\end{aligned}
$$

さらに一つ目の積分にLem9の式(7)を $x$を $x^{-1}$に置き換えて代入すれば

$$
\begin{aligned}
=&\frac{i^{\epsilon_{\chi}}q^{1/2}}{\tau(\bar{\chi})}\int_1^{\infty}x^{-(s-\epsilon_{\chi})/2-1/2}\omega(x,\bar{\chi}) \; dx \\
&+\int_1^{\infty}x^{(s+\epsilon_{\chi})/2-1}\omega(x,\chi) \; dx.
\end{aligned}
$$

（式9）

が得られる。最後の積分は両方とも全平面で絶対収束するので式(9)は $\xi(s,\chi)$の全平面への解析接続を与えている。ここで $\overline{\tau(\chi)}=(-1)^{\epsilon_{\chi}}\tau (\bar{\chi})$が定義から容易に分かること、及びLem4の式(3)に注意すれば

$$
\frac{i^{\epsilon_{\chi}}q^{1/2}}{\tau(\chi)} \cdot \frac{i^{\epsilon_{\chi}}q^{1/2}}{\tau(\bar{\chi})}=1
$$

が成立。したがって式(9)の両辺に $i^{\epsilon_{\chi}}q^{1/2}/\tau(\chi)$をかけると

$$
\begin{aligned}
\frac{i^{\epsilon_{\chi}}q^{1/2}}{\tau(\chi)}\xi(s,\chi)&=\int_1^{\infty}x^{-(s-\epsilon_{\chi})/2-1/2}\omega(x,\bar{\chi}) \; dx \\
&\quad +\frac{i^{\epsilon_{\chi}}q^{1/2}}{\tau(\chi)}\int_1^{\infty}x^{(s+\epsilon_{\chi})/2-1}\omega(x,\chi) \; dx
\end{aligned}
$$

この右辺は再び式(9)より

$$
=\xi(1-s,\bar{\chi})
$$

となる。したがって主張が示された。(QED)

## 一般化されたRiemann予想

Euler積と関数等式から原始指標に付随するDirichlet L関数の零点についての情報を取り出すことができます。

> **Thm10(L関数の自明零点)**
>
> 任意の指標 $\chi$に対し $L(s,\chi)$は $s=-2n-\epsilon_{\chi}\; (n=0,-1,-2,\dots)$で一位の零点を持つ。これら以外の零点は $0 \le \Re(s) \le 1$の範囲にある。

**証明**　まずThm2のEuler積表示からすべてのDirichlet L関数 $L(s,\chi)$は $\Re(s)>1$に零点を持たないことに注意。したがって $\xi(s,\chi)$も $\Re(s)>1$に零点を持たないことがわかる。$\xi(s,\chi)$の定義式

$$
\xi(s,\chi)=\left( \frac{\pi}{q} \right)^{-(s+\epsilon_{\chi})/2}\Gamma\left( \frac{s+\epsilon_{\chi}}{2}\right) L(s,\chi)
$$

において、最初の因子 $(\pi /q)^{-(s+\epsilon_{\chi})/2}$は零点も極も持たない関数である。一方 $\Gamma ((s+\epsilon_{\chi})/2)$は $s=-2n-\epsilon_{\chi}\; (n=0,-1,-2,\dots )$に一位の極を持ち零点は持たない。$\xi(s,\chi)$はThm7より整関数であるから $L(s,\chi)$はここで零点をもち、関数等式よりこれらの零点は全て一位の零点であることがわかる。もしこれらの零点以外に $\Re(s)<0$に $L(s,\chi)$の零点があるなら関数等式より矛盾が生じる。したがって主張が示される。(QED)

$L(s,\chi)$の $0\le \Re(s) \le 1$にある零点を非自明零点と呼びます。Riemann予想は次のようにDirichlet L関数にも一般化されます。

> **Con11(一般化されたRiemann予想)**
>
> 原始指標 $\chi$に付随するL関数 $L(s,\chi)$の任意の非自明零点 $\rho$は $\Re(\rho)=1/2$を満たす。

## おわりに

Dirichlet L関数に対する関数等式の初出はHurwitz(1882)だそうです。一般化されたRiemann予想の初出はA.Piltz(1885)だそうです。

[^1]: $L(s,\chi)$は $\chi$が実指標のとき $s=1$のごく近くの実軸上に零点を持つかもしれないことが知られている。この零点の非存在を示すことは解析数論のひとつの目標であるが、$L(1,\chi)$の下からの鋭い評価を求めることで $s=1$の近くに零点が存在しないことが証明できる。
