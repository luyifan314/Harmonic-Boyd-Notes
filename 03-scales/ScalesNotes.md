# 调和数等值集的幂次节约与长空段

2026 年 12 月 30 日，独立研究稿，尚待审阅。HarmonicScales.tex 为完整单文件稿件。第 1 至 10 节给出损失估计，附录 A 至 F 可分别核查。使用 XeLaTeX，字体为 Noto Serif CJK SC 和 Noto Sans CJK SC。计算用 Python 3.9 或更新版本的标准库，开启断言。

## 结论的适用范围

无条件的第一项进展是把计数中的二次损失限定在一类空段上。一般固定素数计数的数值量级与上一稿相同。第 10 节给出足以推出固定幂次节约的两个条件。附录 F 的零幂次指对数计数的指数趋于零，要求存在满足相应翻转代价及重叠条件的编码。尚未在一般调和数解集上证明这些条件。

## 建议核查

- 第 4 至 6 节使用按条件信息量抽取的位置。需要核查二分长度链上的加权求和、连续长度网格的一致性及窄区间的对数平均。
- 第 7 至 9 节用三条后缀排除中间情形。应重点检查投影纤维的计数和低信息率时的误差。只有在相同切口和相同标志下才假设重抽独立。
- 第 10 节的空段按给定过去后的条件概率定义。引起损失的增长量由原始边际概率计算，两个概率不同。
- 附录 D 是带匹配限制的两条后缀。附录 E 和 F 处理独立变量及非线性编码，均未对一般等值集假设存在这样的表示。

## 复跑

```sh
xelatex -interaction=nonstopmode -halt-on-error HarmonicScales.tex
xelatex -interaction=nonstopmode -halt-on-error HarmonicScales.tex
python3 check_decay.py > decay_again.log
diff -u check_decay.log decay_again.log
python3 check_scales.py > scales_again.log
diff -u check_scales.log scales_again.log
```

check_decay.py 复核前缀恢复和第二段线性化。check_scales.py 检验附录 A 的间距和提升、附录 D 的完全重复和反射恒等式、附录 E 在最小值唯一时的混合差分赋值。两个程序须放在同一目录。日志中的计数均为有限参数实例。它们不能验证熵的极限论证，也不能替代数学证明。

前置研究见 [Boyd-Rigidity 研究稿](https://github.com/luyifan314/Boyd-Rigidity/blob/b4b67c757272c3d621efbe76f490c3ba38525b9d/boyd.tex)。
