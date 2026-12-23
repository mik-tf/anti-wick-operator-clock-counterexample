---
title: "Anti-Wick ordering does not restore the operator clock bound on a null cone"
description: "In the one-mode quantized null-cone clock model with anti-Wick (Berezin-Toeplitz) ordering, the untruncated operator inequality F_eps(T_ell) <= T_tau is false on the vacuum for every eps in (0,1) and every s with 0.42 <= s/Lambda <= 1 - 10^(-150). The proof combines an elementary growth bound for F_eps with one interval-certified spectral window of phi(Q)+phi(P)."
author: "Michaël Perreault"
date: "2026-12-23"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - \newtheorem{proposition}{Proposition}
header_title: "Anti-Wick ordering and the operator clock bound"
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** On a null cone, the affine clock $\tau$ of a light beam bounds its conformal length $\ell$ through a sharp increasing convex function, $\tau \ge F_\varepsilon(\ell)$. In the one-mode quantization of this bound, Weyl ordering keeps the inequality for expectation values but breaks it as an operator inequality. Anti-Wick ordering is a natural candidate for repairing this, since it is positive and removes the kink responsible for the Weyl failure. We prove that it does not, on a large explicit range of the bracket scale. Let $T_\tau$ and $T_\ell$ be the self-adjoint anti-Wick operators of $\tau$ and $\ell$, let $\Lambda = \ln(1/\varepsilon)$, and let $s$ be the bracket scale, so that the vacuum has finite clock expectation exactly when $s < \Lambda$. For every $\varepsilon \in (0,1)$ and every $s$ with $0.42 \le s/\Lambda \le 1 - 10^{-150}$, the inequality $F_\varepsilon(T_\ell) \le T_\tau$ is false, and the vacuum is a counterexample. No truncation is involved. The proof has two parts: an elementary lower bound for the growth of $F_\varepsilon$, uniform in $\varepsilon$, and a single computer-assisted statement, that the vacuum spectral measure of $\phi(Q)+\phi(P)$ gives weight at least $8.39 \times 10^{-110}$ to energies above $50$. That statement is certified in interval arithmetic through the resolvent. At $\varepsilon = 0.1$ and $s = \kappa(\sqrt\varepsilon - \varepsilon + \varepsilon^{3/2})$ with $\kappa \in [6.8, 9.25]$, a separate cell-by-cell certificate shows that even $F_\varepsilon(T_\ell) \le 10^{86}\, T_\tau$ fails.

**Keywords.** Anti-Wick quantization; Berezin-Toeplitz operators; operator inequalities; spectral measure; resolvent bounds; interval arithmetic; null cone.

*Version v1.0.1, 2026-12-23. DOI: [10.5281/zenodo.25582442](https://doi.org/10.5281/zenodo.25582442). CC BY 4.0.*

# Introduction {#sec.intro}

Along a vacuum null cone in general relativity, the affine clock $\tau$ of a light beam controls its conformal hyperbolic length $\ell$: there is a sharp, increasing, convex function $F_\varepsilon$ with $\tau \ge F_\varepsilon(\ell)$ [Per26a]. It grows like a Gaussian, $\ln F_\varepsilon(\ell) \sim \ell^2/(4\Lambda)$, where $\Lambda = \ln(1/\varepsilon)$.

A one-mode quantization of this bound was introduced in [Per26b]. The shear mode becomes a canonical pair $[Q,P] = i$, and a bracket scale $s$, proportional to a Planck area ratio $\kappa$, multiplies the quadratic terms. In Weyl ordering $\ell$ becomes $\sqrt{s}\,(|Q|+|P|)$. The bound then holds for expectation values in every state, but the operator inequality fails on the vacuum for every $\kappa > 0$. The cause is the kink of $|x|$ at zero: it gives the vacuum a power-law spectral tail, which $F_\varepsilon$ amplifies to infinity.

Whether anti-Wick ordering repairs the operator inequality was left open in [Per26b]. There are good reasons to hope so. Anti-Wick ordering is positive. It replaces $|x|$ by an entire function $\phi(x)$, so the kink is gone. In [Per26c] it was shown to restore two operator statements: the quadratic-form bound by the anti-Wick operator of $F_\varepsilon(\ell)$, and a family of inequalities quadratic in the length operator. The same paper showed that the functional-calculus inequality fails for a matrix truncated at Fock level $160$, and left the untruncated operators open. A truncated failure does not settle them, because $F_\varepsilon$ grows so fast that a truncation error cannot be neglected without proof.

Here we settle the untruncated question on a large explicit range of parameters. Write $T_\tau$ and $T_\ell$ for the self-adjoint anti-Wick operators of $\tau$ and $\ell$ (Section 2) and $|0\rangle$ for the vacuum.

```{=latex}
\begin{theorem}[Failure of the operator clock bound]\label{thm:1}
```

Let $\varepsilon \in (0,1)$, $\Lambda = \ln(1/\varepsilon)$, and let $\sigma = s/\Lambda$ satisfy $0.42 \le \sigma \le 1 - 10^{-150}$. Then

$$
\langle 0 | F_\varepsilon(T_\ell) | 0 \rangle > \langle 0 | T_\tau | 0 \rangle ,
$$

where the right side is finite and the left side may be $+\infty$. Hence the inequality $F_\varepsilon(T_\ell) \le T_\tau$ is false. If moreover $1/2 \le \sigma \le 1 - 10^{-10}$, then $F_\varepsilon(T_\ell) \le C\, T_\tau$ is false for every $C \le 10^{22}$.

```{=latex}
\end{theorem}
```

<!-- statement
id: thm.clock
label: PROVED
certificate: certificate/levels.json
-->

At $\varepsilon = 0.1$, with the convention $s = \kappa(\sqrt\varepsilon - \varepsilon + \varepsilon^{3/2})$ of [Per26b], the range contains $3.91 \le \kappa \le (1-10^{-150})\,\kappa_*$, where $\kappa_* = 9.2902\ldots$ is the value at which $s = \Lambda$. The proof uses one computer-assisted input (Proposition 1), which does not depend on $\varepsilon$ or $s$. Everything else is elementary.

The mechanism is simple. The operator $\phi(Q)+\phi(P)$ still puts a small but nonzero amount of vacuum weight at high energy. A lower bound on that weight at one well-chosen energy, multiplied by the value of $F_\varepsilon$ there, already exceeds the whole vacuum expectation of $T_\tau$. No information about the asymptotic tail is needed, in contrast with the Weyl case.

**Relation to known results.** Anti-Wick symbols go back to Berezin [Ber72, Ber74]. For convex $f$ the Berezin-Lieb inequalities compare $f(T_g)$ with $T_{f(g)}$ under the trace [Ber72, Lie73, Sim80]. As an operator inequality, $f(T_g) \le T_{f(g)}$ holds when $f$ is operator convex: this is the Jensen inequality for compressions and positive maps [Dav57, Cho74, HP03], and an operator version of the Berezin-Lieb inequality is used in [Sol06]. For a convex function that is not operator convex, the inequality is known to fail for some compression. So a failure for $F_\varepsilon$ is not surprising in itself. The general theory does not decide it for one fixed quantization map and one fixed symbol, and it gives no state and no size. What is new here is a proof for the operators $T_\ell$ and $T_\tau$ themselves, without truncation, on the vacuum, with an explicit range and explicit constants. Searches made on 22 December 2026 of the web, of preprints, of zbMATH Open (titles only) and of the Lean Zulip chat (live search, 23 December 2026) found no earlier result of this kind. MathSciNet and Google Scholar were not searched.

Section 2 defines the operators and states what the inequality means for unbounded operators. Section 3 certifies the spectral window. Section 4 bounds the vacuum clock from above and $F_\varepsilon$ from below. Section 5 proves Theorem 1. Section 6 reports a separate cell-by-cell certificate with much larger margins. Section 7 describes the algebra checked in Lean.

# Operators and domains {#sec.operators}

**Classical data.** Fix $\varepsilon \in (0,1)$, $\Lambda = \ln(1/\varepsilon)$, $h = \Lambda/2$ and $s > 0$. Following [Per26b] with one mode, let $\ell(q,p) = \sqrt{s}\,(|q|+|p|)$ and

$$
\tau(q,p) = \varepsilon \int_0^h e^t \exp\!\Big(\frac{st}{4h^2} q^2\Big)\,dt + \varepsilon \int_0^h e^{h+t} \exp\!\Big(\frac{s}{4h} q^2 + \frac{st}{4h^2} p^2\Big)\,dt .
$$

The function $F_\varepsilon$ is defined on $[0,\infty)$ by

$$
F_\varepsilon(D) = \inf\Big\{ \varepsilon \int_0^\Lambda e^{t + c(t)}\,dt \; : \; a \ge 0,\ \int_0^\Lambda a\,dt = D,\ c(t) = \frac14\int_0^t a^2\,du \Big\}.
$$

It is increasing, convex and finite [Per26a, Theorem 1]. The proofs below use only this definition and the fact that $F_\varepsilon$ is nondecreasing. That fact is immediate: replacing $a$ by $ra$ with $0 \le r \le 1$ lowers $c$ and hence the clock.

**Anti-Wick operators.** On $\mathcal H = L^2(\mathbb R)$ let $[Q,P] = i$, let $e_0 = |0\rangle, e_1, e_2, \ldots$ be the Hermite basis, and let $|\alpha\rangle$ with $\alpha = (q+ip)/\sqrt2$ be the coherent states. The Bargmann map

$$
V : \mathcal H \to L^2(\mathbb R^2, dq\,dp), \qquad (V\psi)(q,p) = (2\pi)^{-1/2}\langle\alpha|\psi\rangle
$$

is an isometry. For a measurable $f \ge 0$, finite almost everywhere, define the quadratic form

$$
t_f[\psi] = \big\| \sqrt f\, V\psi \big\|^2 = \int f\, |V\psi|^2\,dq\,dp, \qquad D(t_f) = \{\psi : \sqrt f\, V\psi \in L^2\}.
$$

```{=latex}
\begin{lemma}[Domains]\label{lem:1}
```

(a) $t_f$ is a closed nonnegative form. If $D(t_f)$ is dense, there is a unique self-adjoint operator $T_f \ge 0$ with $D(T_f^{1/2}) = D(t_f)$ and $t_f[\psi] = \|T_f^{1/2}\psi\|^2$.

(b) If $D(t_f)$ is dense and $v \in \mathcal H$ satisfies $fVv \in L^2$, then $v \in D(T_f)$ and $T_f v = V^*(f Vv)$.

(c) Every finite linear combination of the $e_n$ lies in $D(T_\ell)$. For $s < \Lambda$ every such vector lies in $D(t_\tau)$. The vacuum lies in $D(t_\tau)$ if and only if $s < \Lambda$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.domains
label: PROVED
-->

```{=latex}
\begin{proof}
```

(a) Multiplication by $\sqrt f$ on its natural domain is a closed operator, and $V$ is bounded, so $\sqrt f\,V$ is closed on $D(t_f)$. Hence $t_f$ is closed, and the representation theorems for closed forms apply [Kat95, Chapter VI, Theorems 2.1 and 2.23].

(b) If $fVv \in L^2$ then $f|Vv|^2 = (fVv)\overline{Vv}$ is integrable, so $v \in D(t_f)$. For $w \in D(t_f)$ the polarized form is $t_f(w,v) = \langle Vw, fVv\rangle = \langle w, V^*(fVv)\rangle$. This is bounded in $w$, so $v \in D(T_f)$ with the stated value.

(c) For a finite combination $v$, $|Vv|^2$ is a polynomial times $e^{-(q^2+p^2)/2}$. As $\ell$ has linear growth, $\ell Vv \in L^2$ and (b) applies. In $\tau$ the coefficients of $q^2$ and $p^2$ in the exponents are at most $s/(4h) = s/(2\Lambda)$. If $s < \Lambda$ this is below $1/2$, so $t_\tau[v] < \infty$. If $s \ge \Lambda$, the second term of $\tau$ is at least a positive multiple of $e^{q^2/2}$, and $t_\tau[e_0] = \infty$.

```{=latex}
\end{proof}
```

From now on $s < \Lambda$, and $T_\ell$, $T_\tau$ are the operators $T_f$ for $f = \ell$ and $f = \tau$. Both forms are densely defined by (c). We write $T_\ell = \sqrt s\, H$, where $H$ is the operator of the symbol $|q|+|p|$. On finite combinations of the $e_n$,

$$
H = \phi(Q)+\phi(P), \qquad \phi(x) = \frac{1}{\sqrt\pi}\int |x-u|\,e^{-u^2}\,du = x\,\mathrm{erf}(x) + \frac{e^{-x^2}}{\sqrt\pi},
$$

because the anti-Wick operator of a function of one quadrature is the Gaussian average of that function, evaluated on the quadrature [Ber74]. The proof uses only $H = H^* \ge 0$ and the action of $H$ on finite combinations. It does not need them to form a core. (They do: all derivatives of $\phi$ of order at least one are bounded, and Nelson's commutator theorem with the harmonic oscillator applies [RS75, Theorem X.37].)

**Meaning of the inequality.** Since $F_\varepsilon \ge 0$ is monotone, hence Borel, $F_\varepsilon(T_\ell)$ is defined by the functional calculus as a nonnegative self-adjoint operator. For nonnegative self-adjoint $A$ and $B$, the statement $A \le B$ means $D(B^{1/2}) \subset D(A^{1/2})$ and $\|A^{1/2}\psi\| \le \|B^{1/2}\psi\|$ for $\psi \in D(B^{1/2})$. It is equivalent to require the inequality only on a form core of $B$, since $A^{1/2}$ is closed. For a unit vector $\psi$ we write $\langle\psi|A|\psi\rangle = \int \lambda\,d\mu_\psi(\lambda) \in [0,+\infty]$ with $\mu_\psi$ the spectral measure of $A$. As $|0\rangle \in D(T_\tau^{1/2})$, a strict inequality $\langle 0|F_\varepsilon(T_\ell)|0\rangle > \langle 0|T_\tau|0\rangle$ refutes $F_\varepsilon(T_\ell)\le T_\tau$. It does so also when the left side is infinite, because then $|0\rangle \notin D(F_\varepsilon(T_\ell)^{1/2})$ and the domain inclusion fails. No separate finiteness argument for $F_\varepsilon(T_\ell)$ is needed.

# A certified spectral window {#sec.window}

Let $m_0$ be the spectral measure of $H$ in the vacuum, a probability measure on $[0,\infty)$.

```{=latex}
\begin{lemma}[Matrix elements]\label{lem:2}
```

The closed span of $\{e_n : n \equiv 0 \bmod 4\}$ reduces $H$. For $n, m \equiv 0 \bmod 4$,

$$
\langle e_n | H | e_m \rangle = -\frac{4\sqrt2}{\pi}\; \frac{\Gamma\big(\tfrac{n+m+3}{2}\big)}{\big((n-m)^2-1\big)\sqrt{n!\,m!}} .
$$

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.matrix
label: PROVED
-->

```{=latex}
\begin{proof}
```

In polar coordinates $\alpha = re^{i\theta}$ one has $dq\,dp = 2r\,dr\,d\theta$, $|q|+|p| = \sqrt2\,r(|\cos\theta|+|\sin\theta|)$, and $(Ve_n)(q,p) = (2\pi)^{-1/2}\,\bar\alpha^n e^{-r^2/2}/\sqrt{n!}$. By Lemma 1(b) the matrix element is

$$
\frac{1}{2\pi\sqrt{n!\,m!}}\int_0^\infty 2\sqrt2\, r^{n+m+2}e^{-r^2}\,dr \int_0^{2\pi} e^{i(n-m)\theta}\,(|\cos\theta|+|\sin\theta|)\,d\theta .
$$

The radial integral is $\sqrt2\,\Gamma((n+m+3)/2)$. With $j = n-m \equiv 0 \bmod 4$ the angular integral equals $-8/(j^2-1)$. This gives the formula. The symbol is invariant under $\theta \mapsto \theta + \pi/2$. This rotation is implemented by the unitary $e_n \mapsto i^n e_n$, which therefore preserves the form of $H$ and commutes with $H$. Its eigenspaces reduce $H$, and the eigenspace for the eigenvalue $1$ is the stated one.

```{=latex}
\end{proof}
```

```{=latex}
\begin{lemma}[Row tail]\label{lem:3}
```

Let $m, n \equiv 0 \bmod 4$ with $n \ge m+2$, and

$$
\rho_{n,m}^2 = \frac{\big((n+m+3)(n+m+5)/4\big)^2}{(n+1)(n+2)(n+3)(n+4)} .
$$

Then $\rho_{n,m} < 1$, $\rho_{n',m} \le \rho_{n,m}$ for $n' \ge n$, and

$$
\sum_{n' \ge n,\ n' \equiv 0\,(4)} |\langle e_{n'}|H|e_m\rangle|^2 \le \frac{|\langle e_n|H|e_m\rangle|^2}{1-\rho_{n,m}^2} .
$$

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.rowtail
label: PROVED
-->

```{=latex}
\begin{proof}
```

By Lemma 2, the ratio $|\langle e_{n+4}|H|e_m\rangle|/|\langle e_n|H|e_m\rangle|$ equals $\rho_{n,m}$ times $((n-m)^2-1)/((n+4-m)^2-1) < 1$. As $m \le n-2$, we have $(n+m+3)(n+m+5) \le (2n+1)(2n+3)$. This is less than $4(n+1)(n+2)$ and less than $4(n+3)(n+4)$, so $\rho_{n,m}^2 < 1$. For monotonicity in $n$, write

$$
\rho_{n,m}^2 = \frac1{16}\cdot\frac{(n+m+3)^2}{(n+1)(n+2)}\cdot\frac{(n+m+5)^2}{(n+3)(n+4)} .
$$

The logarithmic derivative of the first fraction is $\frac{2}{n+m+3} - \frac1{n+1} - \frac1{n+2}$, which is negative because $n+m+3 > n+2$. The second is treated in the same way, using $n+m+5 > n+4$. The sum is therefore dominated by a geometric series with ratio $\rho_{n,m}^2$.

```{=latex}
\end{proof}
```

```{=latex}
\begin{lemma}[Resolvent window]\label{lem:4}
```

Let $\mu \in \mathbb R$, $g > 0$, $R > 0$, $z = \mu+ig$. Let $x$ be a finite combination of the $e_n$, $r = e_0 - (H-z)x$, and suppose $N := \|x\| - \|r\|/g > 0$. Then

$$
m_0\big([\mu-R,\mu+R]\big) \ge g^2\Big(N^2 - \frac1{R^2}\Big).
$$

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.window
label: PROVED
-->

```{=latex}
\begin{proof}
```

Since $H = H^*$, $\|(H-z)^{-1}\| \le 1/g$. From $(H-z)^{-1}e_0 = x + (H-z)^{-1}r$ we get $\|(H-z)^{-1}e_0\| \ge N$. By the spectral theorem

$$
N^2 \le \int \frac{dm_0(E)}{(E-\mu)^2+g^2} \le \frac{m_0([\mu-R,\mu+R])}{g^2} + \frac{1}{R^2}.
$$

```{=latex}
\end{proof}
```

Lemma 4 is rigorous for any trial vector $x$, however it was found. It needs no eigenvalue, no eigenvector and no statement about the nature of the spectrum. The vector $x$ is supported on $n \le M$, but the residual $r$ is taken for the untruncated $H$ and so has infinitely many components. Components up to a row beyond $2M$ are enclosed one by one. The remaining ones are bounded by Lemma 3 and the triangle inequality over the columns.

```{=latex}
\begin{proposition}[Level certificate, computer-assisted]\label{prop:1}
```

There is a closed interval $J \subset (50, 50.05)$ with $m_0(J) \ge 8.39 \times 10^{-110}$.

```{=latex}
\end{proposition}
```

<!-- statement
id: prop.level
label: PROVED
certificate: certificate/levels.json
-->

```{=latex}
\begin{proof}
```

Lemma 4 is applied with $R = 1/100$, $M = 5900$ and exact dyadic rationals $\mu$, $g$ and $x$. The matrix elements, the residual norm (rows $n \le 11844$ individually, the rest by Lemma 3) and the final bound are evaluated in outward-rounded interval arithmetic with $512$ bits. The result is the last row of Table 1.

```{=latex}
\end{proof}
```

| $\mu$ (rounded) | $M$ | lower end of window | certified weight | $\Vert r\Vert/(g\Vert x\Vert)$ |
|:--|--:|:--|:--|:--|
| 24.0961375 | 1440 | 24.0861375 | $6.886\times10^{-49}$ | 0.030 |
| 27.5055091 | 1800 | 27.4955091 | $9.949\times10^{-58}$ | 0.36 |
| 31.9444333 | 2400 | 31.9344332 | $1.493\times10^{-67}$ | 0.20 |
| 39.9812439 | 3900 | 39.9712439 | $1.636\times10^{-87}$ | 0.0014 |
| 50.0327747 | 5900 | 50.0227747 | $8.391\times10^{-110}$ | 0.00042 |

: Certified vacuum weights of windows of half-width $1/100$. Weights are rounded down and error quotients up. Only the last row is used in Theorem 1.

The trial data come from an untrusted fixed-point computation: $\mu$ from a Newton iteration on the last pivot of an elimination, and $x$ from a complex elimination with $z = \mu + ig$. An error there could only lower the certified weight or make the certificate fail.

# Two bounds {#sec.bounds}

```{=latex}
\begin{lemma}[Vacuum clock]\label{lem:5}
```

For $0 < s < \Lambda$ and $\sigma = s/\Lambda$,

$$
\langle 0|T_\tau|0\rangle = \varepsilon\int_0^h \Big[ \frac{e^t}{\sqrt{1-\sigma t/h}} + \frac{e^{h+t}}{\sqrt{(1-\sigma)(1-\sigma t/h)}} \Big]dt \le \frac{1-\varepsilon}{1-\sigma}.
$$

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.vacuum
label: PROVED
-->

```{=latex}
\begin{proof}
```

Under $|Ve_0|^2 = e^{-(q^2+p^2)/2}/(2\pi)$ the variables $q$ and $p$ are independent standard Gaussians, and $e^{cq^2}$ has mean $(1-2c)^{-1/2}$ for $c < 1/2$. Here $2c = st/(2h^2) = \sigma t/h$ or $2c = s/(2h) = \sigma$. This gives the formula by Tonelli's theorem. Since $0 \le t/h \le 1$ and $0<1-\sigma<1$, the factors multiplying $e^t$ and $e^{h+t}$ are at most $1/(1-\sigma)$. Finally $\varepsilon\int_0^h (e^t+e^{h+t})\,dt = \varepsilon(e^\Lambda-1) = 1-\varepsilon$.

```{=latex}
\end{proof}
```

```{=latex}
\begin{lemma}[Growth of $F_\varepsilon$]\label{lem:6}
```

For every $D \ge 0$ and every $d$ with $0 < d \le \Lambda$,

$$
F_\varepsilon(D) \ge \exp\!\Big( \frac{D^2}{4(\Lambda+d)} - 2 + \ln d - \frac d6 \Big).
$$

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.growth
label: PROVED
-->

```{=latex}
\begin{proof}
```

Take $a \ge 0$ with $\int_0^\Lambda a = D$, let $c$ be as in the definition of $F_\varepsilon$, and let $L = \varepsilon\int_0^\Lambda e^{t+c(t)}dt$. We may assume $L < \infty$. As $c$ is nondecreasing and $\varepsilon e^\Lambda = 1$, for $0 \le t < \Lambda$

$$
L \ge \varepsilon\, e^{c(t)}\int_t^\Lambda e^u\,du = e^{c(t)}\big(1-e^{-(\Lambda-t)}\big).
$$

With $u = \Lambda-t$ and $1-e^{-u} = 2e^{-u/2}\sinh(u/2) \ge u\,e^{-u/2}$, this gives

$$
c(\Lambda-u) \le \ln L - \ln u + \frac u2 , \qquad 0 < u \le \Lambda. \tag{1}
$$

Let $\chi(t) = 1$ for $t \le \Lambda-d$ and $\chi(t) = ((\Lambda-t)/d)^{1/2}$ for $\Lambda-d \le t \le \Lambda$. Then $\int_0^\Lambda dt/\chi = (\Lambda-d)+2d = \Lambda+d$. Since $a = 2\sqrt{c'}$ almost everywhere, the Cauchy-Schwarz inequality gives

$$
D^2 = 4\Big(\int_0^\Lambda \sqrt{c'\chi}\,\frac{dt}{\sqrt \chi}\Big)^2 \le 4(\Lambda+d)\int_0^\Lambda c'\chi\,dt .
$$

By (1), $c$ is finite on $[0,\Lambda)$, so it is absolutely continuous on $[0,\Lambda-\delta]$ for $\delta > 0$. Integrate by parts there and let $\delta \to 0$. The boundary terms vanish, because $c(0) = 0$ and $c(\Lambda-\delta)\,\chi(\Lambda-\delta) \to 0$ by (1). Therefore

$$
\int_0^\Lambda c'\chi\,dt = \int_0^d c(\Lambda-u)\,\frac{u^{-1/2}}{2\sqrt d}\,du .
$$

The weight $u^{-1/2}/(2\sqrt d)$ is a probability density on $(0,d)$, under which $-\ln u$ has mean $2-\ln d$ and $u/2$ has mean $d/6$. By (1), $D^2 \le 4(\Lambda+d)(\ln L + 2 - \ln d + d/6)$. Solve for $L$ and take the infimum over $a$.

```{=latex}
\end{proof}
```

For fixed small $d$ the leading coefficient $1/(4(\Lambda+d))$ is close to the true value $1/(4\Lambda)$, at the price of a constant factor, which is harmless here.

# Proof of Theorem 1 {#sec.proof}

```{=latex}
\begin{proof}[Proof of Theorem \ref{thm:1}]
```

**Weight times value.** Let $J$ be the interval of Proposition 1, $E = 50$ and $w = 8.39\times10^{-110}$. Since $F_\varepsilon$ is nonnegative and nondecreasing, and $T_\ell = \sqrt s\,H$,

$$
\langle 0|F_\varepsilon(T_\ell)|0\rangle = \int F_\varepsilon(\sqrt s\,\lambda)\,dm_0(\lambda) \ge m_0(J)\,F_\varepsilon(\sqrt s\,E) \ge w\,F_\varepsilon(\sqrt s\,E).
$$

**Choice of $d$.** Let $\theta = 1/200$ and apply Lemma 6 with $D = \sqrt s\,E$ and $d = \theta\min(\Lambda,1)$. Then $d \le \theta$ and $\Lambda+d \le (1+\theta)\Lambda$, so $D^2/(4(\Lambda+d)) \ge \sigma E^2/(4(1+\theta))$. Also $\min(\Lambda,1) \ge 1-e^{-\Lambda} = 1-\varepsilon$, so $d/(1-\varepsilon) \ge \theta$. Combining with Lemma 5,

$$
\ln\frac{w\,F_\varepsilon(\sqrt s\,E)}{\langle0|T_\tau|0\rangle} \ge G(\sigma) := \frac{\sigma E^2}{4(1+\theta)} + \ln\theta - \frac\theta6 - 2 + \ln w + \ln(1-\sigma).
$$

The right side does not depend on $\varepsilon$.

**Endpoints.** $G$ is concave on $(0,1)$, being the sum of an affine function and $\ln(1-\sigma)$. It is therefore positive on an interval as soon as it is positive at both ends. Interval arithmetic gives

$$
G(0.42) \ge 2.19, \qquad G(1-10^{-150}) \ge 18.04 .
$$

The signs can also be checked in exact integers. At $\sigma = 0.42$ and $\sigma = 1-10^{-150}$ the sum $\sigma E^2/(4(1+\theta)) - 2 - \theta/6$ is at least $259$ and $619$, and since $e > 2.718$ it is enough that

$$
2.718^{259}\cdot\tfrac{1}{200}\cdot 8.39\cdot10^{-110}\cdot 0.58 > 1, \qquad 2.718^{619}\cdot\tfrac{1}{200}\cdot 8.39\cdot10^{-110}\cdot10^{-150} > 1 .
$$

This proves the first claim, by the discussion of the meaning of the inequality in Section 2.

**With a constant.** For $C \le 10^{22}$ it is enough that $G(\sigma) > 22\ln 10$. By concavity this again reduces to the endpoints, where $G(1/2) - 22\ln10 \ge 1.13$ and $G(1-10^{-10}) - 22\ln10 \ge 289$.

```{=latex}
\end{proof}
```

```{=latex}
\begin{corollary}[Failure of the Jensen inequality]\label{cor:1}
```

For $\varepsilon$ and $\sigma$ as in Theorem 1, the inequality $F_\varepsilon(T_\ell) \le T_{F_\varepsilon(\ell)}$ is false, and the vacuum is a counterexample.

```{=latex}
\end{corollary}
```

<!-- statement
id: cor.jensen
label: PROVED
-->

```{=latex}
\begin{proof}
```

Fix $(q,p)$ and let $a = \sqrt s\,|q|/h$ on $[0,h]$ and $a = \sqrt s\,|p|/h$ on $(h,\Lambda]$. Then $\int_0^\Lambda a\,dt = \ell(q,p)$, and the value of the functional in the definition of $F_\varepsilon$ is exactly $\tau(q,p)$. Hence $F_\varepsilon(\ell) \le \tau$ pointwise, so $\langle0|T_{F_\varepsilon(\ell)}|0\rangle \le \langle0|T_\tau|0\rangle < \langle0|F_\varepsilon(T_\ell)|0\rangle$ by Theorem 1.

```{=latex}
\end{proof}
```

# A cell certificate with larger margins {#sec.cells}

Theorem 1 uses crude bounds in exchange for uniformity. For fixed $\varepsilon$ the same window gives far larger margins when both sides are evaluated directly. We cover a range of $\kappa$ by small cells $[\kappa_1,\kappa_2]$, with $s_1$ and $s_2$ the values of $s$ at the two ends.

* *Clock side.* The integrand in Lemma 5 increases in both $t$ and $s$. An upper Riemann sum at $s_2$, in interval arithmetic, therefore bounds $\langle0|T_\tau|0\rangle$ by a number $B$ on the whole cell.
* *Length side.* For a window of Table 1 with lower end $E_1$ and weight $w$, $\langle0|F_\varepsilon(T_\ell)|0\rangle \ge w\,F_\varepsilon(\sqrt{s_1}\,E_1)$ on the whole cell. Put $L = 10^m B/w$. Lemma 7 below gives a length $D$ with $F_\varepsilon(D) = L$, written $D_{\max}(L,\varepsilon)$. If $D \le \sqrt{s_1}\,E_1$, then $w\,F_\varepsilon(\sqrt{s_1}E_1) \ge 10^m B$. The program eliminates $b$ through $L$, brackets $u$ by a certified sign change in the equation for $\Lambda$, and bounds $D$ from above on the bracket.

The exact values come from the following lemma.

```{=latex}
\begin{lemma}[Exact values of $F_\varepsilon$]\label{lem:7}
```

Let $0<u<1$, $b>0$, $\alpha = 1-u$, and suppose that

$$
\Lambda = \frac{b\ln(1/u) - \alpha\ln(1+b)}{\alpha+b} .
$$

Then $F_\varepsilon(D) = L$ for

$$
L = \frac{\varepsilon\,\alpha\, b}{u(1+b)}, \qquad D = \frac{2\sqrt{\alpha b}}{\alpha+b}\,\ln\frac{1+b}{u} .
$$

In particular $F_\varepsilon(D') \ge L$ for every $D' \ge D$.

```{=latex}
\end{lemma}
```

<!-- statement
id: lem.exact
label: PROVED
-->

```{=latex}
\begin{proof}
```

Put $h_0 = L/\varepsilon$, $A_1 = h_0/\alpha$, $B_1 = h_0/b$ and $k = 2\sqrt{A_1 B_1}$. Let $\eta$ decrease from $h_0$ to $0$ by $\eta' = -y$ with $y = (A_1-\eta)(\eta+B_1)/\eta$. Partial fractions give the time taken,

$$
\int_0^{h_0}\frac{\eta\,d\eta}{(A_1-\eta)(\eta+B_1)} = \frac{A_1\ln(1/u) - B_1\ln(1+b)}{A_1+B_1} = \Lambda ,
$$

and for $a = k/\eta$ they give $\int_0^\Lambda a\,dt = k\int_0^{h_0}\frac{d\eta}{(A_1-\eta)(\eta+B_1)} = D$. One checks $y = 1$ at $t = 0$. Since $y = A_1-B_1-\eta+A_1B_1/\eta$, we have $y'/y = 1+A_1B_1/\eta^2 = 1+a^2/4$. Hence $y = e^{t+c}$ with $c$ the function belonging to $a$, and $\eta(t) = \int_t^\Lambda e^{v+c(v)}\,dv$. The clock of $a$ is therefore $\varepsilon h_0 = L$, and $F_\varepsilon(D) \le L$.

Now let $\tilde a \ge 0$ have $\int_0^\Lambda\tilde a = D$ and finite clock, with $\tilde c$ belonging to it. Then $\tilde c$ is finite on $[0,\Lambda)$, $e^{\tilde c} \ge e^c(1+\tilde c-c)$, and $\tilde c(t)-c(t) \ge \frac12\int_0^t a(\tilde a-a)\,dv$. As $a \eta = k$ and $\tilde a - a$ is integrable, Fubini's theorem gives

$$
\int_0^\Lambda e^{t+\tilde c}\,dt \ge h_0 + \frac12\int_0^\Lambda a(\tilde a-a)\,\eta\,dv = h_0+\frac{k}{2}\int_0^\Lambda(\tilde a-a)\,dv = h_0 .
$$

So $F_\varepsilon(D) = L$, and the last claim follows by monotonicity.

```{=latex}
\end{proof}
```

```{=latex}
\begin{proposition}[Cell certificate, computer-assisted]\label{prop:2}
```

Let $\varepsilon = 0.1$.

(a) $F_\varepsilon(T_\ell) \le T_\tau$ is false for every $\kappa \in [3.85, 9.29]$.

(b) For every $\kappa \in [6.8, 9.25]$, $F_\varepsilon(T_\ell) \le C\,T_\tau$ is false for every $C \le 10^{86}$.

```{=latex}
\end{proposition}
```

<!-- statement
id: prop.cells
label: PROVED
certificate: certificate/cells_eps_1_2.json, certificate/cells_eps_1_4.json, certificate/cells_eps_1_10.json, certificate/cells_eps_1_20.json, certificate/cells_eps_1_100.json, certificate/cells_eps_1_10000.json, certificate/cells_eps_1_100000000.json
-->

```{=latex}
\begin{proof}
```

The certificate succeeds on each of the $91$ cells covering $[3.85,9.29]$, with $m \ge 0.91$. On the cells covering $[6.8,9.25]$ it succeeds with $m \ge 86.7$.

```{=latex}
\end{proof}
```

| cell in $\kappa$ | upper bound for the vacuum clock | certified $m$ |
|:--|--:|--:|
| [3.85, 3.90] | 1.2979 | 0.91 |
| [5.05, 5.10] | 1.5335 | 35.81 |
| [6.80, 6.85] | 2.1803 | 86.71 |
| [7.85, 7.95] | 3.1853 | 117.18 |
| [8.95, 9.00] | 7.9442 | 148.9 |
| [9.20, 9.25] | 23.627 | 155.72 |
| [9.27, 9.29] | 367.70 | 156.58 |

: Selected cells at $\varepsilon = 0.1$, on which $\langle0|F_\varepsilon(T_\ell)|0\rangle \ge 10^m\langle0|T_\tau|0\rangle$. Clock bounds are rounded up.

The same certificate succeeds on cells covering $0.4201 \le \sigma \le 0.9949$ for $\varepsilon = 1/2, 1/4, 1/20, 10^{-2}, 10^{-4}$ and $10^{-8}$, with $m \ge 2.18$ throughout. These runs do not use Lemma 6 and serve as a check on Theorem 1.

**Cross checks.** Three further checks, none of which enters the proofs, were made.

1. The matrix elements agree with two direct quadratures.
2. The vacuum clock at $\kappa = 7, 8, 9$ equals $2.26932\ldots$, $3.25875\ldots$ and $7.93190\ldots$ by quadrature, below the certified upper bounds.
3. The closed form of $D_{\max}$ agrees with quadratures derived directly from the Euler-Lagrange equation, for six clock values between $1.05$ and $10^{60}$.

These checks are independent of the two certificates.

# Algebra checked in Lean {#sec.formal}

The accompanying Lean file checks the algebraic steps in Lean 4 with exact rational and integer arithmetic. It uses the core library only, contains no `sorry` and no `native_decide`, and depends only on the standard axioms. It covers the following steps.

* The last step of Lemma 4, for finite atomic measures.
* Weight times value, and the resulting contradiction with $F_\varepsilon(T_\ell) \le C\,T_\tau$, for finite atomic measures and rational numbers.
* The inequality $\rho_{n,m}^2 < 1$ of Lemma 3, in natural numbers.
* The product bound $(1-\sigma)^2 \le (1-x)(1-y)$ for $x,y \le \sigma < 1$ behind Lemma 5.
* The exact form of the two endpoint inequalities in Section 5.

The analysis is not formalized. The spectral theorem, Lemmas 1, 2, 5 and 6 as statements about operators and integrals, and the interval computation behind Proposition 1 rest on the text and on the certificate programs.

# Concluding remarks {#sec.conclusion}

*Relation to the positive results.* Theorem 1 does not conflict with [Per26c, Theorem 1]. There one has $T_\tau \ge T_{F_\varepsilon(\ell)}$, the anti-Wick operator of the composed symbol, and $T_\tau \ge A(c) + T_\ell^2/W(c)$ for each profile $c$. The first is positivity of the quantization. The second uses $T_\ell^2 \le T_{\ell^2}$, a Schwarz inequality [Kad52]. Passing from $T_{F_\varepsilon(\ell)}$ to $F_\varepsilon(T_\ell)$ would need an operator Jensen inequality, which holds for operator convex functions [HP03]. An operator convex function on $[0,\infty)$ grows at most quadratically, while $F_\varepsilon$ grows like a Gaussian. Corollary 1 shows that this obstruction is real and not an artefact of the method. The expectation inequality $\langle T_\tau\rangle \ge F_\varepsilon(\langle T_\ell\rangle)$ is unaffected: it follows from the scalar Jensen inequality.

*Scope.* The theorem concerns one mode, the vacuum state and the stated range of $\sigma$. For $\sigma \ge 1$ the vacuum is outside the form domain of $T_\tau$ and gives no information. For $\sigma < 0.42$ nothing is claimed in either direction. The statement is about operator order in this quantized model and not about the classical bound $\tau \ge F_\varepsilon(\ell)$, which stands.

# Code and data {#sec.code}

The directory `certificate/` contains the programs and their recorded output. They cover Proposition 1 with Table 1, Proposition 2 with Table 2, the endpoint values in Section 5 with a numerical test of Lemma 6, and the three cross checks of Section 6. They need Python 3 with mpmath and NumPy. The certificate behind Theorem 1 took about seven minutes on a workstation. The interval programs rely on the outward rounding of the elementary functions in mpmath's `iv` context, which is not itself verified in a proof assistant. SHA-256 digests are in `SHA256SUMS`. The code and data are archived at https://github.com/mik-tf/anti-wick-operator-clock-counterexample (DOI: 10.5281/zenodo.25582442).

\enlargethispage{2\baselineskip}

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic) and Gemini (Google) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

- [Ber72] F. A. Berezin, *Covariant and contravariant symbols of operators*, Math. USSR Izvestiya 6 (1972), 1117 to 1151.
- [Ber74] F. A. Berezin, *Quantization*, Math. USSR Izvestiya 8 (1974), 1109 to 1165.
- [Cho74] M.-D. Choi, *A Schwarz inequality for positive linear maps on C\*-algebras*, Illinois J. Math. 18 (1974), 565 to 574.
- [Dav57] C. Davis, *A Schwarz inequality for convex operator functions*, Proc. Amer. Math. Soc. 8 (1957), 42 to 44.
- [HP03] F. Hansen and G. K. Pedersen, *Jensen's operator inequality*, Bull. London Math. Soc. 35 (2003), 553 to 564.
- [Kad52] R. V. Kadison, *A generalized Schwarz inequality and algebraic invariants for operator algebras*, Ann. of Math. 56 (1952), 494 to 503.
- [Kat95] T. Kato, *Perturbation Theory for Linear Operators*, Classics in Mathematics, Springer, 1995.
- [Lie73] E. H. Lieb, *The classical limit of quantum spin systems*, Comm. Math. Phys. 31 (1973), 327 to 340.
- [Per26a] M. Perreault, *Affine length bounds the conformal excursion on a null cone: a sharp focusing inequality*, 2026, https://doi.org/10.5281/zenodo.24572220.
- [Per26b] M. Perreault, *A one-mode quantization of the clock bound on a null cone, and its sensitivity to operator ordering*, 2026, https://doi.org/10.5281/zenodo.24575468.
- [Per26c] M. Perreault, *Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure for an entire smoothing*, 2026, https://doi.org/10.5281/zenodo.24962126.
- [RS75] M. Reed and B. Simon, *Methods of Modern Mathematical Physics II: Fourier Analysis, Self-Adjointness*, Academic Press, 1975.
- [Sim80] B. Simon, *The classical limit of quantum partition functions*, Comm. Math. Phys. 71 (1980), 247 to 276.
- [Sol06] J. P. Solovej, *Upper bounds to the ground state energies of the one- and two-component charged Bose gases*, Comm. Math. Phys. 266 (2006), 797 to 818.
