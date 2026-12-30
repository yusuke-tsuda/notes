---
title: "Tikzおぼえがき"
date: "12/03/2020 14:30:28"
status: "Draft"
source_basename: "2020/12/03/Tikzおぼえがき"
---

# Tikzおぼえがき

LaTeXで直接図形を書くことができるtikzパッケージについてのおぼえがき。
実際に自分で使ったものを中心にいくつか紹介。
ここに書いてないことは関連リンクにあるかも。

- [tikzの導入](#tikzの導入)
- [点、線分、円の書き方](#点線分円の書き方)
- [図の中に文字を挿入する](#図の中に文字を挿入する)
- [線のスタイル,色](#線のスタイル色)
- [円弧の書き方](#円弧の書き方)
- [グラフの書き方](#グラフの書き方)
- [領域の塗り方](#領域の塗り方)

## tikzの導入

LaTeXのプリアンブルに

\usepachkage{tikz}
\usetikzlivrary{intersections, calc, arrows} %tikzの拡張機能

と書く。

図形を書くときは\begin{document}と\end{document}の間に

\begin{firure}
\begin{center}
\begin{tikzpicture}
%ここに描画のコマンド
\end{tikzpicture}
\end{center}
\caption{図形の説明やタイトル名}
\end{figure}

と書く。ここでfigure環境はなくても図形の描画は可能だが、図形の位置の調整やタイトル付けなどができるのでセットにしておくといいかも。

Windowsのtexworksでコンパイルされるものの図形が表示されない不具合があった。
プリアンブルにて最初の一文を
\documentclass[dvipdfmx]{article}
に書き換えたら直った。

## 点、線分、円の書き方

tikzは座標を指定して描画する。点、線分、円は次のように書く。

\draw (a,b);  %点(a,b)の描画
\draw (a,b)--(c,d);  %(a,c)と(c,d)をつなぐ線分の描画
\draw (a,b) circle (r);  %中心(a,b) 半径rの円の描画

## 図の中に文字を挿入する

## 線のスタイル,色

線のスタイルや色は\drawの直後に
\draw[線の色やスタイルの指定]
とかく。

## 円弧の書き方

## グラフの書き方

関数 $y=f(x)$のグラフは次のように書く。

\draw plot[domain=a:b] (\x, {f(\x)}); %x=aからx=bまでのf(x)のグラフの描画

## 領域の塗り方

領域の塗り方は主に三つ
\fill[色指定] (a,b)—(c,d)—(e,f)—cycle;  %３点をつなぐ線分で囲まれた領域を塗る
\fill[色指定] (a,b) circle (r);  %中心(a,b)半径rの円の中を塗る
\fill[色指定]
    plot[domain=a:b] (\x,{f(\x)}) —
    plot[domain=c:d] (\x,{g(\x)});
%点f(a),f(b),g(c),g(d)で囲まれた領域を曲線f(x),g(x)に沿って塗る

以上三つを組み合わせれば大体の領域が塗れる。
