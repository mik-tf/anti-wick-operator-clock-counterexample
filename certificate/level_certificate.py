#!/usr/bin/env python3
"""Certified lower bounds for the vacuum spectral weight of H = phi(Q) + phi(P).

Independent second implementation (it shares no code with
the first one).  For each requested level it certifies

    <0| 1_[mu-R, mu+R](H) |0>  >=  w      (untruncated operator H).

Method (resolvent, no eigenvector and no overlap estimate in the proof step):
  1. Matrix elements on span{e_n : n = 0 mod 4} from the polar-coordinate
     integral, in exact integers and one interval square root:
       H_nm = -4 sqrt(2/pi) (2k)!/(4^k k!) / ((j^2-1) sqrt(n! m!)),
       k = (n+m+2)/2,  j = m-n.
  2. A pole mu of the truncated resolvent is located by Newton iteration on the
     last pivot of an elimination (secular function).  Not trusted.
  3. x ~ (H - z)^(-1) e_0, z = mu + i g, from a complex elimination.  Not trusted.
  4. PROOF STEP, mpmath.iv only: r = e_0 - (H - z) x is enclosed on ALL rows
     (interval evaluation for n <= M, column-wise l^2 geometric tail beyond).
     H self-adjoint gives ||(H-z)^(-1)|| <= 1/g, so
       N := ||(H-z)^(-1) e_0|| >= ||x|| - ||r||/g,
     and N^2 = int dm_0(E)/((E-mu)^2+g^2) <= m_0(window)/g^2 + 1/R^2, hence
       m_0([mu-R, mu+R]) >= g^2 (N^2 - 1/R^2).
Usage: level_certificate.py OUT.json E:D [E:D ...]
"""
import json, sys, time
from math import factorial
import numpy as np
from mpmath import iv, mp, mpf

if not __debug__:
    raise SystemExit("run without -O: the certificate checks are assert statements")

BITS = 512
iv.prec = BITS
mp.prec = BITS
P = BITS                      # fixed-point fraction bits for the untrusted part
ONE = 1 << P
R = iv.mpf(1) / 100


def odd_gamma(k):             # (2k)!/(4^k k!) as an integer pair
    return factorial(2 * k) // factorial(k), 1 << (2 * k)


class Matrix:
    """Interval enclosures of H_nm, n, m = 0 mod 4 (indices n = 4a, m = 4b)."""

    def __init__(self, amax):
        self.f = [1 / iv.sqrt(iv.mpf(factorial(4 * a))) for a in range(amax + 1)]
        self.pref = -4 * iv.sqrt(2 / iv.pi)
        self.g = {}

    def gam(self, c):         # c = a + b, k = 2c + 1
        if c not in self.g:
            u, v = odd_gamma(2 * c + 1)
            self.g[c] = self.pref * iv.mpf(u) / iv.mpf(v)
        return self.g[c]

    def __call__(self, a, b):
        j = 4 * (a - b)
        return self.gam(a + b) * self.f[a] * self.f[b] / (j * j - 1)


def fix(x):                   # interval -> fixed-point midpoint (untrusted)
    return int(mp.nint(mpf(x.mid) * ONE))


def fmul(a, b):
    return (a * b) >> P


def eliminate(S):
    """In-place symmetric elimination; returns pivots and multiplier columns."""
    n = S.shape[0]
    piv, L = [], []
    for k in range(n - 1):
        d = S[k, k]
        col = S[k + 1:, k].copy()
        l = np.array([(c << P) // d for c in col], dtype=object)
        for i in range(k + 1, n):         # lower triangle only
            S[i, k + 1:i + 1] -= (l[i - k - 1] * col[:i - k]) >> P
        piv.append(d)
        L.append(l)
    piv.append(S[n - 1, n - 1])
    return piv, L


def locate(A, sigma):
    """Newton on the last pivot d(sigma) of A - sigma; d' = -||(y,1)||^2."""
    n = A.shape[0]
    for _ in range(8):
        S = A.copy()
        for i in range(n):
            S[i, i] -= sigma
        piv, L = eliminate(S)
        y = np.zeros(n, dtype=object)
        y[n - 1] = ONE
        for k in range(n - 2, -1, -1):
            y[k] = -(int(np.dot(L[k], y[k + 1:])) >> P)
        nrm = int(np.dot(y, y)) >> P
        step = (piv[-1] << P) // nrm
        sigma += step
        if abs(step) < 1 << (P // 2 - 60):   # quadratic: next error ~ step^2
            break
    return sigma, y, nrm


def csolve(A, mu, g):
    """Complex symmetric elimination: x with (A - mu - i g) x = e_last."""
    n = A.shape[0]
    Re, Im = A.copy(), np.zeros((n, n), dtype=object)
    for i in range(n):
        Re[i, i] -= mu
        Im[i, i] = -g
    # e_0 is ordered last: only the last pivot and back substitution are needed
    Lr, Li = [], []
    for k in range(n - 1):
        dr, di = Re[k, k], Im[k, k]
        q = dr * dr + di * di
        cr, ci = Re[k + 1:, k].copy(), Im[k + 1:, k].copy()
        lr = np.array([((a * dr + b * di) << P) // q for a, b in zip(cr, ci)], dtype=object)
        li = np.array([((b * dr - a * di) << P) // q for a, b in zip(cr, ci)], dtype=object)
        for i in range(k + 1, n):
            m = i - k
            a, b = lr[m - 1], li[m - 1]
            Re[i, k + 1:i + 1] -= (a * cr[:m] - b * ci[:m]) >> P
            Im[i, k + 1:i + 1] -= (a * ci[:m] + b * cr[:m]) >> P
        Lr.append(lr)
        Li.append(li)
    dr, di = Re[n - 1, n - 1], Im[n - 1, n - 1]
    q = dr * dr + di * di
    xr, xi = np.zeros(n, dtype=object), np.zeros(n, dtype=object)
    xr[n - 1], xi[n - 1] = (dr << 2 * P) // q, -(di << 2 * P) // q
    for k in range(n - 2, -1, -1):
        a, b = xr[k + 1:], xi[k + 1:]
        xr[k] = -((int(np.dot(Lr[k], a)) - int(np.dot(Li[k], b))) >> P)
        xi[k] = -((int(np.dot(Lr[k], b)) + int(np.dot(Li[k], a))) >> P)
    return xr, xi


def ivfix(t):
    return iv.mpf(int(t)) / iv.mpf(ONE)


def certify(E, D):
    t0 = time.time()
    na = D // 4 + 1                       # columns n = 0, 4, ..., 4(na-1)
    Ma = 2 * na + 10                      # rows evaluated in intervals: a < Ma
    H = Matrix(Ma + 1)
    order = list(range(na - 1, -1, -1))   # e_0 last
    A = np.zeros((na, na), dtype=object)
    for a in range(na):
        for b in range(a + 1):
            A[a, b] = A[b, a] = fix(H(a, b))
    Af = np.array([[float(mpf(int(t)) / ONE) for t in row] for row in A])
    lam, vec = np.linalg.eigh(Af)
    i = int(np.argmin(abs(lam - E)))
    jbig = int(np.argmax(abs(vec[:, i])))
    perm = [a for a in order if a != jbig] + [jbig]
    mu, y, nrm = locate(A[np.ix_(perm, perm)], int(mpf(lam[i]) * ONE))
    v0 = abs(mpf(int(y[perm.index(0)])) / ONE) / mp.sqrt(mpf(nrm) / ONE)
    g = int(v0 / 1000 * ONE)
    xr, xi = csolve(A[np.ix_(order, order)], mu, g)
    xr, xi = xr[::-1], xi[::-1]           # index a = n/4
    t1 = time.time()
    # ---------------- proof step: intervals only ----------------
    X, Y, m_, g_ = [ivfix(t) for t in xr], [ivfix(t) for t in xi], ivfix(mu), ivfix(g)
    r2 = iv.mpf(0)
    for a in range(Ma):
        sr = si = iv.mpf(0)
        for b in range(na):
            h = H(a, b)
            sr += h * X[b]
            si += h * Y[b]
        if a < na:                        # subtract z x
            sr -= m_ * X[a] - g_ * Y[a]
            si -= m_ * Y[a] + g_ * X[a]
        if a == 0:
            sr -= 1
        r2 += sr ** 2 + si ** 2
    # rows n = 4a, a >= Ma: |H_{n+4,m}/H_{n,m}| <= rho_m, decreasing in n
    n = 4 * Ma
    tail = iv.mpf(0)
    for b in range(na):
        m = 4 * b
        rho2 = (iv.mpf((n + m + 3) * (n + m + 5)) / 4) ** 2 / ((n + 1) * (n + 2) * (n + 3) * (n + 4))
        assert rho2.b < 1
        col = iv.sqrt(H(Ma, b) ** 2 / (1 - rho2))
        tail += col * iv.sqrt(X[b] ** 2 + Y[b] ** 2)
    res = iv.sqrt(r2) + tail
    xn = iv.sqrt(sum((p * p + q * q for p, q in zip(X, Y)), iv.mpf(0)))
    N = xn - res / g_
    assert N.a > 0, "resolvent error ratio %s: raise D" % mp.nstr(mpf((res / g_ / xn).b), 5)
    w = g_ ** 2 * (N ** 2 - 1 / R ** 2)
    assert w.a > 0, "window weight not positive"
    out = {
        "D": 4 * (na - 1), "rows": 4 * (Ma - 1),
        "energy_lower": mp.nstr(mpf((m_ - R).a) - mpf(10) ** -25, 30),
        "energy_upper": mp.nstr(mpf((m_ + R).b) + mpf(10) ** -25, 30),
        "weight_lower": mp.nstr(mpf(w.a) * (1 - mpf(10) ** -15), 20),
        "resolvent_error_ratio_upper": mp.nstr(mpf((res / g_ / xn).b), 5),
        "tail_share_upper": mp.nstr(mpf((tail / g_ / xn).b), 5),
        "seconds": [round(t1 - t0), round(time.time() - t1)],
    }
    print(json.dumps(out), flush=True)
    return out


if __name__ == "__main__":
    levels = [certify(float(e), int(d)) for e, d in (t.split(":") for t in sys.argv[2:])]
    with open(sys.argv[1], "w") as fh:
        json.dump({"bits": BITS, "R": "1/100", "levels": levels}, fh, indent=1)
