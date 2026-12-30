---
title: "Eulerのトーシェント関数について"
date: "04/12/2020 20:34:21"
status: "Draft"
source_basename: "2020/05/23/Eulerのトーシェント関数について"
---

# Eulerのトーシェント関数について

Eulerのトーシェント関数にまつわる簡単な公式を紹介します。

- [定義など](#定義など)

wiki見ながらいろいろと

## 定義など

> **定義(Eulerのトーシェント関数)**
>
> 数論的関数 $\varphi (n)$を
>
> $$
> \begin{aligned}
> \varphi (n) = \sum_{\substack{m\le n\\ (n,m)=1}}1
> \end{aligned}
> $$
>
> と定めこれをEulerのトーシェント関数という。

計算すれば任意の自然数 $n$に対して

$$
\begin{aligned}
\varphi (n)=n\prod_{\substack{p:\mathrm{素数} \\ p|n}}\Big{(}1-\frac{1}{p}\Big{)}
\end{aligned}
$$

が成り立つ。

さらに

$$
\sum_{d|n}\varphi (d)=\varphi (n)
$$

も言える。

さらに

$$
\frac{n}{\varphi (n)}=\sum_{d|n}\frac{\mu (d)^2}{\varphi (d)}
$$

も言える。

リーマンのゼータ関数とも関係がある。
逆数和の評価について
