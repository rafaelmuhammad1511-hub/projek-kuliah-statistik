"""Anggota 2: visualisasi (histogram, boxplot, rata-rata + 95% CI, waktu per Run)."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
from common import CLEAN_CSV, FIGURES, METODE, WARNA, ensure

ensure(FIGURES)
df = pd.read_csv(CLEAN_CSV)
plt.rcParams.update({"font.size": 10, "axes.grid": True, "grid.alpha": 0.3})
dua = ["Binary_ms", "Hash_ms"]


def ci(x):
    h = stats.t.ppf(0.975, len(x) - 1) * x.std(ddof=1) / np.sqrt(len(x))
    return x.mean(), h


# 1. Histogram
fig, axs = plt.subplots(1, 3, figsize=(13, 3.8))
for ax, (c, nama) in zip(axs, METODE.items()):
    ax.hist(df[c], bins=10, color=WARNA[c], edgecolor="white")
    ax.axvline(df[c].mean(), color="k", ls="--", lw=1, label=f"Mean {df[c].mean():.2f}")
    ax.axvline(df[c].median(), color="gray", ls=":", lw=1.5, label=f"Median {df[c].median():.2f}")
    ax.set(title=nama, xlabel="Waktu 10.000 pencarian (ms)", ylabel="Frekuensi")
    ax.legend(fontsize=8)
fig.suptitle(f"Histogram Waktu Eksekusi (n = {len(df)} per metode)")
fig.tight_layout(); fig.savefig(FIGURES / "histogram_waktu.png", dpi=200); plt.close(fig)

# 2. Boxplot
fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
for ax, cs, ttl in ((axs[0], list(METODE), "Ketiga metode (skala log)"), (axs[1], dua, "Fokus uji: Hash vs Binary")):
    bp = ax.boxplot([df[c] for c in cs], tick_labels=[METODE[c] for c in cs], patch_artist=True, showmeans=True)
    for p, c in zip(bp["boxes"], cs):
        p.set_facecolor(WARNA[c]); p.set_alpha(0.6)
    ax.set_title(ttl); ax.set_ylabel("Waktu (ms)")
axs[0].set_yscale("log")
fig.suptitle("Boxplot Waktu Eksekusi (segitiga = mean)")
fig.tight_layout(); fig.savefig(FIGURES / "boxplot_waktu.png", dpi=200); plt.close(fig)

# 3. Rata-rata + error bar 95% CI
fig, axs = plt.subplots(1, 2, figsize=(10, 4))
for ax, cs, ttl in ((axs[0], list(METODE), "Ketiga metode (skala log)"), (axs[1], dua, "Hash vs Binary")):
    m = [ci(df[c]) for c in cs]
    ax.bar([METODE[c] for c in cs], [a for a, _ in m], yerr=[h for _, h in m], capsize=6,
           color=[WARNA[c] for c in cs], alpha=0.75)
    ax.set_title(ttl); ax.set_ylabel("Mean waktu (ms)")
axs[0].set_yscale("log")
fig.suptitle("Rata-rata Waktu dengan Error Bar 95% CI (t-Student)")
fig.tight_layout(); fig.savefig(FIGURES / "ci_errorbar_waktu.png", dpi=200); plt.close(fig)

# 4. Waktu per Run
fig, axs = plt.subplots(1, 3, figsize=(13, 3.6))
for ax, (c, nama) in zip(axs, METODE.items()):
    o = df[c.replace("_ms", "_outlier")]
    ax.plot(df["Run"], df[c], marker="o", ms=3, color=WARNA[c])
    ax.scatter(df["Run"][o], df[c][o], color="k", zorder=3, label="outlier")
    ax.set(title=nama, xlabel="Run", ylabel="ms")
    if o.any(): ax.legend(fontsize=8)
fig.suptitle("Waktu per Run (cek drift / lonjakan sistem)")
fig.tight_layout(); fig.savefig(FIGURES / "waktu_per_run.png", dpi=200); plt.close(fig)
print("OK: 4 grafik di output/figures")
