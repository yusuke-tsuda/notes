---
title: "自然数の分割とHardy-Littlewoodの円周法①"
date: "08/01/2020 17:41:41"
status: "Publish"
categories:
  - "円周法"
  - "数学解説"
source_basename: "circle-method-1"
---

# 自然数の分割とHardy-Littlewoodの円周法①

解析数論における主要な方法であるHardy-Littlewoodの円周法についてWaring問題を題材にまとめていきます。

- [参考文献](#参考文献)
- [自然数の分割とWaringの問題](#自然数の分割とwaringの問題)
- [Vinogradovの着想](#vinogradovの着想)
- [なぜ"円周法"なのか](#なぜ円周法なのか)
- [Huaの補題](#huaの補題)
- [おわりに](#おわりに)

## 参考文献

**(1)The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)**
円周法の代表的なテキストです。

- [The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)](https://www.amazon.co.jp/dp/0521573475)

**(2)Linnik’s Proof of the Waring–Hilbert Theorem**
後述のHilbertの定理の証明が読めます。
論文URL:[https://lup.lub.lu.se/luur/download?func=downloadFile&recordOId=8874794&fileOId=8874796](https://lup.lub.lu.se/luur/download?func=downloadFile&recordOId=8874794&fileOId=8874796)

**(3)LECTURE NOTES OF WILLIAM CHEN**
William Chen氏によって運営されているブログで公開されているLecture noteです。
URL:[http://www.williamchen-mathematics.info/lnhlmfolder/lnhlm.html](http://www.williamchen-mathematics.info/lnhlmfolder/lnhlm.html)

## 自然数の分割とWaringの問題

Hardy-Littlewoodの円周法は**Waringの問題**や**Goldbach予想**に代表される加法的数論において篩法と並ぶ重要手法です。
この記事では円周法を通して、自然数 $n$を

$$
n=m_1^k+ \cdots +m_s^k
$$

と $s$個の $k$乗数の和に分割する方法について考えていきます。これは上述のWaringの問題と呼ばれる加法的数論の問題と関連しています。

Waringの問題とは古典的には任意の自然数 $k$に対して

全ての自然数が $s$個の自然数の $k$乗数の和で表せる

を満たす $s$は存在するか?という問題です。この問題は**Hilbertにより1909年に解決**されました。

> **Thm1(Hilbert, 1909)**
>
> 任意の自然数 $k$に対してある自然数 $s$が存在して全ての自然数は $s$個の $k$乗数の和で表すことができる。

今回はHardy-Littlewoodの円周法を勉強することがメインなのでこの定理の証明は参考文献(2)などを参照してください。

既に解決済みのWaringの問題ですが、現在では以下のように新たに定式化されて活発に研究されています。

> **Waringの問題(現代版)**
>
> 自然数 $k$に対しThm1で存在が保証されている $s$の最小値を $g(k)$と置く。$g(k)$の値を求めよ。

$g(k)$を求める問題と関連して $G(k)$を

十分大きな全ての自然数が $s$個の $k$乗数の和で書ける

を満たす $s$の最少値と定めます。これら二つの関数 $g(k),G(k)$の値を求めることが現代版のWaringの問題です。そしてこの関数の値を評価するために有効な手法が**Hardy-Littlewoodの円周法**なのです。

この記事では次の定理を目標に勉強していきます。

> **Thm2**
>
> 不等式
>
> $$
> G(k)\le 2^k+1
> $$
>
> が成り立つ。

## Vinogradovの着想

Waringの問題について考えるために関連する関数 $R(n)=R(n;k,s)$を、自然数 $k,s$に対して

$$
R(n)=\sharp \lbrace(m_1,\dots ,m_s)\in \mathbb{N}^s| n=m_1^k+\cdots +m_s^k \rbrace
$$

と定義します。$R(n)$は $n$を $s$個の $k$乗数の和として書く方法の数を表しています。もし仮に $s>2^k$に対して

$$
R(n) \ge 1 \quad (n\to \infty)
$$

を示すことができれば、十分大きな $n$を $s$個の $k$乗数の和で表す方法が1通り以上あることがわかるので目標のThm2が従います。
$R(n)$を調べるためVinogradovは 自然数$k$に対して関数

$$
f(\alpha ):=\sum_{m=1}^N e(\alpha m^k) \quad (\alpha \in \mathrm{R} )
$$

を導入しました。ここで $e(\alpha )=\mathrm{exp}(2\pi i \alpha )$とし $N\in \mathbb{N}$とします。$f(\alpha )$は次のように $R(n)$と関係します。

> **Lem3**
>
> $s\in \mathbb{N}$に対して
>
> $$
> f(\alpha )^s=\sum_{m=1}^{sN^k}R_N(m) e(\alpha m)
> $$
>
> が成り立つ。ここで
>
> $$
> R_N(m)=\sharp \lbrace (m_1,\dots ,m_k) | m =m_1^k+\dots + m_s^k, m_i \le N (\forall i ) \rbrace
> $$
>
> とする。

**証明**  $f(\alpha )^s$を展開すると

$$
f(\alpha )^s = \sum_{m_1=1}^N\cdots \sum_{m_s=1}^Ne\big{(}\alpha(m_1^k+\cdots m_s^k)\big{)}
$$

$m=m_1^k+\dots +m_s^k$と置けば $1\le m \le sN^k$であり、各 $m$が現れる回数は $R_N(m)$回であるから

$$
=\sum_{m=1}^{sN^k}R_N(m)e(\alpha m)
$$

が従う。(QED)

$n\in \mathbb{N}$に対してLem3をモチベーションに $f(\alpha )^s$を $R(n)$に関連付けられないか考えます。まず $N=[n^{1/k} ]$ととることでLem3より

$$
f (\alpha )^s=\sum_{m=1}^{sn}e(\alpha m)
$$

（式1）

と書き直すことができます。このとき $R_N(m)$はその定義より

$$
R_N(m)=R(m) \quad (m \le n)
$$

（式2）

が成り立ちます。さらに簡単な積分計算により整数 $h$に対して

$$
\int_0^1 e(\alpha h)d\alpha =
\begin{cases}
1 \quad &( h=0)\\
0 \quad &( h\neq 0)
\end{cases}
$$

（式3）

がわかります。式(1)式(2)式(3)を合わせて次が得られます。

> **Lem4**
>
> 自然数 $k,s,n$に対して $N=[n^{1/k}]$とし、関数 $f(\alpha ),R(m)$を
>
> $$
> f(\alpha )= \sum_{m=1}^Ne(\alpha m^k)
> $$
>
> $$
> R(m)=\sharp \lbrace(m_1,\dots ,m_s)\in \mathbb{N}^s| m=m_1^k+\cdots +m_s^k \rbrace
> $$
>
> と定義する。このとき
>
> $$
> R(n)=\int_0^1 f(\alpha )^s e(-\alpha n)d\alpha
> $$
>
> （式4）
>
> が成立。

余談ですが式(3)はFourier解析における基本の等式であり式(4)は周期1の関数 $f(\alpha)^s$の第 $n$ Fourier係数になっています。

## なぜ"円周法"なのか

これまでの議論では一切"円"は出てきませんでした。それではなぜ"円周法"と呼ばれるのでしょうか。実は上述のVinogradovのアイデアはHardy-Littlewoodの円周法を元に整理したもので、Hardy-Littlewood(及びRamanujan)によりもともと考えられていたものは関数 $f(\alpha )$の代わりに複素べき級数

$$
F(z)=\sum_{m=1}^{\infty}R(m)z^m \quad (|z|<1)
$$

を考察するというものでした。$B_{\rho}(0)$を半径 $0 < \rho <1$で原点中心の円とすれば留数定理により

$$
R(n)=\int_{B_{\rho} (0)} F(z)z^{-n-1}dz
$$

が成立します。つまり $R(n)$を円周上の積分として表現することができ、これが円周法の名前の由来となりました。現在ではべき級数の $F(z)$の代わりにより扱いやすい $f(\alpha )$が用いられているようです。このような歴史から例えば、区間 (interval)のことを弧(arc)と呼んだりすることがあります。

## Huaの補題

比較的簡単に証明できるHuaの補題を示します。証明のためにWeylの不等式と前進差分を用います。Weylの不等式と前進差分などの指数和に関する事実は
[指数和に関するWeylの不等式](2020-07-21_wyle's_inequality.md)
にて紹介していますのでご参照ください。

> **Lem5(Huaの補題)**
>
> $k$を自然数とし関数 $f(\alpha)$を
>
> $$
> f(\alpha )=\sum_{m=1}^Ne(\alpha m^k)
> $$
>
> と置く。この時 $1\le j \le k$と任意の $\varepsilon >0$に対して
>
> $$
> \int_0^1 |f(\alpha )|^{2^j} d\alpha \ll_k N^{2^j-j+\varepsilon} \quad (N\to \infty )
> $$
>
> （式5）
>
> が成立

**証明** $j$に関する帰納法で証明する。
( $j=1$のとき)  $f(\alpha )$は周期1でありその第$n$ Fourier係数は

$$
c_n=\int_0^1f(\alpha )e(-n\alpha )d\alpha =
\begin{cases}
1 \quad &( n=m^k ,1\le \exists m \le N) \\
0 \quad &(\mathrm{otherwise})
\end{cases}
$$

で与えられる。従って周期1の関数に対するPersevalの等式を用いれば

$$
\int_0^1|f(\alpha )|2d\alpha =\sum_{n}|c_n|^2=N
$$

となり主張が従う。

(帰納法のStep) 今、$1\le j \le k-1$なるある $j$に対して式(5)が成立していると仮定する。以下二つの方法で関数 $|f(\alpha )|^{2^j}$を評価する。

(一つ目の方法) 実関数 $\phi (x)$に対して

$$
T(\phi ; N)=\sum_{m=1}^Ne\big{(}\phi (m)\big{)}
$$

と定める。ここで実数 $\alpha$に対し $\phi (x)=\alpha x^k$と取れば

$$
f(\alpha )=T(\phi , N)
$$

と表現することができる。[指数和に関するWeylの不等式 - プライムス](2020-07-21_wyle's_inequality.md)のProp4で計算したように、$j$個の実数 $h_1,\dots ,h_j$に対する $\phi (x)$の $j$回前進差分は

$$
\Delta_j (\alpha x^k ; h_1,\dots ,h_j )=\alpha h_1\cdots h_j p_j(x; h_1,\dots ,h_j)
$$

と書くことができる。ここで $p_j (x;h_1,\dots ,h_j)$は係数が $h_1,\dots ,h_j$から定まる $x$の 整数係数$k-j$次多項式である。したがって[指数和に関するWeylの不等式 - プライムス](2020-07-21_wyle's_inequality.md)のLem5(Weylの補題)を用いれば、ある区間の族 $I_j=I_j(h_1,\dots ,h_j) \subset [ 1,N ]$が存在して

$$
\begin{aligned}
&{|}f(\alpha )|^{2^j}=|T(\phi ; N)|^{2^j} \\
&\ll N^{2^j-j-1} \sum_{\substack{h_1,\dots ,h_j \\ |h_i|{<}N \; (\forall i) }}\sum_{x \in I_j} e\big{(}\alpha h_1\cdots h_j p_j(x; h_1,\dots ,h_j)\big{)} \\
&= N^{2^j-j-1}\sum_{h\in \mathbb{Z}}\rho (n) e(\alpha h)
\end{aligned}
$$

（式6）

と評価できる。ここで $\rho (h)$は整数 $h$を

$$
h=h_1\cdots h_j p_j (x ; h_1,\dots ,h_j), |h_i | {<}N \; (\forall i) ,x\in I_j
$$

と表現する方法の数を表している。1変数多項式 $p_j$に $x$を代入したとき、同じ値が現れる回数は高々 $O_k(1)$回である。さらに与えられた整数 $h$を $h=h_1\cdots h_{j+1}$と分解したときの各 $h_i$の正負の符号の選び方も高々 $O_k(1)$個である。したがって一般約数関数 $d_{j+1}(h)$に対して成立する評価[^1]

$$
d_{j+1}(h) \ll h^{\varepsilon/2k} \quad (h \in \mathbb{N})
$$

を合わせれば

$$
\rho (0) \ll N^j, \rho (h) \ll h^{\varepsilon/2k} \ll N^{\varepsilon} \; (h\neq 0)
$$

（式7）

と評価できる。ここで最後の不等式は $p_j$が定義から $1\le x,h_i \le N$において一様に $p_j(x;h_1,\dots ,h_j) \ll N^k$と評価できることから上述の和が $h \ll N^{2k}$の上を走ることより従う。

(二つ目の方法) 複素共役を用いて

$$
{|}f(\alpha )|^{2^j}=|f( \alpha)|^{2^{j-1}\cdot 2}=f(\alpha )^{2^{j-1}}f(-\alpha )^{2^{j-1}}
$$

として右辺を展開すると

$$
= \sum_{h}\sigma (h) e(\alpha h)
$$

（式8）

と表せる。ここで $\sigma (h)$は

$$
h=m_1^k+\cdots +m_{2^{j-1}}^k-l_1^k-\cdots -l_{2^{j-1}}^k \quad (1\le m_i,l_i \le N)
$$

と表示する方法の数である。式(8)に $\alpha=0$を代入することで

$$
\sum_{h}\sigma (h) = f(0)^{2^j}=N^{2^j}
$$

（式9）

が得られ、さらに式(3)と帰納法の仮定により

$$
\sigma (0)=\int_0^1|f(\alpha )|^{2^j}d\alpha \ll N^{2^j-j+\varepsilon}
$$

（式10）

が得られる。

(帰納法の結論)式(3)に注意して式(6)及び式(8)を用いれば

$$
\begin{aligned}
\int_0^1|f (\alpha )|^{2^{j+1}}d\alpha&=\int_0^1|f( \alpha )|^{2^j}| \overline{f( \alpha )}|^{2^j}d\alpha \\
&\ll N^{2^j-j-1}\Big{(}\rho (0) \sigma (0) + \sum_{h \neq 0} \rho (h) \sigma (h)\Big{)}
\end{aligned}
$$

と評価できる。これに式(7)式(9)式(10)を代入すれば帰納法の仮定の下で

$$
\ll N^{2^{j+1}-(j+1)+\varepsilon}
$$

が得られる。以上よりLem5の主張が証明された。(QED)

## おわりに

次回「[Major arcとMinor arc](2020-08-04_circle-method-2.md)」につづく

[^1]: 参照:[自然数をいくつかの自然数の積で表す方法の数について - プライムス](2020-04-07_the-number-of-product-expression.md)
