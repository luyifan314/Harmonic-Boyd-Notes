# 调和数等值集的计数上界

2026 年 12 月 30 日研究稿，待独立审阅。HarmonicDecay.tex 是完整、可独立编译的单文件稿件，不依赖上轮文件。HarmonicDecay.pdf 为排版结果。第 14 页的有限计算只验证正文中两项局部代数计算的实例。

## 编译与复跑

使用安装了 Noto Serif CJK SC、Noto Sans CJK SC 字体的 XeLaTeX。需要 fontspec、amsmath、amssymb、amsthm、geometry、fancyhdr、xcolor、hyperref。计算只用 Python 3.9 或更新版本的标准库。请保留断言。

```sh
xelatex -interaction=nonstopmode -halt-on-error HarmonicDecay.tex
xelatex -interaction=nonstopmode -halt-on-error HarmonicDecay.tex
python3 check_decay.py > reproduced.log
diff -u check_decay.log reproduced.log
```

check_decay.log 为本次核验记录。表中 inputs 表示前缀与后缀的有序对数，collisions 表示固定前缀下常数项相等的无序后缀对数，positive_length 统计能恢复至少一位前缀的对数。higher_derivative 只统计表内枚举，不含末尾单独检查的 p=29 实例。

## 建议重点核查

- 第 1 节选取反例长度。计数率上界只在已定义的较短长度上比较，窗口外的短块付出平凡的基数损失。
- 第 3 节式 (9) 和 (12)。对一对后缀在全部尺度使用共同标记，先枚举恢复长度，再使用每个固定长度的边际分布。补全尺度区间需要逐点非负。
- 第 4 节先固定连续块数并取长度极限。第 5 节的网格深度依赖误差容许量，不能依赖当前信息率。
- 第 6 节的循环群引理需要在信息率趋于两个端点时仍保持相对精度。第 7 节保留的斜率在较低精度下已可分离。
- 第 8 节及附录分别负责渐近结论和有限实例。脚本不测试熵论证，不构成形式化验证。

起点见 [Boyd-Rigidity 的 boyd.tex](https://github.com/luyifan314/Boyd-Rigidity/blob/b4b67c757272c3d621efbe76f490c3ba38525b9d/boyd.tex)。本文不声称结果已通过同行评议或已解决有限性猜想。
