---
title: "Dirichlet指標について"
date: "06/27/2020 13:01:42"
status: "Publish"
categories:
  - "整数論"
  - "解析的整数論"
source_basename: "dirichlet_character_1"
---

# Dirichlet指標について

Dirichlet指標についてのまとめノートです。結構詳しく書けてると思うのでDirichlet指標について勉強していたら参考にしてみてください。

- [参考文献](#参考文献)
- [Dirichlet 指標の定義](#dirichlet-指標の定義)
- [基本的な性質](#基本的な性質)
- [準周期性と導手](#準周期性と導手)
- [原始指標の特徴付け](#原始指標の特徴付け)
- [Dirichlet指標の積分解と導手](#dirichlet指標の積分解と導手)
- [おわりに](#おわりに)

## 参考文献

**(1) Multiplicative Number Theory (Graduate Texts in Mathematics 74)**

- [Multiplicative Number Theory (Graduate Texts in Mathematics 74) (Graduate Texts in Mathematics (74))](https://www.amazon.co.jp/dp/0387950974)

**(2) 素数とゼータ関数 (共立講座 数学の輝き)**

- [素数とゼータ関数 (共立講座 数学の輝き)](https://www.amazon.co.jp/dp/4320112008)

一般の有限アーベル群上の指標については次の記事を参照
[有限アーベル群の指標について](2020-06-10_character_of_finite_abel_group.md)

## Dirichlet 指標の定義

Dirichlet指標とは乗法群 $(\mathbb{Z}/q\mathbb{Z})^{\times}$の指標を数論的関数として考えたものです。具体的には次のように定義されます。

> **Def1(Dirichlet指標)**
>
> $q$を整数とする。$\chi:\mathbb{Z}\to \mathbb{C}$が次の三つの条件を満たすとき $\chi$は**mod $q$のDiriclet指標**という。
>
> (1) $\chi (n)$は完全乗法的な関数である
>
> (2) $(n,q) =1 \Leftrightarrow \chi (n) \neq 0$
>
> (3) $n\equiv m \pmod{q}$ならば $\chi (n)=\chi (m)$

一つ例として、$\chi_0 (n)$を

$$
\chi_0 (n) :=
\begin{cases}
1 \quad ( (n,q)=1)\\
0 \quad ( (n,q)\;{>}\;1)
\end{cases}
$$

とするとこれはmod $q$のDirichlet指標になっています。この指標をmod $q$の**自明指標**と呼びます。自明指標でないものを非自明指標と呼びます。

mod $q$の指標を考えることは乗法群 $(\mathbb{Z}/q\mathbb{Z})^{\times}$の指標を考えることと同値です。実際、mod $q$のDirichlet指標 $\chi (n)$を与えたとき $\hat{\chi}$を

$$
\hat{\chi}(n+q\mathbb{Z}):=\chi (n)
$$

と置けば $\hat{\chi}$は $(\mathbb{Z}/q\mathbb{Z})^{\times}$の指標になります。また逆に $\hat{\chi}$が与えられたとき

$$
\chi (n)=
\begin{cases}
\hat{\chi}(n+q\mathbb{Z}) \quad &( (n,q)=1)\\
0 \quad &( (n,q)\; {>} \;1)
\end{cases}
$$

と定義すれば mod $q$のDirichlet指標になります。したがって一般に群の指標に対して言えることはDirichlet指標にも言えることがわかります。

## 基本的な性質

ここで紹介する内容はすべて[有限アーベル群の指標について - プライムス](2020-06-10_character_of_finite_abel_group.md)にて証明してあります。そのため、簡単なものを除いて証明は省くことにします。

> **Prop2**
>
> $\chi (n)$がmod $q$のDhirichlet指標なら $|\chi (n)|=1\; (\forall (n,q)=1) )$が成り立つ。

**証明**　合同式論における[オイラーの定理 (数論) - Wikipedia](https://ja.wikipedia.org/wiki/%E3%82%AA%E3%82%A4%E3%83%A9%E3%83%BC%E3%81%AE%E5%AE%9A%E7%90%86_(%E6%95%B0%E8%AB%96))より

$$
n^{\varphi (q)} \equiv 1 \pmod{q}
$$

が成り立つ。したがってDirichlet指標の条件より

$$
\chi (n)^{\varphi (q)} =\chi (n^{\varphi (q)})=\chi (1)=1
$$

が成り立つ。したがって主張が成立する。(QED)

> **Prop3**
>
> mod $q$のDirichlet指標全体は関数の積で自明指標を単位元とする群をなす。さらに群として $(\mathbb{Z}/q\mathbb{Z})^{\times}$と同型である。

**証明** [有限アーベル群の指標について - プライムス](2020-06-10_character_of_finite_abel_group.md)を参照

> **Prop4**
>
> $\chi$をmod $q$のDirichlet指標とする。このとき
>
> $$
> \sum_{n=1}^{q-1}\chi (n) =
> \begin{cases}
> \varphi (q) \quad &(\chi =\chi_0 ) \\
> 0 \quad &(\chi \neq \chi_0)
> \end{cases}
> $$
>
> が成り立つ。

**証明** $\chi =\chi_0$のときは明らか。$\chi \neq \chi_0$とすると $(a,q)=1$かつ $\chi (a)\neq 1$となる整数 $a$が取れる。このとき

$$
\chi (a) \sum_{n=1}^{q-1}\chi (n) =\sum_{n=1}^{q-1}\chi (n)
$$

であるから $\chi (a) \neq 1$より主張が従う。(QED)

> **Prop5**
>
> 自然数 $n$に対して
>
> $$
> \sum_{\chi} \chi (n) =
> \begin{cases}
> \varphi (q) \quad &(n\equiv 1 \pmod{q} ) \\
> 0 \quad &(n \not \equiv 1 \pmod{q})
> \end{cases}
> $$
>
> が成り立つ。ここで和はmod $q$のDirichlet指標全体を走る。

**証明** [有限アーベル群の指標について - プライムス](2020-06-10_character_of_finite_abel_group.md)を参照

## 準周期性と導手

Dirichlet指標が一般の指標と理論的に異なる点として原始指標の存在が挙げられます。ここではDirichlet指標の準周期、導手、原始指標などを定義しその性質を証明します。

> **Def6(準周期,導手)**
>
> $\chi$をmod $q$のDirichlet指標とし、$q_1$を自然数とする。$q_1|q$かつ条件
>
> $$
> (nm,q)=1,n\equiv m \; (\mathrm{mod}\; q_1) \Rightarrow \chi(n)=\chi(m)
> $$
>
> （式1）
>
> が成立するとき $q_1$は $\chi$の**準周期(Quasi period, Induced residue class)**であるという。$\chi$の準周期のうち最小のものを**導手(Conductor)**という。

全てのmod $q$のDirichlet指標に対して $q$は自明に準周期となります。Dirichlet指標はより小さい準周期を持つことがありますが、後でいくらでも例が挙げられるのでここでは例示は控えることとします。

> **Prop7**
>
> $\chi$を mod $q$のDirichlet指標とし $q_1$を $q$の約数とする。このとき次の二つは同値である。
>
> 1. $q_1$は $\chi$の準周期である。
> 2. 条件
>
> $$
> (n,q)=1,n\equiv 1 \; (\mathrm{mod} \; q_1)\Rightarrow \chi(n)=1
> $$
>
> （式2）
>
> が成立する。

**証明**
( $1 \Rightarrow 2$) 条件(1)を $m=1$として適用すればよい。

( $2\Rightarrow 1$) $(nm,q)=1,n\equiv m \; (\mathrm{mod}\; q_1)$と仮定する。このとき$q_1|q$であるから $(nm,q_1)=1$がわかる。したがってある整数 $m'$で $nm'\equiv mm' \equiv 1 \;(\mathrm{mod} \; q_1)$となるものが取れる。Dirichlet指標の定義と条件(2)より

$$
\chi(n)=\chi(n)\chi(mm')=\chi(nm')\chi(m)=\chi(m)
$$

が得られる。したがって式(1)が成立するので $q_1$は $\chi$の準周期である。(QED)

次に二つの準周期に対して、その最大公約数も準周期になることを示します。

> **Lem8**
>
> $n,q,q_1,q_2$を整数とし,$d=(q_1,q_2)$とする。このとき $(n,q)=1,n\equiv 1 \; (\mathrm{mod}\; d)$ならある整数 $u,v$が存在して
>
> $$
> n=1+uq_1+vq_2, \; (1+uq_1,q)=1
> $$
>
> が成り立つ。

**証明**　$q=r_1r_2$と整数の積に分解する。ここで $r_1,r_2$は $p$を素数として

$$
p|q \mathrm{かつ}p|q_2 \Leftrightarrow p|r_1, \; (q_2, r_2)=1
$$

を満たすようにとれる。このとき $(r_2q_1,q_2)=d$であるからEuclidの互除法よりある $x,y\in \mathbb{Z}$が存在して

$$
n=1+xr_2q_1+yq_2
$$

と表すことができる。明らかに $1+xr_2q_1$は $r_2$と互いに素である。さらに $(n,q)=1$であることから $n-yq_2$は $q_2$と互いに素であり、従って $1+xr_2q_1$と $q_2$も互いに素である。もし素数 $p$が$(1+xr_2q_1,r_1)$を割り切るなら $r_1$の取り方から $p$は $q_2$を割り切るため $(1+xr_2q_1,q_2)=1$に矛盾する。よって $1+xr_2q_1$は $r_1,r_2$と互いに素、つまり $1+xr_2q_1$と $q$が互いに素であることがわかる。以上より $u=xr_2,v=y$とすればLem8の主張を満たす。(QED)

> **Prop9**
>
> $\chi$をmod $q$の指標とし $q_1,q_2$を $\chi$の準周期とする。このとき $d=(q_1,q_2)$も準周期である。

**証明**　Prop7より条件(2)が成立することを確かめればよい。$(n,q)=1$,$n\equiv 1\; (\mathrm{mod}\; d)$とするとLem8より

$$
n=1+uq_1+vq_2,\; (1+uq_1,q)=1
$$

となる整数 $u.v$が取れる。$q_1,q_2$が $\chi$の準周期であることより

$$
\chi(n)=\chi(n-vq_2)=\chi(1+uq_1)=1
$$

となる。従って $d$は $\chi$の準周期となる。(QED)

> **Cor10**
>
> $\chi$をmod $q$のDirichlet指標とし、その導手を $q^{\ast}$とする。もし $q_1$が $\chi$の準周期なら $q_1$は $q^{\ast}$で割り切れる。

**証明**　Prop9より $(q^{\ast},q_1)$も $\chi$の準周期である。$q^{\ast}$は最小の準周期なので

$$
q^{\ast} \le (q^{\ast},q_1) \le q^{\ast}
$$

すなわち $(q^{\ast},q_1)=q^{\ast}$が従う。よって $q^{\ast}|q_1$がわかる。(QED)

原始指標を定義します。

> **Def11(原始指標)**
>
> $\chi$をmod $q$のDirichlet指標とする。$\chi$の導手が $q$のとき $\chi$を原始指標と呼ぶ。

Dirichlet指標に関連する数論の重要な結果のほとんどが原始指標に対してのみ綺麗な形を撮ります。例えば[DirichletのL関数の関数等式](2020-12-05_the_funcitonal_equation_for_L-function.md)は原始指標に対してのみ成立します。

## 原始指標の特徴付け

$\chi_1$を mod $q_1$のDirichlet指標とし $q_1|q$であるとします。このとき $\chi : \mathbb{Z}\to \mathbb{C}\setminus \lbrace 0\rbrace$を

$$
\chi (n)=
\begin{cases}
\chi_1(n) \quad &( (n,q)=1) \\
0 \quad &( (n,q)>1)
\end{cases}
$$

（式3）

と定義すると、これはmod $q$のDirichlet指標になることが確かめられます。式(3)のように定義されるDirichlet指標 $\chi$を、**$\chi_1$から生成されるDirichlet指標**と呼びます。先で保留にしていた準周期性の具体的な例についてですが、式(3)のように定義したDirichlet指標は $q_1$を準周期に持つことが容易に示せます。したがって具体的な準周期を持つDirichlet指標を構成することが可能です。

ここでは原始指標を式(3)を用いて特徴づけ、最後に全てのDirichlet指標がただ一つの原始指標から生成されることを示します。

> **Lem12**
>
> $q_1,q$を自然数とし $(n,q_1)=1$とする。このとき $n \equiv m \; (\mathrm{mod}\; q_1)$かつ $(m,q)=1$となる $m$が存在する。

**証明** 自然数 $t$を

$$
\begin{aligned}
t := \prod_{\substack{p|q \\ p \nmid n,q_1}}p
\end{aligned}
$$

とする。ここで $p$は素数であり空積は1であるとする。$m=n+tq_1$と置けば明らかに $n \equiv m \; (\mathrm{mod}\; q_1)$が成立。以下、$(m,q)=1$を示す。
$m$と $q$がどちらも素数 $p$で割り切れたとする。

($p|n$のとき) このとき$m$の定義より $p|tq_1$となるが、$p|q$であることと $t$の定義より $p$は $t$を割り切らない。したがって $p|q_1$となる。しかしこれは $(n.q_1)=1$に矛盾する。

($p\nmid n$のとき)  このとき、もし $p|q_1$なら $m$の定義より $p|n$となり矛盾する。したがって $p\nmid q_1$である。すると $p|q$であることと $t$の定義より $p|t$となりやはり $p \nmid n$に矛盾。

したがって$m$と $q$をどちらも割り切るような素数は存在しない。すなわち $(m,q)=1$が成立する。(QED)

> **Prop13**
>
> 法が同じであるような相異なるDirichlet指標は同じ指標を生成しない。すなわち $\chi_1,\chi_2$がmod $q_1$のDirichlet指標で、ある $q_1$の倍数 $q$に対して
>
> $$
> \chi_1(n) =\chi_2(n)\quad (\forall (n,q)=1)
> $$
>
> を満たすなら $\chi_1=\chi_2$である。

**証明**　$(n,q_1)>1$のときは $\chi_1(n)=\chi_2(n)=0$である。$(n,q_1)=1$のときLem12より

$$
(m,q)=1,\; n\equiv m \; (\mathrm{mod}\; q_1)
$$

となる整数 $m$が存在する。したがって仮定より

$$
\chi_1(n)=\chi_1(m)=\chi_2(m)=\chi_2(n)
$$

が成立。従って $\chi_1=\chi_2$である。(QED)

準周期とは次のように関係します。

> **Prop14**
>
> $\chi$をmod $q$のDirihclet指標とし $q_1|q$とする。このとき次の二つの条件は同値。
>
> 1. $\chi$はmod $q_1$のDirichlet指標から生成される。
> 2. $\chi$は準周期 $q_1$をもつ。

**証明** まず $\chi$がmod $q_1$のDirichlet指標 $\chi_1$から生成されるとする。このとき $(n,q)=(m,q)=1$かつ $n\equiv m \; (q_1)$ならば

$$
\chi (n) = \chi_1(n)= \chi_1(m)=\chi (m)
$$

となるから式(1)が成立。
逆に式(1)が成り立っているとする。このとき $\chi_1$を

- $(n,q_1)>1$のときは $\chi_1 (n):=0$
- $(n,q)=1$のときは $\chi_1(n):=\chi (n)$
- $(n,q_1)=1$かつ $(n,q) {>}1$のときは補題9で存在が保証される $m$をとって $\chi_1 (n):=\chi (m)$

と定めると、仮定より $\chi_1$は $m$の取り方によらずwell-definedに定まる。したがって $\chi_1$はmod $q_1$のDirichlet指標となる。明らかに $\chi_1$は $\chi$を生成するDirichlet指標になっている。(QED)

> **Thm15**
>
> 全てのDirichlet指標は導手を法とするただ一つの原始指標から生成される。特にDirichlet指標 $\chi$が原始指標であることは、$\chi$が相異なるDirihclet指標からは生成されないことと同値である。

**証明**
(原始指標から生成されること) $\chi$をmod $q$のDirichlet指標とし、その導手を $q^{\ast}$とする。このときProp14よりmod $q^{\ast}$のDirichlet指標 $\chi^{\ast}$で $\chi$を生成するものが存在する。もし $\chi^{\ast}$がより $q_1 {<}q^{\ast}$なる準周期をもつなら $\chi$も $q_1$を準周期に持つことになり矛盾する。したがって $\chi^{\ast}$は原始指標でなければならない。

(一意性) まずmod $q$のDirichlet指標 $\chi$がmod $q_1$の原始指標 $\chi_1$から生成されているとき、$\chi$の導手は $q_1$であることを示す。$q^{\ast}$を $\chi$の導手とし、$\chi$を生成するmod $q^{\ast}$のDirichlet指標を $\chi^{\ast}$とする。$\chi$がmod $q_1$のDirichlet指標から生成されていることからProp14より $\chi$は $q_1$を準周期に持つ。よってCor10より $q^{\ast}|q_1$がわかる。今仮定より

$$
\chi_1(n)=\chi^{\ast}(n) \quad (\forall (n,q)=1)
$$

が成り立っているが、この等式を全ての $(n,q_1)=1$に対して示す。$(n,q_1)=1$とするとLem12から

$$
(m,q)=1,\; n\equiv m \; (\mathrm{mod}\; q_1)
$$

を満たす整数 $m$が存在する。さらに $q^{\ast}|q_1$であることから

$$
(n,q^{\ast})=1, \; n\equiv m \; (\mathrm{mod} \; q^{\ast})
$$

が言える。したがって

$$
\chi_1(n)=\chi_1(m)=\chi^{\ast}(m)=\chi^{\ast}(n)
$$

が示される。これは $\chi_1$が $\chi^{\ast}$から生成されることを示しているが、$\chi_1$の導手は $q_1$であるから $q_1=q^{\ast}$でなければならない。従って $\chi$の導手が $q_1$であることが示された。これとProp13を合わせれば $\chi$を生成する原始指標が一意に決定されることがわかる。(QED)

## Dirichlet指標の積分解と導手

有限アーベル群の指標に関する記事の中で次の性質を示しました。

> **Prop16(Dirichlet指標の積分解)**
>
> $q=p_1^{a_1}\cdots p_t^{a_t}\; (p_i:\mathrm{素数},a_i \in \mathbb{N})$と素因数分解されるとする。このとき任意のmod $q$のDirichlet指標 $\chi$に対してmod $p_i^{a_i}$のDirichlet指標 $\chi_i \; (i=1,\dots ,t)$が一意に存在して
>
> $$
> \chi(n)=\chi_1(n)\cdots \chi_t(n) \quad (\forall n\in \mathbb{Z})
> $$
>
> が成立する。

証明は[有限アーベル群の指標について - プライムス](2020-06-10_character_of_finite_abel_group.md)を参照してください。ここではこの積分解と導手の関係を紹介します。

> **Thm17**
>
> $q_1.q_2$を互いに素な整数、$\chi_1,\chi_2$をそれぞれmod $q_1,q_2$のDirichlet指標、$q_1^{\ast},q_2^{\ast}$をそれぞれ $\chi_1,\chi_2$の導手とする。このときmod $q=q_1q_2$の Dirichlet指標 $\chi$を
>
> $$
> \chi(n):=\chi_1(n)\chi_2(n)
> $$
>
> と定めると $\chi$の導手は $q_1^{\ast}q_2^{\ast}$で与えられる。

**証明**　まず $q_1^{\ast}q_2^{\ast}$が $\chi$の準周期であることを示す。$(n,q)=1,n\equiv 1\; (\mathrm{mod}\; q_1^{\ast} q_2^{\ast})$とすると $(n,q_1)=1, n\equiv 1\; (\mathrm{mod}\; q_i^{\ast})$が $i=1,2$で成立。よって $\chi_1,\chi_2$それぞれの準周期性より

$$
\chi(n)=\chi_1(n)\chi_2(n)=1
$$

が成り立つ。したがって $q_1^{\ast}q_2^{\ast}$は $\chi$の準周期である。
次に $\chi$の導手を $q^{\ast}$と置くと、 $d_i=(q^{\ast},q_i)$が $\chi_i$の準周期であることを示す。特に $i=1$のときに示せば $i=2$でも同様に示せる。$(n,q_1)=1,n\equiv 1\; (\mathrm{mod}\; d_1)$とする。$(q_1,q_2)=1$であるから中国剰余定理により

$$
m\equiv n \; (\mathrm{mod}\; q_1), \; m\equiv 1 \; (\mathrm{mod}\; q_2)
$$

を満たす整数 $m$が取れる。$m$の取り方より $(m,q_1)=(m,q_2)=1$が成立。従って $(m,q)=1$がわかる。さらに $d_2|q_2$であることより $m\equiv 1 \; (\mathrm{mod} \; d_2)$であり、従って $m \equiv 1 \; (\mathrm{mod} [d_1,d_2 ])$が得られる。仮定より $(d_1, d_2)=1$であり、さらに $d_1d_2=q^{\ast}$であるから $[ d_1,d_2 ] =q^{\ast}$が得られる。すなわち $m\equiv  1 \; (\mathrm{mod}\; q^{\ast})$が得られる。したがって$\chi$が準周期 $q^{\ast}$を持つことより

$$
1=\chi(m)=\chi_1(m)\chi_2(m)=\chi_1(n)\chi_2(1)=\chi_1(n)
$$

が成立。以上より $d_1$が $\chi_1$の準周期であることが示された。
もし $q^{\ast}=d_1d_2 {<}q_1^{\ast}q_2^{\ast}$なら $d_1,d_2$の少なくとも一方は $q_1^{\ast},q_2^{\ast}$より小さくなる。しかしこれは導手の最小性に矛盾する。したがって $q_1^{\ast}q_2^{\ast}\le q^{\ast}$となり、再び導手の最小性より $q^{\ast}=q_1^{\ast}q_2^{\ast}$がわかる。(QED)

Thm18より次の系が簡単に示せます。証明は省略します。

> **Cor18**
>
> $q=q_1q_2, (q_1,q_2)=1$とし、$\chi_1,\chi_2$をそれぞれmod $q_1,q_2$のDirichlet指標とする。$\chi=\chi_1 \chi_2$に対し次は同値。
>
>

1. $\chi$はmod $q$の原始指標
2. $\chi_1,\chi_2$はそれぞれmod $q_1,q_2$の原始指標

## おわりに

Dirichlet指標について学びました。原始指標は少し複雑ですが素数論の根幹を成す重要な概念です。
