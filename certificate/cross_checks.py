#!/usr/bin/env python3
"""Non-interval cross checks of the formulas used by the certificates."""
from math import factorial
import numpy as np
from mpmath import mp, mpf, iv, quad, sqrt, exp, log, erf, pi, cos, sin, inf, hermite, linspace
import level_certificate as lc, clock_certificate as cc

if not __debug__:
    raise SystemExit("run without -O: the certificate checks are assert statements")
mp.dps = 30


def phi(x): return x * erf(x) + exp(-x * x) / sqrt(pi)


print("1. H_nm: gamma formula, polar quadrature, position-space quadrature")
H = lc.Matrix(12)
for a, b in ((0, 0), (0, 1), (1, 1), (1, 3), (2, 5)):
    n, m = 4 * a, 4 * b
    rad = quad(lambda r: r ** (n + m + 2) * exp(-r * r), linspace(0, 12, 13))
    ang = quad(lambda t: (abs(cos(t)) + abs(sin(t))) * cos((n - m) * t), linspace(0, 2 * pi, 17))
    polar = sqrt(2) * rad * ang / (pi * sqrt(mpf(factorial(n)) * factorial(m)))
    hn = lambda k, x: hermite(k, x) * exp(-x * x / 2) / sqrt(sqrt(pi) * mpf(2) ** k * factorial(k))
    pos = 2 * quad(lambda x: phi(x) * hn(n, x) * hn(m, x), linspace(-14, 14, 57))
    f = mpf(H(a, b).mid)
    print("  ", (n, m), mp.nstr(f, 18), mp.nstr(polar - f, 3), mp.nstr(pos - f, 3))
    assert abs(polar - f) < 1e-20 and abs(pos - f) < 1e-20

print("2. vacuum clock: closed one-dimensional form, phase-space integral, certified upper bound")
eps = mpf(1) / 10
for kap in (7, 8, 9):
    s = kap * (sqrt(eps) - eps + eps * sqrt(eps)); h = log(1 / eps) / 2
    one = eps * quad(lambda t: exp(t) / sqrt(1 - s * t / (2 * h * h))
                     + exp(h + t) / sqrt((1 - s / (2 * h)) * (1 - s * t / (2 * h * h))), [0, h])
    # phase-space weight e^{-(q^2+p^2)/2}/(2 pi); the p and q integrals factor
    gau = lambda c: quad(lambda q: exp(c * q * q - q * q / 2), [-inf, 0, inf]) / sqrt(2 * pi)
    two = eps * quad(lambda t: exp(t) * gau(s * t / (4 * h * h))
                     + exp(h + t) * gau(s / (4 * h)) * gau(s * t / (4 * h * h)), [0, h])
    V = cc.vacuum_clock_upper(cc.s_of(iv.mpf(kap), iv.mpf(1) / 10), iv.mpf(1) / 10)
    print("  ", kap, mp.nstr(one, 15), mp.nstr(two, 15), mp.nstr(V, 15))
    assert abs(one - two) < 1e-10 and one < V < one * 1.01

print("3. D_max: closed form of Lemma 7 against the Euler-Lagrange quadratures")
# Maximise D = int_0^Lam a dt at fixed tau = eps int_0^Lam e^t exp(c) dt, c' = a^2/4.
# With w(t) = (eps/4) int_t^Lam e^(u+c(u)) du stationarity is a w = mu (constant), and
# v = -w' as a function of w is v = eps/4 + (w0 - w) + (mu^2/4)(1/w - 1/w0), w0 = tau/4.
# So Lam = int_0^w0 dw/v and D = int_0^w0 mu dw/(w v): two quadratures, one unknown mu.
mp.prec = 100
eps = mpf(1) / 10; Lam = log(1 / eps)
for tau in (mpf("1.05"), mpf(2), mpf(10), mpf(10) ** 5, mpf(10) ** 20, mpf(10) ** 60):
    w0 = tau / 4
    def quads(mu):
        # w = w0 e^(-y); split at the scales where the integrand changes
        z = lambda y: -mp.expm1(-y)            # 1 - w/w0 without cancellation
        den = lambda y: exp(-y) * w0 * (eps / 4 + w0 * z(y)) + mu * mu / 4 * z(y)
        cut = sorted({mpf(0), mpf(1), mpf(5)} | {abs(log(w0 / q)) for q in (eps, mu, mu * mu / w0)})
        pts = []
        for y in cut + [cut[-1] + 60]:
            pts += [y] if not pts else [pts[-1] + (y - pts[-1]) * k / 6 for k in range(1, 7)]
        f = lambda y: (w0 * exp(-y)) ** 2 / den(y)
        g = lambda y: mu * w0 * exp(-y) / den(y)
        y0 = eps / 4 * w0 / (w0 * w0 + mu * mu / 4)     # width of the layer at w = w0
        geo = [mpf(0)]
        while y0 < pts[1]:                              # then 1/y decay: geometric cuts
            geo.append(y0)
            y0 *= 1000
        pts = geo + pts[1:]
        return quad(f, pts), quad(g, pts)
    # int dw/v decreases in mu, from log(1 + tau/eps) > Lam to 0: bracketed root in log mu
    top = log(w0) / 2 + 3
    while quads(exp(top))[0] > Lam:
        top += 3
    bot = top - 3
    while quads(exp(bot))[0] < Lam:
        bot -= 3
    a = exp(mp.findroot(lambda q: quads(exp(q))[0] - Lam, (bot, top), solver="anderson", tol=1e-22))
    D = quads(a)[1]
    C = cc.D_max_upper(tau, iv.mpf(1) / 10)
    print("   tau = %s: quadratures %s  closed form %s" % (mp.nstr(tau, 6), mp.nstr(D, 14), mp.nstr(C, 14)))
    assert abs(D - C) < 1e-9 * (1 + D)
print("ALL CROSS CHECKS PASS")
