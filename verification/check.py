"""Small integer partitions, heat bath and clock tests."""
from itertools import product
import numpy as np


def square(L):
    n = L*L
    states = list(product((-1, 1), repeat=n))
    edges = [(i, j) for i in range(n) for j in range(i)
             if (i-j == 1 and i//L == j//L) or i-j == L]

    def weight(x):
        return 4**sum(x[i] == x[j] for i, j in edges)

    weights = list(map(weight, states))
    joint = dict(zip(states, weights))
    for k in range(1, n+1):
        for prefix in product((-1, 1), repeat=k):
            fixed = sum(joint[prefix+tail] for tail in product((-1, 1), repeat=n-k))
            ghost = sum(weight(tuple(g*s for s in prefix)+tail)
                        for g in (-1, 1) for tail in product((-1, 1), repeat=n-k))
            assert ghost == 2*fixed
    p = np.asarray(weights, dtype=float)/sum(weights)
    G = np.sqrt(p)
    H = np.zeros((len(p), len(p)))
    for idx, x in enumerate(states):
        for i in range(n):
            if x[i] == 1:
                continue
            other = idx ^ (1 << (n-i-1))
            v = G[[idx, other]]
            H[np.ix_([idx, other], [idx, other])] += np.eye(2)-np.outer(v, v)/(v@v)
    assert np.linalg.norm(H@G) < 1e-12
    signs = np.array([1 if sum(x) >= 0 else -1 for x in states])
    diff = H*signs[:, None]*signs[None, :]-H
    assert np.all(diff[[abs(sum(x)) > 2 for x in states]] == 0)
    gap = np.linalg.eigvalsh(H)[1]
    test = G@diff@G / (1-(p@signs)**2)
    assert 0 < gap <= test+1e-12
    print(f"L={L}, unscaled gap {gap:.8f}, sign quotient {test:.8f}")


def clock(T, delta):
    pi = np.array([delta/T]*T + [1-delta])
    clean = np.zeros((T+1, T+1))
    for t in range(T):
        v = np.sqrt(pi[t:t+2])[::-1]*[1, -1]
        clean[t:t+2, t:t+2] += np.outer(v, v)/(v@v)
    wrong = clean.copy()
    wrong[0, 0] += 1
    assert np.linalg.norm(clean@np.sqrt(pi)) < 1e-13
    first = np.linalg.eigvalsh(clean)
    # An unpenalized wrong block duplicates the clean zero mode.
    assert abs(first[0]) < 1e-13
    gap = min(first[1], np.linalg.eigvalsh(wrong)[0])
    assert delta/(4*T*T) <= gap <= delta/T + 1e-13


if __name__ == "__main__":
    for L in (2, 3):
        square(L)
    for T, d in product((2, 3, 8, 25, 64), (0.4, 1e-2, 1e-5, 1e-8)):
        clock(T, d)
    print("20 clock comparisons passed")
