"""Exact continuation. Remove digits that fail mod p before high precision work."""
from verify import harmonic_states
import sys


def extend(p, depth):
    units = harmonic_states(p, depth)
    digits = [[] for _ in range(p)]
    s = 0
    digits[0].append(0)
    for d in range(1,p):
        s = (s+pow(d,-1,p)) % p
        digits[s].append(d)
    front = [(0,0)]
    total = 0
    maximum = 0
    mod = p**depth
    for i in range(depth):
        nxt = []
        for z,y in front:
            choices = digits[y%p]
            if not choices:
                continue
            value = next(units(z, depth-i))
            r, num, den = p*z, 0, 1
            last = 0
            for e in choices:
                if i==0 and e==0:
                    continue
                for j in range(last+1,e+1):
                    num, den = (num*(r+j)+den)%mod, den*(r+j)%mod
                last = e
                diff = (y-value-num*pow(den,-1,mod))%mod
                assert not diff%p
                nxt.append((r+e, diff//p))
                maximum = max(maximum,r+e)
        total += len(nxt)
        front = nxt
        mod //= p
        print(i+1, len(front), total, flush=True)
        if not front:
            break
    print('p',p,'depth',i+1,'end',len(front),'closed',not front,'total',total,'maximum',maximum)


if __name__=='__main__':
    extend(int(sys.argv[1]),int(sys.argv[2]))
