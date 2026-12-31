---
title: "Vaughanの公式"
date: "05/21/2020 20:56:52"
status: "Draft"
source_basename: "2020/05/21/Vaughanの公式"
---

# Vaughanの公式

von Mangoldt関数に対するVaughanの等式と呼ばれる式を紹介します。

- [Vaughanの公式](#vaughanの公式)

## Vaughanの公式

まず$U,V>0$に対して関数 $a_i (n) \; (1\le i \le 4)$を

$$
\begin{aligned}
&a_1 (n)=
\begin{cases}
\Lambda (n) \quad &&(n \le U) \\
0 \quad &&(n > U)
\end{cases}\\
&a_2(n)=-\sum_{\substack{mdr=n \\ m \le U \\ d \le V}}\Lambda (m) \mu (d) \\
&a_3(n)=\sum_{\substack{hd=n \\ d \le V}}\mu (d)\log h \\
&a_4(n)=-\sum_{\substack{mk=n \\ m{>}U \\ k >1}}\Lambda (m) \Big{(}\sum_{\substack{d|k \\ d\le V}}\mu (d) \Big{)}
\end{aligned}
$$

と置きます。Vaughanの公式とは次のようなものです。

> **補題3(Vaughanの公式)**
>
> $$
> \Lambda (n)=a_1(n)+a_2(n)+a_3(n)+a_4(n)
> $$
