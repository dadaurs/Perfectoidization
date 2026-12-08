"""Orders of products of roots of line products and of their p-power roots (mu^2).

    python scripts/loss_counterexample.py p i T m1[,m2] k:e:r [k:e:r ...]

The element is  H = x_1^m1 x_2^m2 * prod G_k^{e/p^r}  (G_k the line product over P^1(Z/p^k)).
Prints the least u-order over the slots of the lift of H^{1/p^i}, capped at T.
With i = 0 this is ord_B(H); with i = 1 it is the least order of the Frobenius
components of H (Q2-results, (1.1)).  Uses the engine of scripts/slot_orders.py.

Examples (notes/conjectures/Q2-bounded-loss-refuted.md):
    p=7:  H = G_1^3 x_1^4 :   7 0 52 4 1:3:0  -> 49 ;   7 1 8 4 1:3:0  -> 3
    p=5:  H = G_2 x_1^37  :   5 0 127 37 2:1:0 -> 126 ;  5 1 26 37 2:1:0 -> 19
"""
import sys
from slot_orders import Engine, FFTEngine, SlotRing


def element(p, i, D, mask, m, factors):
    """x_1^{m1/p^i} x_2^{m2/p^i} * prod G_k^{e/p^{r+i}} as a slot array with q = p^(i + max r)."""
    rmax = max([r for _, _, r in factors], default=0)
    q = p ** (i + rmax)
    R = SlotRing(p, q, D, mask)
    A = R.one()
    for k, e, r in factors:
        s = p ** (rmax - r)                            # W' = W^s = Z^{1/p^{r+i}}
        for _ in range(e):
            for b in range(p ** k):                    # W'_1^b - W'_2
                A = (R.mulW(A, b * s, 0) - R.mulW(A, 0, s)) % p
            for a in range(0, p ** k, p):              # W'_1 - W'_2^a, p | a
                A = (R.mulW(A, s, 0) - R.mulW(A, 0, a * s)) % p
    s = p ** rmax                                      # x_a^{1/p^i} = W_a^s - 1
    for _ in range(m[0]):
        A = (R.mulW(A, s, 0) - A) % p
    for _ in range(m[1]):
        A = (R.mulW(A, 0, s) - A) % p
    return A


if __name__ == '__main__':
    p, i, T = (int(a) for a in sys.argv[1:4])
    m = [int(a) for a in sys.argv[4].split(',')] + [0]
    factors = [tuple(int(c) for c in a.split(':')) for a in sys.argv[5:]]
    E = (FFTEngine if T > 90 else Engine)(p, T)
    A = element(p, i, E.D, E.mask, m, factors)
    o = E.orders(A)
    name = ' '.join(f'G_{k}^({e}/p^{r})' for k, e, r in factors) + f' x_1^{m[0]} x_2^{m[1]}'
    print(f'p={p}: least slot order of ({name})^(1/p^{i}) = {o.min()} (cap {T}); '
          f'slots at the minimum: {(o == o.min()).sum()} of {o.size}', flush=True)
