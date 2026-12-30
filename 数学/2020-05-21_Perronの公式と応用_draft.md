---
title: "Perronの公式と応用"
date: "05/21/2020 20:45:10"
status: "Draft"
source_basename: "2020/05/21/Perronの公式と応用"
---

# Perronの公式と応用

Perronの公式を示します。
※ここでは通常"Perronの公式"と呼ばれているものとは違うことを書いています。もちろん通常のPerronの公式と非常に関係の深い内容です。

- [Perronの公式](#perronの公式)
- [Perronの公式の証明](#perronの公式の証明)
- [応用](#応用)

## Perronの公式

普通Perronの公式と言ったら[ペロンの公式 - Wikipedia](https://ja.wikipedia.org/wiki/%E3%83%9A%E3%83%AD%E3%83%B3%E3%81%AE%E5%85%AC%E5%BC%8F)のことを指すんですが…
ここでは次の漸近公式をPerronの公式と呼ぶことにします。

> **定理1(Perronの公式)**
>
> $c>0,T>0,y>0$に対して
>
> $$
> \frac{1}{2\pi i}\int_{c-iT}^{c+iT}\frac{y^s}{s}ds =
> \begin{cases}
> O(y^c\min {1,T^{-1}|\log y|^{-1}} ) \quad &&(0{<}y{<}1) \\
> 1/2+O(cT^{-1}) \quad &&(y=1) \\
> 1+O(y^c\min {1,T^{-1}|\log y|^{-1}} ) \quad &&(y>1)
> \end{cases}
> $$
>
> が成り立つ。

この公式は通常Perronの公式と呼ばれている公式の導出にも必要になります。ただし普通は定理1をPerronの公式とは呼ばないので注意してください。

## Perronの公式の証明

定理1を証明していきましょう。

**証明**

## 応用

定理1から次の公式を導くことができます。数列の和の評価とかに使える漸近公式です。

> **補題2**
>
> $T>0,\beta >0, \alpha \in \mathbb{R}$に対して
>
> $$
> \int_{-T}^Te^{it\alpha}\frac{\sin t\beta}{t}dt=
> \begin{cases}
> \pi +O(T^{-1}(\beta -|\alpha |)^{-1} )\quad &(|\alpha |< \beta ) \\
> O( T^{-1}(|\alpha |-\beta )^{-1} )\quad &(| \alpha |> \beta )
> \end{cases}
> $$
>
> が成り立つ。
