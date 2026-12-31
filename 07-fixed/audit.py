"""Audit the saved traversal logs and compare both implementations."""
from math import isqrt
from pathlib import Path
import re

def rows(path):
    a = Path(path).read_text().splitlines()
    table = [tuple(map(int, x.split())) for x in a[:-1]]
    last = a[-1].split()
    p, depth, end, size, top = [int(last[k]) for k in [1,3,5,9,11]]
    assert len(table) == depth
    total = 0
    for n,(k,added,cumulative) in enumerate(table,1):
        assert n==k and (added>0 or k==depth)
        total += added
        assert total==cumulative
    assert (end==0)==(last[7]=='True') and total==size and added==end
    assert p**(depth-1-int(end==0))<=top<p**(depth-int(end==0))
    return table, (p,depth,end,size,top)


primes = [p for p in range(3,1000,2) if all(p%d for d in range(2,isqrt(p)+1))]
batch = [tuple(map(int,x.split())) for x in Path("counts.txt").read_text().splitlines()[1:]]
assert [x[0] for x in batch] == primes
closed = []
for p,precision,levels,remaining,count,maximum in batch:
    a,summary = rows(f'trees/p{p}.log')
    assert summary==(p,levels,remaining,count,maximum)
    assert levels<=precision
    if remaining:
        assert p==397 and levels==640 and remaining==551
    else:
        closed.append(count)
assert (len(closed),sum(closed))==(166,69887)
for p,name,depth in [(83,'tree83.log',220),(83,'gmp83.log',339),(397,'check397.log',640)]:
    a,_ = rows(f'trees/p{p}.log')
    b,summary = rows(name)
    assert len(a)>=depth and len(b)>=depth and a[:depth]==b[:depth]
    print(p, name, 'matching levels', depth)
    if p==397:
        assert summary[:4]==(397,650,410,185150)
text=Path('verify.log').read_text()
assert sum(map(int,re.findall(r'cases=\s*(\d+)',text)))==57854324
for line in text.splitlines():
    if 'nodes=' not in line:
        continue
    p,levels,count,remaining,maximum = map(int,re.findall(r'\d+',line))
    a,s=rows(f'trees/p{p}.log')
    assert a[levels-1]==(levels,remaining,count)
    if not remaining:
        assert s[-1]==maximum
print('all checks passed',len(primes),'odd primes /',len(closed),'complete trees /',sum(closed),'positive nodes on complete trees')
