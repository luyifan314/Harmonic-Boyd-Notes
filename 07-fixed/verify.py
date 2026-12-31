"""Finite checks for Boyd Round 7. Python 3.10+ standard library, keep assertions on."""
from math import comb, log, exp
from fractions import Fraction
from itertools import product
from collections import defaultdict


def harmonic_states(p, depth):
    # L_e(z) = H_(pz+e) - H_z/p. The complete unit blocks have a
    # Newton expansion in binomial(z,k) modulo p**depth.
    modulus = p**depth
    inv = [pow(j, -1, modulus) for j in range(1, p)]
    coeff = [0]*(depth+1)
    row = [1]   # k! S(j,k), j = 0
    powers = inv[:]
    factor = 1
    for j in range(depth):
        term = factor*sum(powers) % modulus
        for k, value in enumerate(row):
            coeff[k+1] = (coeff[k+1]+term*value) % modulus
        row = [0]+[k*(row[k-1]+(row[k] if k<len(row) else 0)) % modulus
                    for k in range(1,j+2)]
        powers = [a*b % modulus for a,b in zip(powers,inv)]
        factor = -p*factor % modulus

    def values(z, prec):
        mod = p**prec
        base, choose = 0, 1
        for k in range(1, min(z,prec)+1):
            choose = choose*(z+1-k)//k
            base += choose*(coeff[k] % mod)
        value = base % mod
        yield value
        for j in range(1,p):
            value = (value + pow(p*z+j,-1,mod)) % mod
            yield value
    return values


def check_tree(p, depth):
    values = harmonic_states(p, depth)
    for z in list(range(40))+[99,201]:
        for q in {1, 2, 3, depth//2, depth}:
            modulus = p**q
            actual = sum(pow(i,-1,modulus) for i in range(1,p*z+1) if i%p)
            for j,w in enumerate(values(z,q)):
                if j:
                    actual += pow(p*z+j,-1,modulus)
                assert (w-actual) % modulus == 0
    frontier = [(0,0)]   # (prefix z, y = -H_z/p)
    totals, small, maximum = [], set(), 0
    for i in range(depth):
        mod = p**(depth-i)
        nxt = []
        for z,y in frontier:
            for e,w in enumerate(values(z,depth-i)):
                if (i == 0 and e == 0) or (y-w)%p:
                    continue
                zz = p*z+e
                nxt.append((zz, ((y-w)%mod)//p))
                if zz <= 400:
                    small.add(zz)
                maximum = max(maximum,zz)
        totals.append(len(nxt))
        frontier = nxt
        if not frontier:
            break
    ref = set()
    H = Fraction()
    for i in range(1,min(p**depth,401)):
        H += Fraction(1,i)
        if H.numerator % p == 0:
            ref.add(i)
    assert small == ref
    print(f'p={p:2d}  levels={len(totals):3d}  nodes={sum(totals):6d}  '
          f'end={totals[-1]:5d}  closed={not frontier}  max={maximum}')
    return totals


def check_three(p):
    # Exhaust all z mod p^2, w != v, a. The final y' may be arbitrary.
    # At fixed z,w,v,a,x, test whether every y can have a match.
    # Tables are computed directly by splitting denominators into layers.
    residues = [0]
    for j in range(1,p):
        residues.append((residues[-1]+pow(j,-1,p)) % p)
    image = set(residues)
    assert len(image)<p
    unit = [0]
    for j in range(1,p*p):
        unit.append((unit[-1]+(pow(j,-1,p*p) if j%p else 0)) % (p*p))
    mod = p**3
    cases, partial, bad = 0, 0, 0
    acceptable = {c for c in range(p) if all((y+c)%p in image for y in image)}
    assert acceptable == {0}
    for z in range(p*p):
        lead = [0]
        for d in range(1,p):
            lead.append((lead[-1]+pow(p*z+d,-1,mod)) % mod)
        for w,v in product(range(p), repeat=2):
            if w==v:
                continue
            cases += p
            if (lead[w]-lead[v])%p:
                continue
            for a in range(p):
                partial += 1
                for x in range(p):
                    r = (lead[w]-lead[v]+p*(unit[p*w+x]-unit[p*v+(x+a)%p]))%mod
                    if r%(p*p) or r//(p*p) not in acceptable:
                        break
                else:
                    bad += 1
    assert not bad
    print(f'p={p:2d}  cases={cases:10d}  pass_first={partial:8d}  forbidden={bad}')


def check_weak():
    # Test the circular covering inequality on nonuniform prefix trees.
    import random
    rng = random.Random(77031)
    checked = 0
    for n in range(4,17):
        strings = sorted(set(tuple(rng.randrange(3) if rng.random()<i/n else 0
                                   for i in range(n)) for j in range(53)))
        prefixes = defaultdict(int)
        windows = defaultdict(int)
        for x in strings:
            for j in range(n+1):
                prefixes[x[:j]] += 1
            for j in range(n):
                for k in range(1,n+1):
                    windows[(x+x)[j:j+k]] += 1
        for x in strings:
            masses = [log(prefixes[x[:i]]/prefixes[x[:i+1]],3) for i in range(n)]
            for l in range(1,n//4+1):
                def info(j,k):
                    return log(n*len(strings)/windows[(x+x)[j:j+k]],3)
                total = sum(info(j,2*l) for j in range(n))
                for factor in [1,1.1,2,3,6,11,64]:
                    bad = 0.0
                    for j in range(n):
                        if info(j,l)>factor*sum((masses+masses)[j:j+l]):
                            bad += masses[(j+l-1)%n]
                    assert bad*factor*l <= 4*total + 1e-8
                    checked += 1
    z = 13/48
    a = exp(12*(-z*log(z)-(1-z)*log(1-z))-(31/4)*log(3))
    assert a/(1-a)<0.286
    print('covering checks',checked,'binary-model bound',f'{a/(1-a):.10f}')


if __name__ == '__main__':
    print('Three-digit obstruction')
    for p in (3,5,7,11,13,17,19,23,29,31):
        check_three(p)
    print('Circular covering')
    check_weak()
    print('Original Boyd tree through 80 digits or exhaustion. Positive roots only.')
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        check_tree(p,80)
