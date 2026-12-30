---
title: "自然数の分割とHardy-Littlewoodの円周法④"
date: "09/02/2020 15:23:36"
status: "Publish"
categories:
  - "円周法"
  - "数学解説"
source_basename: "circle-method-4"
---

# 自然数の分割とHardy-Littlewoodの円周法④

今回が「自然数の分割とHardy-Littlewoodの円周法」の最終回です。当初の目標であったWaringの問題に関する結果の証明をこの記事で完成させます。

前回の記事はこちら ↓↓
[自然数の分割とHardy-Littlewoodの円周法③](2020-08-17_circle-method-3.md)

- [復習とNotation](#復習とnotation)
- [予備知識](#予備知識)
- [特異積分](#特異積分)
- [特異級数](#特異級数)
- [当初の目標の証明](#当初の目標の証明)
- [おわりに](#おわりに)
- [参考文献](#参考文献)

## 復習とNotation

自然数 $k,s\ge 2$に対し

$$
R(n)=\sharp \left\lbrace (m_1,\dots ,m_s )\in \mathbb{N}^s | m_1^k+m_s^k=n \right\rbrace \quad (n\in \mathbb{N} )
$$

とします。以下、自然数 $n,q,a \; {(}(q,a)=1{)}$に対し

$$
v (\beta)=v_n(\beta )=\sum_{m=1}^n \frac{1}{k}m^{1/k-1}e\left( \beta m\right)
$$

$$
J(n)=\int_{-1/2}^{1/2}v (\beta)^se(-\beta n)\; d \beta
$$

$$
S(q,a) =\sum_{m=1}^q e\left( \frac{a}{q}m^k \right)
$$

$$
\begin{aligned}
S(q)=\sum_{\substack{a=1 \\ (q,a)=1}}^q \frac{1}{q^s}S(q,a)^s e\left( -\frac{a}{q}n \right)
\end{aligned}
$$

$$
\mathfrak{S}(n)=\sum_{q=1}^{\infty}S(q)
$$

と定めます。前回までに次の $R(n)$の漸近公式を証明しました。

> **Thm1**
>
> $s>2^k$なら $\mathfrak{S}(n)$は $n$に対して一様に絶対収束する。さらに、ある定数 $\delta =\delta_k >0$が存在して
>
> $$
> R(n)= J(n)\mathfrak{S}(n)+O_k\left( n^{s/k-1-\delta} \right) \quad (n\to \infty )
> $$
>
> が成立。

今回の記事では特異積分 $J(n)$と特異級数 $\mathfrak{S}(n)$を考察していきます。

以下オーダー評価は十分大きい $n$に対して成立し、オーダー定数は断りなく $k$に依存することとします。

## 予備知識

特異積分と特異級数を議論するために必要な予備知識をまとめておきます。特に特異級数について議論するときにある種の合同方程式に関する結果が必要になりますが、ここでは参考文献を挙げるに留めます。

> **予備知識1**
>
> ベータ関数
>
> $$
> \beta (p,q) =\int_0^1 x^{p-1} (1-x)^{q-1} \; dx \quad (p,q>0)
> $$
>
> に対して等式
>
> $$
> \beta (p,q)=\frac{\Gamma (p)\Gamma (q)}{\Gamma(p+q)}
> $$
>
> が成立。

素数 $p$に対し $\tau(p) \in \mathbb{Z}_{\ge 0}$を

$$
p^{\tau (p)} |k \; \mathrm{かつ} \; p^{\tau (p)+1} \nmid k
$$

を満たすものとします。また

$$
\gamma (p)=
\begin{cases}
\tau (p)+1 \quad &(p>1 \; \mathrm{or} \; p=2 \; \mathrm{かつ} \; \tau(p)=0 ) \\
\tau (p)+2 \quad &(p=2 \; \mathrm{かつ} \; \tau (p)>0)
\end{cases}
$$

と定義します。これについて次が成立します。

> **予備知識2**
>
> 素数 $p$と$p \nmid a$なる整数 $a$に対し合同方程式
>
> $$
> x^k \equiv a \; (\mathrm{mod} \; p^{\gamma (p)} )
> $$
>
> が解を持つなら任意の自然数 $l$に対して
>
> $$
> x^k \equiv a \; (\mathrm{mod} \; p^l )
> $$
>
> が解を持つ。

> **予備知識3**
>
> $s >2^k$なら任意の $n$に対して合同方程式
>
> $$
> x_1^k+\dots +x_s^k \equiv n \quad (\mathrm{mod} \; p^{\gamma (p)}) \quad ( (x_1,p)=1)
> $$
>
> は少なくとも一つ解を持つ。

これらの結果を証明するためにもそれなりの量の紙面が必要になるためいずれ別記事で公開したいと思います。

## 特異積分

特異積分に対しては次のような漸近公式が成立します。

> **Thm2**
>
> $s\ge2$に対し
>
> $$
> J(n)=\Gamma \left(1+\frac{1}{k} \right)^s  \Gamma \left( \frac{s}{k} \right)^{-1}n^{s/k-1} \left( 1+O\left( n^{-1/k} \right) \right)
> $$
>
> が成立。

**証明**  $s$に関する帰納法で示す。

( $s=2$のとき) 定義より

$$
\begin{aligned}
J(n)=\sum_{\substack{1\le m_1,m_2 \le n \\ m_1+m_2=n}}\frac{1}{k^2}(m_1m_2)^{1/k-1}=\sum_{m=1}^{n-1}\frac{1}{k^2}m^{1/k-1}(n-m)^{1/k-1}
\end{aligned}
$$

と計算できる。この右辺をベータ関数を用いて評価する。

> **Lem3**
>
> $q \ge p > 0,p \le 1$に対して
>
> $$
> \sum_{m=1}^{n-1}m^{p-1}(n-m)^{q-1}=n^{p+q-1} \frac{\Gamma (p) \Gamma (q)}{\Gamma (p+q)}\left(1+O_{p,q}\left( n^{-p} \right) \right)
> $$
>
> が成立。

**Lem3の証明**   以下オーダー定数は断りなく $p,q$に依存することとする。$\phi (x)=x^{p-1}(n-x)^{q-1}$と置くと簡単な導関数の計算によって $q<1,p<1$のときのみ $\phi'(X)=0$となる $X\in (0,n)$が存在し、さらにそのような $X$は

$$
X=\frac{1-p}{2-p-q}n
$$

で与えられることがわかる。 特に $n$が十分大きければ $X\in (1,n-1)$と取ることができる。したがって $\phi (x)$は $p<1,q<1$のときは区間 $(0,X),(X,n)$のそれぞれで単調関数であり、 $p=1$もしくは $q\ge 1$のときは $(0,n)$で単調関数となる。以下場合分けにより主張を示す。

( $p= 1$もしくは $q \ge 1$のとき) このとき積分判定法によ

$$
\sum_{m=1}^{n-1} \phi (m)= \int_1^{n-1} \phi (x) \; dx +O\left( \max \left\lbrace \phi (1),\phi (n-1) \right\rbrace \right)
$$

（式1）

が成立する。このとき

$$
\max \left\lbrace \phi (1),\phi (n-1) \right\rbrace\ll n^{q-1}
$$

$$
\int_0^1\phi (x)\; dx \ll n^{q-1}
$$

$$
\int_{n-1}^n\phi (x) \;dx \ll n^{p-1} \le n^{q-1}
$$

であるからこれを式(1)に代入すれば

$$
\sum_{m=1}^{n-1}\phi (m) = \int_{0}^n\phi (x) \; dx +O\left( n^{q-1} \right)
$$

$u=x/n$と変数変換して予備知識1を適用すれば

$$
=n^{p+q-1}\frac{\Gamma (p)\Gamma (q)}{\Gamma(p+q)}\left( 1+O\left( n^{-p} \right) \right)
$$

を得る。

( $p<1,q<1$のとき) このときは $M=[X]$とおいて和を

$$
\sum_{m=1}^{n-1}\phi (m)=\sum_{1\le m \le M}\phi (m)+\sum_{M+1 \le m \le n-1} \phi(m)
$$

と分解すればそれぞれの和に積分判定法を用いることができ

$$
\begin{aligned}
=\left( \int_1^M+\int_{M+1}^{n-1}\right) \phi (x) \; dx &+O\left( \max \left\lbrace \phi (1),\phi (M) \right\rbrace \right) \\
&+O\left( \max \left\lbrace \phi (M+1),\phi (n-1)\right\rbrace \right)
\end{aligned}
$$

（式2）

が成立することがわかる。またこのとき

$$
\max \left\lbrace \phi (1),\phi (M) \right\rbrace \ll n^{q-1}
$$

$$
\max \left\lbrace \phi (M+1),\phi (n-1)\right\rbrace \ll n^{p-1} \le n^{q-1}
$$

$$
\int_M^{M+1}\phi (x) \; dx \ll n^{q-1}
$$

$$
\int_0^1\phi (x) \; dx \ll n^{q-1}
$$

$$
\int_{n-1}^n \phi (x) \; dx \ll n^{p-1} \le n^{q-1}
$$

であるからこれらを式(2)に代入することで

$$
\sum_{m=1}^{n-1}\phi (m) =\int_0^n \phi (x) \; dx +O\left( n^{q-1} \right)
$$

$u=x/n$と変数変換して予備知識1を用いれば

$$
=n^{p+q-1}\frac{\Gamma (p) \Gamma (q)}{\Gamma (p+q)}\left( 1+O\left( n^{-p} \right) \right)
$$

が得られる。(QED)

Lem3は積分で成り立っていたベータ関数の公式を和に置き換えることで誤差項が出てくるけど類似の結果が成立するという感じになっていておもしろいです。

**Thm2の証明つづき**　$p=q=1/k$としてLem3を用いれば

$$
J(n)=\frac{1}{k^2}n^{2/k-1}\frac{\Gamma (1/k)^2}{\Gamma(2/k)} \left( 1+O\left( n^{-1/k}\right) \right)
$$

ガンマ関数の公式 $\Gamma(s+1)=s\Gamma (s)$を用いれば

$$
=\Gamma \left( 1+\frac{1}{k} \right)^2 \Gamma \left(\frac{2}{k} \right)^{-1}n^{2/k-1}  \left( 1+O\left( n^{-1/k}\right) \right)
$$

が得られる。

(帰納法のステップ)　$s\ge 2$で成立すると仮定して $s+1$で証明する。パラメータ $s$を明記して $J(n)=J_s(n)$と書く。容易に

$$
J_{s+1}(n)=\sum_{m=1}^{n-1}\frac{1}{k}m^{1/k-1}J_s(n-m)
$$

と計算できる。帰納法の仮定より

$$
\begin{aligned}
J_{s+1}(n)=& \Gamma \left(1+\frac{1}{k} \right)^s  \Gamma \left( \frac{s}{k} \right)^{-1}\frac{1}{k}\sum_{m=1}^{n-1}m^{1/k-1} (n-m)^{s/k-1} \\
&+O\left(\sum_{m=1}^{n-1}m^{1/k-1} (n-m)^{s/k-1/k-1} \right)
\end{aligned}
$$

（式3）

が成立。式(3)の第一項の和は $p=1/k,q=s/k$としてLem3を用いれば

$$
\begin{aligned}
&\sum_{m=1}^{n-1}m^{1/k-1}(n-m)^{s/k-1} \\
& =n^{1/k+s/k-1} \frac{\Gamma (1/k) \Gamma (s/k)}{\Gamma (1/k+s/k)}\left(1+O\left( n^{-1/k} \right) \right)
\end{aligned}
$$

同様に第二項は

$$
\begin{aligned}
&\sum_{m=1}^{n-1}m^{1/k-1} (n-m)^{s/k-1/k-1} \\
&=n^{s/k-1} \frac{\Gamma (1/k) \Gamma (s/k-1/k)}{\Gamma (s/k)}\left(1+O\left( n^{-1/k} \right) \right) \ll n^{s/k-1}
\end{aligned}
$$

であるからこれを式(3)に代入すれば $s+1$でも主張の漸近公式が示される。
以上より帰納法によって主張が示された。(QED)

## 特異級数

続いて特異級数について議論していきます。まずは代数的にどんどん計算していきます。以下、任意の自然数 $n$を固定して計算します。

> **Prop4**
>
> $(a,q)=(b,r)=(q,r)=1$を満たす自然数 $a,b,q,r$に対して
>
> $$
> S(qr,ar+bq)=S(q,a)S(r,b)
> $$
>
> が成立。

**証明** まず集合 $\left\lbrace tr+uq | 1 \le t \le q, 1\le u \le r \right\rbrace$が法 $qr$の完全剰余類になることを示す。今

$$
tr+uq\equiv t'r+u'q \; (\mathrm{mod} \; qr)
$$

とすると

$$
tr\equiv t'r \; (\mathrm{mod}\; q ), \; uq \equiv u'q \; (\mathrm{mod} \; r)
$$

が成立。仮定より $(q,r)=1$であるから

$$
t \equiv t' \; (\mathrm{mod} \; q), \; u \equiv u' \; (\mathrm{mod} \;r )
$$

となる。定義より $1 \le t,t' \le q,\; 1\le u, u' \le r$なので $t=t',\; u=u'$ となる。明らかに上の集合の元の個数は $qr$個なので完全剰余類になる。
Prop4を示す。定義と上述の議論から

$$
\begin{aligned}
S(qr,ar+bq)&=\sum_{m=1}^{qr}e \left( \frac{ar+bq}{qr}m^k \right) \\
&=\sum_{t=1}^q\sum_{u=1}^r e \left( \frac{ar+bq}{qr}(tr+uq)^k \right)
\end{aligned}
$$

二項定理より

$$
=\sum_{t=1}^q\sum_{u=1}^r e \left(\frac{a}{q}(tr)^k \right) e\left( \frac{b}{r}(uq)^k \right) =S(q,a)S(r,b)
$$

となる。(QED)

> **Cor5**
>
> $(q,r)=1$なる自然数 $q,r$に対して
>
> $$
> S(qr)=S(q)S(r)
> $$
>
> が成立。つまり $S(q)$は乗法的な関数である。

**証明**　$(q,r)=1$なら

$$
\begin{aligned}
S(qr)=\sum_{\substack{a=1\\ (a,qr)=1}}^{qr} \frac{1}{(qr)^s}S(qr,a)^s e\left( -\frac{a}{qr}n \right)
\end{aligned}
$$

Prop4の証明の最初の議論により

$$
\begin{aligned}
=\sum_{\substack{t=1 \\ (t,q=1)}}^q \sum_{\substack{u=1\\ (u,r)=1}}^r\frac{1}{(qr)^s}S(qr.tr+uq)^se\left( -\frac{tr+uq}{qr}n \right)
\end{aligned}
$$

Prop4より

$$
=S(q)S(r)
$$

となる。(QED)

Prop5より特異級数 $\mathfrak{S}(n)=\sum_{q=1}^{\infty}S(q)$は $s>2^k$なら

$$
\mathfrak{S}(n)=\prod_{p:\mathrm{素数}}\left( \sum_{h=0}^{\infty} S\left( p^h\right) \right)
$$

と書くことができます。そこで素数 $p$に対して

$$
T(p)=\sum_{h=0}^{\infty}S\left( p^h \right)
$$

と定めておきます。注意として $S(q)$が実数であることは容易にわかります。したがって $T(p)$も実数になります。

> **Thm6**
>
> $s>2^k$なら任意の $n$に対して $\prod_p T(p)$は絶対収束し、特異級数に対して
>
> $$
> \mathfrak{S}(n)=\prod_pT(p)
> $$
>
> が成立。ここで積は素数 $p$全体を走る。さらにある定数 $c=c_k$が存在して
>
> $$
> \frac{1}{2} < \prod_{p \ge c}T(p) <\frac{3}{2}
> $$
>
> が成立する。

**証明** 各素数 $p$に対して

$$
T(p)=1+\sum_{h=1}^{\infty}S\left( p^h \right)
$$

であり、[前回の記事](2020-08-17_circle-method-3.md#特異級数)の式(7)より

$$
S(q) \ll \frac{1}{q^{1+1/2^k}}
$$

（式4）

であるから $s>2^k$なら無限積が絶対収束することがわかる。[^1]したがって $\mathfrak{S}(n)=\prod_p T(p)$も成立。主張後半の不等式を示す。式(4)より

$$
\sum_{h=1}^{\infty}S(p^h) \ll \frac{1}{p^{1+1/2^k}}
$$

が成立。これと$x>-1$で成立する不等式

$$
\frac{x}{1+x} \le \log (1+x) \le x
$$

を用いれば

$$
-\frac{1}{p^{1+1/2^k}-1} \le \log T(p) \le \frac{1}{p^{1+2^k}}\quad (\forall p)
$$

つまり

$$
\log T(p) \ll \frac{1}{p^{1+1/2^k}}
$$

が得られる。したがって任意の $\varepsilon >0$に対して $k,\varepsilon$のみに依存する定数 $c$が存在して

$$
\sum_{p\ge c} \log T(p) \ll \sum_{p \ge c}\frac{1}{p^{1+1/2^k}} \le \varepsilon
$$

が成立。$\varepsilon$を適切に固定することで所望の不等式が得られる。(QED)

Thm6より特異級数を調べるためには小さい素数 $p$に関する $T(p)$を調べればよいことがわかります。 $T(p)$を調べるために予備知識3に関連するある合同方程式の解をつなげる公式を示します。

> **Prop7**
>
> $s>2^k$とし、$M_n(q)$を合同方程式
>
> $$
> x_1^k+ \cdots +x_s^k =n \; (\mathrm{mod} \; q) \quad (1\le x_i \le q)
> $$
>
> の解の個数とする。このとき任意の自然数 $q$に対して
>
> $$
> \sum_{d|q} S(d)=q^{1-s}M_n(q)
> $$
>
> 及び
>
> $$
> T(p)=\lim_{l \to \infty}p^{l(1-s)}M_n (p^l)
> $$
>
> が成立する。

**証明** 等比数列の和の公式を用いれば

$$
\frac{1}{q}\sum_{r=1}^qe \left( \frac{h}{q}r \right) =
\begin{cases}
=1 \quad &(h \equiv 0 \; (q) )\\
=0 \quad &(h \not \equiv 0 \; (q) )
\end{cases}
$$

がわかる。したがって $M_n(q)$は

$$
\begin{aligned}
M_n(q)&=\frac{1}{q} \sum_{m_1=1}^q \cdots \sum_{m_s=1}^q \sum_{r=1}^q e\left( \frac{m_1^k+\cdots +m_s^k-n}{q}r \right) \\
&= \frac{1}{q} \sum_{r=1}^q \sum_{\substack{1\le m_i \le q \\ 1\le i \le s}} e\left( \frac{m_1^k+\cdots +m_s^k-n}{q}r \right)
\end{aligned}
$$

（式5）

と書くことができる。ここで各 $r,q$に対し $a=r/(r,q),d=q/(r,q)$とおくと

$$
e \left( \frac{(m+d)^k}{q}r \right) =e\left( \frac{m^k}{q}{r} \right)
$$

であるから

$$
\begin{aligned}
\sum_{m=1}^q e \left( \frac{(m+d)^k}{q}r \right) &= (r,q) \sum_{m=1}^de \left( \frac{m^k}{q}r \right) \\
&=\frac{q}{d}\sum_{m=1}^q e\left( \frac{m^k}{d}a \right)
\end{aligned}
$$

が成立。これを式(5)に $m=m_i$として代入すれば

$$
\begin{aligned}
M_n(q)&=\frac{1}{q}\sum_{d|q}\sum_{\substack{a=1 \\ (a,d)=1}}^d \left( \frac{q}{d} \right)^s \sum_{\substack{m_i=1\\ 1\le i \le s}}^de\left( \frac{m_1^k+\cdots +m_s^k -n}{d}a \right) \\
&=\frac{1}{q^{1-s}}\sum_{d|q}S(d)
\end{aligned}
$$

 となり一つ目の等式が示せた。
二つ目の等式は自然数 $l$に対して一つ目の等式より

$$
p^{l(1-s)}M_n\left( p^l\right) =\sum_{d|p^l}S(d)=\sum_{h=0}^lS\left( p^h \right)
$$

であるから

$$
T(p)=\lim_{l\to \infty}\sum_{h=0}^l S\left( p^l \right) =\lim_{l\to \infty} p^{l(1-s)}M_n\left( p^l \right)
$$

が従う。(QED)

そうすると次は $M_n\left( p^l \right)$を調べなければいけないわけですが、これに関しては予備知識2及び3を認めると簡単に調べることができます。

> **Lem8**
>
> $s>2^k$とする。このとき任意の素数 $p$と $t\ge \gamma(p)$に対して
>
> $$
> M_n\left( p^t \right) \ge p^{(t-\gamma (p))(s-1)}
> $$
>
> が成立。

**証明** 予備知識3より

$$
x_1^k+\cdots +x_s^k \equiv n \; (\mathrm{mod} \; p^{\gamma (p)})
$$

を満たす $1\le x_i \le p^{\gamma (p)},\; (x_1,p)=1$が存在する。$1\le y_2, \dots , y_s \le p^{t}$を $y_i \equiv x_i \; (p^{\gamma (p)})$となるように選ぶと、予備知識2より

$$
y_1^k \equiv n- y_2^k-\cdots -y_s^k \; (\mathrm{mod} \; p^t)
$$

を満たす $1\le y_1 \le p^t$が存在する。$y_2,\dots ,y_s$の取り方は $p^{(t-\gamma(p))(s-1)}$通りだから

$$
M_n\left( p^t \right) \ge p^{(t-\gamma(p))(s-1)}
$$

が従う。(QED)

以上の議論から特異級数 $\mathfrak{S}(n)$の評価を得ることができます。

> **Thm9**
>
> $s>2^k$なら
>
> $$
> \mathfrak{S}(n) \gg 1
> $$
>
> が成立。

**証明** Thm6、prop7、Lem8より

$$
\begin{aligned}
\mathfrak{S}(n) &\gg \prod_{p\le c}T(p) =\prod_{p\le c}\lim_{l\to \infty}p^{l(1-s)}M_n\left( p^l \right) \\
& \ge \prod_{p\le c}p^{\gamma (p)(1-s)} \gg 1
\end{aligned}
$$

と評価できる。(QED)

## 当初の目標の証明

特異積分及び特異級数に対して得られた式を用いることで最終的に $R(n)$を次のように展開することができます。さらに系として当初の目標であった $R(n)\ge 1$を示すことができます。

> **Thm10**
>
> $s>2^k$とする。このとき $k$飲みに依存する定数 $\delta >0$が存在して
>
> $$
> R(n)=\Gamma \left(1+\frac{1}{k} \right)^s \Gamma \left( \frac{s}{k} \right)^{-1}n^{s/k-1}\mathfrak{S}(n)+O \left( n^{s/k-1-\delta} \right)
> $$
>
> が成立。ここで $\mathfrak{S}(n)$は $\mathfrak{S}(n) \gg 1$を満たす。

**証明** $\mathfrak{S}(n)\ll 1$に注意してThm1とThm2より容易に導ける。(QED)

> **Cor11**
>
> $s>2^k$とする。このとき十分大きい任意の $n$に対して
>
> $$
> R(n) \ge 1
> $$
>
> が成立。つまり $G(k)\le 2^k+1$が成立。

**証明** Thm10より

$$
R(n) \gg n^{s/k-1}
$$

であるから $n$が十分大きければ $R(n)\ge 1$である。(QED)

## おわりに

おわりです。

## 参考文献

**(1) The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)**

- [The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)](https://www.amazon.co.jp/dp/0521573475)

これをMain textとして勉強してきました。

**(2) Elements of number theory**

- [Elements of Number Theory (Dover Books on Mathematics)](https://www.amazon.co.jp/dp/0486781658)

残念ながら予備知識2,3を認めて話を進めてしまいました。それらの証明はこちらの6章が参考になります。いずれこの話題も記事にしたい...。

[^1]: 注意として数列 $u_n$に対し無限積 $\prod (1+u_n)$が絶対収束するとは $\sum u_n$が絶対収束することである。
