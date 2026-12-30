from pathlib import Path
def read(s):
    return Path(s+'.tex').read_text()
e=read('entropy_local')
pre=e[:e.index(r'\begin{document}')]
pre=pre[:pre.index(r'\definecolor')] + r'''\definecolor{ink}{HTML}{132E45}
\definecolor{mut}{HTML}{425D71}
\definecolor{sea}{HTML}{006B67}
\hypersetup{colorlinks=true,urlcolor=sea,linkcolor=sea,pdftitle={调和数等值集的计数上界}}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\sffamily\small\color{ink}调和数等值集的计数上界}
\fancyhead[R]{\sffamily\small\color{sea}数论研究稿\quad 2026.12.30}
\fancyfoot[R]{\sffamily\small\color{mut}\thepage}
\renewcommand{\headrulewidth}{.35pt}
\linespread{1.08}
\setlength{\parindent}{1.8em}
\setlength{\parskip}{.15em plus .04em}
\raggedbottom
''' +pre[pre.index(r'\theoremstyle'):]
pre+=r'''\begin{document}
'''
s=read('energy3').splitlines()
s[0]=r'\section{三条分支与中间区域的排除}'
s[2]=r'存在只依赖于 $p$ 的常数 $C_p\ge1$，使得以下事件'
s[4]='%'
s[5]=r' \mathcal E_k=\{d(R_k)\ge C_p U,\ A_k=1\}'
s[7]=r'满足'
s[9]=r' \sum_{k\in\mathcal K}\pr(\mathcal E_k)=o(S).'
s[17]=r'给定 $P$ 后，再给定所有 $k\in\mathcal K$ 的 $A_k$ 和 $\ind_{\mathcal E_k}$ 构成的标记 $C$。'+s[17][s[17].index('条件于'):]
s[24]=s[24].split('将 $G_k$')[0]+r'因为 $\mathcal E_k$ 由标记确定，只需估计 $\mathcal E_k$ 与 $(*)$ 同时发生的概率之和。'
s[32]=r'取只依赖于 $p$ 的充分小常数 $\epsilon>0$，最后确定其大小。舍弃切口左右不足 $2k$ 位的情形，概率总和 $O(e^{-S})$。由引理 \ref{lem:typical}，舍弃概率总和为 $o(S)$ 的例外后，在 $\mathcal E_k$ 上可同时使用'
s[46]=s[46].split('故由')[0]+r'故再舍弃概率总和为 $O_{p,\epsilon}(L)=o(S)$ 的例外，可以假定每个量均小于 $t$ 或大于 $T$。尤其是 $(*)$ 给出 $\lambda_i<t$。'
s[49]=s[49].replace('未加权概率','概率')
s[54]=r'由 \eqref{eq:record} 和所选尺度，有 $n_*+\log_p(2k)=o(Uk)$。取 $C_p$'+s[54].split('取 $C_p$')[1]
s[56]=s[56].split('若 $l')[0]+r'由 \eqref{eq:fib} 可知基数至多为 $p^{2Uk+n_*}$。以下每次估计长度至多 $2k$ 的等值集纤维均用此界。'
p='\n'.join(s).replace('N^{1/8}', 'n_*').replace('F_k',r'\mathcal E_k').replace('乘上至多为 $2$ 的权重后总和仍有界','其和为 $o(1)$').replace('本引理下限中的','本引理中的')
p=p.replace('先剔除',r'预先取 $\epsilon$ 足够小，使 $T/t=(\epsilon\tau)^{-2}$ 超过下文所需的各个只依赖 $p$ 的常数。先剔除').replace('由 '+r'\eqref{eq:jet}，若出现这种情形',r'若 $p=3$，则 $\vp(d_i(z))=2\lambda_i-1<2t<T$，这一事件为空。若 $p\ge5$，由 \eqref{eq:jet}，在这种情形下')
p=p.replace('减去 $H_a/p$ 后为 $p$ 进整数。',r'减去 $H_a/p$ 后为 $p$ 进整数。这里保留之前所有完整块中分母不被 $p^k$ 整除的项，故 $T_a(0)$ 不一定为零。')
p=p.replace('本引理中的 $C_p$',r'本引理中的 $C_p$').replace('满足引理 '+r'\ref{lem:quantenergy} 的误差要求',r'满足引理 \ref{lem:quantenergy} 取 $c_0=1/16$、$\sigma=15/16$ 时的误差要求')
Path('polar.tex').write_text(p)
parts=['intro','roots','drift','neighbors','arith','polar','conclusion','appendix']
tex=pre+'\n\n'.join(read(x) for x in parts)+'\n\\end{document}\n'
Path('HarmonicDecay.tex').write_text(tex)

