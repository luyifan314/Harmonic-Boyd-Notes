# 调和数分子的素数整除问题

[最新研究稿 · PDF](03-scales/HarmonicScales.pdf) · [LaTeX 源码](03-scales/HarmonicScales.tex) · [复核说明](03-scales/ScalesNotes.md) · [三轮原始压缩包](archives/)

固定素数 $p$，令 $H_n=\sum_{j=1}^n 1/j$。我们研究有多少个下标使 $H_n$ 约分后的分子被 $p$ 整除，即

$$
J_p(X)=\#\{1\le n\le X : v_p(H_n)\ge 1\}.
$$

本仓库收录 2026 年 12 月 30 日的三轮研究稿。文稿中的证明尚待独立审阅，也没有经过形式化验证。**一般情形下，解集是否有限仍未解决。**

## 阅读顺序

| 版本 | 研究稿 | 内容 | 复现 |
| --- | --- | --- | --- |
| 03 | [调和数等值集的幂次节约与长空段](03-scales/HarmonicScales.pdf) · 29 页 | 第 1 至 10 节研究计数损失的来源。附录 A 至 F 涵盖联合等值集、根球、重复数字及非线性编码 | [说明](03-scales/ScalesNotes.md) |
| 02 | [调和数等值集的计数上界](02-decay/HarmonicDecay.pdf) · 14 页 | 固定素数的衰减界、同步重抽和循环群能量估计 | [说明](02-decay/DecayNotes.md) |
| 01 | [调和数分子的素数整除问题](01-progress/HarmonicProgress.pdf) · 28 页 | 变素数的一致估计、固定素数的渐近常数和端点分支 | [分篇目录及说明](01-progress/README.md) |

第二轮和第三轮研究稿给出的固定素数计数上界为

$$
\log(1+J_p(X))\ll_p \log X\,\exp\!\bigl(-c_p\sqrt{\log\log X}\bigr).
$$

第三轮把进一步改进归结到长空段上的信息量增长。第 10 节的固定幂次节约和附录 F 的零幂次结论都有附加条件。尚未证明一般解集满足这些条件。

## 复核

在仓库根目录用 Python 3.9 或更新版本运行以下命令。有限计算只依赖标准库，覆盖局部代数等式和若干小参数实例。它们无法检验完整的渐近证明。

```sh
python3 verify.py
```

编译各版研究稿需要 XeLaTeX 与 Noto Serif CJK SC、Noto Sans CJK SC。第一轮合订本另用 PyMuPDF 合并。各目录的说明列出了命令及依赖项。

[工作笔记](working-notes/)保留推导片段、早期版本及组稿程序。正式引用请标明所用版本。第一轮至第三轮的原始源码包及其校验值见 [archives](archives/)。

## 参考项目

研究起点为 [luyifan314/Boyd-Rigidity 的指定提交](https://github.com/luyifan314/Boyd-Rigidity/tree/b4b67c757272c3d621efbe76f490c3ba38525b9d)。本仓库单独整理后续推导，相关文献和所用结论见各篇正文。
