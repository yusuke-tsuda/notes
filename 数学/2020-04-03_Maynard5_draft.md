---
title: "Maynardの双子素数に関する論文　§5"
date: "04/03/2020 19:41:29"
status: "Draft"
source_basename: "Maynard5"
---

# Maynardの双子素数に関する論文　§5

Maynardの論文「*Small gaps between primes*」の§5を読んでいきます。

前回の記事を載せる

- [Notationと復習](#notationと復習)
- [テクニカルな仮定](#テクニカルな仮定)
- [S_1(N)の漸近評価(補題5.1)](#s1nの漸近評価補題51)

## Notationと復習

$H=\lbrace h_1, \dots , h_k\rbrace$は固定されたadmissible setであるとします。
LandauのBig-O記法及びSmall-O記法、Vinogradov記号は全て$N\to \infty$で成立するものとし、オーダー定数の$k$依存は明記しません。各々の記号については、

- $\varphi (n)$はEulerのトーシェント関数
- $\mu (n)$はMöbius関数
- $τ_r (n)$は自然数 $n$を $r$個の積で表す方法の個数、つまり

$$
τ_r (n) =\sum_{m_1 \cdots m_r=n}1
$$

- $(a,b),[a,b$]はそれぞれ最大公約数と最小公倍数
- $D_0=\log \log \log N$
- $W=\prod_{p\le D_0}p \ll (\log \log N)^2$
- $\nu_0$は任意の $1\le i \le k$に対して $(\nu_0 + h_i,W)=1$となる整数
- $\theta$は固定された素数の分布レベル
- $\delta>0$に対し $R=N^{\theta /2 -\delta}$

とします。

関数 $\tau_r (n)$や $\varphi (n)$についての公式や漸近評価などは以下の記事で紹介しました。
[自然数をいくつかの自然数の積で表す方法の数について](2020-04-07_the-number-of-product-expression.md)
[Maynardの論文に出てくるある和の評価について](2020-04-12_estimate-Maynard_draft.md)

最終目標は与えられた数列$\lambda_{d_1, \dots , d_k}$から定まるweight

$$
\omega_n=\Big{(} \sum_{d_i|n+h_i \; (\forall i)}\lambda_{d_1, \dots d_k} \Big{)}^2
$$

に対して定まる２つの和

$$
\begin{aligned}
&S_1(N)=\sum_{ \substack{N\le n <2N \\ n \equiv \nu_0 \pmod{W}}} \omega_n \\
&S_2(N)=\sum _{ \substack{N\le n <2N \\ n \equiv \nu_0 \pmod{W}}} \Big{(}\sum_{i=1}^k \chi_{\mathbb{P}}(n+h_i) \Big{)} \omega_n
\end{aligned}
$$

の漸近公式（命題4.1)を証明することです。

## テクニカルな仮定

ここからはいくつかの仮定のもとではなしを進めていきます。
ここで課された仮定は証明を追っていくとその必要性がわかります。

> **仮定1**
>
> $\lambda_{d_1, \dots , d_k}$は
>
> $$
> \prod_{i=1}^k d_i \ge R \Rightarrow \lambda_{d_1, \dots , d_k}=0
> $$
>
> を満たす。

> **仮定2**
>
> $d:=\prod_{i=1}^kd_i$に対し
>
> $$
> \mu (d)^2=0 \Rightarrow \lambda_{d_1, \dots , d_k}=0
> $$
>
> を満たす。

仮定2はMöbius関数の定義より全ての $d_i$がsquare freeでありかつ $(d_i ,d_j)=1 \; (i \neq j)$が成り立つときのみ $\lambda_{d_1, \dots , d_k}$は値を持つということを仮定しています。

> **仮定3**
>
> $$
> (d,W)>1 \Rightarrow \lambda_{d_1, \dots , d_k}=0
> $$
>
> を満たす。

上記3つの仮定により和の長さがかなり短くなって $S_1, S_2$の扱いが楽になります。さて本題に入りましょう。

## S_1(N)の漸近評価(補題5.1)

まずは $S_1$についての評価である補題5.1を読んでいきます。ちょっぴり計算は長いですが、このあたりの**証明の大部分はシンプルな和の順序交換のみ**で構成されています。なので根気強く読めば割とよめちゃいます。

> **補題5.1**
>
> $$
> \begin{aligned}
> y_{r_1, \dots ,r_k}=\Big{(} \prod_{i=1}^k \mu (r_i)\varphi (r_i) \Big{)} \sum_{\substack{d_1, \dots , d_k \\ r_i| d_i \; (\forall i)}}\frac{\lambda_{d_1, \dots , d_k}}{\prod_{i=1}^k d_i}
> \end{aligned}
> $$
>
> とし $y_{\max }=\sup_{r_1 ,\dots ,r_k}|y_{r_1, \dots , r_k}|$と定める。このとき漸近公式
>
> $$
> S_1(N)=\frac{N}{W}\sum_{r_1, \dots , r_k} \frac{y_{r_1 , \dots , r_k}^2}{\prod_{i=1}^k \varphi (r_i)}+O\Big{(}\frac{y_{\max}^2 \; \varphi (W)^k N (\log R)^k}{W^{k+1}D_0}\Big{)}
> $$
>
> が成立する。

**証明** $\omega_n$の定義式の2乗を展開すると

$$
\begin{aligned}
\omega_n=\sum_{\substack{d_1,\dots ,d_k \\ e_1, \dots ,e_k \\ d_i, e_i| n+h_i \; (\forall i)}} \lambda_{d_1,\dots ,d_k}\lambda_{e_1, \dots ,e_k}
\end{aligned}
$$

となる。さらに $d_i,e_i| n+h_i \Leftrightarrow [ d_i,e_i ]|n+h_i$であるから

$$
\begin{aligned}
= \sum_{\substack{d_1,\dots ,d_k \\ e_1, \dots ,e_k \\ [d_i,e_i]| n+h_i \; (\forall i)}} \lambda_{d_1,\dots ,d_k}\lambda_{e_1, \dots ,e_k}
\end{aligned}
$$

と書き換えられる。これを $S_1(N)$に代入して和の順序を交換すれば

$$
\begin{aligned}
S_1(N)&=\sum_{\substack{N\le n <2N \\ n \equiv \nu_0 \pmod{W}}} \sum_{\substack{d_1,\dots ,d_k \\ e_1, \dots ,e_k \\ [d_i,e_i]| n+h_i \; (\forall i)}} \lambda_{d_1,\dots ,d_k}\lambda_{e_1, \dots ,e_k} \\
&= \sum_{\substack{d_1,\dots ,d_k \\ e_1, \dots ,e_k}} \lambda_{d_1,\dots ,d_k}\lambda_{e_1, \dots ,e_k} \sum_{\substack{N\le n <2N \\ n \equiv \nu_0 \pmod{W} \\ [d_i,e_i]|n+h_i \; (\forall i)}}1
\end{aligned}
$$

となる。括弧の中の和は $N \le n <2N$なる $n$のうち $k+1$本の連立合同方程式

$$
\begin{cases}
\quad \; \;n&\equiv \nu_0 &&\pmod{W} \\
n+h_1 &\equiv 0 &&\pmod{[d_1,e_1]}\\
& \vdots \\
n+h_k &\equiv 0 &&\pmod{[d_k,e_k]}
\end{cases}
$$

（式1）

を満たすもの全体を走る。したがって中国剰余定理よりこの和を評価することができる。以下、三つの場合に場合分けをして括弧の中の和を評価する。

(場合分け1) $W, [d_1,e_1], \dots ,[d_k,e_k]$がpairwiseに互いに素なとき、このとき(1)は$q=W\prod_{i=1}^k[d_i,e_i]$を法として一意解を持つ。したがってこの場合括弧の中の和は

$$
\frac{N}{q}+O(1)
$$

と評価できる。

pairwiseに互いに素ではない場合をさらに二つの場合に分けて考える。

(場合分け2) $1\le i \le k$で $(W, [d_i,e_i ] )>1$のとき、もし(1)の解が存在するなら法が互いに素でない場合における中国剰余定理[^1]より

$$
\nu_0+h_i \equiv 0 \pmod{(W,[d_i,e_i])}
$$

となる。しかし $\nu_0 +h_i$と $W$は互いに素であるから(1)の解は存在しない。

(場合分け3) ある $1\le i \neq j \le k$で $([d_i,e_i ] ,[d_j,e_j ] )>1$のとき、特に $([d_i,e_i ] ,[d_j,e_j ] )$を割り切る素数 $p$がとれる。(1)の解が存在するとして、もし $p\le D_0$となるものが取れるなら (場合分け2) の時と同様に$\nu_0$の取り方に矛盾する。したがって $p>D_0$である。しかし $N$が十分大きいとき $h{<}D_0 (\forall h \in H)$とできるので $h_i \not \equiv h_j \pmod{p}$となってしまい(1)は解を持たないことが分かる。

以上より先の和は(場合分け1)の部分のみ考えればよい。そこで

$$
\begin{aligned}
\sum_{\substack{d_1,\dots ,d_k \\ e_1, \dots ,e_k \\ W, [d_1,e_1], \dots, [d_k,e_k] :\; \mathrm{互いに素}}}=\underset{\substack{d_1, \dots ,d_k \\ e_1, \dots ,e_k}}{{\sum}'}
\end{aligned}
$$

とおけば

$$
\begin{aligned}
S_1(N)&= \underset{\substack{d_1, \dots ,d_k \\ e_1, \dots ,e_k}}{{\sum}'} \Bigg{(}\lambda_{d_1,\dots ,d_k}\lambda_{e_1, \dots ,e_k} \sum_{\substack{N\le n <2N \\ n \equiv \nu_0 \pmod{W} \\ [d_i,e_i]|n+h_i \; (\forall i)}}1 \Bigg{)}\\
&=\frac{N}{W}\underset{\substack{d_1, \dots ,d_k \\ e_1, \dots ,e_k}}{{\sum}'} \frac{\lambda_{d_1,\dots ,d_k}\lambda_{e_1, \dots ,e_k}}{\prod_{i=1}^k [d_i,e_i]} +O\Big{(} \underset{\substack{d_1, \dots ,d_k \\ e_1, \dots ,e_k}}{{\sum}'} |\lambda_{d_1,\dots ,d_k}\lambda_{e_1, \dots ,e_k}| \Big{)}
\end{aligned}
$$

（式2）

と評価できる。
(2)の誤差項を評価していく。仮定1から $\prod_{i=1}^k d_i, \prod_{i=1}^k e_i {<}R$のところのみ考えればよい。そこで $\lambda_{\max }=\sup_{d_1, \dots ,d_k} |\lambda_{d_1, \dots ,d_k}|$と置くと誤差項は

$$
\begin{aligned}
\ll \lambda_{\max }^2 \Big{(}\sum_{\substack{d_1, \dots ,d_k \\ \prod_{i=1}^k d_i {<} R}}1 \Big{)}^2
= \lambda_{\max }^2 \Big{(}\sum_{d{<}R}\tau_k(d)\Big{)}^2
\ll \lambda_{\max }^2 R^2 (\log R)^{2k}
\end{aligned}
$$

となる。
つぎに(2)の主要項の評価を行う。$\varphi (n)$に対して成り立つ等式

$$
\sum_{u|n}\varphi (u) =n
$$

及び等式

$$
[d_i,e_i](d_i,e_i)=d_ie_i
$$

を用いれば

$$
\frac{1}{[d_i,e_i]}=\frac{1}{d_ie_i}\sum_{u_i|(d_i,e_i)}\varphi (u_i) = \frac{1}{d_ie_i}\sum_{u_i|d_i,e_i}\varphi (u_i)
$$

と書き換えられる。これを代入すれば(2)の主要項は

$$
\begin{aligned}
&=\frac{N}{W}\underset{\substack{d_1, \dots ,d_k \\ e_1, \dots ,e_k}}{{\sum}'} \frac{\lambda_{d_1,\dots ,d_k}\lambda_{e_1,\dots ,e_k}}{\prod_{i=1}^kd_ie_i}\prod_{i=1}^k\Big{(}\sum_{u_i|d_i,e_i}\varphi (u_i) \Big{)} \\
&=\frac{N}{W}\underset{\substack{d_1, \dots ,d_k \\ e_1, \dots ,e_k}}{{\sum}'}\frac{\lambda_{d_1,\dots ,d_k}\lambda_{e_1,\dots ,e_k}}{\prod_{i=1}^kd_ie_i}\sum_{\substack{u_1,\dots ,u_k \\ u_i|d_i, e_i \; (\forall i)}}\prod_{i=1}^k \varphi (u_i) \\
&=\frac{N}{W}\sum_{u_1,\dots, u_k}\Big{(}\prod_{i=1}^k\varphi (u_i)\Big{)}\underset{\substack{d_1, \dots ,d_k \\ e_1, \dots ,e_k \\ u_i|d_i,e_i \; (\forall i)}}{{\sum}'}\frac{\lambda_{d_1, \dots ,d_k}\lambda_{e_1, \dots ,e_k}}{(\prod_{i=1}^kd_i)(\prod_{i=1}^ke_i)}
\end{aligned}
$$

（式3）

となる。
次に$\sum'$について考える。
もし $W$と$[d_i,e_i$]が互いに素でないなら、仮定3より $\lambda_{d_1, \dots ,d_k}$と $\lambda_{e_1, \dots ,e_k}$のいずれか一方は0になる。したがって $\sum'$から $W$と$[d_i,e_i$]が互いに素という条件は外すことができる。
次に仮定2より $\sum'$の和は $(d_i,d_j)=1, (e_i,e_j)=1\; (i \neq j)$の部分のみ考えればよい。このとき $[d_i,e_i$]と$[d_j,e_j$]が互いに素という条件は $(d_i,e_j)=1,(e_i,d_j)=1$と同値である。
以上より $\sum'$は

$$
\begin{aligned}
\underset{\substack{d_1, \dots ,d_k \\ e_1, \dots ,e_k}}{{\sum}'}=\sum_{\substack{d_1, \dots ,d_k \\e_1 ,\dots ,e_k \\ (d_i,e_j)=1 \; (i\neq j)}}
\end{aligned}
$$

と書き換えることができる。Möbius関数の基本公式より $(d_i,e_j)=1 \; (i\neq j)$という条件の指示関数は

$$
\begin{aligned}
\prod_{1\le i\neq j \le k}\Big{(}\sum_{s_{i,j}|d_i,e_j }\mu (s_{i,j})\Big{)}
=\sum_{\substack{s_{i,j} \; (1\le i\neq j \le k) \\ s_{i,j}|d_i,e_j \; (\forall i\neq j )}}\Big{(}\prod_{1\le i\neq j \le k}\mu (s_{i,j})\Big{)}
\end{aligned}
$$

とかけるので最終的に(3)の最後の和は

$$
\begin{aligned}
\underset{\substack{d_1, \dots ,d_k \\ e_1, \dots ,e_k \\ u_i|d_i,e_i \; (\forall i)}}{{\sum}'}
&=\sum_{\substack{d_1, \dots, d_k \\ e_1, \dots ,e_k \\ u_i|d_i,e_i \; (\forall i )}}\sum_{\substack{s_{i,j} \; (1\le i\neq j \le k) \\ s_{i,j}|d_i,e_j \; (\forall i\neq j )}}\Big{(}\prod_{1\le i\neq j \le k}\mu (s_{i,j})\Big{)} \\
&=\sum_{s_{i,j} \; (1\le i\neq j \le k)}\Big{(}\prod_{1\le i\neq j \le k}\mu (s_{i,j})\Big{)}
\sum_{\substack{d_1, \dots, d_k \\ e_1, \dots ,e_k \\ u_i|d_i,e_i \; (\forall i ) \\ s_{i,j}|d_i,e_j \; (\forall i \neq j)}}
\end{aligned}
$$

とかける。したがって(3)は

$$
\begin{aligned}
\frac{N}{W}\sum_{u_1,\dots, u_k}\Big{(}\prod_{i=1}^k\varphi (u_i)\Big{)}\sum_{s_{i,j} \; (1\le i\neq j \le k)}\Big{(}\prod_{1\le i\neq j \le k}\mu (s_{i,j})\Big{)} \\
\times \sum_{\substack{d_1, \dots, d_k \\ e_1, \dots ,e_k \\ u_i|d_i,e_i \; (\forall i ) \\ s_{i,j}|d_i,e_j \; (\forall i \neq j)}}\frac{\lambda_{d_1, \dots ,d_k}\lambda_{e_1, \dots ,e_k}}{(\prod_{i=1}^kd_i)(\prod_{i=1}^ke_i)}
\end{aligned}
$$

（式4）

と変形できる。
(4)の和のうち、$d_{i,j}$が $u_i,u_j$と互いに素でないところは仮定(2)より0となる。同様に $s_{i,j}$が $s_{i,a},s_{b,j}\; (a \neq j, b\neq i)$と互いに素でないならその項は0になる。さらにMöbius関数がかかっているので $s_{i,j}$はsquare freeな部分のみに制限できる。したがって

$$
\begin{aligned}
\underset{s_{i,j} \; (1\le i \neq j \le k)}{{\sum }^{\ast }}
=\sum_{\substack{
s_{i,j} \; (1\le i \neq j \le k) \\
s_{i,j}\; : \; \mathrm{square}\; \mathrm{free} \\
(s_{i,j},u_i)=1 \; (\forall i\neq j) \\
(s_{i,j},u_j)=1 \; (\forall i\neq j) \\
(s_{i,j},s_{i,a})=1 \; (\forall i , \forall a \neq j)\\
(s_{i,j},s_{b,j})=1 \; (\forall j , \forall b \neq i)}}
\end{aligned}
$$

とおけば(4)は

$$
\begin{aligned}
\frac{N}{W}\sum_{u_1,\dots, u_k}\Big{(}\prod_{i=1}^k\varphi (u_i)\Big{)}\underset{s_{i,j} \; (1\le i \neq j \le k)}{{\sum }^{\ast }}\Big{(}\prod_{1\le i\neq j \le k}\mu (s_{i,j})\Big{)} \\
\times \sum_{\substack{d_1, \dots, d_k \\ e_1, \dots ,e_k \\ u_i|d_i,e_i \; (\forall i ) \\ s_{i,j}|d_i,e_j \; (\forall i \neq j)}}\frac{\lambda_{d_1, \dots ,d_k}\lambda_{e_1, \dots ,e_k}}{(\prod_{i=1}^kd_i)(\prod_{i=1}^ke_i)}
\end{aligned}
$$

（式5）

とかける。(5)の最後の和は $\sum {}^{\ast}$の条件のもとで

$$
\begin{aligned}
\sum_{\substack{d_1, \dots, d_k \\ e_1, \dots ,e_k \\ u_i|d_i,e_i \; (\forall i ) \\ s_{i,j}|d_i,e_j \; (\forall i \neq j)}}&\frac{\lambda_{d_1, \dots ,d_k}\lambda_{e_1, \dots ,e_k}}{(\prod_{i=1}^kd_i)(\prod_{i=1}^ke_i)} \\
&=\Big{(}\sum_{\substack{d_1, \dots , d_k \\ a_i|d_i \; (\forall i)}}\frac{\lambda_{d_1,\dots ,d_k}}{\prod_{i=1}^kd_i}\Big{)}
\Big{(}\sum_{\substack{e_1, \dots , e_k \\ b_j|e_j \; (\forall j)}}\frac{\lambda_{e_1,\dots ,e_k}}{\prod_{i=1}^ke_i}\Big{)}
\end{aligned}
$$

（式6）

とかける。ただし

$$
a_i=u_i\prod_{j\neq i}s_{i,j}\; , \;
b_j=u_j\prod_{i\neq j}s_{i,j}
$$

と置いた。
そこで

$$
\begin{aligned}
y_{r_1, \dots , r_k}=\Big{(} \prod_{i=1}^k \mu (r_i)\varphi (r_i)\Big{)} \sum_{\substack{d_1,\dots ,d_k \\ r_i|d_i \; (\forall i)}}\frac{\lambda_{d_1, \dots ,d_k}}{\prod_{i=1}^kd_i}
\end{aligned}
$$

（式7）

とおくと $y_{r_1, \dots ,r_k}$もまた仮定1から仮定3を満たすことがわかる。定義より $\mu (\prod_{i=1}^kd_i)^2=1$なる $d_1,\dots ,d_k$に対して

$$
\begin{aligned}
\sum_{\substack{r_1,\dots , r_k \\ d_i|r_i \; (\forall i)}}\frac{y_{r_1, \dots , r_k}}{\prod_{i=1}^k \varphi (r_i)}
&=\sum_{\substack{r_1,\dots , r_k \\ d_i|r_i \; (\forall i)}}\Big{(}\prod_{i=1}^k \mu (r_i)\Big{)}\sum_{\substack{e_1,\dots e_k \\ r_i|e_i \; (\forall i)}}\frac{\lambda_{e_1, \dots ,e_k}}{\prod_{i=1}^ke_i} \\
&=\sum_{e_1, \dots, e_k}\frac{\lambda_{e_1, \dots ,e_k}}{\prod_{i=1}^ke_i}\sum_{\substack{r_1,\dots ,r_k\\ d_i|r_i \; (\forall i) \\ r_i |e_i \; (\forall i)}} \prod_{i=1}^k \mu (r_i) \\
&=\sum_{e_1, \dots, e_k}\frac{\lambda_{e_1, \dots ,e_k}}{\prod_{i=1}^ke_i}\prod_{i=1}^k\Big{(}\sum_{\substack{r_i \\ d_i|r_i \; (\forall i) \\ r_i|e_i \: (\forall i)}} \mu (r_i) \Big{)}
\end{aligned}
$$

となる。$\lambda_{e_1,\dots ,e_k}$に対する仮定から最後の和は各 $e_i$がsquarefreeなところのみ考えればよい ここsquare freeな必要ないかも。さらに $d_i|e_i$のところ以外は和に影響を与えない。したがってこれは

$$
\begin{aligned}
=\sum_{\substack{e_1, \dots, e_k \\ \mu (e_i)^2=1 \; (\forall i) \\ d_i|e_i\; (\forall i)}}\frac{\lambda_{e_1, \dots ,e_k}}{\prod_{i=1}^ke_i}\prod_{i=1}^k\Big{(}\sum_{\substack{r_i \\ d_i|r_i \; (\forall i) \\ r_i|e_i \: (\forall i)}} \mu (r_i) \Big{)}
\end{aligned}
$$

と書き換えられる。Möbius関数の和の部分は

$$
\begin{aligned}
\sum_{\substack{r_i \\ d_i|r_i \; (\forall i) \\ r_i|e_i \: (\forall i)}} \mu (r_i)
=\sum_{\substack{r_i' \\ r_i' | e_i/d_i}}\mu (r_i') \mu (d_i)
=
\begin{cases}
\mu (d_i) &\quad (e_i=d_i) \\
0 &\quad (e_i \neq d_i)
\end{cases}
\end{aligned}
$$

となる。以上より

$$
\begin{aligned}
\sum_{\substack{r_1,\dots , r_k \\ d_i|r_i \; (\forall i)}}\frac{y_{r_1, \dots , r_k}}{\prod_{i=1}^k \varphi (r_i)}
=\frac{\lambda_{d_1,\dots ,d_k}}{\prod_{i=1}^k\mu (d_i)d_i}
\end{aligned}
$$

（式8）

となる。
つまり仮定1から仮定3を満たす $\lambda_{d_1, \dots ,d_k}$を与えることと、仮定1から仮定3を満たす $y_{r_1,\dots ,r_k}$を与えることは同値である。
(7)を(5)もしくは(6)に代入すれば $S_1(N)$の主要項は $y_{ \max }=\sup_{r_1, \dots ,r_k}|y_{r_1,\dots ,r_k}|$で評価できる。
$S_1(N)$の誤差項は $\lambda_{\max }$による評価をすでに与えているので、これを $y_{\max}$による評価で書き換える。以下

$$
d=\prod_{i=1}^kd_i \; , \; r=\prod_{i=1}^kr_i \; , r'=\prod_{i=1}^kr_i'
$$

とおく。(8)より仮定1から仮定3を考慮すれば

$$
\begin{aligned}
\lambda_{\max}
\le
y_{\max} \sup_{\substack{d_1,\dots , d_k \\ \mu (d)^2=1}}\Big{(}d\sum_{\substack{r_1,\dots , r_k\\ d_i|r_i \; (\forall i) \\ r{<}R}}\frac{\mu (r)^2}{\varphi (r)}
\Big{)}
\end{aligned}
$$

となる。最後の和は $r=r'd,r'{<}R/d$とかける $r$を走る。$r'$と $d$が互いに素でなければ $\mu (r)^2=0$となるから $(r',d)=1$のところのみ考えればよい。したがって上の和は

$$
\begin{aligned}
&=y_{\max} \sup_{\substack{d_1,\dots , d_k \\ \mu (d)^2=1}}\Big{(}d\sum_{\substack{r'_1,\dots , r'_k\\ r'{<}R/d \\ (r',d)=1}}\frac{\mu(r'd)^2}{\varphi (r'd)}\Big{)} \\
&=y_{\max} \sup_{\substack{d_1,\dots , d_k \\ \mu (d)^2=1}}\Big{(}\frac{d}{\varphi (d)}\sum_{\substack{r'_1,\dots , r'_k\\ r'{<}R/d \\ (r',d)=1}}\frac{\mu(r')^2}{\varphi (r')}\Big{)} \\
\end{aligned}
$$

和の中の各$r'{<}R/d$は多くとも $\tau_k(r')\le \tau_k(r'd)$回しか出てこないので $d/\varphi (d)$の公式を用いて

$$
\begin{aligned}
&\le y_{\max} \sup_{\substack{d_1,\dots ,d_k \\ \mu(d)^2=1}}\big{(}\sum_{e|d}\frac{\mu(e)^2}{\varphi (e)}\sum_{\substack{r'{<}R/d \\(r',d)=1}}\frac{\mu (r')^2\tau_k(r')}{\varphi (r')}\Big{)} \\
&\le
y_{\max} \sup_{\substack{d_1,\dots ,d_k \\ \mu(d)^2=1}}\big{(}\sum_{e|d}\sum_{\substack{r'{<}R/d \\(r',d)=1}}\frac{\mu (r'e)^2\tau_k(r'e)}{\varphi (r'e)}\Big{)} \\
&\le y_{\max }\sum_{u{<}R}\frac{\mu (u)^2\tau_k(u)}{\varphi (u)} \ll y_{\max }(\log R)^k
\end{aligned}
$$

と評価できる。
したがって$S_1(N)$の誤差項は $O(\lambda_{\max }^2 R^2 (\log R)^{2k} )=O(y_{\max }^2R^2(\log R)^{4k})$とできる。
$S_1(N)$の主要項の式(5)、$S_1(N)$の誤差項の評価、$y_{r_1,\dots ,r_k}$の定義式(7)を合わせれば

$$
\begin{aligned}
S_1(N)=&\frac{N}{W}\sum_{u_1,\dots ,u_k}\Big{(}\prod_{i=1}^k \varphi (u_i)\Big{)}
\underset{s_{i,j} \; (1\le i \neq j \le k)}{{\sum }^{\ast }}\Big{(}\prod_{1\le i\neq j\le k}\mu (s_{i,j}) \Big{)} \\
&\times \prod_{i=1}^k \frac{\mu (a_i) \mu (b_i)}{\varphi (a_i) \varphi (b_i)}y_{a_1,\dots ,a_k}y_{b_1,\dots ,b_k} \\
&{+}O(y_{\max }R^2 (\log R)^{4k})
\end{aligned}
$$

（式9）

となる。ただし $a_i,b_i$は先に定義したものである。
(9)の主要項は $\sum{}^\ast$の制限と乗法性より

$$
\begin{aligned}
&\frac{N}{W}\sum_{u_1,\dots ,u_k} \Big{(}\prod_{i=1}^k\frac{\mu (u_i)^2}{\varphi (u_i)}\Big{)} \\
&\times \underset{s_{i,j} \; (1\le i \neq j \le k)}{{\sum }^{\ast }}\Big{(}\prod_{1\le i\neq j \le k}\frac{\mu (s_{i,j})}{\varphi (s_{i,j})^2}\Big{)}y_{a_1,\dots ,a_k}y_{b_1,\dots ,b_k}
\end{aligned}
$$

（式10）

となる。
(10)の和の中で、もしある $s_{i,j}$で $(s_{i,j},W)>1$となるものがあるなら

$$
\prod_{i=1}^ka_i=\prod_{i=1}^kb_i=\Big{(}\prod_{i=1}^ku_i\Big{)}\Big{(}\prod_{i\neq j}s_{i,j} \Big{)}
$$

（式11）

であるから仮定3よりそのような項は0になる。したがって $W$の定義より全ての $s_{i,j}$が $s_{i,j}>D_0$もしくは $s_{i,j}=1$のいずれかを満たす場合のみ考えればよい。
主要項の和うち $s_{i,j}=1\; (\forall i\neq j)$である項は

$$
\frac{N}{W}\sum_{u_1,\dots ,u_k}\frac{y_{u_1,\dots ,u_k}^2}{\prod_{i=1}^k\varphi (u_i)}
$$

（式12）

となり求めていた主要項である。
最後に少なくとも一つ $s_{i,j}{>}D_0$となるものがある項の影響を考える。まず $u_1,\dots ,u_k$に渡る和は(11)より $(u_i,W)=1$となる部分のみ考えればよい。さらに仮定1より $u_i{<}R$の部分のみ考えればよいことがわかる。したがって少なくとも一つ $s_{i,j}{>}D_0$となるものがある項は

$$
\begin{aligned}
&\le\frac{y_{\max }^2 N}{W} \Big{(}\sum_{\substack{u{<}R \\ (u,W)=1}}\frac{\mu (u)^2}{\varphi (u)}\Big{)}^k
\Big{(}\sum_{s{>}D_0}\frac{\mu (s)^2}{\varphi (s)^2}\Big{)}\Big{(}\sum_{s\ge 1}\frac{\mu (s)^2}{\varphi (s)^2}\Big{)}^{k^2-k-1}\\
&\ll \frac{y_{\max }^2\varphi (W)^k N (\log R)^k}{W^{k+1}D_0}
\end{aligned}
$$

となる(ここの最後の評価を勉強する)。
したがって $S_1(N)$の誤差項は

$$
O\Big{(} \frac{y_{\max }^2\varphi (W)^k N (\log R)^k}{W^{k+1}D_0}
{+}y_{\max }^2R^2(\log R)^{4k}\Big{)}
$$

となる。ここで $R$の定義と $\theta {<}1$であることより

$$
R^2(\log R)^{4k} =N^{\theta -2\delta }(\log R)^{4k}\ll N^{1-2\delta }
$$

であり、さらに

$$
W^{k+1}D_0 \ll N^{\delta}
$$

となるから

$$
\frac{\varphi (W)^k N (\log R)^k}{W^{k+1}D_0}
\gg N^{1-\delta }
\gg R^2(\log R)^{4k}
$$

となる。したがって $S_1(N)$の誤差項は

$$
O\Big{(}\frac{y_{\max }^2\varphi (W)^k N (\log R)^k}{W^{k+1}D_0}\Big{)}
$$

となり(12)と合わせて

$$
S_1(N)=\frac{N}{W}\sum_{u_1,\dots ,u_k}\frac{y_{u_1,\dots ,u_k}^2}{\prod_{i=1}^k\varphi (u_i)}+O\Big{(}\frac{y_{\max }^2\varphi (W)^k N (\log R)^k}{W^{k+1}D_0}\Big{)}
$$

を得る。(QED)

[^1]: たとえば [中国剰余定理と法が互いに素でない場合への拡張 | 高校数学の美しい物語](https://mathtrain.jp/remainder)
