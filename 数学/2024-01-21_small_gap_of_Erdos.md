---
title: "双子素数予想に関するErdősの結果"
date: "01/21/2024 20:14:50"
status: "Publish"
categories:
  - "整数論"
  - "篩法"
  - "素数"
  - "解析的整数論"
source_basename: "small_gap_of_Erdos"
---

# 双子素数予想に関するErdősの結果

- [参考文献](#参考文献)
- [素数の間隔の平均値](#素数の間隔の平均値)
- [双子素数予想へのアプローチ](#双子素数予想へのアプローチ)
- [Erdősによる(3)の証明](#erdősによる3の証明)
- [おわりに](#おわりに)

## 参考文献

Erdős. P. 1940 The difference of consecutive primes. *Duke Math. J.* **6**, 438--441.
[The difference of consecutive primes](https://projecteuclid.org/journals/duke-mathematical-journal/volume-6/issue-2/The-difference-of-consecutive-primes/10.1215/S0012-7094-40-00635-4.short)

## 素数の間隔の平均値

素数 $p$に対して $p_+$を $p$の次の素数とします。このとき

$$
p_+-p=2
$$

を満たす素数 $p$を双子素数(の小さいほう)と呼びます。双子素数予想によると双子素数は無限に存在すると予想されていますが未解決です。双子素数予想は解けないので代わりに $p_+-p$ の上からの評価を考えます。

$N \ge 2$に対して区間 $(N,2N$]にある素数を下から順に $p_1, \dots, p_r$と書きます。このとき素数定理から

$$
r = \frac{N}{\log N}(1+o(1) ) \quad (N \to \infty)
$$

がわかります。特に任意の $\varepsilon >0$に対して $N$が十分大きいとき

$$
r > \frac{N}{\log N} (1-\varepsilon)
$$

（式1）

が成立します。また $(N,2N$ ]の素数の間隔を全て足し合わせると

$$
\sum_{i=1}^{r-1} (p_{i+1}-p_i ) = p_r -p_1 < N
$$

（式2）

がわかります。ここで $\delta>0$に対し

$$
p_{i+1}-p_i > (1+\delta)\log N  \quad (i=1,\dots, r-1)
$$

が成立しているなら式(1)から十分小さい $\varepsilon>0$と十分大きい $N\ge2$に対して

$$
\sum_{i=1}^{r-1} (p_{i+1}-p_i) >N
$$

が成立することが分かりますが、これは式(2)に矛盾します。
従って任意の $\delta >0$に対して $N$が十分大きければ

$$
p_{i+1}-p_i \le (1+\delta) \log N < (1+\delta) \log p_i
$$

が成り立つ $i=1, \dots, r-1$が存在します。従って特に次が成立します。

> **Theorem1**
>
> $$
> \liminf_{p \to \infty} \frac{p_+-p}{\log p} \le 1
> $$

## 双子素数予想へのアプローチ

双子素数予想は自明に

$$
\liminf_{p\to \infty} (p_+-p) =2
$$

と同値です。もし

$$
\liminf_{p\to \infty}(p_+-p) < \infty
$$

がわかると明らかに

$$
\liminf_{p\to \infty} \frac{p_+-p}{\log p} =0
$$

です。一方で素数定理からはTheorem1が得られています。なので順当に考えると

$$
\liminf_{p\to \infty} \frac{p_+ -p}{\log p} <1
$$

（式3）

を示すことが最初の目標になります。このような結果を最初に無条件で証明したのは[Paul. Erdős](https://ja.wikipedia.org/wiki/%E3%83%9D%E3%83%BC%E3%83%AB%E3%83%BB%E3%82%A8%E3%83%AB%E3%83%87%E3%82%B7%E3%83%A5)です。本記事ではErdősによる式(3)の証明[^1]について紹介します。

実際に式(3)の証明を行う前に前述の値

$$
E_1 = \liminf_{p\to \infty} (p_+-p) \text{　及び　} E_2 = \liminf_{p\to \infty} \frac{p_+-p}{\log p}
$$

の評価の変遷を紹介。前述のとおり素数定理からは $E_2 \le 1$が簡単に導出でき、非自明な結果をいくつかピックアップすると $E_2$の方は

$$
\begin{aligned}
&E_2 < 1 \quad &&\text{(P. Erdős, 1940)}\\
&E_2< \frac{1}{2} \quad &&\text{(Bombieri, Davenport, 1965)}\\
&E_2=0 \quad &&\text{(Goldston, Pimtz, Yıldırım, 2009)} \\
\end{aligned}
$$

$E_1$の方は

$$
\begin{aligned}
&E_1 < 70000000 \quad &&\text{(Y. Zhang, 2014)}\\
&E_1 \le 600 \quad &&\text{(J. Maynard, 2015)}
\end{aligned}
$$

などがあります。現在の世界記録は $E_2 \le 246$だそうです。本記事で紹介するErdősによる最初の結果は篩法で得られる双子素数の個数に関する結果を用いてThoerem1の証明をもじった初等的なものです。BombieriとDavenportによる1965年の結果ではHardy-Littlewoodの円周法と[Bombieri-Vinogradovの平均素数定理](2020-05-04_error_of_primes_in_arithmetic_progression.md#平均誤差とBombieri-Vinogradovの定理)が基本的なツールです。Goldston, Pintz, Yıldırımによる2009年の結果では円周法を用いず篩法のみで計算しており、著者の頭文字を取ってGPYの篩などと呼ばれています。ZhangやMaynardによる結果はGPYの篩の手法を継承していますが、特にMaynardの結果は有名です。

## Erdősによる(3)の証明

以下、記号等は概ねErdősの原論文に沿って議論します。次が主定理です。

> **Theorem2**
>
> ある $c_1>0$が存在して
>
> $$
> \liminf_{p\to \infty} \frac{p_+-p}{\log p} {<} 1-c_1
> $$
>
> が成立する。

Theorem2の証明に向けて二つ補題を用意します。

> **Lemma3**
>
> ある定数 $c_2>0$が存在して任意の正整数 $a$に対して方程式
>
> $$
> a=p_i-p_j \quad ( p_i,p_j \le n)
> $$
>
> を満たす素数 $p_i,p_j$の数は上から
>
> $$
> < c_2 \prod_{p|a} \left(1+\frac{1}{p}\right) \frac{n}{(\log n)^2}
> $$
>
> と評価できる。

**証明** 求める方程式の解の個数は

$$
\pi_a(n) = \lbrace p\le n-a \; | \; p+a : \text{素数} \rbrace
$$

と書ける。$a$が奇数のときは $p=2$しかあり得ないので所望の評価は自明である。 $a$が偶数のとき[Selbergの篩 - プライムス](2024-01-21_Selberg_sieve.md#双子素数への応用)のTheorem4から

$$
\pi_a(n) \ll \prod_{2{<}p|a} \frac{p-1}{p-2} \frac{n}{(\log n)^2}
$$

が成立する。従って

$$
\prod_{2{<}p|a} \frac{p-1}{p-2} \ll \prod_{2{<}p|a} \left(1+\frac{1}{p}\right)
$$

が得られれば所望の不等式が得られるが、これは

$$
\begin{aligned}
\prod_{2 {<} p|a} \frac{(p-1)p}{(p-2)(p+1)} &= \prod_{2{<}p|a} \left( 1+\frac{2}{(p-2)(p+1)}\right) \ll 1
\end{aligned}
$$

より成立する。(QED)

> **Lemma4**
>
> $0{<}c_3{<}1$とし
>
> $$
> \sum_a' = \sum_{(1-c_3)\log n \le a \le (1+c_3)\log n}
> $$
>
> と書くことにする。このとき $c_3$が十分小さいければ
>
> $$
> \sum_a' \prod_{p|a} \left( 1+\frac{1}{p} \right) {<} \frac{1}{6c_2} \log n
> $$
>
> が十分大きい $n$で成立する。

**証明** $\mu(d)$をMöbius関数として

$$
\begin{aligned}
\sum_a' \prod_{p|a} \left( 1+\frac{1}{p} \right) &=\sum_a' \sum_{d|a} \frac{\mu(d)^2}{d}  \\
&=\sum_{d \le (1+c_3)\log n} \frac{\mu(d)^2}{d} \sum_{d|a}' 1
\end{aligned}
$$

が成立。最後の和は

$$
\sum_{d|a}'1 = \left[ \frac{(1+c_3)\log n- (1-c_3)\log n}{d} \right]  \le \frac{2c_3\log n}{d} +1
$$

なので

$$
\begin{aligned}
&\sum_a' \prod_{p|a} \left( 1+\frac{1}{p} \right) \\
&\le 2c_3(\log n) \sum_{d\le (1+c_3)\log n} \frac{\mu(d)^2}{d^2} +\sum_{d\le(1+ c_3)\log n} \frac{\mu(d)^2}{d} \\
\end{aligned}
$$

一つ目の $d$の和は収束するので収束値を $D$と置く。二つ目の $d$の和は

$$
\le \log (1+c_3)+\log \log n
$$

なので結局

$$
\sum_{a}'\prod_{p|a} \left(1+\frac{1}{p}\right) \le \left(2Dc_3 +\frac{\log (1+c_3)+\log \log n}{\log n}\right) \log n
$$

となる。従って $c_3$を十分小さくとれば所望の不等式が得られる。(QED)

以上で準備完了です。Theorem2を証明します。

**Theorem2の証明** 区間 $(n/2,n$]における素数を小さい順に $p_1,\dots, p_x$と書く。さらに

$$
b_i = p_{i+1}-p_i \quad (i=1,\dots , x-1)
$$

と置く。Theorem1の議論と同様にして任意の $\varepsilon>0$に対して $n$が十分大なら

$$
x >\left(\frac{1}{2}-\varepsilon \right) \frac{n}{\log n}
$$

（式4）

及び

$$
\sum_{i=1}^{x-1} b_i < \frac{n}{2}
$$

（式5）

が成立することがわかる。またLemma3,4を用いれば

$$
(1-c_3)\log n\le b_i \le (1+c_3)\log n
$$

を満たす $b_i$の数は上から

$$
\le  \sum_a' c_2 \prod_{p|a} \left(1+\frac{1}{p} \right) \frac{n}{(\log n)^2} \le \frac{n}{6\log n}
$$

（式6）

と評価できる。今 $b_i$の集合を

$$
\begin{aligned}
&A=\lbrace b_i\; {|} \; b_i \le (1-c_3)\log n \rbrace \\
&B= \lbrace b_i \; {|} \; (1-c_3)\log n \le b_i \le (1+c_3)\log n \rbrace \\
&C= \lbrace b_i \; {|} \; b_i > (1+c_3)\log n \rbrace
\end{aligned}
$$

と三つに互いに素な三つの集合に分ける。もし仮に $A$が空集合なら $|B| + |C| = x-1$なので式(4)と式(6)から

$$
{|}C| = x- |B|- 1> \left(\frac{1}{3}-\varepsilon \right) \frac{n}{\log n} -1
$$

が成立。従って $\varepsilon$を十分小さく取れば

$$
\begin{aligned}
\sum_{i=1}^{x-1}b_i &= \sum_{b_i \in B} b_i + \sum_{b_i \in C} b_i \\
& > (1-c_3)(\log n) |B| + (1+c_3)(\log n) |C|  \\
& = (1-c_3)(\log n) (x-1-|C|) +(1+c_3)(\log n) |C| \\
& = (1-c_3) (x-1) \log n  +2c_3(\log n) |C| \\
& > \left (\frac{1}{2} + \frac{c_3}{6} - (c_3+1)\varepsilon - o(1) \right)n > \frac{n}{2}
\end{aligned}
$$

が十分大きい $n$で成立。これは式(5)に矛盾する。従って $n$が十分大なら $A$は空集合出ない、つまり

$$
b_i = p_{i+1}-p_i < (1-c_3)\log n
$$

を満たす $b_i$が存在する。従って

$$
\liminf_{p\to \infty} \frac{p_+-p}{\log p} < 1-c_3
$$

がわかる。(QED)

## おわりに

もともとはMaynardの結果[^2]を紹介するつもりだったのですが、Maynardの手法はいくらか予備知識を仮定すれば計算自体は簡単な微積分と線形代数のみで扱うことが出来ます。ただブログとして書き起こすには非常に面倒くさい文量です。そもそもMaynardの論文自体はアクセスが容易なので、それならと思い立ち一番最初の結果を紹介することにしました。このあたりの篩法の計算[^3]を追えるならMaynardの論文も大体読めると思うので、興味があったらどうぞ。

[^1]: Erdős. P. 1940 [The difference of consecutive primes.](https://projecteuclid.org/journals/duke-mathematical-journal/volume-6/issue-2/The-difference-of-consecutive-primes/10.1215/S0012-7094-40-00635-4.short) *Duke Math. J.* **6**, 438--441.
[^2]: [Small gaps between primes](https://arxiv.org/abs/1311.4600)
[^3]: [Brunの純正篩](2021-08-29_Brun's_pure_sieve.md) [Selbergの篩](2024-01-21_Selberg_sieve.md)
