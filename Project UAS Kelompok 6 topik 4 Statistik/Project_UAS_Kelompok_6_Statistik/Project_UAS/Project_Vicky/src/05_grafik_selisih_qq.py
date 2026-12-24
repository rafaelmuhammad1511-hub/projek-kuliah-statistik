"""Anggota 3: histogram selisih berpasangan + Q-Q plot (gaya seaborn).
Selisih = Binary - Hash (positif berarti Hash lebih cepat).
Kolom kiri: selisih dalam ms (uji utama). Kolom kanan: selisih log-waktu (pemeriksaan sensitivitas).
Input : data/Topik04_clean.csv
Output: output/figures/grafik_selisih_qq.png"""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
from common import CLEAN_CSV, FIGURES, ensure

ensure(FIGURES)
df = pd.read_csv(CLEAN_CSV)
d_ms = (df["Binary_ms"] - df["Hash_ms"]).to_numpy()
d_log = (np.log(df["Binary_ms"]) - np.log(df["Hash_ms"])).to_numpy()
data = [("Selisih Binary - Hash (ms)", d_ms, "Selisih (ms)", "ms"),
        ("Selisih log-waktu (Binary - Hash)", d_log, "Selisih log-waktu", "")]

sns.set_theme(style="whitegrid", context="notebook")
warna = sns.color_palette("Dark2", 3)[2]
fig, axs = plt.subplots(2, 2, figsize=(10, 8))
for j, (judul, d, xlab, unit) in enumerate(data):
    p = stats.shapiro(d).pvalue
    ax = axs[0, j]
    sns.histplot(d, bins=10, kde=True, color=warna, edgecolor="white", alpha=0.55, ax=ax)
    ax.axvline(0, color="k", ls="--", lw=1)
    ax.set_title(judul)
    ax.set_xlabel(xlab); ax.set_ylabel("Frekuensi")
    ax = axs[1, j]
    stats.probplot(d, dist="norm", plot=ax)
    ax.get_lines()[0].set_markerfacecolor(sns.color_palette()[0])
    ax.set_title(f"Q-Q plot ({'ms' if unit else 'log-waktu'}); Shapiro p = {p:.3g}".replace(".", ","))
    ax.set_xlabel("Kuantil teoretis")
    ax.set_ylabel("Nilai terurut (ms)" if unit else "Nilai terurut (log-waktu)")
fig.tight_layout()
fig.savefig(FIGURES / "grafik_selisih_qq.png", dpi=200)
print("OK: output/figures/grafik_selisih_qq.png")
