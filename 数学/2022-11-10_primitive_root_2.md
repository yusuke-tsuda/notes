---
title: "原始根② 指数計算"
date: "11/10/2022 12:00:00"
status: "Publish"
categories:
  - "数学解説"
  - "整数論"
  - "素数"
source_basename: "primitive_root_2"
---

# 原始根② 指数計算

前回の原始根における記事で素数 $p$を法とする原始根の存在を示しました。
[原始根① 素数の場合とArtin予想](2022-02-14_primitive_root.md)
今回は原始根を用いて乗法群における対数の類似である**指数**を導入し、その性質について紹介します。

- [参考文献](#参考文献)
- [indexの定義](#indexの定義)
- [指数とべき乗剰余](#指数とべき乗剰余)
- [指数と位数の関係](#指数と位数の関係)
- [おわりに](#おわりに)

## 参考文献

**(1)Elements of number theory**

- [Elements of Number Theory (Dover Books on Mathematics)](https://www.amazon.co.jp/dp/0486781658)

**(2)整数論入門**

- [復刊 整数論入門](https://www.amazon.co.jp/dp/4320019172)

## indexの定義

まず原始根について簡単に復習します。
整数 $m$と $(a,m)=1$を満たす整数に対して

$$
a^r\equiv 1 \; (\text{mod} \; m)
$$

を満たす最小の正整数 $r$を**$a$のmod $m$における位数**と呼び $\text{ord}_m(a)$と書きます。
さらに $\text{ord}_m(a)=\phi(m)$を満たす $a$を**mod $m$の原始根**と呼びます。
一般にmod $m$の原始根が存在するかどうかは分かりませんが、冒頭で紹介したように前回の記事で**素数 $p$を法とする原始根の存在**を証明しました[^1]。

以下、素数 $p$をひとつ固定します。

> **Definition1(指数)**
>
> $g$をmod $p$の原始根とし、$a$を $(a,p)=1$を満たす整数とする。このとき
>
> $$
> g^r \equiv a \; (\text{mod} \; p)
> $$
>
> を満たす最小の非負整数 $r$を $g$を底とする $a$の指数と呼び $\text{ind}_g(a)$と書く。

[前回の記事](2022-02-14_primitive_root.md)のlemma 3から $p \nmid a,b$の時

$$
a\equiv b \; (\text{mod} \; p) \; \Leftrightarrow \; \text{ind}_g(a)=\text{ind}_g(b)
$$

（式1）

が容易に分かります。

以下、mod $p$の原始根 $g$を一つ固定して議論します[^2]。また $\text{ind}_g(a)$を略記して $\text{ind}(a)$と書くことにします。指数は対数と似た次のような性質を持ちます。

> **Proposition 2**
>
> $p\nmid a,b$のとき
>
> $$
> \text{ind}(ab) \equiv \text{ind}(a)+\text{ind}(b) \; (\text{mod}\; p-1)
> $$
>
> が成立する。

**証明** [前回の記事](2022-02-14_primitive_root.md)のLemma 3及び

$$
g^{\text{ind}(ab)} \equiv ab \equiv g^{\text{ind}(a)} g^{\text{ind}(b)} \; (\text{mod} \; p)
$$

より従う。(QED)

掛け算を行う際に対数表を用いて計算する方法は有名ですが、Proposition 2から**指数表を用意することで対数と同様に掛け算を足し算に変換できる**ことが分かります。

例として $p=37$の指数表を見ていきます。
$g=2$としたときの指数表は次のようになります。

![p=37, g=2のときの指数表](https://cdn-ak.f.st-hatena.com/images/fotolife/M/MathNote/20221110/20221110084116.jpg)

この表は

- 各行の見出しが指数の10の位
- 各列の見出しが指数の1の位
- 行列の成分が2^(10×行の見出し+列の見出し)をmod $37$で見たときの値

というように対応しています。この表は指数と整数の相互参照が出来るようになっています。読み方の具体例を挙げます。

(例1) 26の指数 $\text{ind}(26)$を知りたい場合、まず表の成分から26を見つける。26は2行目の3列にあるので見出しを見ることで $\text{ind}(26)=12$がわかる。

(例2) 逆に指数が19になる整数を見つけたい場合、表の2行10列目の成分である35が指数19を持つ。つまり $\text{ind}(35)=19$となる。

(例3) 26×35をmod $37$で計算したい。指数表からそれぞれの指数が12, 19であることがわかるのでProposition 2から

$$
\text{ind}(26\times 35)\equiv 12+19 =31 \; (\text{mod}\; 36)
$$

となる。指数が31となる数は指数表から22であることがわかるので式(1)から

$$
26\times 35 \equiv 22 \; (\text{mod}\; 37)
$$

が得られる。

## 指数とべき乗剰余

次に指数を用いて合同方程式

$$
x^n \equiv a \; ( \text{mod} \; p)
$$

（式2）

について考えます。$p\nmid a$で式(2)が解をもつとき**$a$は $n$乗剰余**であると言います。たとえば平方剰余については[Gaussによる有名な定理](https://ja.wikipedia.org/wiki/%E5%B9%B3%E6%96%B9%E5%89%B0%E4%BD%99%E3%81%AE%E7%9B%B8%E4%BA%92%E6%B3%95%E5%89%87)がありますが、一般の剰余に対して指数を用いて次のことが言えます。

> **Proposition 3**
>
> $d=(n,p-1)$と置く。$p\nmid a$のとき次の三つは同値
>
>

1.式(2)が解を持つ
2. $d|\text{ind}(a)$
3. $a^{(p-1)/d} \equiv 1 \; (\text{mod}\; p)$ [^3]

**証明** ($1 \Leftrightarrow 2$)式(1)とProposition 2から、式(2)が解を持つことは

$$
n \; \text{ind} (x) \equiv \text{ind}(a) \; (\text{mod} \; p-1)
$$

が解を持つことと同値。この一次合同方程式が解を持つことは $d|\text{ind}(a)$となることと同値。
($2 \Leftrightarrow 3$)式(1)を用いて

$$
\begin{aligned}
&\text{ind}(a) \equiv 0 \; (\text{mod}\; d) \\
\Leftrightarrow \quad &\frac{p-1}{d} \text{ind}(a) \equiv 0 \; (\text{mod}\; \frac{p-1}{d}d = p-1) \\
\Leftrightarrow \quad &a^{(p-1)/d} \equiv 1 \; (\text{mod} \; p)
\end{aligned}
$$

となる。(QED)

Proposition 3から指数表があれば具体的な整数 $a,n$に対して式(2)が解を持つかどうか簡単に判定することが出来ます。

$p=37,g=2$の場合の指数表を再掲して具体例を見てみます。

![p=37, g=2の指数表](https://cdn-ak.f.st-hatena.com/images/fotolife/M/MathNote/20221110/20221110084116.jpg)

(例1) $x^{14}\equiv 26 \; (\text{mod}\; 37)$が解を持つかどうか考える。このとき $d=(14,36)=2$であり、指数表から $\text{ind}(26)=12$なので $d|\text{ind}(26)$が成立。Proposition 3からこの方程式は解を持つことがわかる。

(例2) $x^{14} \equiv 15 \; (\text{mod} \; 37)$は解を持たない。なぜなら 指数表から$\text{ind}(15)=13$であり $d\nmid \text{ind}(15)$となるため。

## 指数と位数の関係

指数について色々と紹介してきましたが、最後に指数と位数の関係について述べて終わりにしたいと思います。

> **Proposition 4**
>
> $\delta|p-1$とする。このとき $p\nmid a$に対して$a$の位数が $\delta$になることと
>
> $$
> (\text{ind}(a),p-1)=\frac{p-1}{\delta}
> $$
>
> が成立することは同値。

**証明**  $\text{ord}_p(a)=\delta$とする。定義から

$$
a^{\delta} \equiv 1 \; (\text{mod}\; p)
$$

が成立。 従ってProp 3から $(p-1)/\delta$は $\text{ind}(a)$の約数であることがわかる。さらに $\text{ord}_p(a)$の最小性から、$p-1$と $\text{ind}(a)$の公約数のうち $(p-1)/\delta$が最大のものとなる。従って

$$
(\text{ind}(a),p-1)=\frac{p-1}{\delta}
$$

が成立する。逆に等式が成立しているなら $\delta$は

$$
\frac{p-1}{c} |\text{ind}(a)
$$

を満たす $c|p-1$のうち最小の数である。このときProp 3から

$$
a^c \equiv 1 \; ( \text{mod} \; p)
$$

となるが、$\delta$の最小性から $\text{ord}_p(a)=\delta$がわかる。(QED)

この命題をもちいて**原始根の数を計算**することが出来ます。

> **Corollary 5**
>
> $\delta| p-1$とする。このとき $\text{mod}\; p$の元で位数 $\delta$のものはちょうど $\phi(\delta)$個存在する。特にmod $p$の原始根はちょうど $\phi(p-1)$個存在する。

**証明** Proposition 4から

$$
( r,p-1)=\frac{p-1}{\delta}
$$

を満たす $r=1,\dots , p-1$を数え上げればよい。そのような $r$は $(p-1)/\delta$の倍数なので

$$
\frac{p-1}{\delta}, \; 2\; \frac{p-1}{\delta}, \dots , \; \delta \; \frac{p-1}{\delta}
$$

のうち

$$
r=c \; \frac{p-1}{\delta} \quad ((c,\delta)=1)
$$

と書ける数で全てである。従って位数 $\delta$の元はちょうど $\phi(\delta)$個ある。

## おわりに

原始根を用いた指数計算について紹介しました。次回は原始根の大きさの問題について紹介します。

[^1]: 実際、原始根は法が $2,4,p^k,2p^k$の時に限り存在することが証明できる。ここでは議論しないが素数法の時以外でも原始根が存在するときにここで述べられていることと同様の性質が成立する。
[^2]: ここで述べられる事実はすべて原始根の取り方に依らない。
[^3]: [Eulerの規準](https://ja.wikipedia.org/wiki/%E3%82%AA%E3%82%A4%E3%83%A9%E3%83%BC%E3%81%AE%E8%A6%8F%E6%BA%96)の一般化
