"""Example 3.5 of notes/lt-dual-diagonal-filtration.md: Theorem 3.3 fails for p < d.

p = 3, d = 4, mu = (2, 2, 17/3).  The cyclic carry order is L(mu) = 13, but the
exact expansion of x^mu in B (valid as long as no v_j^p occurs below the cut)
starts at u^12 with coefficient x_2^{2/3} w_0^2 w_1^2 w_2^2 v_2.
Usage: python hand_example.py
"""
from envelope import Envelope, VPowerError, naive_carry

p, d = 3, 4
env = Envelope(p, d, 2)
Q = env.Q
mu = (2 * Q, 2 * Q, 5 * Q + 2 * Q // 3)
print("cyclic carry (L, normal form):", naive_carry(p, d, mu, Q))
cut = 15
try:
    out = env.normal_form(0, mu, [0] * 3, [0] * 3, cut, strict=False)
except VPowerError as error:
    raise SystemExit("a power v_j^p occurs below u^%d: %s" % (cut, error))
print("expansion mod u^%d (terms (a, x-exponent in 1/%d, w-exponents, v-exponents): coefficient):" % (cut, Q))
for key in sorted(out):
    print(" ", key, out[key])
print("order:", Envelope.order(out, cut))
