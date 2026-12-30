from pathlib import Path
p=Path('HarmonicBounds.tex')
s=p.read_text()
s=s.replace(r'重复第 6 节，以充分小的固定误差门槛和充分大的 $K$，在去掉对数长度 $O_{d,d\prime,d\prime\prime}(1)$', '重复第 6 节')
s=s.replace("重复第 6 节，以充分小的固定误差门槛和充分大的 $K$，在去掉对数长度 $O_{d,d',d''}(1)$（也允许依赖密度余量）的尺度后，得到 $A(y)<(1-d')y$。", r"""在 $[4K,T]$ 上取 $k=\lceil y\rceil$，以 $(d''-d')/4$ 为第 6 节中两种例外条件的门槛。这里仅需引理 6 和式 \eqref{info}，例外尺度的期望对数长度为 $O_{d',d''}(1)$。由剩余概率有正下界，可选一组样本使例外长度有界。增大固定的 $K$ 以吸收取整，余下尺度满足 $A(y)<(1-d')y$。""")
s=s.replace(r"\topic{量词}",r"""\topic{一个推论\quad 分母上的例外数}
固定 $0<\theta<1$。令 $D_n$ 为 $H_n$ 的最简正分母，$t_p=\lfloor\theta\log_p X\rfloor$。则
\[
 \#\{1\le n\le X:\exists p\le\log X,\ p^{t_p}\nmid D_n\}=X^{\theta+o(1)}.
\]
确实，对充分大的 $X$，各 $t_p\ge1$。分离 $p^{t_p}$ 的倍数后，相应例外恰好满足
$\lfloor n/p^{t_p}\rfloor\in\JJ_p\cup\{0\}$。对每个 $p$，令 $Y=X/p^{t_p}\ge X^{1-\theta}$，所以 $p\le\log Y/(1-\theta)$，由上一段一致界知例外数至多 $p^{t_p}(1+J_p(Y))\le X^{\theta+o(1)}$。对 $p$ 求和仍有此界。反向取 $p=2$ 和 $n<2^{t_2}$ 即可。

\topic{量词}""")
s=s.replace("式 \\eqref{sqrt} 缩小了固定素数上界中常数对 $p$ 的依赖。",r"式 \eqref{sqrt} 缩小了固定素数上界中常数对 $p$ 的依赖。另稿《调和数等值集的分支限制与计数常数》用更长的论证把上极限压到 $2\log 2$。")
p.write_text(s)
