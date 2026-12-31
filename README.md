# 调和数分子的素数整除问题

[最新研究稿 · PDF](07-fixed/Boyd-Round7.pdf) · [主文源码](07-fixed/Product.tex) · [复核说明](07-fixed/README.md) · [完整归档](archives/Boyd-Round7.zip)

固定素数 $p$，令 $H_n=\sum_{j=1}^n 1/j$。我们研究有多少个下标使 $H_n$ 约分后的分子被 $p$ 整除，即

$$
J_p(X)=\left\lvert\left\lbrace 1\le n\le X : v_p(H_n)\ge 1\right\rbrace\right\rvert.
$$

本仓库收录第一至第三稿和第七稿，沿用各稿的原始编号。文稿中的证明尚待独立审阅，也没有经过形式化验证。**一般情形下，解集是否有限仍未解决。**

## 阅读顺序

| 版本 | 研究稿 | 内容 | 复现 |
| --- | --- | --- | --- |
| 07 | [固定素数的 Boyd 问题与分支集中](07-fixed/Boyd-Round7.pdf) · 29 页 | 前缀计数判据、多分支恢复、三位同余和固定素数的解树计算 | [说明与源码](07-fixed/README.md) |
| 03 | [调和数等值集的幂次节约与长空段](03-scales/HarmonicScales.pdf) · 29 页 | 第 1 至 10 节研究计数损失的来源。附录 A 至 F 涵盖联合等值集、根球、重复数字及非线性编码 | [说明](03-scales/ScalesNotes.md) |
| 02 | [调和数等值集的计数上界](02-decay/HarmonicDecay.pdf) · 14 页 | 固定素数的衰减界、同步重抽和循环群能量估计 | [说明](02-decay/DecayNotes.md) |
| 01 | [调和数分子的素数整除问题](01-progress/HarmonicProgress.pdf) · 28 页 | 变素数的一致估计、固定素数的渐近常数和端点分支 | [分篇目录及说明](01-progress/README.md) |

第二轮和第三轮研究稿给出的固定素数计数上界为

$$
\log(1+J_p(X))\ll_p \log X\;\exp\bigl(-c_p\sqrt{\log\log X}\bigr).
$$

第三轮把进一步改进归结到长空段上的信息量增长。第 10 节的固定幂次节约和附录 F 的零幂次结论都有附加条件。尚未证明一般解集满足这些条件。

第七稿给出以解树前缀计数表示的上界。要得到一般固定素数的固定幂次节约，仍需在解集足够大时控制分支的集中程度。

## 复核

在仓库根目录用 Python 3.9 或更新版本运行以下命令，复核前三稿的归档和计算，并检查第七稿的校验值与解树日志。有限计算只依赖标准库，覆盖局部代数等式和若干小参数实例。它们无法检验完整的渐近证明。

```sh
python3 verify.py
```

编译各版研究稿需要 XeLaTeX 与 Noto Serif CJK SC、Noto Sans CJK SC。第一稿和第七稿的合订本另用 PyMuPDF 合并。第七稿的全量重算还需要 C++17、OpenMP 和 GMP。各目录的说明列出了命令及依赖项。

[工作笔记](working-notes/)保留推导片段、早期版本及组稿程序。正式引用请标明所用版本。各稿的归档及其校验值见 [archives](archives/)。

## 参考项目

研究起点为 [luyifan314/Boyd-Rigidity 的指定提交](https://github.com/luyifan314/Boyd-Rigidity/tree/b4b67c757272c3d621efbe76f490c3ba38525b9d)。本仓库单独整理后续推导，相关文献和所用结论见各篇正文。
