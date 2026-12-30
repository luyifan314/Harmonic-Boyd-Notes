# 工作笔记

这里保留各轮的数学片段、替代证明和历史组稿代码。部分估计在后续版本里已调整，部分片段共用符号和编号。请以三个分版目录的完整研究稿为准。

- [大小偏置及非算术模型](mi_final.txt) 讨论信息量加权时的局部估计和反例模型。
- [图像稠密性](density.txt) 是第一轮相应章节的早期文字稿。
- [三分支排除](energy4.tex)、[空段](extra6.tex) 与 [非线性编码](faces6.tex) 等文件是第三轮组稿用的章节片段。

## 从工作笔记重建主源码

可在仓库根目录运行以下命令。脚本会写入当前目录，因此先创建临时副本。三个 cmp 均不输出内容表示与入库源码完全相同。

```sh
set -eu
base="$PWD"
tempdir="$(mktemp -d)"
cp working-notes/* 01-progress/entropy_local.tex "$tempdir/"
(
  cd "$tempdir"
  python3 revise.py
  python3 revisions2.py
  cmp HarmonicBounds.tex "$base/01-progress/HarmonicBounds.tex"
  python3 compose.py
  cmp HarmonicDecay.tex "$base/02-decay/HarmonicDecay.tex"
  python3 compile6.py
  cmp HarmonicScales.tex "$base/03-scales/HarmonicScales.tex"
)
```
