---
title: "Poissonの和公式とテータ関数のモジュラー関係式"
date: "04/24/2020 15:53:16"
status: "Publish"
categories:
  - "ゼータ関数"
  - "解析的整数論"
source_basename: "poisson_summation"
---

# Poissonの和公式とテータ関数のモジュラー関係式

数論における重要公式**Poissonの和公式**を証明します。さらに応用としてリーマンゼータ関数関数等式の証明にも応用できる**テータ関数のモジュラー関係式**と呼ばれる等式を証明します。

- [参考文献](#参考文献)
- [Fourier級数展開とFourier変換](#fourier級数展開とfourier変換)
- [Poissonの和公式](#poissonの和公式)
- [テータ関数のモジュラー関係式](#テータ関数のモジュラー関係式)
- [おわりに](#おわりに)

## 参考文献

**(1) 素数とゼータ関数 (共立講座 数学の輝き)**

- [素数とゼータ関数 (共立講座 数学の輝き)](https://www.amazon.co.jp/dp/4320112008)

**(2) Multiplicative Number Theory (Graduate Texts in Mathematics 74)**

- [Multiplicative Number Theory (Graduate Texts in Mathematics 74)](https://www.amazon.co.jp/dp/0387950974)

## Fourier級数展開とFourier変換

Poissonの和公式は**Fourier級数展開とFourier変換に関連する公式**です。ここではFourier級数展開とFourier変換について簡単に紹介します。

まずFourier級数展開についてです。$f(x)$を周期Lの実変数複素数値関数とします。つまり $f(x)=f(x+L)$が成り立っているということです。この時

$$
c_n=\frac{1}{L}\int_0^{L}f(y)e^{-2n\pi i y/L} \; dy
$$

と定めこれを $f(x)$の第 $n$ Fourier係数と呼びます。

※以下の議論において整数全体を走る無限和は

$$
\sum_{n \in \mathbb{Z}} =\sum_{-\infty}^{\infty}=\lim_{N\to \infty} \sum_{n=-N}^N
$$

を意味しています。

> **定理(Fourier級数展開)**
>
> $f(x)$が周期 $L$の関数であって点 $x$で微分可能なら
>
> $$
> f(x)=\sum_{n\in \mathbb{Z}}c_ne^{2n\pi i x/L}
> $$
>
> が成り立つ。

さらにFourier変換を定義します。
実変数複素数値関数 $f(x)$に対して

$$
\widehat{f}(\xi )=\int_{-\infty}^{\infty}f(x)e^{-2\pi i x \xi } \; dx
$$

を $f(x)$のFourier変換と呼びます。

Fourier級数展開、Fourier変換ともに解析学のかなり重要な位置を占めていて合わせてFourier解析や調和解析などと呼ばれています。

さてFourier級数展開とFourier変換。眺めているとずいぶんと似ているような気がします。そこでこの二つの間になにか関係が成り立つんじゃないかと思うのは至極当然。その解答がPoissonの和公式です。

## Poissonの和公式

ではPoissonの和公式を証明します。

> **定理(Poissonの和公式)**
>
> $C^1$級関数 $f(x)$は $f(x)=O(|x|^{-1-\delta})$をある $\delta {>}0$に対して満たすとする。このとき
>
> $$
> \sum_{n\in \mathbb{Z}}f(n)=\sum_{n\in \mathbb{Z}}\widehat{f}(n)
> $$
>
> が成り立つ。

**証明** 関数 $F(x)$を

$$
F(x)=\sum_{k \in \mathbb{Z}}f(x+k)
$$

と定める。$f(x)$に対する仮定より $F(x)$は $\mathbb{R}$上一様収束する。したがって $F(x)$は $C^1$級である。このとき $F$の変数を1ずらしても和は整数全体を走るから

$$
F(x+1)=\sum_{k\in \mathbb{Z}}f(x+k+1) =F(x)
$$

となることがわかる。つまり $F(x)$は周期1の微分可能な関数である。そこで $F(x)$の第 $n$ Fourier係数を計算すると

$$
\begin{aligned}
c_n&=\int_0^1F(y)e^{-2n\pi i y}\; dy \\
&=\sum_{k\in \mathbb{Z}}\int_0^1f(y+k)e^{-2n\pi i y}\; dy
\end{aligned}
$$

$y+k=x$と変数変換すれば

$$
\begin{aligned}
&=\sum_{k\in \mathbb{Z}}\int_k^{k+1}f(x)e^{-2n\pi i x}\; dx \\
&=\int_{-\infty}^{\infty} f(x)e^{-2n\pi i x}\; dx =\widehat{f}(n)
\end{aligned}
$$

と計算できる。$F(x)$をFourier級数展開すると

$$
F(x)=\sum_{k\in \mathbb{Z}}f(x+k)=\sum_{n\in \mathbb{Z}}c_ne^{2n\pi i x}=\sum_{n\in \mathbb{Z}}\widehat{f}(n)e^{2n\pi i x}
$$

この式に $x=0$を代入すれば主張の式を得る。(QED)

## テータ関数のモジュラー関係式

Poissonの和公式の重要な応用である**テータ関数のモジュラー関係式**を証明します。以下、複素数 $z=x{+}iy$に対して複素数の部分集合 $H$を

$$
H=\lbrace z \in \mathbb{C} | y>0\rbrace
$$

と置きます。$H$は上半平面と呼ばれます。このとき

$$
\theta (z)=\sum_{n\in \mathbb{Z}}e^{\pi i n^2 z} \quad (z \in H)
$$

と定め、これを**テータ関数**といいます。絶対値をとれば

$$
{|}\theta (z) {|} \le \sum_{n \in \mathbb{Z}} e^{-\pi n^2y}
$$

となるので $\theta (z)$は $H$上で広義一様に絶対収束することがわかり $H$上の正則関数になります。
さて、テータ関数のモジュラー関係式とは次の公式のことを言います。

> **定理(テータ関数のモジュラー関係式)**
>
> 任意の $z\in H$に対して
>
> $$
> \theta \Big{(}-\frac{1}{z}\Big{)}=\Big{(}\frac{z}{i}\Big{)}^{1/2}\theta (z)
> $$
>
> が成り立つ。

$H$上の関数のうち上記モジュラー関係式に類する関数等式を満たすものはモジュラー形式と呼ばれます。テータ関数はモジュラー形式の一例となります。その意味で上の関係式はモジュラー関係式と呼ばれます[^1]。

モジュラー関係式は次のより一般的な補題から即座に導くことができます。この補題自体もDirichletのL関数の関数等式を導く際に用いられます。

> **補題**
>
> 任意の $x {>}0, \alpha \in \mathbb{R}$に対して
>
> $$
> \sum_{n\in \mathbb{Z}}e^{-(n+\alpha )^2\pi /x}= x^{1/2}\sum_{n\in \mathbb{Z}}e^{-n^2\pi x+2\pi in\alpha}
> $$
>
> が成立。

**補題の証明** 関数 $f_{\alpha, x} (y)$を

$$
f_{\alpha, x}(y)=e^{-(y+\alpha )^2\pi /x}
$$

と置く。これにPoissonの和公式を適用すると

$$
\sum_{n\in \mathbb{Z}}f_{\alpha ,x}(n) =\sum_{n\in \mathbb{Z}}\int_{-\infty}^{\infty}e^{-(y+\alpha )^2\pi /x-2\pi iny} \; dy
$$

積分変数を $y+\alpha =xu$と変換すると

$$
=x\sum_{n\in \mathbb{Z}}e^{2\pi i n \alpha } \int_{-\infty}^{\infty} e^{-\pi x u^2-2 \pi i n x u}\; du
$$

となる。 被積分関数の指数部分は平方完成により

$$
{-}\pi x u^2-2 \pi i n x u =-\pi x (u+in)^2 -n^2\pi x
$$

となるから

$$
=x\sum_{n=-\infty}^{\infty} e^{-n^2\pi x+2\pi i n \alpha}\int_{-\infty}^{\infty}e^{-\pi x(u+in)^2}\; du
$$

（式1）

となる。式(1)の最後の積分を複素積分と積分値を求める。
まず $n \ge 0$のとき、下の図1のように曲線 $C_N$を $-N+in$ からスタートし $N+in$まで進む直線とすると式(1)の積分は

$$
=\lim_{N\to \infty} \int_{C_N}e^{-\pi x z^2}\; dz
$$

とかける。さらに被積分関数は正則関数であるから積分路を $C'_N$に変形できて

$$
=\lim_{N\to \infty}\int_{C'_N}e^{-\pi x z^2}\; dz
$$

（式2）

となる。

![図1](https://cdn-ak.f.st-hatena.com/images/fotolife/M/MathNote/20200424/20200424142828.png)

ここで $C'_N$上の積分のうち最後の $N$から $N+in$までの虚軸に沿った積分路の部分の絶対値を計算すると、任意の $n \ge 0$に対して

$$
\begin{aligned}
\int_0^n e^{-\pi x (N+it)^2}i\; dt &=ie^{-\pi  x N^2} \int_0^n e^{-2\pi i N xt +t^2}\; dt \\
&\ll e^{-\pi x N^2} \to 0 \quad (N\to \infty)
\end{aligned}
$$

が成立。同様に $-N+in$から $-N$までの積分も0に収束する。したがって式(2)は

$$
=\lim_{N\to \infty} \int_{-N}^Ne^{-\pi x t^2}\; dt=\int_{-\infty}^{\infty}e^{-\pi x t^2}\; dt
$$

変数を $t=u/\sqrt{\pi x}$と変換すれば

$$
=\frac{1}{\sqrt{\pi x}}\int_{-\infty}^{\infty}e^{-u^2} \;du=\frac{1}{\sqrt{x}}
$$

となる。ただし最後はガウス積分による。同様に $n{<} 0$のとき式(1)の積分は $x^{-1/2}$となる。以上の計算を式(1)に代入すれば

$$
\sum_{n\in \mathbb{Z}}f_{\alpha ,x}(n)=x^{1/2}\sum_{n=-\infty}^{\infty}e^{-n^2\pi x+2\pi in\alpha}
$$

となり補題の主張が得られる。(QED)

補題の公式と複素関数論における一致の定理よりテータ関数のモジュラー関係式が示されます。

**モジュラー関係式の証明** 補題の式で $\alpha =0$とすれば

$$
\sum_{n\in \mathbb{Z}}e^{-n^2 \pi /x}=x^{1/2}\sum_{n\in \mathbb{Z}}e^{-n^2\pi x}
$$

となる。これを少し書き換えると

$$
\sum_{n\in \mathbb{Z}}e^{\pi i n^2/(-ix)}=\Big{(}\frac{ix}{i}\Big{)}^{1/2}\sum_{n\in \mathbb{Z}} e^{\pi i n^2 (ix)}
$$

となりテータ関数の定義よりこれは

$$
\theta \Big{(}-\frac{1}{ix}\Big{)} =\Big{(}\frac{ix}{i}\Big{)}^{1/2} \theta (ix)
$$

となる。したがって $z=ix \; (x>0)$のときは主張のモジュラー関係式が成り立つ。主張のモジュラー関係式の両辺は明らかに $H$上の正則関数であるから複素関数論における一致の定理よりモジュラー関係式は $H$上で成り立つことがわかる。(QED)

## おわりに

Poissonの和公式とその応用を考えました。ここで出てきた補題はリーマンゼータ関数やL関数の関数等式を導くのにとても便利です。さらにテータ関数はモジュラー関係式によってモジュラー形式、あるいは保型形式という数論における重要な分野へとつながる重要な関数です。

[^1]: なぜモジュラーと呼ばれるのでしょう？ご存知の方いましたらコメントで教えてください。
