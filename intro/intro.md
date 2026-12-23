---
title: 'Can a reordering rescue a lower bound? An introduction to Anti-Wick ordering on a null cone'
description: "A plain introduction to why anti-Wick ordering does not make a clock inequality on a null cone hold as an operator inequality, on an explicit range of the bracket scale."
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
header_title: "Can a reordering rescue a lower bound?"
header-includes:
  - \usepackage{float}
  - \floatplacement{figure}{H}
---

**Abstract.** This companion introduction to the research paper *Anti-Wick ordering does not restore the operator clock bound on a null cone* explains, in plain terms, a negative result. A classical lower bound says that a certain clock is never smaller than a fast growing function of a certain length. In a one-mode quantum model using anti-Wick ordering, the same statement read as an inequality between operators is false on an explicit range of the bracket scale. The text says what the statement means, why one might have hoped for it, and how a single number computed with error control rules it out.

**Keywords.** Anti-Wick quantization; operator inequalities; vacuum state; spectral tail; interval arithmetic; null cone.

*Version v1.0.1, 2026-12-23. DOI: [10.5281/zenodo.25582442](https://doi.org/10.5281/zenodo.25582442). CC BY 4.0.*

# The question {#sec.question}

Light beams in general relativity travel along surfaces called null cones. Along such a cone one can measure progress with a clock $\tau$, the affine parameter of the beam, and with a length $\ell$ that records how much the shape of the beam's cross section has been distorted. An earlier paper [Per26a] proves a sharp bound $\tau \ge F_\varepsilon(\ell)$. Here $\varepsilon$ is a number between $0$ and $1$, and $F_\varepsilon$ is increasing, convex and grows like a Gaussian, roughly as $e^{\ell^2/(4\Lambda)}$ with $\Lambda = \ln(1/\varepsilon)$.

In a quantum model with one degree of freedom [Per26b], the clock and the length become operators. Call them $T_\tau$ and $T_\ell$. A number $s$, called the bracket scale, sets how large the quantum effects are. The natural question is whether the classical bound survives in its strongest form,

$$
F_\varepsilon(T_\ell) \le T_\tau .
$$

This says that in every quantum state the average of $F_\varepsilon(T_\ell)$ is at most the average of $T_\tau$. It is stronger than comparing $F_\varepsilon$ of the average length with the average clock, which does hold.

# Why one might hope, and what is true {#sec.answer}

Turning a classical function into an operator requires a choice of ordering. With the symmetric choice, called Weyl ordering, the inequality was already shown to fail [Per26b], and the cause was a sharp corner in the length. Anti-Wick ordering averages the classical function over small blobs in phase space. This removes the corner and keeps positive functions positive. In [Per26c] it was shown to repair two related operator statements.

It does not repair this one. Let $\sigma = s/\Lambda$. The research paper proves that for every $\varepsilon$ and for every $\sigma$ between $0.42$ and $1 - 10^{-150}$, the average of $F_\varepsilon(T_\ell)$ in the vacuum state is larger than the average of $T_\tau$. The vacuum is the lowest state of the underlying oscillator, about as quiet a state as there is. For $\sigma$ between $1/2$ and $1 - 10^{-10}$, not even a huge constant factor helps: $F_\varepsilon(T_\ell) \le C\, T_\tau$ is false for every $C$ up to $10^{22}$.

# How one number decides it {#sec.how}

The average of a function of $T_\ell$ in the vacuum is computed by asking how the vacuum is spread over the possible values of the length. Almost all of the weight sits at small values. A very small part sits far out. Since $F_\varepsilon$ grows like a Gaussian, a very small weight far out can still dominate the average.

The paper writes $T_\ell = \sqrt{s}\,H$ and shows, with a computer calculation that controls every rounding error, that the vacuum puts a weight of at least $8.39\times10^{-110}$ near the value $50$ of $H$. That weight is tiny, but $F_\varepsilon$ at this point is larger still. On the other side, the average of $T_\tau$ can be bounded from above by hand. Comparing the two gives a margin $G(\sigma)$: the left side is at least $e^{G(\sigma)}$ times the right side whenever $G(\sigma) > 0$. Figure 1 shows this margin.

![The proved margin in powers of ten, as a function of $\sigma = s/\Lambda$. Where the curve is above zero, the operator inequality fails on the vacuum. The curve stops at $\sigma = 0.995$; closer to $1$ it turns down, and it stays positive up to $1 - 10^{-150}$.](../figures/margin.png){width=88%}

Only one input comes from the computer, and it depends neither on $\varepsilon$ nor on $s$. The rest of the argument is elementary. Several algebraic steps are also checked in the Lean proof assistant, while the analysis itself is not formalized.

# Concluding remarks {#sec.conclusion}

The result concerns one mode, one state and the stated range of $\sigma$. Below $\sigma = 0.42$ nothing is claimed in either direction, and for $\sigma \ge 1$ the vacuum gives no information. The classical bound $\tau \ge F_\varepsilon(\ell)$ is not affected, and neither is the inequality between averages, $\langle T_\tau\rangle \ge F_\varepsilon(\langle T_\ell\rangle)$. What fails is the stronger statement between the operators themselves.

# Use of AI {#sec.ai .unnumbered}

Claude (Anthropic) and Gemini (Google) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

This introductory text accompanies *Anti-Wick ordering does not restore the operator clock bound on a null cone*, by Michaël Perreault, stored in the same repository. The code and data are archived at https://github.com/mik-tf/anti-wick-operator-clock-counterexample; the archived DOI is added in version 1.0.1.

# References {#sec.refs .unnumbered}

- [Per26a] M. Perreault, *Affine length bounds the conformal excursion on a null cone: a sharp focusing inequality*, 2026, https://doi.org/10.5281/zenodo.24572220.
- [Per26b] M. Perreault, *A one-mode quantization of the clock bound on a null cone, and its sensitivity to operator ordering*, 2026, https://doi.org/10.5281/zenodo.24575468.
- [Per26c] M. Perreault, *Anti-Wick quantization of the null-cone clock bound: Toeplitz restoration, Kadison-Schwarz bounds, and persistent vacuum failure for an entire smoothing*, 2026, https://doi.org/10.5281/zenodo.24962126.
