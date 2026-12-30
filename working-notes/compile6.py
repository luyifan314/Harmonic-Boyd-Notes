from pathlib import Path
def rd(n):
    return Path(n+".tex").read_text().strip()+'\n'
head=rd("HarmonicDecay").split(r'\begin{document}')[0]+r'\begin{document}'+'\n'
head=head.replace('调和数等值集的计数上界','调和数等值集的幂次节约与长空段')
L=['begin6','roots','prefix6','exact6','sync6','mass6','mass6b','jump6','jump6b','grid6','arith','energy4','end6']
s=head+'\n'.join(rd(n) for n in L)
s=s.replace(r'在 $[x-5k,x+5k]$',r'在 $[x-9k,x+9k]$').replace('x-5k','x-9k').replace('x+5k','x+9k').replace('x-3k,x+3k','x-8k,x+8k')
s=s.replace(r'下界用 $(x-8k,x+8k]$ 作为大块时需要更大的可用点范围，故直接选取一个',r'对下界，选取一个').replace(r'将可用点与网格范围一并扩大至 $[x-9k,x+9k]$，上面的比较不变，加入倍数 $8$。',r'预先在 \eqref{eq:dilate} 中加入倍数 $8$。')
s=s.replace(r'用更大的可用点范围时，只对离 $x$ 不超过 $9k$ 的点使用比较，仍可用式 \eqref{eq:thin}。','')
s=s.replace('标记独立设计','标记分别设计').replace('原来的计数证明逐字适用','将上述计数证明的相应误差替换后仍然成立')
s=s.replace('长 $k$ 的将来','长 $k$ 的将来')
s=s.replace(r'\section{允许熵率趋于端点的循环群估计}',r'\section{允许熵率趋于端点的循环群估计}')
s=s.replace(r'\paragraph{起点与范围。}',rd('extra6')+r'\paragraph{起点与范围。}')
s=s.replace('第二式的 $2$ 换成','第二个估计的指数 $2$ 换成').replace('当 $p=3$ 时这已经排除了两条不同的串，','当 $p=3$ 时这已经排除了两条不同的串，')
s=s.replace(r'第 \ref{sec:consequences} 节以前的证明自足',r'正文证明自足')
s=s.replace('第一阶','第一阶')
s+=r'\clearpage\appendix'+'\n'
for f in ('joint','rootball','plateau','nearcopy','extraenergy','faces6'):
 if Path(f+'.tex').exists():
    s+=rd(f)+'\n'
s+=r'\end{document}'+'\n'
Path('HarmonicScales.tex').write_text(s)
