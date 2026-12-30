# 调和数分子的素数整除问题

2026 年 12 月 30 日研究稿。各篇自成一体，尚待独立核查，未证明解集有限。

起点为 [luyifan314/Boyd-Rigidity](https://github.com/luyifan314/Boyd-Rigidity/tree/b4b67c757272c3d621efbe76f490c3ba38525b9d) 的 boyd.tex 和 rigidity.tex。本文与原稿的比较以该提交为准。三篇各自编号，以下页码按合订本计算。

| 文件名（各有 .tex 和 .pdf） | 页码 | 主要内容 |
| --- | --- | --- |
| cover | 1 | 结论、适用范围与阅读顺序 |
| HarmonicBounds | 2–13 | 连续逆幂和的平方间距，变素数的一致计数界 |
| entropy_local | 14–22 | 三条分支与加法能量，固定素数的渐近常数 |
| density | 23–28 | 无界端点长度与图像稠密性的等价关系，固定升高分支的条件下界 |

## 复核次序

1. 在合订页 3 验证不同平移中心互异及导数次数，在页 5 另行验证完整区间的模素数平方同余。页 8 的局部平方和估计用于页 9 的指数。
2. 页 15–17 证明循环群引理。页 18–20 从两组差函数得到不同斜率，页 21–22 的互信息求和产生最终常数。固定素数的极限不能直接用于增长的素数。
3. 页 23 的定理 A 与页 27 的附加假设分开阅读。后一假设在文中没有得到证明。

## 复跑有限计算

在本目录用 Python 3.8 或更新版本的标准库运行，保留断言。gap_test.log 是本次运行记录。

```sh
python3 gap_test.py 2000 > check.log
diff -u gap_test.log check.log
```

脚本检查 5 至 2000 的素数，并对 16843 做端点补充测试。它仅检验第一篇的若干代数步骤，不能验证整个渐近论证。

## 重建合订本

压缩包中已有四个 PDF，可直接使用 Python 3.12 和 PyMuPDF 1.26.6 运行合并程序。程序依据各篇页数建立书签，逐条检查内部引用的目标页与外部网址。

```sh
python3 merge.py
```

如需从 TeX 源码开始，请使用带有 fontspec、amsmath、amssymb、amsthm、mathtools、geometry、xcolor、fancyhdr、hyperref、booktabs 的 XeLaTeX，并安装 Noto Serif CJK SC 和 Noto Sans CJK SC 字体。

```sh
set -e
for name in cover HarmonicBounds entropy_local density
do
    xelatex -interaction=nonstopmode -halt-on-error "$name.tex"
    xelatex -interaction=nonstopmode -halt-on-error "$name.tex"
done
python3 merge.py
```

若字体或版式变动导致页数改变，请同步调整 cover.tex 和 merge.py 中的页码。
