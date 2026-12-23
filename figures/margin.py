"""Figure of the companion introduction: the margin G(sigma) of Section 5.

G(sigma) = sigma E^2/(4(1+theta)) + ln(theta) - theta/6 - 2 + ln(w) + ln(1-sigma),
with E = 50, theta = 1/200 and w = 8.39e-110.  G > 0 means that the left side
of the clock inequality is larger than exp(G) times the right side.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

E, THETA, LN_W = 50.0, 1 / 200, np.log(8.39) - 110 * np.log(10)


def margin(sigma):
    return (sigma * E**2 / (4 * (1 + THETA)) + np.log(THETA) - THETA / 6 - 2
            + LN_W + np.log1p(-sigma))


sigma = np.linspace(0.38, 0.995, 800)
value = margin(sigma) / np.log(10)
plt.rcParams.update({"font.size": 10, "mathtext.fontset": "cm", "font.family": "serif"})
fig, ax = plt.subplots(figsize=(5.6, 3.2))
ax.axvspan(0.42, 0.995, color="#4477aa", alpha=0.12, lw=0, label="covered by Theorem 1")
ax.axhline(0, color="black", lw=0.8)
ax.plot(sigma, value, color="#1f4e79", lw=1.8, label=r"lower bound $G(\sigma)/\ln 10$")
ax.plot([0.5], [margin(0.5) / np.log(10)], "o", color="#aa3333", ms=5,
        label=r"$\sigma = 1/2$: factor above $10^{22}$")
ax.set_xlim(0.38, 1.0)
ax.set_xlabel(r"$\sigma = s/\Lambda$")
ax.set_ylabel("orders of magnitude")
ax.legend(loc="upper left", frameon=False)
fig.tight_layout()
fig.savefig(Path(__file__).with_name("margin.png"), dpi=300)
for s in (0.42, 0.5):
    print(s, margin(s), margin(s) / np.log(10))
print("1-1e-10", (margin(0.0) + (1 - 1e-10) * E**2 / (4 * (1 + THETA)) - 10 * np.log(10)) / np.log(10))
