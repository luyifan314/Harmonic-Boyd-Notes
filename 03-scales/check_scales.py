"""Small independent checks for the appendices of HarmonicScales.tex."""
from collections import defaultdict
from math import isqrt
from check_decay import val

def primes(limit):
    for n in range(5, limit+1, 2):
        if all(n % k for k in range(3, isqrt(n)+1, 2)):
            yield n

def joint(p):
    # ceil(sqrt(2p-2))-1
    r = isqrt(2*p-3)
    assert 2 <= r <= p-3
    mod = p*p
    inv = [pow(i, -1, mod) for i in range(1,p)]
    powers = [1]*(p-1)
    labels = [0]*p
    found = False
    for j in range(1,r+1):
        powers = [x*y%mod for x,y in zip(powers,inv)]
        if j>=2 and sum(powers)%mod:
            found = True
        partial = 0
        names = {}
        groups = defaultdict(list)
        for i in range(p):
            if i:
                partial = (partial+powers[i-1])%p
            key = (labels[i],partial)
            labels[i] = names.setdefault(key,len(names))
            groups[labels[i]].append(i)
        for group in groups.values():
            for t,b in enumerate(group):
                for a in group[:t]:
                    if (a,b)==(0,p-1):
                        continue
                    B = ((j+1)**2//4)*(1 if a+b==p-1 else 2)
                    assert B<=min(b-a-1,p-b+a-2), (p,j,a,b,B)
        if j==r:
            assert [v for v in groups.values() if len(v)>1]==[[0,p-1]]
    assert found

def block(p,t,a):
    """T_a(x) minus T_a(0), via the unlayered rational sum."""
    n=p**t
    arr=[0]
    for x in range(1,n):
        e=val(x,p,t)
        arr.append((arr[-1]+p**(t-e-1)*pow(a*p**(t-e)+x//(p**e),-1,n))%n)
    return arr

def copy_check(p,t,a,b):
    n=p**t
    d=val(a-b,p,t)
    m=(t-d)//2
    lead_size=p**(t-m)
    u,v=block(p,t,a),block(p,t,b)
    reflected=block(p,t,-1-b)
    for x in range(n):
        y=x//lead_size*lead_size
        assert (u[x]-v[x]-u[y]+v[y])%n==0
        assert (v[n-1-x]-v[n-1]-reflected[x])%n==0
    return n

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Do not turn off assertions")
    ps=list(primes(1000))+[16843]
    for p in ps:
        joint(p)
    print("joint gap, reflection, lifting checks:",len(ps),"primes (5 to 1000 and 16843)")
    n=sum(copy_check(p,t,2,2+p**j)
          for p,t in [(3,8),(5,6),(7,5),(11,4)] for j in range(t+1))
    print("exact repetition and reflection checks:",n,"suffixes")


def mixed(p, n, trials):
    """Check the minimum-valuation rule of Appendix E by direct modular sums."""
    from random import Random
    rng=Random(2030+p)
    q=p-1
    mod=p**n
    # Units cancel in opposite pairs over each full period mod p^(n-j).
    sums=[0]
    for i in range(1,p**((n+1)//2)+1):
        sums.append((sums[-1]+(pow(i,-1,mod) if i%p else 0))%mod)
    found=0
    for _ in range(trials):
        tags=list(range(q))+[rng.randrange(-1,q) for _ in range(n-q)]
        rng.shuffle(tags)
        enc=[rng.sample(range(p),2) for _ in tags]
        last={}
        scores=[]
        for j,tag in enumerate(tags,1):
            if tag<0:
                continue
            last[tag]=j
            if len(last)==q:
                scores.append(j+sum(j-i for i in last.values()))
        c=min(scores)
        if scores.count(c)!=1 or c>n:
            continue
        total=0
        for bits in range(1<<q):
            sign=(-1)**(bin(bits).count('1'))
            endpoint=0
            for j,(tag,pair) in enumerate(zip(tags,enc)):
                endpoint=p*endpoint+pair[0 if tag<0 else (bits>>tag)&1]
                total+=sign*p**j*sums[endpoint % p**(n-j)]
        assert val(total,p,n)==c-1, (p,tags,c)
        found+=1
    return found

if __name__=="__main__":
    for p,n in [(3,12),(5,14)]:
        print("unique mixed minima with predicted valuation:",p,n,mixed(p,n,3000))
    print("All assertions passed.")
