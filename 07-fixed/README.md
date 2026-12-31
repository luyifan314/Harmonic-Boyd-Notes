# 固定素数的 Boyd 问题 · 第七稿

2026 年 12 月 31 日。本稿沿用第三稿的部分恢复和三分支局部排除引理，进一步研究固定素数的计数上界。数学推导尚待独立审阅，未经形式化验证。

[阅读合订本](Boyd-Round7.pdf) · [主文源码](Product.tex) · [完整归档](../archives/Boyd-Round7.zip) · [逐素数计数](counts.txt)

## 结论范围

主文第 5 节给出可直接用于固定素数全部解的计数式。将不超过 $X$ 的全部正整数解和零写成 $n=\lfloor\log_p X\rfloor+1$ 位，允许前导零。令 $M=1+J_p(X)>1$，在这 $M$ 条串中均匀取一条，用 $C_i$ 表示与它前 $i$ 位相同的串数。令 $K=\lfloor\sqrt n\rfloor$，独立均匀取 $0\le i\le n-K$。记 $P$ 为 $C_i/C_{i+K}\ge M^{K/(2n)}$ 的概率。主文第 8 页给出

$$
\log_p M \ll_p n^{1-c_p/\log(e/P)}.
$$

常数 $c_p$ 未显式求出。若在大基数情形能证明 $P$ 一致远离零，就得到固定幂次节约。当前未证明这个条件。对每个固定奇素数无条件消去所有结构量后，一般数值界仍为第三稿的平方根指数界。

## 阅读顺序

PDF 各篇局部编号从一开始。合订本书签给出实际页码。

| 合订本 | 文稿 | 使用范围 |
| --- | --- | --- |
| 1–8 | [Product.tex](Product.tex) | 全体解。第 2 节按分支质量取样的尾界，第 5 节截断、前缀计数及同时覆盖 |
| 9–13 | [S1.tex](S1.tex) | 未知共同后段的消去和线性长度的候选名单 |
| 14–16 | [S5.tex](S5.tex) | 多个后段同时区分的必要条件，递归复制与非线性敏感度 |
| 17–19 | [Binary.tex](Binary.tex) | 全部等值集的三位限制，以及能通过两项结构检验的非算术例子 |
| 20–24 | [S2.tex](S2.tex) | 满足短线性递推的解子集 |
| 25–27 | [S7.tex](S7.tex) | 可由少数状态参数反复表示的解子集 |
| 28–29 | [Check.tex](Check.tex) | 精确解树、有限检验与对照文献 |

background 中的 HarmonicScales 是第三稿，主文调用其第 4 节和第 8 节的引理。RMS.tex 为第六稿的均方根方法。mi_final.txt 第七节给出递归复制模型。新稿将自由数字限制为二元选择，区分直接复制与混合。文中 S1、S5 的默认记号与主文不同。

## 复核计算

可以先运行以下命令检查交付日志，无须重新运行长计算。仅使用 Python 标准库。源文件的完整性核对须在改动或编译前运行。

~~~sh
sha256sum -c SHA256SUMS
python3 -B audit.py
~~~

counts.txt 每行列出奇素数、预设精度、实际检查层数、末层解数、累计正整数解数和已见最大下标。trees 逐层记录层号、新解数和累计数。末层为空表示严格终止。397 的批量行到 640 位，单独的 check397.log 到 650 位。后者是截断计数。完整计数的文献来源见 [Carofiglio、Cherubini 与 Gambini，观察 2.1](https://doi.org/10.1017/S0004972725100154)。这里的程序用于复核，不主张数值纪录。

全量重建使用 Python 3.12、支持 OpenMP 的 C++17 编译器、GMP 和 GMPXX。请保留断言。在解压目录的副本中运行，避免覆盖原日志。批量计算含 397 的高精度运行，耗时较长。

~~~sh
g++ -std=c++17 -O3 -fopenmp fast.cpp -lgmpxx -lgmp -o fast
g++ -std=c++17 -O3 -fopenmp powers.cpp -lgmpxx -lgmp -o powers
python3 -B verify.py > verify.log
python3 -B extend.py 83 220 > tree83.log
OMP_NUM_THREADS=7 ./fast 83 420 > gmp83.log
python3 -B batch.py > counts.txt
OMP_NUM_THREADS=7 ./powers 397 650 > check397.log
python3 -B audit.py
~~~

verify.py 覆盖 p 不超过 31 的奇素数的三位局部检验，并对 100 以内的奇素数做最多 80 层的遍历。小树覆盖不等式测试使用浮点容差，解树计数及三位同余使用整数运算。audit.py 比较程序输出的一致性，不代替数学证明。

## 文稿重建

使用 XeLaTeX、Noto Serif CJK SC、Noto Sans CJK SC 以及 PyMuPDF。重建 PDF 时元数据可能改变。

~~~sh
for file in Product S1 S5 Binary S2 S7 Check; do
  xelatex -interaction=nonstopmode -halt-on-error "$file.tex"
  xelatex -interaction=nonstopmode -halt-on-error "$file.tex"
done
python3 merge.py
~~~
