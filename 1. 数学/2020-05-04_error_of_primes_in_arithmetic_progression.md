---
title: "等差数列中の素数の個数について"
date: "05/04/2020 18:50:21"
status: "Publish"
categories:
  - "数学小話"
  - "素数"
  - "篩法"
  - "解析的整数論"
source_basename: "error_of_primes_in_arithmetic_progression"
---

# 等差数列中の素数の個数について

素数分布論において重要な結果である**算術級数の素数定理**について調べていきます。算術級数の素数定理自体はすでに証明されているのですが、等差数列中の素数分布についてより深く調べていくと双子素数予想などとも関係が深いことがわかります。今回は等差数列中の素数の個数に関する話題を証明なしで紹介します。

- [参考文献](#参考文献)
- [算術級数の素数定理とその誤差項](#算術級数の素数定理とその誤差項)
- [Siegel-Walfiszの定理とGRH](#siegel-walfiszの定理とgrh)
- [Brun-Titchmarshの定理](#brun-titchmarshの定理)
- [平均誤差とBombieri-Vinogradovの定理](#平均誤差とbombieri-vinogradovの定理)
- [Montgomeryの予想](#montgomeryの予想)
- [おわりに](#おわりに)

## 参考文献

**(1) Multiplicative Number Theory (Graduate Texts in Mathematics 74)**

- [Multiplicative Number Theory (Graduate Texts in Mathematics 74)](https://www.amazon.co.jp/dp/0387950974)

**(2) 解析的整数論〈1〉素数分布論 (朝倉数学大系)**

- [解析的整数論〈1〉素数分布論 (朝倉数学大系)](https://www.amazon.co.jp/dp/425411821X)

**(3) [Levels of distribution and the affine sieve](https://arxiv.org/abs/1406.1375)**
等差数列中の素数に関するSurvey論文

## 算術級数の素数定理とその誤差項

等差数列中の素数に関する基本事項を紹介します。
$(q,a)=1$なる自然数 $q,a$に対して

$$
\begin{aligned}
\pi (x;q,a) := \sum_{\substack{p\le x \\ p \equiv a \pmod{q}}}1
\end{aligned}
$$

と定めます。ただし右辺の和は素数 $p$に渡って走ります。
$\varphi (n)$でEulerのトーシェント関数、$\mathrm{Li}(x)$を

$$
\mathrm{Li} (x)=\int_2^{x}\frac{dt}{\log t}
$$

と置きます。**算術級数の素数定理**とは次のような素数定理の類似です。

> **定理(算術級数の素数定理)**
>
> 任意の $q,a$に対し $(q,a)=1$ならば
>
> $$
> \pi (x;q,a)=\frac{\mathrm{Li} (x)}{\varphi (x)} (1+o(1)) \quad (x\to \infty )
> $$
>
> が成り立つ。

算術級数の素数定理の誤差項 $E(x;q,a)$を

$$
E(x;q,a):= \pi (x;q,a)-\frac{\mathrm{Li}(x)}{\varphi (q)}
$$

と置きます。上述の定理は $(q,a)=1$に対し

$$
E(x;q,a )=o(\mathrm{Li(x)}) \quad (x\to \infty)
$$

となることと書き直せます。
この関数 **$E(x;q,a)$のより鋭い評価をあたえよう**というのは素数分布論の主題のひとつであって、実際に上述の評価よりもっと鋭い評価が得られています。

> **定理(Poussinの誤差項)**
>
> $(q,a)=1$に対して
>
> $$
> E(x;q,a) \ll x \; \mathrm{exp} (-c_q \sqrt{\log x})
> $$
>
> が成り立つ。ここで $c_q$は $q$に依存する定数。

さて、ここまでは素数定理と大体同じように話がすすむのですが**法 $q$に関する誤差項の一様な評価を求める**なら難易度がグッと上がります。
$\pi (x;q,a)$を調べて分かったことを何か他のことに応用するとき、**いくつかの法 $q$に対する $\pi (x;q,a)$及び $E(x;q,a)$を一度に扱わなければならない**ことがあります。そのような状況で法 $q$に関して一様な評価が得られているととても便利です。

## Siegel-Walfiszの定理とGRH

$E(x;q,a)$の一様な評価について、$q$が $x$と比較してある程度小さいときには次のような定理が知られています。

> **定理(Siegel-Walfiszの定理)**
>
> 任意の $A>0$に対してある定数 $c_A$が存在して
>
> $$
> E(x;q,a) \ll x\; \mathrm{exp}(-c_A \sqrt{\log x})
> $$
>
> が $q \le (\log x )^{A}$, $(q,a)=1$で一様に成り立つ。

$e^x$のテイラー展開から簡単に任意の $B>0$に対して

$$
\mathrm{exp}(c_A \sqrt{\log x}) \gg_A (\log x)^{A+B} \ge q (\log x)^B
$$

がわかるのでSiegel-Walfiszの定理から任意の $A,B>0$に対し

$$
E(x;q,a) \ll_A \frac{x}{q(\log x)^B}
$$

が同じ範囲で成立することが言えます。この形で出てくることも多いです。ただ扱える**$q$が $x$と比較してかなり小さい**ので少々応用が限られるようです。

算術級数の素数定理を証明するためによく知られている方法が**DirichletのL関数**を用いた方法です。特にL関数の零点分布が非常に重要でSiegel-Walfiszの定理もL関数の零点分布に関するある定理から従います。
L関数の零点分布に対しては大きな未解決予想「**一般化されたリーマン予想(GRH)**」があります。これはすべてのDirichlet L関数の非自明零点は実部が1/2だろうという予想ですが、この予想から $E(x;q,a)$に関して次が言えます。

> **定理(GRH下の誤差項の評価)**
>
> GRHを仮定すると
>
> $$
> E(x;q,a) \ll x^{1/2}(\log x)^2
> $$
>
> が $q{<}x$, $(q,a)=1$で一様に成立。

ただしGRH下での上の評価は $q$が $\varphi (q) \gg x^{1/2} (\log x)^3$を満たすくらい大きければ、$\mathrm{Li}(x) \ll x/ \log x$と合わせて自明に成り立つことがわかります。したがってGRH下での上記の評価は $q\ll x^{1/2}$くらいのときに強い評価を与えています。

## Brun-Titchmarshの定理

上述の結果はかなり精密な漸近公式について調べていました。Siegel-Walfitzの定理から少し計算をすると $q \le (\log x)^A$なら漸近公式

$$
\pi (x;q,a)=\frac{x}{\varphi (q)\log x}(1+o(1))
$$

が成立すると言い換えることができます。これはとても精密な $\pi (x;q,a)$の評価ですが $q$の範囲はそれほど広くありません。そこで評価を荒くして $\pi (x;q,a)$の上界だけに的を絞ることで $q$の範囲をもっと広くとることを考えてみると次が成立します。

> **定理(Brun-Titchmarshの定理)**
>
> $q{<}x, (a,q)=1$のとき
>
> $$
> \pi (x;q,a) \le \frac{2x}{\varphi (q)\log (x/q)}
> $$
>
> が成立。

もちろん $q$を固定した場合は算術級数の素数定理の方が良い評価をあたえますが、Brun-Titchmarshの定理は多くの法 $q$を一度に扱えることが特徴です。

## 平均誤差とBombieri-Vinogradovの定理

GRHがかなり鋭い評価を与えるとは言ったものの、GRHを証明することはまだまだ難しいところ。こういうとき平均値を考えることで応用上は十分な結果を導くことができることがあります。
平均と言ってもいろいろありますが、ここでは単純に**誤差項の和に関する性質**を考えたいと思います。$Q>0$は後で定めるとして誤差項の和

$$
\sum_{q\le Q} \max_{(q,a)=1} |E(x;q,a)|
$$

を考えます。GRHを仮定すると先の定理から任意の $A>1$に対して $Q=x^{1/2}(\log x)^{-A-2}$と置けば容易に

$$
\sum_{q\le Q} \max_{(q,a)=1} |E(x;q,a)| \ll \frac{x}{(\log x)^A}
$$

が言えます。じゃあとりあえずGRHを仮定しないでこれが証明できればすごいうれしいのですが、なんと**GRH下とほとんど同じ評価が無条件で証明されています。**

> **定理(Bombieri-Vinogradovの定理)**
>
> 任意の $A>0$に対してある定数 $B$が存在して $Q=x^{1/2}(\log x)^{-B}$に対して
>
> $$
> \sum_{q\le Q} \max_{(q,a)=1} |E(x;q,a)| \ll \frac{x}{(\log x)^A}
> $$
>
> が成立する。

これは本当に驚くべき結果で、**応用上GRHを回避することができる可能性を示唆**しています。たとえばJames Maynard(2015)によって証明された

$$
\liminf_{n\to \infty} (p_{n+1}-p_n) \le 600
$$

という結果はBombieri-Vinogradovの定理から証明されました。ただし $p_n$は昇順に並べたときの $n$番目の素数を表しています。

GRHは個別の $q,a$に対する $E(x;q,a)$の評価の一つの目標地点と言えますが、平均誤差に関してはGRHを超えた目標が与えられています。
$\theta >0$に対して素数が分布レベル $Q$を持つとは、任意の $A >0$に対し

$$
\sum_{q\le Q} \max_{(q,a)=1} |E(x;q,a)| \ll \frac{x}{(\log x)^A}
$$

が成立することを言います。たとえばBombieri-Vinogradovの定理から任意の $\varepsilon >0$に対して素数が分布レベル $Q=x^{1/2-\varepsilon}$を持っているといえます。GRHを仮定しても上述の通りこの分布レベルを超えません。分布レベルに関して次が予想されています。

> **未解決問題(Elliott-Halberstam予想)**
>
> 任意の $\varepsilon>0$に対して素数は分布レベル $Q=x^{1-\varepsilon}$を持つ。

実は素数の分布レベルは $Q=x(\log x)^{-B}$($B>0$は任意の数)にはなりえないことが証明されています[^1]。したがって**Elliott-Halberstam予想は誤差の平均値に関する究極の予想**であるといえます。

## Montgomeryの予想

最後にMontgomeryの予想を紹介します。

> **未解決問題(Montgomery予想)**
>
> 任意の $\varepsilon >0$に対して
>
> $$
> \pi (x;q,a)=\frac{\mathrm{Li}(x)}{\varphi (q)}+O\Big{(}\frac{x^{1/2+\varepsilon}}{q^{1/2}}\Big{)}
> $$
>
> が成立。

Montgomery予想を仮定すればElliott-Halberstam予想は容易に導くことができますが、ここまでくるともはや夢のまた夢って感じでしょうか。

## おわりに

算術級数の素数定理に関連する話題は現在も活発に研究されています。どれも非常に重要な定理で、様々なところで応用されているのでぜひ勉強してみてください。いずれ各定理の証明を記事にしたいと思います。

[^1]: 参照 : [Limitations to the equi-distribution of primes I](https://www.jstor.org/stable/1971450?origin=crossref&seq=1#metadata_info_tab_contents)
