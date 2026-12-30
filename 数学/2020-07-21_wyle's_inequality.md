---
title: "指数和に関するWeylの不等式"
date: "07/21/2020 23:59:31"
status: "Publish"
categories:
  - "数学解説"
source_basename: "wyle's_inequality"
---

# 指数和に関するWeylの不等式

加法的整数論において重要な指数和に関するWeylの不等式を示します。

- [Notation](#notation)
- [Weylの不等式](#weylの不等式)
- [１次多項式の場合と前進差分](#１次多項式の場合と前進差分)
- [Weylの補題](#weylの補題)
- [Weylの不等式の証明](#weylの不等式の証明)
- [参考文献](#参考文献)

## Notation

実数 $\alpha$に対して

$$
\| \alpha \| :=\min_{n\in \mathbb{Z}} |\alpha -n|
$$

と定めます。次の諸性質は容易に示せます。

> **Prop1**
>
> (1) $0 \le \| \alpha \| \le 1/2 \quad (\forall \alpha \in \mathbb{R})$
>
> (2) $\| \alpha +n \| =\| \alpha \| \quad (\forall \alpha \in \mathbb{R}, \forall n \in \mathbb{Z})$
>
> (3) $\| \alpha \pm \beta \| \le \| \alpha \| + \| \beta \| \quad ( \forall \alpha, \beta \in \mathbb{R})$
>
> (4) $\| \alpha \pm \beta \| \ge \| \alpha \| - \| \beta \| \quad (\forall \alpha, \beta \in \mathbb{R})$
>
> (5) $\| a \alpha \| \le |a| \cdot \| \alpha \| \quad (\forall \alpha \in \mathbb{R}, \forall a \in \mathbb{Z})$
>
> (6) $\| a/q \| \ge 1/q \quad (\forall a,q \in  \mathbb{Z}, a \not \equiv 0 \; (\mathrm{mod} q))$
>
> (7) $| \alpha \| \le |\alpha | \quad (\forall \alpha \in \mathbb{R} )$

**証明** (3)と(5)のみ示す。(3)については

$$
\begin{aligned}
\| \alpha + \beta \| &= \min_{n,m \in \mathbb{Z}} |\alpha +\beta -n-m | \\
& \le \min_{n,m \in \mathbb{Z}} (|\alpha -n| + | \beta -m | )\\
& = \| \alpha \| + \| \beta \|
\end{aligned}
$$

より成立。(5)については

$$
\begin{aligned}
\| a \alpha \| &= \min_{n \in \mathbb{Z}} |a\alpha -n | \\
&= |a| \cdot \min_{n\in \mathbb{Z}} \Big{|} \alpha - \frac{n}{a} \Big{|} \\
& \le  |a| \cdot \min_{n\in a\mathbb{Z}} \Big{|} \alpha - \frac{n}{a} \Big{|} \\
& = |a| \cdot \|\alpha \|
\end{aligned}
$$

より成立。(QED)

さらに実数 $\alpha$に対して

$$
e(\alpha ) :=e^{2\pi i \alpha}
$$

と定めます。明らかに $e(\alpha)$は周期1の関数です。

## Weylの不等式

関数 $\phi : \mathbb{R} \to \mathbb{R}$と $Q \in \mathbb{N}$に対して

$$
T (\phi ; Q ) := \sum_{x=1}^Q e(\phi (x))
$$

と定め、これを**$\phi$に関する指数和**と呼びます。ここで $x$は自然数を走ります。三角不等式から容易に

$$
{|}T(\phi, Q) | \le Q
$$

（式1）

という自明な評価を導くことができますが、和はガウス平面の円周上の点を走るため打ち消しあいによって式(1)よりも良い評価を得られると期待できます。それを実際に $\phi$が多項式の場合に実行したものが次の**Weylの不等式**です。

> **Thm2(Weyl's inequality)**
>
> $k \in \mathbb{N}$とする。実数 $\alpha$ と既約分数 $a/q$は
>
> $$
> \Big{|}\alpha - \frac{a}{q} \Big{|} \le \frac{1}{q^2}
> $$
>
> （式2）
>
> を満たしているとする。このとき $\forall \varepsilon >0$と最高次の係数が $\alpha$の任意の $k$次多項式
>
> $$
> \phi (x) = \alpha x^k +\alpha_1 x^{k-1}+ \cdots + \alpha_k
> $$
>
> に対して
>
> $$
> T(\phi ; Q) \ll_k Q^{1+\varepsilon}\Big{(}\frac{1}{q}+\frac{1}{Q}+\frac{q}{Q^k} \Big{)}^{1/2^{k-1}}
> $$
>
> （式3）
>
> が成立。

証明はいくつか補題を用意したのち、この記事の最後に行います。ここではWeylの不等式が自明な評価式(1)と比べて"良い"評価であるかを考えます。

($q \ge Q^k$のとき) このときWeylの不等式(3)の右辺の因子について容易に

$$
\Big{(}\frac{1}{q}+\frac{1}{Q}+\frac{q}{Q^k} \Big{)} \gg 1
$$

が得られるため、Weylの不等式は自明な評価と比べて弱い評価しか与えていません。したがってこのときはWeylの不等式は自明に成立します。

($q < Q^k$のとき) このときweylの不等式は自明な不等式よりも良い評価を与えています。実際に、Weylの不等式における $\varepsilon$を $\varepsilon /2^{k-1}$に置き換えれば

$$
T(\phi , Q) \ll_k Q\Big{(}\frac{Q^{\varepsilon}}{q}+\frac{1}{Q^{1-\varepsilon}}+\frac{q}{Q^{k-\varepsilon}} \Big{)}^{1/2^{k-1}}
$$

なので仮に $Q^{2\varepsilon } \le q \le Q^{k-2\varepsilon}$とするなら

$$
\begin{aligned}
&\le Q \Big{(} \frac{2}{Q^{\varepsilon}} + \frac{1}{Q^{1-\varepsilon}}\Big{)}^{1/2^{k-1}} \\
&= Q \cdot o(1) \quad (Q\to \infty )
\end{aligned}
$$

となり自明な評価よりも良い評価を与えることがわかります。

注意として、不等式(2)は実数 $\alpha$を有理数 $a/q$で近似していることを表していてDiophantus近似の理論やDirichletの近似定理にモチベーションがあります。

## １次多項式の場合と前進差分

まず最も単純な場合である $\phi$が1次多項式である場合を考察します。

> **Prop3**
>
> 任意の実数 $\alpha, \beta$に対して
>
> $$
> \sum_{x=1}^Qe(\alpha x +\beta ) \ll \min \lbrace Q, \|\alpha \|^{-1} \rbrace
> $$
>
> （式4）
>
> が成立。

**証明** まず等比数列の和公式より

$$
\Big{|} \sum_{x=1}^Qe(\alpha x +\beta )\Big{|}=\Big{|} \sum_{x=1}^Qe(\alpha)^x\Big{|}\ll \frac{2}{| 1-e(\alpha )|}
$$

（式5）

が成立。ここで $e(\alpha )=e (\| \alpha \|)$に注意して、Eulerの公式及び三角関数の倍角公式を用いれば

$$
{|}1-e(\alpha )| =2\sin (\pi \| \alpha \| )
$$

が得られる。Prop1より $0 \le \pi \| \alpha \| \le \pi /2$であるからJordanの不等式[^1]

$$
\frac{2}{\pi }x \le \sin x \le x \quad (0 \le x \le \frac{\pi }{2} )
$$

を用いれば

$$
{|}1-e(\alpha )| \ge 4 \| \alpha \|
$$

となる。これを式(5)に代入して

$$
\sum_{x=1}^Qe(\alpha x +\beta ) \ll \| \alpha \|^{-1}
$$

が得られる。指数和の自明な評価を合わせれば主張が成立することがわかる。(QED)

Prop3の系として、まったく同様の議論をすることで、区間 $I$に対して

$$
\sum_{x \in I} e(\alpha x+\beta ) \ll \min \lbrace |I|, \| \alpha \|^{-1} \rbrace
$$

も導くことができます。ここで $|I|$は区間の長さ、和は $I$に含まれる自然数を走ります。

次に実関数に対する **$j$回前進差分作用素**( $j \in \mathbb{N}$)を定義します。まず実関数 $\phi (\alpha )$と実数 $\beta_1$に対して1回前進差分作用素 $\Delta_1$を

$$
\Delta_1 (\phi (\alpha ); \beta_1 ):= \phi (\alpha +\beta_1 )-\phi (\alpha )
$$

と定義します。さらに実数 $\beta_1, \dots ,\beta_j$に対して $j$回前進差分作用素 $\Delta_j$を帰納的に

$$
\Delta_j (\phi (\alpha ) ; \beta_1, \dots , \beta_j ) := \Delta_1 \big{(} \Delta_{j-1}( \phi (\alpha ); \beta_1, \dots ,\beta_{j-1} ) ; \beta_j \big{)}
$$

と定義します。計算練習として次の命題を示します(計算練習ですがWeylの不等式の証明のアイデアの本質部分を担っています)。

> **Prop4**
>
> 自然数 $k,j$と実数 $\beta_1, \dots , \beta_j$に対して
>
> $$
> \begin{aligned}
> &\Delta_j(\alpha^k ; \beta_1,\dots ,\beta_j ) \\
> &=\sum_{\substack{l_0 , l_1 , \dots , l_j \\ l_0 \ge 0, l_1 \ge 1 , \dots , l_j \ge 1 \\ l_0 + l_1 +\cdots +l_j =k}}\frac{k!}{l_0! l_1 ! \cdots l_j!}\alpha^{l_0}\beta_1^{l_1}\cdots \beta_j^{l_j}
> \end{aligned}
> $$

**証明** $k$を固定し$j$に関する帰納法で示す。$j=1$の時は二項定理より明らか。$j$で主張が成立していると仮定すると $j+1$回差分の定義より

$$
\begin{aligned}
&\Delta_{j+1}(\alpha^k ; \beta_1,\cdots ,\beta_{j+1} )\\
&=\sum_{\substack{l_0 , l_1 , \dots , l_j \\ l_0 \ge 0, l_1 \ge 1 , \dots , l_j \ge 1 \\ l_0 + l_1 +\cdots +l_j =k}}\frac{k!}{l_0! l_1 ! \cdots l_j!}\big{(}(\alpha+\beta_{j+1})^{l_0}-\alpha^{l_0} \big{)}\beta_1^{l_1}\cdots \beta_j^{l_j} \\
\end{aligned}
$$

と書ける。$l_0=0$の項は0になるから無視できて二項定理より

$$
\begin{aligned}
=\sum_{\substack{l_0 , l_1 , \dots , l_j \\ l_0 \ge 1, l_1 \ge 1 , \dots , l_j \ge 1 \\ l_0 + l_1 +\cdots +l_j =k}}
\sum_{l_{j+1}=0}^{l_0-1}
\frac{k!}{l_1 ! \cdots l_j! l_{j+1}!(l_0-l_{j+1})!}\alpha^{l_{j+1}}\beta_1^{l_1}\cdots \beta_j^{l_j}\beta_{j+1}^{l_0-l_{j+1}}
\end{aligned}
$$

ここで $l_0'=l_{j+1}, l_{j+1}' =l_0-l_{j+1}$と置きなおせば和は

$$
l_0'+l_1+\cdots+l_j+l_{j+1}'=k
$$

$$
l_0' \ge 0, l_1 \ge 1, \dots , l_j \ge 1, l_{j+1}' \ge 1
$$

を満たす組を走るから主張の公式が $j+1$でも成立する。(QED)

Prop4より $\Delta_j(\alpha^k ; \beta_1,\dots ,\beta_j )$は $k-j$次の多項式になることがわかります(微分のアナロジー)。特に

$$
\begin{aligned}
&\Delta_{k-1}(\alpha^k; \beta_1, \dots , \beta_{k-1}) =k!\beta_1 \cdots \beta_{k-1} \Big{(}\alpha +\sum_{i=1}^{k-1}\frac{\beta_i}{2}\Big{)}
\end{aligned}
$$

$$
\Delta_k (\alpha^k;\beta_1,\dots ,\beta_k) = k!\beta_1 \cdots \beta_k
$$

$$
\Delta_{k+1}(\alpha^k; \beta_1, \dots , \beta_{k+1})=0
$$

などが得られます。

## Weylの補題

Weylの不等式の証明のアイデアは

1. まず $T(\phi ;Q)$と前進差分をつなげる式を証明する(Weylの補題)。
2. 前進差分を繰り返して多項式 $\phi$の次数を1次まで落とす。
3. 1次多項式についてはProp3の式(4)を用いることでWeylの不等式を得る。

というストーリーからなります。ここでは一つ目のステップで $T(\phi ;Q)$を前進差分とつなげるために必要なWeylの補題を証明します。

> **Lem5(Weylの補題)**
>
> 任意の関数 $\phi$と $Q,j \in \mathbb{N}$に対して
>
> $$
> \begin{aligned}
> {|}T(\phi ; Q)|^{2^j} \le (2Q)^{2^j-j-1}\sum_{\substack{h_1,\dots ,h_j \\ |h_i|{<}Q \; (\forall i)}}T_j(\phi; h_1,\dots ,h_j)
> \end{aligned}
> $$
>
> （式6）
>
> が成立。ここで
>
> $$
> T_j(\phi; h_1,\dots ,h_j) := \sum_{x\in I_j(h_1,\dots ,h_j)}e\Big{(}\Delta_j\big{(}\phi (x);h_1,\dots ,h_j\big{)}\Big{)}
> $$
>
> であり、$I_j(h_1,\dots ,h_j)$は
>
> $$
> I_1(h_1) \subset [1,Q]
> $$
>
> $$
> I_j (h_1,\dots ,h_j) \subset I_{j-1}(h_1, \dots ,h_{j-1})
> $$
>
> を満たすある区間である。

**証明** $j$に関する帰納法で証明する。まず $j=1$のときは

$$
{|}T(\phi ;Q)|^2 = \sum_{h_1=1}^Q \sum_{x=1}^Q e(\phi (h_1)-\phi (x))
$$

$h_1 \to h_1+x$と変数変換すると

$$
=\sum_{x=1}^Q \sum_{h_1=1-x}^{Q-x} e\big{(}\Delta_1(\phi (x);h_1)\big{)}
$$

和の順序を交換すれば

$$
\begin{aligned}
=\sum_{h_1=1-Q}^{Q-1} \sum_{\substack{1 \le x \le Q \\ 1-h_1 \le x \le Q-h_1}}e\big{(}\Delta_1(\phi (x);h_1)\big{)}
\end{aligned}
$$

となるから $I_1(h_1)=[1,Q] \cap [1-h_1,Q-h_1]$と置けば

$$
=\sum_{|h_1| {<} Q} \sum_{x \in I_1(h_1)}e\big{(}\Delta_1(\phi (x);h_1)\big{)}=\sum_{|h_1| {<}Q} T_1(\phi ;h_1)
$$

が得られる。次に$j$で成立していると仮定すると

$$
\begin{aligned}
{|}T(\phi; Q)|^{2^{j+1}} \le (2Q)^{2^{j+1}-2j-2}\Big{(}\sum_{\substack{h_1,\dots ,h_k \\ |h_i| {<} Q \; (\forall i)}}T_j(\phi; h_1,\dots ,h_j) \Big{)}^2
\end{aligned}
$$

（式7）

と評価できる。和の部分はCauchyの不等式を用いれば

$$
\begin{aligned}
&\Big{(}\sum_{\substack{h_1,\dots ,h_k \\ |h_i| {<} Q \; (\forall i)}}T_j(\phi; h_1,\dots ,h_j) \Big{)}^2 \\
&\le \Big{(}\sum_{\substack{h_1,\dots ,h_k \\ |h_i| {<} Q \; (\forall i)}}1\Big{)}\cdot \Big{(}\sum_{\substack{h_1,\dots ,h_k \\ |h_i| {<} Q \; (\forall i)}}|T_j(\phi; h_1,\dots ,h_j) |^2 \Big{)} \\
&\le (2Q)^j \sum_{\substack{h_1,\dots ,h_k \\ |h_i| {<} Q \; (\forall i)}}|T_j(\phi; h_1,\dots ,h_j) |^2
\end{aligned}
$$

であるからこれを式(7)に代入して

$$
\begin{aligned}
{|}T(\phi; Q)|^{2^{j+1}} \le  (2Q)^{2^{j+1}-j-2}\sum_{\substack{h_1,\dots ,h_k \\ |h_i| {<} Q \; (\forall i)}}|T_j(\phi; h_1,\dots ,h_j) |^2
\end{aligned}
$$

（式8）

を得る。ここで $T_j$の定義から

$$
\begin{aligned}
&{|}T_j(\phi; h_1,\dots ,h_j) |^2 \\
&= \sum_{h_{j+1} \in I_j(h_1,\dots ,h_j)}\sum_{x \in I_j (h_1,\dots ,h_j)}e\Big{(}\Delta_j \big{(} \phi (h_{j+1})-\phi (x);h_1, \dots h_j \big{)}\Big{)}
\end{aligned}
$$

であり$h_{j+1} \to h_{j+1}+x$と変数変換すれば前進差分の定義より

$$
=\sum_{x \in I_j (h_1,\dots ,h_j)} \sum_{h_{j+1}+x \in I_j (h_1,\dots ,h_j)}e\Big{(}\Delta_{j+1}\big{(} \phi (x);h_1,\dots ,h_{j+1} \big{)}\Big{)}
$$

さらに定義(と帰納法の仮定)より $I_j \subset [1,Q]$であるから和の順序を交換して

$$
\begin{aligned}
=\sum_{h_{j+1}=1-Q}^{Q-1} \sum_{\substack{x \in I_j (h_1,\dots ,h_j)\\ x+h_{j+1} \in I_j (h_1,\dots ,h_j)}}e\Big{(}\Delta_{j+1}\big{(} \phi (x);h_1,\dots ,h_{j+1} \big{)}\Big{)}
\end{aligned}
$$

を得る。したがって $I_{j+1}(h_1,\dots ,h_{j+1}):=I_j(h_1,\dots ,h_j) \cap \lbrace x | x+h_{j+1} \in I_j(h_1,\dots ,h_j) \rbrace$
と定めて式(8)に代入すれば主張の式(6)が得られる。(QED)

## Weylの不等式の証明

最後に一つ補題を示したのち、Weylの不等式Thm2の証明に取り掛かります。

> **Lem6**
>
> $X,Y \ge 1$とし実数 $\alpha$と既約分数 $a/q$は不等式(2)を満たすとする。このとき
>
> $$
> S=\sum_{x\le X}\min \Big{\lbrace }\frac{XY}{x}, \| \alpha x \|^{-1} \Big{ \rbrace }
> $$
>
> と置くと
>
> $$
> S \ll XY\Big{(} \frac{1}{q}+\frac{1}{Y}+\frac{q}{XY} \Big{)} \log (2 Xq)
> $$
>
> が成立する。

**証明** $S$における和をmod $q$の剰余類ごとに分けることで

$$
\begin{aligned}
S&=\sum_{r=1}^q \sum_{\substack{x \equiv r \; (q) \\ x \le X}}\min \Big{\lbrace }\frac{XY}{x}, \| \alpha x \|^{-1} \Big{ \rbrace } \\
&=\sum_{r=1}^q \sum_{0 \le j \le (X-r)/q} \min \Big{\lbrace }\frac{XY}{qj+r}, \| \alpha (qj+r)\|^{-1} \Big{ \rbrace } \\
&\le \sum_{0\le j \le X/q} \sum_{r=1}^q \min \Big{\lbrace }\frac{XY}{qj+r}, \| \alpha (qj+r)\|^{-1} \Big{ \rbrace }
\end{aligned}
$$

と評価できる。次に不等式(2)をモチベーションに

$$
\begin{aligned}
\alpha (qj+r) &= \alpha q j +\alpha r - \frac{a}{q}r +\frac{a}{q}r \\
&=\frac{\alpha q^2j +ar}{q} + \frac{(\alpha q^2 - aq)r}{q^2}
\end{aligned}
$$

と変形し $y_j=[ \alpha q^2j ], \theta = \alpha q^2 -aq$と置けば

$$
\alpha (qj+r)=\frac{y_j+ar}{q}+\frac{ \lbrace\alpha q^2 j \rbrace }{q}+ \frac{\theta r}{q^2}
$$

と書ける。$j=0$かつ $r \le q/2$のときはProp1の(4)から

$$
\| \alpha r \| \ge \Big{\|} \frac{ar}{q} \Big{\|} - \Big{\|} \frac{\theta r}{q^2} \Big{\|}
$$

Prop1の(5)と不等式(2)より $\| \theta r /q^2 \| \le 1/2q$であるから

$$
\ge \Big{\|} \frac{ar}{q} \Big{\|} - \frac{1}{2q}
$$

 Prop1の(6)より $\| ar/q \| \ge 1/q$だから

$$
\ge \frac{1}{2}\Big{\|} \frac{ar}{q} \Big{ \|}
$$

（式9）

と評価できる。次に各 $j \ge 0$に対して式(9)と同種の不等式

$$
\| \alpha (qj +r) \| \ge \frac{1}{2} \Big{\|} \frac{y_j+ar}{q}\Big{\|}
$$

（式10）

が成立するかどうかを考える。もし式(10)が成立しない、つまり

$$
\| \alpha (qj +r) \| {<} \frac{1}{2} \Big{\|} \frac{y_j+ar}{q}\Big{\|}
$$

となっていると仮定すると $j=0$のときと同様の議論により

$$
\frac{1}{2}\Big{\|} \frac{y_j+ar}{q}\Big{\|} {<} \Big{\|} \frac{ \lbrace\alpha q^2 j \rbrace }{q}+ \frac{\theta r}{q^2} \Big{\|}
$$

さらにProp1の(7)に注意して

$$
\le \frac{1}{q}+\frac{1}{2q} = \frac{3}{2q}
$$

が成立。つまり式(10)が成立しないなら

$$
\Big{\|} \frac{y_j+ar}{q}\Big{\|} {<}\frac{3}{q}
$$

（式11）

が成立する。今、$a$は$q$と互いに素であることより $y_j+ar \; (1\le r \le q)$は法 $q$の完全剰余系である。したがって式(11)が成立するような $r$は $j$によらず多くとも五つしか存在しない。また $j > 0$なら $qj+r \ge qj >0$である。以上の議論よりSの和を

- $j=0$かつ式(10)が成立しない $r$ (このとき$r >q/2$)
- $j=0$かつ式(10)が成立する $r$
- $j\ge 1$かつ式(10)が成立しない $r$
- $j \ge 1$かつ式(10)が成立する $r$

の四つに分けて評価すれば

$$
\begin{aligned}
S \ll &\frac{XY}{q} +\sum_{1\le r \le q-1}\Big{\|} \frac{ar}{q} \Big{\|}^{-1}\\
&+\sum_{1 \le j \le X/q}\frac{XY}{qj} + \sum_{1 \le j \le X/q} \sum_{\substack{r=1 \\ q \nmid y_j+ar }}^q \Big{\|} \frac{y_j+ar}{q} \Big{\|}^{-1}
\end{aligned}
$$

 を得る。さらに各項は

$$
\begin{aligned}
&\mathrm{第2項} \le \sum_{r=1}^{q-1}\Big{\|} \frac{ar}{q} \Big{\|}^{-1}\ll \sum_{1\le h \le q/2} \frac{q}{h}\\
&\mathrm{第3項} \le \frac{XY}{q}\sum_{1\le j \le X} \frac{1}{j}\\
&\mathrm{第4項} \ll \sum_{1\le j\le X/q} \sum_{1\le h \le q/2} \frac{q}{h} \le \frac{X}{q} \sum_{1\le h \le q/2} \frac{q}{h}
\end{aligned}
$$

と評価できるから

$$
\begin{aligned}
S &\ll \frac{XY}{q}\log (2X) +q \log (2q) + X\log (2q) \\
&\ll XY\Big{(} \frac{1}{q}+ \frac{1}{Y} +\frac{q}{XY} \Big{)}\log (2Xq)
\end{aligned}
$$

が得られる。(QED)

それではWeylの不等式の証明を行います。

**Weylの不等式Thm2の証明** 目標の不等式(3)を示すためには

$$
{|}T(\phi ;Q)|^{2^{k-1}} \ll_k Q^{2^{k-1}+\varepsilon }\Big{(}\frac{1}{q}+\frac{1}{Q}+\frac{q}{Q^k}\Big{)}
$$

を示せばよい。Weylの補題Lem5を $j=k-1$として用いれば

$$
\begin{aligned}
{|}T(\phi ;Q)|^{2^{k-1}} \ll_k Q^{2^{k-1}-k}\sum_{\substack{h_1,\dots , h_{k-1} \\ |h_i| {<} Q \; (\forall i)}}T_{k-1} (\phi ; h_1,\dots ,h_{k-1})
\end{aligned}
$$

（式12）

が得られる。ここで和の部分は $h=k!h_1\cdots h_{k-1}, I_{k-1}=I_{k-1}(h_1,\dots ,h_{k-1})$と置けば具体的に

$$
\begin{aligned}
\sum_{\substack{h_1,\dots , h_{k-1} \\ |h_i| {<} Q \; (\forall i)}}\sum_{x\in I_{k-1}}e \Big{(}h \alpha \big{(}x+\sum_{i=1}^{k-1} \frac{h_i}{2}\big{)}+\frac{(k-1)!}{k!}h \alpha_1 \Big{)}
\end{aligned}
$$

と書くことができる。この和のうち $h=0$となる項の影響は $|I_{k-1}| \le Q$に注意すれば

$$
\begin{aligned}
\ll Q\sum_{\substack{ h_1, \dots ,h_{k-1} \\ |h_i| < Q \; (\forall i) \\ h=0}} \ll Q^{k-1}
\end{aligned}
$$

（式13）

 $h\neq 0$となる項の影響はProp3(及びその後の系)より

$$
\begin{aligned}
\ll \sum_{\substack{ h_1, \dots ,h_{k-1} \\ |h_i| < Q \; (\forall i) \\ h\neq 0}} \min \lbrace Q, \| \alpha h \| \rbrace^{-1}
\end{aligned}
$$

となる。さらに $\| \alpha h\| =\| -\alpha h \|$に注意して $1 \le h \le k!Q^{k-1}$の和にまとめなおせば

$$
\ll \sum_{h=1}^{k!Q^{k-1}}\rho (h) \min  \lbrace Q, \| \alpha h \| \rbrace^{-1}
$$

ここで $\rho (h)$は $h$に対して

$$
k!h_1 \cdots h_{k-1} =h , |h_i| {<}Q
$$

を満たす整数の組 $h_1, \dots ,h_{k-1}$の個数である。$h_i$の正負の符号の選び方は高々 $O_k(1)$個なので約数関数の評価を考えれば[^2]

$$
\rho (h) \ll d (h) \ll h^{\varepsilon /(k-1)}
$$

となるから結局 $h\neq 0$なる項の影響は

$$
\ll Q^{\varepsilon} \sum_{h=1}^{k!Q^{k-1}}\min \lbrace Q, \| \alpha h \| \rbrace^{-1}
$$

（式14）

となる。評価式(13)式(14)を式(12)に代入すれば

$$
\begin{aligned}
{|}T(\phi ;Q)|^{2^{k-1}} &\ll_k Q^{2^{k-1}-k+\varepsilon} \Big{(}Q^{k-1}+\sum_{h=1}^{k!Q^{k-1}} \min \lbrace Q, \| \alpha h \|^{-1} \rbrace \\
& \ll Q^{2^{k-1}-k+\varepsilon} \Big{(}Q^{k-1}+\sum_{h=1}^{k!Q^{k-1}} \min \Big{\lbrace} \frac{k!Q^k}{h}, \| \alpha h \|^{-1} \Big{ \rbrace } \Big{)}
\end{aligned}
$$

最後の和にLem6を $X=k!Q^{k-1},Y=Q$として適用すれば

$$
\ll Q^{2^{k-1}+\varepsilon} \Big{(}\frac{1}{q}+\frac{1}{Q}+\frac{q}{Q^k} \Big{)} \log (2qQ^{k-1})
$$

が得られる。ここでもし $q < Q^k$と仮定するなら $\log (2qQ^{k-1}) \ll Q^{\varepsilon}$となるので

$$
\ll Q^{2^{k-1}+2\varepsilon} \Big{(}\frac{1}{q}+\frac{1}{Q}+\frac{q}{Q^k} \Big{)}
$$

となり証明が完了する。一方 $q\ge Q^k$なら先の議論よりWeylの不等式は自明に成立。以上よりThm2が証明された。(QED)

## 参考文献

**The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)**

- [The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)](https://www.amazon.co.jp/dp/0521573475)

[^1]: 参照: [ジョルダンの不等式とその３通りの証明 | 高校数学の美しい物語](https://mathtrain.jp/jordan)
[^2]: 参照:[自然数をいくつかの自然数の積で表す方法の数について - プライムス](2020-04-07_the-number-of-product-expression.md)
