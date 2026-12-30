---
title: "Dirichlet指標のGauss和について"
date: "06/02/2020 17:31:28"
status: "Publish"
categories:
  - "解析的整数論"
  - "整数論"
source_basename: "Gauss_sum_of_Dirichlet_character"
---

# Dirichlet指標のGauss和について

Dirichlet指標のGauss和について紹介します。目標はGauss和の絶対値を求めることです。

- [参考文献](#参考文献)
- [Dirichlet指標のGauss和の定義](#dirichlet指標のgauss和の定義)
- [便利な公式](#便利な公式)
- [Gauss和の絶対値](#gauss和の絶対値)
- [おわりに](#おわりに)

## 参考文献

**(1) Multiplicative Number Theory (Graduate Texts in Mathematics 74)**

- [Multiplicative Number Theory (Graduate Texts in Mathematics 74)](https://www.amazon.co.jp/dp/0387950974)

**(2) 素数とゼータ関数 (共立講座 数学の輝き)**

- [素数とゼータ関数 (共立講座 数学の輝き)](https://www.amazon.co.jp/dp/4320112008)

Dirichlet指標の性質については次の記事を参照
[Dirichlet指標について](2020-06-27_dirichlet_character_1.md)

## Dirichlet指標のGauss和の定義

$q$を自然数とし

$$
e_q(n)=e^{(2\pi i n)/q}
$$

と置きます。これは明らかに1の $q$乗根になっています。mod $q$のDirichlet指標 $\chi$に対し**Gauss和** $\tau (\chi )$を

$$
\tau (\chi) =\sum_{n=1}^q \chi (n)e_q(n)
$$

と定義します。こいつが今回のメインテーマです。

後で必要になるので1の $q$乗根に関する補題を一つ示しておきます。

> **Lem1**
>
> $\zeta_q$を1の $q$乗根とする。このとき
>
> $$
> \sum_{i=0}^{q-1}\zeta_q^i =
> \begin{cases}
> q \quad &(\zeta_q =1)\\
> 0 \quad &(\zeta_q\neq 1)
> \end{cases}
> $$
>
> が成り立つ。

**証明** $\zeta_q=1$のときは明らか。$\zeta_q \neq 1$のときは、等比数列の和の公式をもちいれば

$$
\sum_{i=0}^{q-1}\zeta_q^i = \frac{1-\zeta_q^q}{1-\zeta} =0
$$

となる。 (QED)

Gauss和について次のことが簡単に示せます。

> **Prop2**
>
> 任意のDirichlet指標$\chi$に対し
>
> $$
> \tau (\bar{\chi} )=\chi (-1) \overline{\tau (\chi )}
> $$
>
> が成り立つ。特に $|\tau (\chi )|=|\tau (\bar{\chi})|$である。

**証明**　定義から

$$
\begin{aligned}
\overline{\tau(\bar{\chi})}&=\sum_{h=1}^q\chi(n)e_q(-n) \\
&=\sum_{h=1}^q\chi(-n)e_q(n)=\chi(-1)\tau(\chi)
\end{aligned}
$$

となるので主張が従う。(QED)

## 便利な公式

Gauss和を用いる際に頻出の便利公式を紹介します。次の公式は目標の公式のプロトタイプです。

> **Prop3**
>
> $\chi$をmod $q$のDirichlet指標とする。このとき $(n,q)=1$となる自然数 $n$に対して
>
> $$
> \chi (n)\tau (\bar{\chi})=\sum_{h=1}^q\bar{\chi}(h)e_q(nh)
> $$
>
> が成り立つ。

**証明** Dirichlet指標の絶対値は1であるから $\chi (n) \bar{\chi}(n)=|\chi (n)|^2=1$である。したがって $n$のmod $q$での逆元 $n^{-1}$をとれば $\bar{\chi} (n)=\chi (n^{-1})$がなりたつ。したがって

$$
\begin{aligned}
\chi (n)\tau (\bar{\chi})
&=\sum_{m=1}^q\chi (n) \bar{\chi} (m)e_q(m) \\
&=\sum_{m=1}^q \bar{\chi}(n^{-1}m)e_q(m)
\end{aligned}
$$

$n^{-1}m=h$と置けば

$$
\quad \quad=\sum_{h=1}^q\bar{\chi}(h) e_q(nh)
$$

となる。(QED)

次が目標の便利公式です。

> **Thm4**
>
> $\chi$をmod $q$の原始的Dirichlet指標とする。任意の自然数 $n$に対して
>
> $$
> \chi (n)\tau (\bar{\chi})=\sum_{h=1}^q\bar{\chi}(h)e_q(nh)
> $$
>
> （式1）
>
> が成り立つ。

**証明**$(n,q)=1$のときは補題2であるから $(n,q)>1$と仮定する。 $n/q$を既約分数で表示したものを $n_1/q_1$と表す。もし $q_1=1$なら $n$は $q$の倍数であるから式(1)の両辺は0になる。したがって以下 $q_1>1$と仮定して証明をする。このとき式(1)の左辺は明らかに0であるから

$$
\sum_{h=1}^q\bar{\chi}(h)e_q(nh)=\sum_{h=1}^q\bar{\chi}(h)e_{q_1}(n_1h)=0
$$

（式2）

を示せば定理4が従う。以下式(2)を示す。
$q=q_1q_2$と置き、$h$を

$$
h=uq_1+v \quad (0 \le u \le q_2-1, 1 \le v \le q_1)
$$

とパラメータ付ける。このとき $e_{q_1}(n_1h)=e_{q_1}(n_1v)$に注意して

$$
\sum_{h=1}^q\bar{\chi}(h)e_{q_1}(n_1h)
=\sum_{u=0}^{q_2-1}\sum_{v=1}^{q_1}\bar{\chi}(uq_1+v)e_{q_1}(n_1v)
$$

したがって式(2)は

$$
S(v)=\sum_{u=0}^{q_2-1}\bar{\chi}(uq_1+v) =0 \quad (\forall v)
$$

に帰着される。$S(v)$を $q_1$だけシフトすると

$$
\begin{aligned}
S(v+q_1)&=\sum_{u=1}^{q_2}\bar{\chi}(uq_1+v) \\
&=\sum_{u=1}^{q_2-1}\bar{\chi}(uq_1+v)+\bar{\chi}(v)\\
& =S(v)
\end{aligned}
$$

となるので $S(v)$は周期 $q_1$を持つことがわかる。今 $\chi$は原始指標と仮定しているので、原始指標の定義と[Dirichlet指標について - プライムス](2020-06-27_dirichlet_character_1.md)のProp7より

$$
(c,q)=1,\; c\equiv 1 \; (\mathrm{mod}\; q_2),\; \chi(c)\neq 1
$$

となる整数 $c$が存在する。このとき適当な整数 $k$を用いて $c=1+kq_2$と書ける。以上より

$$
\begin{aligned}
\bar{\chi}(c)S(v)&=\sum_{u=0}^{q_2-1}\bar{\chi}(uq_1+v+ukq+kvq_1)\\
&=\sum_{u=0}^{q_2-1}\bar{\chi}(uq_1+v+kvq_1)\\
&=S(v+kvq_1)=S(v)
\end{aligned}
$$

 $\chi(c)\neq 1$より $S(v)=0$が従う。(QED)

## Gauss和の絶対値

Thm4は使い道がいろいろありますが、ここでは応用として原始指標に対するGauss和の絶対値を計算してみたいと思います。

> **Thm5**
>
> $\chi$をmod $q$の原始的Dirichlet指標とすると
>
> $$
> {|} \tau (\chi)|=\sqrt{q}
> $$
>
> が成り立つ。

**証明** Thm4より任意の $n$に対して

$$
{|}\chi (n)\tau (\bar{\chi} )|^2 = \sum_{h_1=1}^q\sum_{h_2=1}^q\bar{\chi}(h_1)\chi (h_2)e_q(n(h_1-h_2) )
$$

これを $1\le n \le q$に渡って足し合わせれば

$$
\varphi (q) {|}\tau (\bar{\chi})|^2=\sum_{h_1,h_2}\bar{\chi}(h_1)\chi (h_2) \Big{(}\sum_{n=1}^q e_q(n(h_1-h_2) ) \Big{)}
$$

最後の和は1の $q$乗根に渡る和であるからLem1より $h_1=h_2$のときのみ値を持ち、その値は $q$となる。したがって

$$
\varphi (q) {|}\tau (\bar{\chi})|^2= q\sum_{h=1}^q{|}\chi (h)|^2=q\varphi (q)
$$

が得られ、これとProp2より主張が従う。(QED)

## おわりに

ここに書いてある程度Gauss和について知っていると[L関数の関数等式](2020-12-05_the_funcitonal_equation_for_L-function.md)や平方剰余の相互法則が示せます。素数分布論などでは必須の概念です。
