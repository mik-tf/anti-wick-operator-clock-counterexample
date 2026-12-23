#!/usr/bin/env python3
"""Certified failure of <0|F_eps(T_ell)|0> <= <0|T_tau|0> on cells of kappa.

Input: level files from level_certificate.py (windows [E1,E2] with weight w).
For a cell [k1,k2], s1 = s(k1), s2 = s(k2):
  * T_tau side: the integrands of <0|T_tau|0> increase in t and in s, so an
    upper Riemann sum at s2 (interval arithmetic) bounds the whole cell.
  * T_ell side: <0|F(T_ell)|0> >= w F(sqrt(s1) E1).
  * F(D) >= L  if  D_max(L) <= D.  D_max(L) is the length of Lemma 7 of the paper,
    bounded above on a bracket that holds a root u by a certified sign change.
The cell is certified with margin 10^m if D_max(10^m V / w) <= sqrt(s1) E1.
Untrusted floats only choose m and the bracket.  All checks use mpmath.iv.
Usage: echo K0 K1 K2 ... | clock_certificate.py OUT.json EPS LEVEL.json [LEVEL.json ...]
with EPS a fraction such as 1/10.
"""
import json, sys
from multiprocessing import Pool
from mpmath import iv, mp, mpf

if not __debug__:
    raise SystemExit("run without -O: the certificate checks are assert statements")

iv.prec = 400
mp.prec = 400


def hi(x): return mpf(x.b)
def lo(x): return mpf(x.a)


def s_of(kappa, eps):
    r = iv.sqrt(eps)
    return kappa * (r - eps + eps * r)


def vacuum_clock_upper(s, eps, n=1500):
    """Upper Riemann sum; None if the last factor is not positive."""
    h = iv.log(1 / eps) / 2
    full = 1 - s / (2 * h)
    if not lo(full) > 0:
        return None
    step, eh, q, tot = h / n, iv.sqrt(1 / (eps * full)), iv.exp(h / n), iv.mpf(0)
    e = iv.mpf(1)
    for i in range(1, n + 1):
        e *= q
        tot += e * (1 + eh) / iv.sqrt(1 - s * i / (2 * h * n))
    return hi(eps * step * tot)


def G(u, lam0):
    al = 1 - u
    r = lam0 * u / al
    b = r / (1 - r)
    return (b * iv.log(1 / u) - al * iv.log(1 + b)) / (al + b)


def D_max_upper(L, eps):
    with mp.workprec(400):          # the bracket search needs it; callers may lower mp.prec
        return _D_max_upper(L, eps)


def _D_max_upper(L, eps):
    lam0, Lam = iv.mpf(L) / eps, iv.log(1 / eps)
    top = 1 / (1 + mpf(lam0.mid))                 # u in (0, 1/(1+lam0))
    lo_f, hi_f = mpf(0), mpf(1)                   # u = top * f, bisection
    for _ in range(330):
        m = (lo_f + hi_f) / 2
        if m == lo_f or m == hi_f:
            break
        if mpf(G(iv.mpf(top * m), lam0).mid) > mpf(Lam.mid):
            hi_f = m
        else:
            lo_f = m
    c = (lo_f + hi_f) / 2
    d = c * mpf(2) ** -150
    u1, u2 = iv.mpf(top * (c - d)), iv.mpf(top * (c + d))
    assert hi(G(u1, lam0) - Lam) < 0 < lo(G(u2, lam0) - Lam), "bracket"
    u = iv.mpf([lo(u1), hi(u2)])
    al = 1 - u
    r = lam0 * u / al
    b = r / (1 - r)
    return hi(2 * iv.sqrt(al * b) / (al + b) * iv.log((1 + b) / u))


def margin(V, w, D, eps):
    """Largest m on a grid of 1/100 with a certified factor 10^m, or None."""
    ok = lambda m: D_max_upper(V / w * mpf(10) ** m * (1 + mpf(2) ** -300), eps) <= D
    a, b = 0, 1
    if not ok(mpf(0)):
        return None
    while ok(mpf(b)):
        a, b = b, 2 * b
    a, b = 100 * a, 100 * b
    while b - a > 1:
        c = (a + b) // 2
        a, b = (c, b) if ok(mpf(c) / 100) else (a, c)
    return a / 100


def load(paths):
    out = []
    for p in paths:
        for l in json.load(open(p))["levels"]:
            E1 = iv.mpf(l["energy_lower"])
            out.append((lo(E1), lo(iv.mpf(l["weight_lower"]))))
    return sorted(out)


def best(s1, s2, eps, levels):
    V = vacuum_clock_upper(s2, eps)
    res = (None, None)
    if V is None:
        return V, res
    for E1, w in levels:
        m = margin(V, w, lo(iv.sqrt(s1) * iv.mpf(E1)), eps)
        if m is not None and (res[0] is None or m > res[0]):
            res = (m, float(E1))
    return V, res


def one_cell(job):
    a, b, num, den, levels = job
    eps = iv.mpf(num) / den
    V, (m, E) = best(s_of(iv.mpf(a), eps), s_of(iv.mpf(b), eps), eps, levels)
    return {"cell": [a, b],
            "vacuum_clock_upper": None if V is None else mp.nstr(V * (1 + mpf(10) ** -10), 12),
            "log10_margin": m, "level": E}


if __name__ == "__main__":
    num, den = (int(x) for x in sys.argv[2].split("/"))
    levels = load(sys.argv[3:])
    grid = sys.stdin.read().split()
    with Pool(6) as pool:
        rows = pool.map(one_cell, [(a, b, num, den, levels) for a, b in zip(grid, grid[1:])], 1)
    for r in rows:
        print(r["cell"], r["vacuum_clock_upper"], r["log10_margin"], r["level"])
    bad = sum(r["log10_margin"] is None for r in rows)
    with open(sys.argv[1], "w") as f:
        json.dump({"eps": sys.argv[2], "cells": rows, "all_certified": bad == 0}, f, indent=1)
    print("ALL CERTIFIED" if not bad else "%d cells FAILED" % bad)
