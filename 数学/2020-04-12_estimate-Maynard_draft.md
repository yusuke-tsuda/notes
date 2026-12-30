---
title: "Maynardの論文に出てくるある和の評価について"
date: "04/12/2020 22:37:07"
status: "Draft"
categories:
  - "篩法"
  - "素数"
  - "解析的整数論"
source_basename: "estimate-Maynard"
---

# Maynardの論文に出てくるある和の評価について

James Maynardの双子素数に関する論文「*Small gaps between primes*」を勉強していたら

$$
\sum_{n{<}x}\frac{\mu (n)^2 \tau_k(n)}{\varphi (n)}
$$

という和の評価を使っていました。これについて紹介します。

- [参考文献](#参考文献)
- [予備知識](#予備知識)
- [本題](#本題)
- [コメント](#コメント)

## 参考文献

**(1) Small gaps between primes**
arXivのリンク:[[1311.4600] Small gaps between primes](https://arxiv.org/abs/1311.4600)

**(2) 解析的整数論〈1〉素数分布論 (朝倉数学大系)**

- [解析的整数論〈1〉素数分布論 (朝倉数学大系)](https://www.amazon.co.jp/dp/425411821X)

## 予備知識

上に書いた和の中にでてきた関数についてですが、まず $\varphi (n)$はEulerのトーシェント関数で $\mu (n)$はMöbius関数です。$\tau_k(n)$については以下の記事で詳しく紹介しました。

[自然数をいくつかの自然数の積で表す方法の数について](2020-04-07_the-number-of-product-expression.md)

トーシェント関数については

$$
\sum_{n{<}x}\frac{1}{\varphi (n)} =O(\log x)
$$

が成り立つことを証明なしで用います。[^1]

## 本題

次の評価を示します。証明は上の $\tau_k (n)$の記事の中における

$$
\sum_{n{<}x}\frac{\tau_k (n)^l}{n} \ll (\log x)^{k^l}
$$

の証明とまったく同様に進みます。

> **定理**
>
> 任意の 自然数 $k,l$ に対し
>
> $$
> \sum_{n{<}x}\frac{\mu (n)^2 \tau_k(n)^l}{\varphi (n)} \ll (\log x)^{k^l}
> $$
>
> が成立する。

**証明** まず $\tau_k (n)$の定義と和の順序の交換により

$$
\begin{aligned}
\sum_{n{<}x}\frac{\mu (n)^2 \tau_k(n)^l}{\varphi (n)}
=\sum_{\substack{e_1,\dots , e_k \\ \prod_{i=1}^ke_i {<}x}}\frac{\mu (\prod_{i=1}^ke_i)^2 \tau_k(\prod_{i=1}^ke_i)^{l-1}}{\varphi (\prod_{i=1}^ke_i)}
\end{aligned}
$$

とできる。和の中身はMöbius関数がかかっているので $e_1,\dots ,e_k$がpairwiseに互いに素なとき以外は0になる。したがって上の和は

$$
\begin{aligned}
=\sum_{\substack{e_1,\dots , e_k \\ \prod_{i=1}^ke_i {<}x \\ (e_i,e_j)=1 \; (\forall i\neq j)}}\frac{\mu (\prod_{i=1}^ke_i)^2 \tau_k(\prod_{i=1}^ke_i)^{l-1}}{\varphi (\prod_{i=1}^ke_i)}
\end{aligned}
$$

となる。この変形とそれぞれの関数の乗法性及び不等式

$$
\tau_k\Big{(}\prod_{i=1}^k n_i\Big{)} \le \prod_{i=1}^k\tau_k(n_i)
$$

により

$$
\begin{aligned}
\sum_{n{<}x}\frac{\mu (n)^2 \tau_k(n)^l}{\varphi (n)}
&\le
\sum_{\substack{e_1,\dots , e_k \\ \prod_{i=1}^ke_i {<}x \\ (e_i,e_j)=1 \; (\forall i\neq j)}}\prod_{i=1}^k\frac{\mu (e_i)^2 \tau_k(e_i)^{l-1}}{\varphi (e_i)} \\
&\le
\Big{(}\sum_{n{<}x}\frac{\mu (n)^2\tau_k(n)^{l-1}}{\varphi (n)}\Big{)}^k
\end{aligned}
$$

を得る。この不等式を繰り返し用いれば

$$
\sum_{n{<}x}\frac{\mu (n)^2 \tau_k(n)^l}{\varphi (n)}
\le
\Big{(}\sum_{n{<}x}\frac{\mu (n)^2}{\varphi (n)}\Big{)}^{k^l}
\ll (\log x)^{k^l}
$$

を得る。(QED)

## コメント

上の評価はEulerのトーシェント関数だけではなく分母を他のいろいろな関数に置き換えても似たことが言えると思います。

[^1]: たとえば [On an error term of Landau-II](https://projecteuclid.org/euclid.rmjm/1250127232)を参照。
