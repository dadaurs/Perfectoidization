"""One variable: the Pochhammer basis pi_j(Z) = prod_{l<j} (Z - (1+q)^l) of F_p[[q]][Z] and the valuation
v(sum H_j pi_j) = min_j ( d(j) + p*ord_q(H_j)/(p-1) ),  d(j) = sum_l p^l floor(j/p^l)   (Theorem 1).
Test of (D+):  v(Z d/dZ pi_j) >= d(j) - p.

    python3 poch1.py p J
"""
import sys
import numpy as np
from math import comb
from fractions import Fraction

def d1(n, p):
    s, pw = 0, 1
    while n >= pw:
        s += pw * (n // pw); pw *= p
    return s

class Q:
    """polynomials in Z with coefficients in F_p[q]/q^prec: array (deg+1, prec)."""
    def __init__(self, p, prec):
        self.p, self.prec = p, prec
        self.qpow = {}
    def node(self, l):
        if l not in self.qpow:
            self.qpow[l] = np.array([comb(l, s) % self.p for s in range(self.prec)], dtype=np.int64)
        return self.qpow[l]
    def smul(self, a, b):
        return np.convolve(a, b)[:self.prec] % self.p
    def pi(self, j):
        P = np.zeros((1, self.prec), dtype=np.int64); P[0, 0] = 1
        for l in range(j):
            N = np.zeros((P.shape[0] + 1, self.prec), dtype=np.int64)
            N[1:] += P
            nd = self.node(l)
            for i in range(P.shape[0]):
                N[i] = (N[i] - self.smul(P[i], nd)) % self.p
            P = N % self.p
        return P
    def expand(self, G):
        """coefficients H_i of G in the Pochhammer basis (Newton/synthetic division)."""
        G = G.copy() % self.p
        deg = G.shape[0] - 1
        H = []
        # divide successively by (Z - node(l)): remainder is H_l
        cur = G
        for l in range(deg + 1):
            nd = self.node(l)
            # synthetic division of cur by (Z - nd)
            n = cur.shape[0]
            quo = np.zeros((max(n - 1, 0), self.prec), dtype=np.int64)
            carry = np.zeros(self.prec, dtype=np.int64)
            for i in range(n - 1, -1, -1):
                val = (cur[i] + self.smul(carry, nd)) % self.p
                if i > 0:
                    quo[i - 1] = val
                    carry = val
                else:
                    rem = val
            H.append(rem)
            cur = quo
            if cur.shape[0] == 0:
                break
        return H
    def val(self, G):
        p = self.p
        best = None
        for i, Hi in enumerate(self.expand(G)):
            nz = np.nonzero(Hi)[0]
            if nz.size == 0:
                continue
            v = Fraction(d1(i, p)) + Fraction(p * int(nz[0]), p - 1)
            if best is None or v < best[0]:
                best = (v, [(i, int(nz[0]), int(Hi[nz[0]]))])
            elif v == best[0]:
                best[1].append((i, int(nz[0]), int(Hi[nz[0]])))
        return best

if __name__ == '__main__':
    p, J = int(sys.argv[1]), int(sys.argv[2])
    prec = 3 * J + 10
    R = Q(p, prec)
    worst = None
    for j in range(1, J + 1):
        P = R.pi(j)
        dP = np.array([(i % p) * P[i] % p for i in range(P.shape[0])])
        b = R.val(dP)
        if b is None:
            continue
        drop = d1(j, p) - b[0]
        if worst is None or drop > worst[0]:
            worst = (drop, j)
        if drop > p:
            print('VIOLATION j', j, 'd(j)', d1(j, p), 'v(delta pi_j)', b[0])
    print('p', p, 'J', J, 'max drop d(j) - v(delta pi_j) =', worst)
