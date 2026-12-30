"""Independent finite-field checks for the spacing and derivative bounds.
Run with Python 3.8+ and assertions enabled. No external data or packages.
"""
from collections import Counter, defaultdict
from math import isqrt, factorial
import sys


def primes_up_to(limit):
    for p in range(5, limit + 1, 2):
        if all(p % d for d in range(3, isqrt(p) + 1, 2)):
            yield p


def jets(p, length, x, r):
    """Low coefficients of product (x + i + T), 1 <= i <= length."""
    a = 1
    b = 0
    if r == 1:
        for t in range(x + 1, x + length + 1):
            a, b = a * t % p, (b * t + a) % p
        return [a, b]
    row = [1] + [0] * r
    for t in range(x + 1, x + length + 1):
        for k in range(r, 0, -1):
            row[k] = (row[k] * t + row[k - 1]) % p
        row[0] = row[0] * t % p
    return row


def fibres(p, stats):
    """Refine the fibres of the first r reciprocal moments, keeping all collisions."""
    inv = [0] + [pow(i, -1, p) for i in range(1, p)]
    fact = [1]
    deriv = [0]
    for t in range(1, p):
        deriv.append((deriv[-1] * t + fact[-1]) % p)
        fact.append((fact[-1] * t) % p)
    powers = [1] * p
    active = [list(range(p))]
    for r in range(1, p - 1):
        m = r // 2
        weight = (m + 1) * (r - m)
        assert weight == (r + 1)**2 // 4
        values = [0] * p
        for i in range(1, p):
            powers[i] = powers[i] * inv[i] % p
            values[i] = (values[i - 1] + powers[i]) % p
        new = []
        for group in active:
            blocks = defaultdict(list)
            for i in group:
                blocks[values[i]].append(i)
            for block in blocks.values():
                if len(block) < 2:
                    continue
                if block == [0, p - 1]:
                    continue
                new.append(block)
                count = Counter()
                for j, x in enumerate(block):
                    for y in block[j + 1:]:
                        h = y - x
                        if h == p - 1:
                            continue
                        assert p - 1 - h >= r + 1
                        assert h >= r + 1
                        assert h + m < p and h - 1 >= weight
                        count[h] += 1
                        stats[f'pairs_R{r}'] += 1
                        for t in range(m + 1):
                            if r == 1:
                                # Differentiate P_y(T) = P_x(T) P_h(x+T) at T = 0.
                                assert (deriv[y]*fact[x] - deriv[x]*fact[y]) % p == 0
                                stats['jet_centres'] += 1
                                continue
                            row = jets(p, h + m, x - t, r)
                            assert all(c == 0 for c in row[m + 1:]), (p, r, x, h, t)
                            stats['jet_centres'] += 1
                for h, n in count.items():
                    assert n * weight <= h - 1
                    stats['fibre_gap_bounds'] += 1
        active = new
        if not active:
            return


def endpoint(p, stats):
    """Check the doubling identity mod p^2 through j=min(32,p-3)."""
    modulus = p * p
    inv = [pow(i, -1, modulus) for i in range(1, p)]
    powers = inv[:]
    assert sum(a*a for a in inv[:p//2]) % p == 0
    r = 2
    for j in range(2, min(32, p - 3) + 1):
        powers = [a * b % modulus for a, b in zip(powers, inv)]
        upper = sum(a * b for a, b in zip(powers[p//2:], inv[p//2:])) % p
        assert (2 * (2**j - 1) * sum(powers) - p * j * upper) % modulus == 0
        if sum(powers) % modulus == 0:
            if j == r:
                r += 1
            assert upper == 0
            assert sum(a*b for a, b in zip(powers[:p//2], inv[:p//2])) % p == 0
        stats['doubling_identities'] += 1
    g = sum(inv[:p//2]) % p
    m = r // 2
    assert (m + 1) * (r - m) <= p//2 + m < p
    for t in range(m + 1):
        row = jets(p, p//2 + m, -t, r)
        for j in range(m + 1, r + 1):
            # Coefficient of T^j after multiplying by exp(-gT) mod T^(r+1).
            assert sum(c * pow(-g, j-i, p) * pow(factorial(j-i), -1, p)
                       for i, c in enumerate(row[:j+1])) % p == 0
        stats['half_interval_jet_centres'] += 1


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Please enable Python assertions')
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    stats = Counter()
    for p in primes_up_to(limit):
        stats['primes'] += 1
        fibres(p, stats)
        endpoint(p, stats)
    print('Range: 5 <= p <=', limit)
    for name in sorted(stats):
        print(name, stats[name])
    extra = Counter()
    endpoint(16843, extra)
    print('Supplementary endpoint check at 16843:', dict(extra))
    print('All checks passed.')
