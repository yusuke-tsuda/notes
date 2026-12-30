---
title: "Maynardの双子素数に関する論文　§1~§3"
date: "04/03/2020 19:38:27"
status: "Draft"
source_basename: "2020/04/05/Maynardの双子素数に関する論文_§1~§3"
---

# Maynardの双子素数に関する論文　§1~§3

2015年にイギリスの数学者James Maynardによる論文

「***Small gaps between primes***」[^1]

が数学の論文誌「Annals of Mathematics」[^2]に掲載されました。
この論文の中でMaynardは初等的な方法で

$$
\liminf_{n\to \infty}(p_{n+1}-p_n) \le 600
$$

を示し、数学会に大きな衝撃を与えました。ただし $p_n$は小さい方から $n$番目の素数を表します。
この論文の証明付きの解説を複数記事にわたって行います。この記事では双子素数予想に関する簡単な解説とイントロ部分の§1〜§3をまとめました。

- [約束事](#約束事)
- [双子素数予想と歴史](#双子素数予想と歴史)
- [k-tuple予想について](#k-tuple予想について)
- [Elliott-Halberstam予想について](#elliott-halberstam予想について)
- [Main theoremsを見る](#main-theoremsを見る)
- [Goldston、Pints、Yildirimの篩](#goldstonpintsyildirimの篩)
- [参考文献](#参考文献)

## 約束事

この記事及び続きのMaynard論文解説記事において

- 論文に出てくる定義や定理などは論文と同じ番号をつける
- 論文では省略されている定義や命題に関しては番号づけはしない

ということにします。

## 双子素数予想と歴史

歴史上もっともはやく双子素数予想に関して結果を与えたのViggo Brunという数学者です。Brunは1919年に現在Brunの篩と呼ばれる方法を用いて

$$
\begin{aligned}
\sum_{\substack{p:\mathrm{素数} \\ p+2:\mathrm{素数}}}\Big{(}\frac{1}{p}+\frac{1}{p+2}\Big{)}<\infty
\end{aligned}
$$

を証明することに成功しました。その業績からBrunは篩法の創設者として知られ、数多くの数学者によって篩法の研究が進められてきました。そして2013年、とうとう中国の数学者Zhang Yitangにより

$$
\liminf_{n\to \infty}(p_{n+1}-p_n) \le 70000000
$$

が示されました。この結果は隣り合う素数のSmall gapの有界性が初めて示されたものであり素数分布論における大きなブレイクスルーとなりました。その後も多くの数学者により上記の70000000の値が改善されていきました。改善の道のりにおいてさらなる技術革新を起こしたのがJames Maynardです。彼はZhang Yitangとは全く違う初等的な方法により双子素数予想、もしくは一般に $k$-tuple予想と呼ばれる問題にさらなるブレイクスルーを起こし、上述のようにSmall gapを600まで落とすことに成功したのです。[^3]

ちなみにMaynardの論文の中で、Terence TaoもMaynardと同様の手法により似た結果を導いたとプライベートコミュニケーションで話したとの記述があります。そのことからこの論文の中で用いられた手法はMaynard-Taoの篩と呼ばれることもあります。めっちゃかっこいいですね…。

## k-tuple予想について

$k$-tuple予想とは双子素数予想の一般化にあたる予想です。
ここで双子素数予想とは、$n$と $n+2$がどちらも素数になるような自然数 $n$が無限に存在するという予想です。双子素数予想は、

$$
\liminf_{n\to \infty}(p_{n+1}-p_n)=2
$$

が成り立つということと明らかに同値です。ただし $p_n$は小さい方から数えて $n$番目の素数を表します。
以下、$k$を自然数とし、$H=\lbrace h_1,\dots ,h_k\rbrace$を相異なる $k$個の非負整数の集合とします。$H$と素数 $p$に対して

$$
\nu_H(p) := \sharp \lbrace h+p\mathbb{Z} | h \in H\rbrace
$$

と定めます。ここで $h+p\mathbb{Z}$は $p$を法とした $h$の剰余類です。ちょっとわかりづらいので１つ計算例を挙げておきます。

**例** たとえば $H=\lbrace 1,2,4,7,9\rbrace$, $p=5$として $\nu_H(p)$を計算してみます。剰余類の個数だけ数えるので、$2\equiv 7 \pmod{5},\; 4 \equiv 9 \pmod{5}$より $\nu_H(p)=3$となります。

> **定義(許容集合)**
>
> $H=\lbrace h_1,\dots ,h_k\rbrace$ を相異なる非負整数の集合とする。このとき$H$がadmissible(許容可能)であるとは、任意の素数 $p$に対し
>
> $$
> \nu_H(p) \le p-1
> $$
>
> を満たすことを言う。

双子素数予想の一般化は次のように与えられます。

> **$k$-tuple予想**
>
> $H=\lbrace h_1, \dots ,h_k\rbrace$をadmissibleとする。このとき $n+h_1, \dots , n+h_k$が全て素数となるような自然数 $n$が無限に存在する。

$k$-tuple予想が成立するなら、あきらかに

$$
\liminf_{n\to \infty}(p_{n+k}-p_n) \le \max_{1\le i,j \le k} (h_i-h_j)
$$

が成り立ちます。
また、上の予想で $H=\lbrace0,2\rbrace$ととった場合が双子素数予想にあたります。

条件として与えたadmissibleは次の意味で $k$-tuple予想を考えるのに本質的に必要な仮定です。

> **命題**
>
> $H=\lbrace h_1, \dots ,h_k\rbrace$がadmissibleでないなら $k$-tuple予想は成り立たない。

**証明** admissibleの定義よりある素数 $p$が存在して $\nu_H(p)=p$が成り立つ。このとき任意の自然数 $n$に対し$n$分だけシフトした集合 $H_n =\lbrace n+h_1, \dots , n+h_k\rbrace$を考えると、ある $1\le i \le k$に対して $n+h_i \equiv 0 \pmod{p}$が成立することがわかる。したがって任意の自然数 $n$に対して $n+h_1, \dots ,n+h_k$のうちの少なくとも１つは素数 $p$で割り切れることがわかる。$n$が十分大きければ $n+h_i > p$が任意の $1 \le i \le k$で成立するので必ず $p$を真の約数としてもつ $H_n$の元が存在する。したがってこの場合 $k$-tuple予想は成立しない。(QED)

無限個の素数を許容するという意味でadmissibleと名付けたのだと思います。

## Elliott-Halberstam予想について

Elliott-Halberstam予想とは算術級数中の素数の分布に関する問題です。$\pi (x)$で $x$以下の素数の個数、$\pi (x;q,a)$で $x$以下の素数のうち $p\equiv a\pmod{q}$となるような素数の個数を表すとすると、素数定理及び算術級数の素数定理より $(q,a)=1$なら

$$
\pi (x;q,a) \sim  \frac{\mathrm{Li}(x)}{\varphi (q)} \sim \frac{\pi (x)}{\varphi (q)}
$$

（式1）

となります。ただし $\varphi (q)$はオイラーのトーシェント関数で

$$
\mathrm{Li}(x)=\int_2^x\frac{dt}{\log t}
$$

です。さらにde la Vallée Poussinによって、ある $q$に依存する定数 $C_q$が存在して $(q,a)=1$なる $a$に対して

$$
\pi (x;q,a)=\frac{\mathrm{Li}(x)}{\varphi (q)}+O(xe^{-C_q\sqrt{\log x}})
$$

（式2）

が成り立つことが示されています。この二つの式よりわかることがあって

1. $q$を法とした素数の分布は剰余類 $a$に依らずだいたい一様に分布している。
2. $\pi (x;q,a)$の漸近公式は $q$に依存して与えられる。

まず一つ目ですが、$q$と互いに素な1から $q$までの数は全部で $\varphi (q)$個あるので、仮に各剰余類の中の素数がちゃんと一様に存在するなら

$$
\pi (x; q,a)=\frac{\pi (x)}{\varphi (q)}
$$

（式?）

が全ての $(q,a)=1$に対して期待されます。しかし式(1)は漸近公式であるため必ず誤差が出てきます。そこで

$$
\max_{(q,a)=1} \Big{|}\pi (x;q,a)-\frac{\pi (x)}{\varphi (q)}\Big{|}
$$

という量はどのくらいなのだろうかという疑問が湧きます。
次に二つ目について、主に篩法に関する議論の中で一度にたくさんの法 $q$に関して $\pi (x;q,a)$を扱わなければならない状況が現れることがあります。そんなとき $\pi (x;q,a)$の評価が $q$に依存すると非常に困ることが起きます。しかしPoussinの評価(2)は残念ながら法 $q$に依存しています。そこで法 $q$に依らない評価が得られるかが問題になるのです。
上記の二つの疑問に対して得られている重要な結果がBombieri-Vinogradovの定理です。これは素数分布論で有名な定理でありMaynardの論文の中で非常に重要な役目を果たします。まず素数の分布レベルというものを定義しておきます。

> **定義(素数の分布レベル)**
>
> $0<\theta <1$に対し素数が分布レベル $\theta$を持つとは、任意の $A>0$に対して
>
> $$
> \sum_{q\le x^{\theta}} \max_{(a,q)=1} \Big{|} \pi (x;q,a)-\frac{\pi (x)}{\varphi (q)}\Big{|} \ll_A \frac{x}{(\log x)^A}
> $$
>
> が成立することを言う。

次がBombieri-Vinogradovの定理です。

> **定理(Bombieri-Vinogradovの定理)**
>
> 任意の $0<\theta <1/2$に対して素数は分布レベル $\theta$を持つ。

※この記事ではBombieri-Vinogradovの定理の証明は行わずに結果のみを引用します。

Bombieri-Vinogradovの定理はすでに証明された命題ですが、究極的には次のように予想がされています。

> **Elliott-Halberstam予想**
>
> 任意の $0<\theta <1$に対して素数は分布レベル $\theta$を持つ。

## Main theoremsを見る

Maynardの論文の主定理を見ていきましょう。

> **定理1.1**
>
> 任意の自然数 $m$に対して
>
> $$
> \liminf_{n\to \infty}(p_{n+m}-p_n) \ll m^3e^{4m}
> $$
>
> が成り立つ。

> **定理1.2**
>
> $r$を自然数とし $A=\lbrace a_1, \dots ,a_r\rbrace$を相異なる非負整数の集合とする。さらに自然数 $m$に対して $A$の $m$個の元を持つ部分集合のうち $m$-tuple予想を満たすようなものの数を $A_m$とする。このとき任意の自然数 $m$に対して $r$が十分大きいなら
>
> $$
> \frac{A_m}{\sharp \lbrace \lbrace h_1, \dots ,h_m\rbrace \subset A\rbrace }\gg_m 1
> $$
>
> が成り立つ。

定理1.2によって$k$-tuple予想を満たすようなadmissible setの存在がある程度保証されます。
もっとも話題になった双子素数に関する定理は次のようなものです。

> **定理1.3**
>
> $$
> \liminf_{n\to \infty}(p_{n+1}-p_n) \le 600
> $$
>
> が成り立つ。

さらにElliott-Halberstam予想のもと次のような評価が成り立ちます。

> **定理1.4**
>
> Elliott-Halberstam予想が成立するなら
>
> $$
> \begin{aligned}
> &\liminf_{n\to \infty}(p_{n+1}-p_n)\le 12 \\
> &\liminf_{n\to \infty}(p_{n+2}-p_n)\le 600
> \end{aligned}
> $$
>
> が成り立つ。

## Goldston、Pints、Yildirimの篩

Maynardの着想はGoldston、 Pintz、 Yildirimの論文「*Primes in tuples Ⅰ*」に源流があります。彼らの手法は頭文字をとってGPY-methodとかGPYの篩などと呼ばれています。彼らはその手法により

$$
\liminf_{n\to \infty} \frac{p_{n+1}-p_n}{\log p_n}=0
$$

を示すことに成功しました。リーマン予想下で示されている素数のGapの評価が

$$
p_{n+1}-p_n =O(\sqrt{p_n}\log p_n)
$$

ですから上のGPYの結果はリーマン予想下で得られるGapの大きさと比べてはるかに小さいGapが無限に存在するということを表しています。
彼らの着想は至ってシンプルかつ強力です。まず $\chi_{\mathbb{P}}(n)$は素数の指示関数を表すとし$H=\lbrace h_1, \dots ,h_k\rbrace$をadmissible setとします。GPYの着想は $\omega_n>0$と $\rho >0$に対して

$$
S(N,\rho )=\sum_{N\le n <2N} \Big{(}\sum_{i=1}^k \chi_{\mathbb{P}}(n+h_i)-\rho \Big{)}\omega_n
$$

を考えるというものです。ここで $\omega_n$はweight(重み)と呼ばれます。

> **命題**
>
> 上の状況で $S(N,\rho )>0$が成り立つなら、$n+h_1, \dots ,n+h_k$のうち少なくとも $\lfloor \rho+1 \rfloor$個が素数であるような自然数 $n$が $N \le n <2N$に少なくとも１つ存在する。

**証明** $S(N, \rho )>0$が成り立つなら少なくとも１つの$n\in [N,2N)$に対して

$$
\Big{(}\sum_{i=1}^k\chi_{\mathbb{P}}(n+h_i)-\rho \Big{)}\omega_n >0
$$

でなければならない。さらに $\omega_n >0$より

$$
\sum_{i=1}^k\chi_{\mathbb{P}}(n+h_i)-\rho >0
$$

が言える。したがって $n+h_1, \dots ,n+h_k$のうち素数であるものの個数は $\rho$を超えなければならない。$\rho$を超える最小の自然数は $\lfloor \rho +1\rfloor$と書けるので主張が示された。(QED)

上の命題より $S(N,\rho )>0$が大きい全ての $N$に対して示されると、$n+h_1, \dots ,n+h_k$のうち少なくとも $\lfloor \rho+1 \rfloor$個が素数であるような自然数 $n$が無限にあることがわかります。
さてGPYではweight $\omega_n$として

$$
\omega_n=\Big{(}\sum_{d|\prod_{i=1}^k(n+h_i)}\lambda_d \Big{)}^2
$$

として $S(N,\rho )$を考えることで彼らの定理を証明することに成功しました。ここで $\lambda_d$は適当な数列です。Maynardの手法とGPYの手法の根本的な差異はweight $\omega_n$の取り方にあります。Maynardはweightを定める数列 $\lambda_d$ の代わりに $k$個の自然数 $d_1, \dots ,d_k$ごとに定まる数 $\lambda_{d_1,\dots ,d_k}$を用いて

$$
\omega_n=\Big{(}\sum_{d_i|n+h_i \;(\forall i)} \lambda_{d_1, \dots ,d_k} \Big{)}^2
$$

というweightに対して $S(N,\rho )$を考えました。このことよりMaynardの手法は多次元篩とも呼ばれています。変数をたくさん増やすことで自由度が大幅に増えた結果、MaynardはGPYよりもかなり強い結果を導くことに成功したのです。

## 参考文献

後日追記予定

[^1]: arxiv:[[1311.4600] Small gaps between primes](https://arxiv.org/abs/1311.4600)
[^2]: すっごい良い数学のジャーナル
[^3]: 現在のSmall gapの世界記録は246。
