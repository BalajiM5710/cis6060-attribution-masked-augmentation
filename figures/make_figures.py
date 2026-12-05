"""Paper-sized result figures. Values are the final means and standard
deviations over three seeds (Table 2 and Appendix Table 6 of the report).
Usage: python make_figures.py
Writes pearson_paper.png and gain_over_c0_paper.png (7 in wide, 300 dpi)."""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"font.family": "serif", "font.size": 8})
COL = {"C0": "#555555", "C1": "#4C78A8", "C2": "#2E9E5B", "C3": "#F28E2B"}
LAB = {"C0": "C0 no augmentation", "C1": "C1 random mutation",
       "C2": "C2 attribution mask", "C3": "C3 random mask"}
X = ["1%", "10%", "100%"]

# test Pearson r: mean, SD over three seeds, for 1%, 10%, 100% of the training data
P = {"Dev": {"C0": ([.283, .524, .673], [.025, .009, .003]),
             "C1": ([.287, .540, .674], [.029, .007, .003]),
             "C2": ([.306, .544, .674], [.006, .017, .004]),
             "C3": ([.303, .546, .674], [.009, .006, .003])},
     "Hk":  {"C0": ([.220, .655, .751], [.025, .004, .002]),
             "C1": ([.257, .656, .763], [.039, .003, .003]),
             "C2": ([.224, .665, .757], [.035, .004, .001]),
             "C3": ([.263, .654, .761], [.013, .004, .005])}}

# gain over C0: mean, SD
G = {"Dev": {"C1": ([.0046, .0164, .0011], [.0297, .0123, .0005]),
             "C2": ([.0234, .0205, .0010], [.0230, .0085, .0025]),
             "C3": ([.0207, .0227, .0010], [.0155, .0069, .0046])},
     "Hk":  {"C1": ([.0361, .0018, .0128], [.0140, .0072, .0014]),
             "C2": ([.0033, .0109, .0068], [.0355, .0039, .0035]),
             "C3": ([.0428, -.0009, .0106], [.0143, .0080, .0046])}}

# ---------------- Figure: baseline learning curve (single column) ----------------
fig, ax = plt.subplots(figsize=(3.4, 2.3))
x = np.arange(3)
for t, c in zip(["Dev", "Hk"], ["#7B5EA7", "#C0392B"]):
    m, s_ = P[t]["C0"]
    ax.errorbar(x, m, yerr=s_, marker="o", ms=4, lw=1.4, capsize=2, color=c, label=t)
ax.set_xticks(x); ax.set_xticklabels(X); ax.set_xlabel("Training data used")
ax.set_ylabel("Test Pearson r"); ax.set_ylim(0, 1)
ax.spines[["top", "right"]].set_visible(False); ax.grid(axis="y", color="#e0e0e0", lw=0.5)
ax.legend(frameon=False, fontsize=7.5, loc="lower right")
plt.tight_layout()
plt.savefig("pearson_paper.png", dpi=300); plt.close()

# ---------------- Figure: gain over C0 with deltas on the bars ----------------
fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.3), sharey=True)
w = 0.26
for ax_, t in zip(axes, ["Dev", "Hk"]):
    for j, c in enumerate(["C1", "C2", "C3"]):
        m, s = map(np.array, G[t][c])
        xs = np.arange(3) + (j - 1) * w
        ax_.bar(xs, m, w, yerr=s, capsize=2, color=COL[c], error_kw={"lw": 0.7}, label=LAB[c])
        for xi, mi, si in zip(xs, m, s):
            ax_.text(xi, max(mi + si, 0) + 0.002, f"{mi:+.3f}".replace("-", "\u2212"), rotation=90,
                     ha="center", va="bottom", fontsize=6)
    ax_.axhline(0, color="black", lw=0.7)
    ax_.set_xticks(range(3)); ax_.set_xticklabels(X)
    ax_.set_xlabel("Training data used"); ax_.set_title(t, fontsize=9)
    ax_.spines[["top", "right"]].set_visible(False)
axes[0].set_ylabel("Gain in test Pearson r over C0")
axes[0].set_ylim(-0.04, 0.085)
h, l = axes[0].get_legend_handles_labels()
fig.legend(h, l, loc="lower center", ncol=3, frameon=False, fontsize=7.5)
plt.tight_layout(rect=(0, 0.09, 1, 1))
plt.savefig("gain_over_c0_paper.png", dpi=300)
