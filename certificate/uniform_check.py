#!/usr/bin/env python3
"""The arithmetic of Theorem 1 (every eps in (0,1), 0.42 <= s/Lambda <= 1 - 10^-150).

Part A (proof step, mpmath.iv): with the level (E, w) of levels.json near 50,
  g(sigma) = sigma E^2/(4(1+theta)) + ln theta - theta/6 - 2 + ln w + ln(1-sigma)
is concave in sigma, so g > 0 on the whole interval if g > 0 at both ends.
Part B (sanity check, not used in the proof): the growth lemma
  D_max(L)^2 <= 4 (Lambda+d) (ln L + 2 - ln d + d/6),  0 < d <= Lambda,
against the closed form of Lemma 7 of the paper.
"""
import json, os
from mpmath import iv, mp, mpf
import clock_certificate as cc

if not __debug__:
    raise SystemExit("run without -O: the certificate checks are assert statements")

here = os.path.dirname(os.path.abspath(__file__))
l = json.load(open(os.path.join(here, "levels.json")))["levels"][-1]
E, w = iv.mpf(l["energy_lower"]), iv.mpf(l["weight_lower"])
assert E.a > 50 and w.a > iv.mpf("8.39e-110").b
E, w = iv.mpf(50), iv.mpf("8.39e-110")          # the rounded values quoted in the paper


def g(sigma, one_minus, theta):
    return sigma * E ** 2 / (4 * (1 + theta)) + iv.log(theta) - theta / 6 - 2 + iv.log(w) + iv.log(one_minus)


th = iv.mpf(1) / 200
tiny = iv.mpf(10) ** -150
for name, v in (("sigma = 0.42", g(iv.mpf(42) / 100, iv.mpf(58) / 100, th)),
                ("sigma = 1 - 10^-150", g(1 - tiny, tiny, th))):
    print("A.", name, mp.nstr(mpf(v.a), 10))
    assert v.a > 0

v = g(iv.mpf(1) / 2, iv.mpf(1) / 2, th) - 22 * iv.log(10)
u = g(1 - iv.mpf(10) ** -10, iv.mpf(10) ** -10, th) - 22 * iv.log(10)
print("A. constant 10^22 on [1/2, 1 - 10^-10]:", mp.nstr(mpf(v.a), 6), mp.nstr(mpf(u.a), 6))
assert v.a > 0 and u.a > 0

worst = None
for eps in ("0.9", "0.5", "0.1", "0.001", "1e-8"):
    e = iv.mpf(eps)
    Lam = iv.log(1 / e)
    for L in ("1.5", "10", "1e10", "1e60", "1e110"):
        D = cc.D_max_upper(mpf(L), e)
        for f in ("1", "0.3", "0.05", "0.005"):
            d = Lam * iv.mpf(f)
            bound = iv.sqrt(4 * (Lam + d) * (iv.log(iv.mpf(L)) + 2 - iv.log(d) + d / 6))
            q = mpf((iv.mpf(D) / bound).b)
            assert q < 1, (eps, L, f)
            worst = q if worst is None else max(worst, q)
print("B. largest D_max / bound over 100 cases:", mp.nstr(worst, 6))
print("ALL UNIFORM CHECKS PASS")
