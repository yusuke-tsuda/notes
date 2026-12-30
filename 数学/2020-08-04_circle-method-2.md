---
title: "自然数の分割とHardy-Littlewoodの円周法②"
date: "08/04/2020 12:55:19"
status: "Publish"
categories:
  - "円周法"
  - "数学解説"
source_basename: "circle-method-2"
---

# 自然数の分割とHardy-Littlewoodの円周法②

前回に引き続きHardy-Littlewoodの円周法を学びます。

前回の記事はこちら↓↓
[自然数の分割とHardy-Littlewoodの円周法①](2020-08-01_circle-method-1.md)

- [参考文献](#参考文献)
- [前回の復習](#前回の復習)
- [どう積分を分割するか](#どう積分を分割するか)
- [Major arcとMinor arc](#major-arcとminor-arc)
- [Minor arc上の評価](#minor-arc上の評価)
- [おわりに](#おわりに)

## 参考文献

**The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)**

- [The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)](https://www.amazon.co.jp/dp/0521573475)

## 前回の復習

考察対象は自然数 $n$を

$$
n=m_1^k+\cdots +m_s^k
$$

と $s$個の $k$乗数で表す方法についてです。自然数 $n,k,s$を取り$R(n)$を

$$
R(n)=\sharp \lbrace (m_1,\dots ,m_s)\in \mathbb{N}^s | n=m_1^k+\cdots +m_s^k \rbrace
$$

と定め、さらに $N=[ n^{1/k} ]$に対して

$$
f(\alpha )=\sum_{m=1}^Ne(\alpha m^k) \quad (\alpha \in \mathbb{R})
$$

と定めます。ここで $e(\alpha )=\mathrm{exp}(2\pi i \alpha )$です。このとき前回の記事において

$$
R(n)=\int_0^1 f(\alpha )^s e(-\alpha n)d \alpha
$$

（式1）

が成立することを確かめました。最終的にこの公式から、 $s>2^k$なら

$$
R(n) \ge 1 \quad (n\to \infty )
$$

を示すことが目標です。今回は右辺の積分についてより深い議論をします。基本的な流れは

1. 積分を簡単なところ(Minor arc)と難しいところ(Major arc)に分ける
2. 簡単なところはWeylの不等式やHuaの補題などを用いてさらっと評価する
3. 難しいところは $f(\alpha )$の挙動を詳しく調べ漸近公式を証明する。

というような感じです。

## どう積分を分割するか

基本的な流れはふむふむなるほどと納得するとして、実際どう式(1)を難しいところと簡単なところに分けるかは議論が必要です。そして残念ながらどう分けるかのモチベーションはあまり詳しく書かれていないみたいです...。したがって以下の議論は**私の想像によるもの**になります。間違っている部分やもっと良いアイデアがあるかもしれないので、お気づきの点がありましたらご指摘ください。

まずモチベーションのために二つ補題を用意します。これらの補題は実際に $R(n)$の議論において用いることになります。

> **Lem1(Dirichletの近似定理)**
>
> $\alpha \in \mathbb{R}$とする。このとき任意の正の数 $X\ge 1$に対し、ある自然数 $1\le q \le X$と $q$と互いに素な整数 $a$が存在して
>
> $$
> \Big{|} \alpha - \frac{a}{q}\Big{|} \le \frac{1}{qX}\le \frac{1}{q^2}
> $$
>
> が成立。

**証明** インテジャーズさんの記事[ディリクレの近似定理 - INTEGERS](http://integers.hatenablog.com/entry/2016/07/27/184728)などを参照。

> **Lem2(Weylの不等式)**
>
> 実数 $\alpha$と既約分数 $a/q$は
>
> $$
> \Big{|}\alpha - \frac{a}{q}\Big{|} \le \frac{1}{q^2}
> $$
>
> を満たすとする。このとき任意の $\varepsilon >0$に対し
>
> $$
> f(\alpha ) \ll_k N^{1+\varepsilon}\Big{(}\frac{1}{q}+\frac{1}{N}+\frac{q}{N^k}\Big{)}^{1/2^{k-1}}
> $$
>
> が成立。

**証明** [指数和に関するWeylの不等式 - プライムス](2020-07-21_wyle's_inequality.md)を参照。

上記の記事内でも考えたようにWeylの不等式は十分小さい $\nu >0$に対して[^1]

$$
N^{\nu} \le q \le N^{k-\nu}
$$

（式2）

のときに自明な評価と比べて良い評価を与えます。今、適当に $\alpha \in (0.1]$を取ってきます。Dirichletの近似定理において $X=N^{k-\nu}$と取ることで

$$
\Big{|} \alpha- \frac{a}{q}\Big{|} \le \frac{1}{qN^{k-\nu}}  \quad (1 \le  \exists q \le N^{k-\nu}, (a,q)=1 )
$$

（式3）

となるのでWeylの不等式を式(2)の右側の不等式を成立させながら用いることができます。したがって次は式(2)の左側の不等式を成立させるように $\alpha$の取り方を制限する必要が出てきます。これを実行するために、あらかじめ $q\le N^{\nu}$なる有理数 $a/q$で近似できる $\alpha$を除いておけば良いわけです。つまり $1\le a \le q \le N^\nu, (a,q)=1$に対して

$$
\mathfrak{M}(q,a)=\lbrace \alpha \; | \; |\alpha -a/q| \le N^{\nu -k} \rbrace
$$

と定めて $\alpha \not \in \mathfrak{M}(q,a) \; (\forall a,q)$とすると式(3)の不等式の下で

$$
\Big{|} \alpha- \frac{a}{q}\Big{|} \le \frac{1}{N^{k-\nu}}
$$

となるので$\alpha \not \in \mathfrak{M}(q,a)$より $q \ge N^{\nu}$でなくてはならないことがわかります。これで式(2)の左側の不等式も手に入れることができ、Weylの不等式を意味あるものとして用いることができるようになります。
まとめると

$\alpha \not \in \mathfrak{M}(q,a) \; (\forall a,q)$ ならWeylの不等式が使えてめっちゃ簡単！

## Major arcとMinor arc

上述のモチベーションを数学的に定式化していきます。
$k\in \mathbb{N}$を固定し、$n\in \mathbb{N}$に対し $N=[n^{1/k}]$と定めます。十分小さい[^2] $\nu >0$を取り$1\le a \le q \le N^{\nu}$に対し

$$
\mathfrak{M}(q,a)=\lbrace \alpha \in \mathbb{R}\; | \; |\alpha -a/q | \le N^{\nu -k} \rbrace
$$

と定義すると次が成立します。

> **Prop3**
>
> (1) $\mathfrak{M}(q,a)$は互いに交わらない区間である。
>
> (2) $\mathfrak{u}=(N^{\nu-k}, 1+N^{\nu-k} ]$とおくと $\mathfrak{M}(q,a) \subset \mathfrak{u}$が任意の $1\le a \le q \le N^{\nu}$で成立。

**証明**　(1) $N^{\nu}<2$なら自明なので $N^{\nu}\ge 2$と仮定する。相異なる既約分数 $a_1/q_1$,$a_2/q_2$を $1 \le a_i \le q_i \le N^{\nu}$を満たすようにとる。このとき主張を示すためには

$$
\Big{|}\frac{a_1}{q_1}-\frac{a_2}{q_2}\Big{|} >2N^{\nu-k}
$$

（式4）

を示せばよい。仮定より $|a_1q_2-a_2q_1| \ge 1$なので

$$
\Big{|}\frac{a_1}{q_1}-\frac{a_2}{q_2}\Big{|} \ge \frac{1}{|q_1q_2|} \ge N^{-2\nu }
$$

が成立。一方で仮定より

$$
2N^{\nu-k} \le N^{2\nu -k}
$$

であり$\nu$が十分小さければ $2\nu-k \le -2\nu$となるので式(4)が成立する。したがって $\mathfrak{M}(q_1.a_1) \cap \mathfrak{M}(q_2.a_2)=\emptyset$が従う。

(2) $\nu$が十分小さければ $N\le 2$のときは自明。したがって $N>2$する。任意の $1\le a \le q \le N^{\nu}$に対し

$$
N^{\nu-k} {<} \frac{a}{q}-N^{\nu-k} \; , \; \frac{a}{q}+N^{\nu-k} \le 1+N^{\nu-k} \
$$

を示せばよい。二つ目の不等式は自明であり、一つ目の不等式は

$$
\begin{aligned}
\frac{a}{q}-N^{\nu -k} &\ge \frac{1}{N^\nu}-N^{\nu-k} \\
&=N^{\nu -k} \big{(}N^{k-2\nu}-1 \big{)} > N^{\nu -k}
\end{aligned}
$$

となる。したがって題意が成立。(QED)

難しいところ(Major arc)と簡単なところ(Minor arc)を定義します。

> **Def4(Major arcとMinor arc)**
>
> 上記の設定の下
>
> $$
> \begin{aligned}
> \mathfrak{M}:=\bigcup_{\substack{1\le a \le q \le N^{\nu} \\ (a,q)=1}}\mathfrak{M}(q,a)
> \end{aligned}
> $$
>
> と定め、$\mathfrak{M}$をMajor arcという。さらに $\mathfrak{m}:=\mathfrak{u} \setminus \mathfrak{M}$をMinor arcという。

二点注意ですが、まず $\mathfrak{M}$も $\mathfrak{m}$もどう見てもintervalなのにarcと呼ばれているのは前回の記事で紹介したように歴史上の理由によるものです。また、今回はWaringの問題を対象及び上述の関数 $f(\alpha )$を対象として議論しているためMajor arcとMinor arcはこの定義になりますが、問題や関数を取り換えることでその都度新たに適切なMajor arcとMinor arcが定義されます。式(1)における被積分関数が周期1であることとProp3より次が従います。

> **Prop5**
>
> $$
> R(n)=\int_{\mathfrak{M}}f(\alpha )^se(-\alpha n )d\alpha +\int_{\mathfrak{m}}f(\alpha )^se(-\alpha n)d\alpha
> $$

## Minor arc上の評価

Minor arcの上での積分はモチベーションのセクションで少し議論したようにWeylの不等式を用いて評価することができます。途中で前回証明したHuaの補題を用いるので再掲しておきます。

> **Lem6(Huaの補題)**
>
> $1\le j \le k$と任意の $\varepsilon >0$に対して
>
> $$
> \int_0^1 |f(\alpha )|^{2^j} d\alpha \ll_k N^{2^j-j+\varepsilon} \quad (N\to \infty )
> $$
>
> が成立

Minor arcの上での積分は次のように評価されます。

> **Thm7**
>
> $s {>} 2^{k}$と仮定する。このとき $k$にのみ依存するある定数 $\delta=\delta_k>0$が存在して
>
> $$
> \int_{\mathfrak{m}}f(\alpha )^s e(-\alpha n)d\alpha \ll_k n^{s/k-1-\delta } \quad (n\to \infty )
> $$
>
> が成立。

**証明** 明らかに

$$
\int_{\mathfrak{m}}|f(\alpha )|^sd\alpha \ll n^{s/k-1-\delta }
$$

を示せば主張が従う。$\varepsilon >0$を任意の正の実数とする。容易に

$$
\int_{\mathfrak{m}}|f(\alpha )|^s d\alpha \le \Big{(}\sup_{\alpha \in \mathfrak{m}}|f(\alpha )|\Big{)}^{s-2^k}\int_0^1|f(\alpha )|^{2^k} d\alpha
$$

（式5）

と評価でき、この右辺積分項はHuaの補題を $j=k$として適用すれば

$$
\int_0^1 |f(\alpha )|^{2^k} d\alpha \ll_k N^{2^k-k+\varepsilon}
$$

（式6）

と評価できる。式(5)の右辺 $\sup$の項を評価するために任意の $\alpha \in \mathfrak{m}$を取りDirichletの近似定理を $X=N^{k-\nu}$に適用すれば $1\le q \le N^{k-\nu}, (a,q)=1$なる整数 $q,a$が存在して

$$
\Big{|}\alpha - \frac{a}{q} \Big{|} \le \frac{1}{qN^{k-\nu}} \le \frac{1}{N^{k-\nu}}
$$

が成立。$\alpha$の取り方より $N^{\nu-k}<\alpha \le 1-N^{\nu-k}$となることに注意すれば $1 \le a \le q$となる。したがって、もし $q \le N^{\nu}$なら $\alpha \in \mathfrak{m}$に矛盾するので $N^{\nu} {<} q \le N^{k-\nu}$となる。 この $\alpha$に対してWeylの不等式を適用すれば[^3]

$$
\begin{aligned}
f(\alpha ) &\ll_k N^{1+\varepsilon /(s-2^k)}\Big{(}\frac{1}{q}+\frac{1}{N}+\frac{q}{N^k}\Big{)}^{1/2^{k-1}} \\
&\le N^{1+\varepsilon /(s-2^k) -\nu /2^{k-1}}
\end{aligned}
$$

が成立。 $\alpha \in \mathfrak{m}$は任意だったので

$$
\Big{(}\sup_{\alpha \in \mathfrak{m}}|f(\alpha )|\Big{)}^{s-2^k} \ll N^{s-2^k +\varepsilon -s\nu /2^{k-1}+2\nu} \le N^{s-2^k+\varepsilon-\nu /2^{k-1}}
$$

（式7）

が得られる。式(6)式(7)を式(5)に適用すれば

$$
\int_{\mathfrak{m}}|f(\alpha )|^sd\alpha \ll N^{s-k-(\nu/2^{k-1}-2\varepsilon)} \le n^{s/k-1-(\nu /2^{k-1}-2\varepsilon )/k}
$$

が得られる。$\varepsilon >0$が十分小さければ

$$
\delta := \frac{\nu /2^{k-1}-2\varepsilon}{k} >0
$$

となるので主張が証明された。(QED)

Prop5より次の公式が得られます。

> **Cor8**
>
> $k$のみに依存するある定数 $\delta=\delta_k>0$が存在して $s>2^k$に対し
>
> $$
> R(n)=\int_{\mathfrak{M}}f(\alpha )^se(-\alpha n) d\alpha +O_k(n^{s/k-1-\delta}) \quad (n\to \infty )
> $$
>
> が成り立つ。

## おわりに

次回「[Major arcの計算](2020-08-17_circle-method-3.md)」につづく。

[^1]: $\varepsilon$は他で使いたいところがあるので $\nu$を用いる。
[^2]: 今後の議論がすべてうまくいく程度に小さくとる。
[^3]: $s-2^k>0$を仮定しているので $\varepsilon$の代わりに $\varepsilon /(s-2^k)$を用いることができる。こう取り換えることで評価式がきれいになるため。
