---
title: "H. Mikawa and T. P. Peneva : A variant of the Bombieri-Vinogradov theorem."
date: "05/05/2020 16:44:51"
status: "Draft"
categories:
  - "論文"
source_basename: "A_variant_of_the_Bombieri-Vinogradov_theorem_"
---

# H. Mikawa and T. P. Peneva : A variant of the Bombieri-Vinogradov theorem.

タイトルの論文を読んでいきます。
この論文は篩法に関するもので、**Bombieri-Vinogradovの定理のある変形**が証明されています。

- [背景](#背景)
- [主定理](#主定理)
- [定理1の証明の概略](#定理1の証明の概略)
- [Type1とType2の和と定理2](#type1とtype2の和と定理2)
- [おわりに](#おわりに)
- [参考文献](#参考文献)

## 背景

$\Lambda (n)$をvon Mangoldt関数とし、$(q,a)=1$となる自然数 $q,a$に対し

$$
\begin{aligned}
\psi (x;q,a) =\sum_{\substack{n \le x \\ n \equiv a \pmod{q} }} \Lambda (n)
\end{aligned}
$$

と置きます。さらに関数$E(x;q,a)$を

$$
E(x;q,a)=\psi (x;q,a)-\frac{x}{\varphi (q)}
$$

としこれを算術級数の素数定理の誤差項と呼びます。ここで $\varphi (q)$はEulerのトーシェント関数です。
$E(x;q,a)$に関する結果の一つに**Bombieri-Vinogradovの定理**というものがあります。

> **定理(Bombieri-Vinogradovの定理)**
>
> 任意の $A>0$に対してある定数 $B$が存在して $Q=x^{1/2}(\log x)^{-B}$に対して
>
> $$
> \sum_{q\le Q} \max_{(q,a)=1} |E(x;q,a)| \ll \frac{x}{(\log x)^A}
> $$
>
> が成立する。

Bombieri-Vinogradovの定理や関連の話題について以下の記事で紹介しています。

[算術級数の素数定理についてのはなし](2020-05-04_error_of_primes_in_arithmetic_progression.md)

Bombieri-Vinogradovの定理は非常に重要で、種々の変形や一般化が考えられています。その一つとしてElliottによって示された次の定理があります。

> **定理(Elliott, 2001)**
>
> $f$を $\mathrm{deg} (f) {>} 1$なる整数係数多項式で最高次の係数が正であるものとする。このとき任意の $A>0$と $0\le \theta {<} 1/4$ に対して
>
> $$
> \sum_{0 {<} f(k) \le x^{\theta}} \frac{\varphi (f(k))}{k} \max_{(a,f(k))=1} |E(x; f(k),a)| \ll \frac{x}{(\log x)^A}
> $$
>
> が成り立つ。

最高次の係数 $C$が正の多項式は $f(k) \sim Ck^{\mathrm{deg}(f)}$ぐらいの大きさで増加するので、次数が2以上であれば $\varphi (f(k))/k$は急速に大きくなりそうです。しかし和の条件 $0 < f(k) \le x^{\theta}$により左辺の和はかなり制限された部分を走ることになるでしょう[^1]。それらが作用しあってBombieri-Vinogradovの定理の類似が成り立っているようです。

## 主定理

さてこの論文の主定理を見ていきます。一つ目は上記のElliottの定理を改善したものです。

> **定理1**
>
> $f$を $\mathrm{deg} (f) {>} 1$なる整数係数多項式で最高次の係数が正であるものとする。このとき任意の $A>0$と $0\le \theta {<} 8/19$ に対して
>
> $$
> \sum_{0 {<} f(k) \le x^{\theta}} \frac{\varphi (f(k))}{k} \max_{(a,f(k))=1} |E(x; f(k),a)| \ll \frac{x}{(\log x)^A}
> $$
>
> が成り立つ。

あともう少しで1/2に到達できそうです。
定理1を示すために係数にかかっている $\varphi (f(k))/k$についての情報が必要になります。これについても論文の中で以下の定理が示されています。

> **定理2**
>
> $f$を先の多項式とし $A>0$とする。このとき、$A,f$に依存するある $B>0$が存在して $Q=x(\log x)^{-B}$に対して
>
> $$
> \begin{aligned}
> \sum_{0 {<} f(k) \le Q}\frac{\varphi (f(k))}{k} \sum_{\substack{1 \le a \le f(k) \\ (a,f(k))=1}}(E(x;f(k),a))^2 \ll \frac{x^2}{(\log x)^A}
> \end{aligned}
> $$
>
> が成り立つ。

## 定理1の証明の概略

ここでは定理1の証明の概略について紹介します。
最初のステップでは**Vaughanの公式**と呼ばれる補題を用いて和を分解します。
$\mu (n)$をMöbius関数とし $U,V>0$に対して関数 $\Lambda_i (n) \; (1\le i \le 4)$を

$$
\begin{aligned}
&\Lambda_1 (n)=
\begin{cases}
\Lambda (n) \quad &&(n \le U) \\
0 \quad &&(n {>} U))
\end{cases}\\
&\Lambda_2(n)=\sum_{\substack{jhr=n \\ j \le U \\ h \le V}}\Lambda (j) \mu (h) \\
&\Lambda_3(n)=\sum_{\substack{jh=n \\ h \le V}}(\log j)\mu (h) \\
&\Lambda_4(n)=\sum_{\substack{jh=n \\ j{>}U \\ h >1}}\Lambda (j) \Big{(}\sum_{\substack{d|h \\ d\le V}}\mu (d) \Big{)}
\end{aligned}
$$

と置きます。Vaughanの公式とは次のようなものです。

> **補題(Vaughanの公式)**
>
> $$
> \Lambda (n)=\Lambda_1(n)-\Lambda_2(n)+\Lambda_3(n)-\Lambda_4(n)
> $$

注意として $U=V=:Z$となるときはMöbius関数の基本公式より

$$
\begin{aligned}
\sum_{\substack{d|h \\ d\le Z}}\mu (d) =0 \quad (1 {<} h \le Z)
\end{aligned}
$$

であることより

$$
\begin{aligned}
\Lambda_4(n)=\sum_{\substack{jh=n \\ j,h {>} Z}} \Lambda (j) \Big{(}\sum_{\substack{d|h \\ d\le Z}}\mu (d) \Big{)}
\end{aligned}
$$

とかけます。
さて、Vaughanの公式と三角不等式より

$$
{|}E(x;q,a){|} \le \sum_{i=1}^4|E_i(x;q,a)|+{|}G(x;q){|}
$$

と評価できます。ただしここで

$$
\begin{aligned}
E_i(x;q,a)=\sum_{\substack{n\le x \\ n\equiv a \pmod{q}}}\Lambda_i (n)-\frac{1}{\varphi (q)}\sum_{\substack{n\le x\\ (n,q)=1}}\Lambda_i(n) \\
\end{aligned}
$$

$$
\begin{aligned}
G(x;q)=\frac{1}{\varphi (q)}\sum_{\substack{n\le x\\ (n,q)=1}}\Lambda (n)-\frac{x}{\varphi (q)}
\end{aligned}
$$

と定めます。

> **補題**
>
> $f$を先の多項式とする。$\theta {<}1$なら任意の $A{>}0$と $Q=x^{\theta}$に対して
>
> $$
> \sum_{0 {<} f(k) \le Q}\frac{\varphi (f(k))}{k}{|}G(x;f(k)){|} \ll \frac{x}{(\log x)^A}
> $$
>
> が成り立つ。ただしオーダー定数は $A,f$に依存する。

**証明** 主張の和を変形すると

$$
\begin{aligned}
\sum_{0{<} f(k) \le Q} \frac{1}{k}\Big{|} \sum_{\substack{n\le x \\ (n,f(k))=1}}\Lambda (n) - x\Big{|}
\end{aligned}
$$

（式1）

であるがvon Mangoldt関数の定義より

$$
\begin{aligned}
\sum_{\substack{n\le x \\ (n,f(k))=1}}\Lambda (n)= \psi (x) - \sum_{\substack{p|f(k) \\ p^m\le x}}\log p
\end{aligned}
$$

 とかける。ただし $\psi (x) = \sum_{n\le x}\Lambda (n)$とし、最後の和の $p$は素数、 $m$は自然数を走る。これより式(1)は

$$
\begin{aligned}
&=\sum_{0{<}f(k)\le Q}\frac{1}{k}{|}\psi (x)-x{|}
{+}\sum_{0{<}f(k)\le Q}\frac{1}{k}\sum_{\substack{p{|}f(k) \\ p^m \le x}}\log p
\end{aligned}
$$

（式2）

と分解できる。

(式(2)の一つ目の和の評価) 素数定理より任意の $A>0$に対して

$$
\psi (x)=x+O\Big{(}\frac{x}{(\log x)^{A+1}}\Big{)}
$$

であり

$$
\sum_{0{<}f(k) \le Q} \frac{1}{k}\ll  \sum_{0{<}k \le Q} \frac{1}{k}\ll \log Q \ll \log x
$$

であるから式(2)の一つ目の和は $x/ (\log x)^A$で抑えられる。

(式(2)の二つ目の和の評価) $n$の相異なる素因数の個数を $\omega (n)$と表す。すると式(2)の二つ目の和の $p,m$に渡る和の部分は $\log p$が出現する回数を考えれば

$$
\begin{aligned}
\sum_{\substack{p|f(k) \\ m \le (\log x)/(\log p) }} \log p \ll \omega (f(k))\log x
\end{aligned}
$$

と評価できる。したがって式(2)の二つ目の和は

$$
\ll (\log x)\sum_{0 {<} f(k) \le Q }\frac{\omega (f(k))}{k} \le (\log x)\sum_{0 {<} k \le Q} \omega (k)
$$

となる。ここで $\sum_{0{<}k \le Q}\omega (k) \ll Q \log \log Q$であることより[^2](2)の二つ目の和は $x/(\log x)^A$で抑えられる。

以上より補題を示せた。(QED)

この補題により定理1を示すためには

$$
G_i(x) = \sum_{0 {<} f(k) \le Q} \frac{\varphi (f(k))}{k}\max_{(a,f(k))=1}{|}E_i(x;q,a){|} \ll \frac{x}{(\log x)^A}
$$

を示せば十分であることがわかります。

## Type1とType2の和と定理2

ここからの流れをさらっと見ていきます。
$G_1\sim G_3$をType 1の和、$G_4$をType2の和と呼びます。
Type2の和に関してはTheorem2を認めればほしい評価が示されます。
Type1の和は$G_1,G_3$に関しては初等的に評価できますが $G_2$を評価するためには次の定理が必要になります。

> **定理(Iwaniec, 1982)**
>
> 任意の $\varepsilon >0$に対して
>
> $$
> \pi (x;q,a) \ll \frac{(2+\varepsilon )x}{\varphi (q) \log D}
> $$
>
> が $x\to \infty, q\le x^{9/20-\varepsilon}$で成り立つ。ただし $D=xq^{-3/8}$とする。

これはBrun-Titchmarshの定理の改善にあたります。

定理2はSiegel-Walfiszの定理を介して円周法を用いて証明されています。

## おわりに

大体一週間くらいでこの論文を読んできました。なんとなく証明の道筋や方法が見えてきました。いくつか重要そうな手法が並んでいますね。いずれこの論文の詳細を読むかもしれないし読まないかもしれませんが勉強や研究の道しるべになるといいなぁと思います。Bombieri-Vinogradovの定理の種々の変形はよく考えられているので関連している定理を見て行きたいと思います。円周法勉強しなければです。

## 参考文献

**(1) Multiplicative Number Theory (Graduate Texts in Mathematics 74)**

- [Multiplicative Number Theory (Graduate Texts in Mathematics 74)](https://www.amazon.co.jp/dp/0387950974)

この本でVaughanの公式の証明やオリジナルのBombieri-Vinogradovの定理の証明を読むことができます。解析数論の入門本として定評のある本です。

**(2) The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)**

- [The Hardy-Littlewood Method (Cambridge Tracts in Mathematics)](https://www.amazon.co.jp/dp/0521573475)

HardyとLittlewoodによる円周法(Circle method)を学ぶのに適した本です。もし円周法を集中して学びたいと思ったらこの本に目を通してみるといいかもしれません。

**(3) Primes in short arithmetic progressions with rapidly increasing differences**
論文URL [https://www.ams.org/journals/tran/2001-353-07/home.html](https://www.ams.org/journals/tran/2001-353-07/home.html)
上述のElliottによる定理の論文です。

**(4) On the Brun-Titchmarsh theorem**
論文URL [https://projecteuclid.org/euclid.jmsj/1239801818](https://projecteuclid.org/euclid.jmsj/1239801818)
上述のIwaniecによる定理の論文です。
**(5) A variant of the Bombieri-Vinogradov theorem**
論文URL [http://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/1511.html](http://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/1511.html)
タイトルの論文です。

[^1]: 原論文では「法は疎な集合の上を走る」と表現されています。
[^2]: [Prime omega function - Wikipedia](https://en.wikipedia.org/wiki/Prime_omega_function)参照。いつかこれの証明します。
