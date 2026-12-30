"""Finite checks of the local lemmas. Python 3.9 or newer, standard library only."""
from collections import Counter, defaultdict
from functools import lru_cache
from random import Random


def val(a, p, cap):
    if not a:
        return cap
    e = 0
    while e < cap and a % p == 0:
        e += 1
        a //= p
    return e


def check_prefixes(p, k):
    """Direct expansion of the sums in the prefix recovery lemma."""
    n = p**k
    terms = []
    for t in range(1, n):
        v = val(t, p, k)
        terms.append((t//p**v, p**(k-v), p**(k-1-v)))
    roots = defaultdict(set)
    stats = Counter()
    for z in range(n):
        # jets[j][w] = [T^j] sum_{t=1}^w p^(k-1) / ((z+T)p^k+t)
        jets = [[0] for _ in range(p-1)]
        fibres = defaultdict(list)
        fibres[0].append(0)
        for w, (unit, power, fac) in enumerate(terms, 1):
            inv = pow(unit + z*power, -1, n)
            add = fac * inv % n
            for row in jets:
                row.append((row[-1]+add) % n)
                add = -add * power * inv % n
            f = fibres[jets[0][-1]]
            for v in f:
                stats["collisions"] += 1
                for j in range(1, p-1):
                    b = val(jets[j][w]-jets[j][v], p, k)
                    if b < k:
                        r = roots[w, v, b, j]
                        r.add(z % p**(k-b))
                        assert len(r) <= p-1-j, (p, k, z, w, v, b, j)
                        stats["positive_length"] += 1
                        if j > 1:
                            stats["higher_derivative"] += 1
                        break
                else:
                    common = 0
                    while w // p**(k-common-1) == v // p**(k-common-1):
                        common += 1
                    assert k <= (p-1)*(common+1)-1
            f.append(w)
    stats["prefix_suffix_inputs"] = n*n
    stats["nonempty_root_groups"] = len(roots)
    stats["groups_with_multiple_roots"] = sum(len(r)>1 for r in roots.values())
    return stats


def linearization(p, k):
    """Check the congruence before imposing the equal-set condition."""
    rng = Random(20261230 + 10*p + k)
    n = p**k
    mod = n*n

    @lru_cache(None)
    def block(z):
        vals = [0]
        derivs = [0]
        for t in range(1, n):
            v = val(t, p, k)
            fac = p**(k-1-v)
            power = p**(k-v)
            inv = pow(z*power+t//p**v, -1, mod)
            vals.append((vals[-1]+fac*inv) % mod)
            derivs.append((derivs[-1]-fac*power*inv*inv) % mod)
        return vals, derivs

    # T_w(x) includes all preceding complete blocks of length n.
    # The terms divisible by n have been cancelled by H_w / p.
    base = [0]
    for j in range(n-1):
        base.append((base[-1]+block(j)[0][-1]) % n)
    for _ in range(300):
        w, v, x, y, z0, b = (rng.randrange(n) for _ in range(6))
        z = z0+n*b
        small, derivative = block(z0)
        tw = base[w] + block(w)[0][x]
        tv = base[v] + block(v)[0][y]
        rhs = small[w]-small[v]+n*(b*(derivative[w]-derivative[v])+tw-tv)
        a, c = w*n+x, v*n+y
        # Direct summation including terms divisible by n.
        lhs = 0
        for t in range(min(a,c)+1, max(a,c)+1):
            e = val(t, p, 2*k)
            inv = pow(z*p**(2*k-e)+t//p**e, -1, mod)
            lhs += p**(2*k-1-e)*inv
        if a < c:
            lhs = -lhs
        assert (lhs-rhs) % mod == 0, (p, k, w, v, x, y, z0, b)
    return 300


def second_order():
    # Two suffixes whose first usable derivative is j=2.
    p, k = 29, 3
    w, v = 5046, 927
    mod = p**k
    def jet(z):
        a, b, c = 0, 0, 0
        for t in range(v+1,w+1):
            e = val(t,p,k)
            power = p**(k-e)
            inv = pow(z*power+t//p**e, -1, mod)
            term = p**(k-1-e)*inv
            a += term
            b -= term*power*inv
            c += term*(power*inv)**2
        return (a % mod, b % mod, c % mod)
    assert jet(9) == (0, 0, 19343)
    assert val(19343, p, k) == 2
    roots = [z for z in range(p) if jet(z)[:2] == (0,0)]
    assert roots == [9]
    print("second_order_p29: z mod 29 =", roots, "jet mod 29^3 =", jet(9))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions.")
    total = Counter()
    print("p k inputs collisions positive_length higher_derivative")
    for p, top in [(3, 5), (5, 4), (7, 3), (11, 2), (13, 2)]:
        for k in range(1, top+1):
            stats = check_prefixes(p,k)
            print(p, k, stats["prefix_suffix_inputs"], stats["collisions"],
                  stats["positive_length"], stats["higher_derivative"])
            total.update(stats)
    for key in sorted(total):
        print(key, total[key])
    print("linearization_checks", sum(linearization(p,k) for p,k in
          [(3, 3), (5, 2), (7, 2), (11, 1), (13, 1)]))
    second_order()
    print("All checks passed.")
