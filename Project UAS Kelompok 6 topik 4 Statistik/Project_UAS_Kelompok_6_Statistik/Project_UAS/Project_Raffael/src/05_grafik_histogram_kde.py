"""Anggota 2: histogram + kurva KDE per metode (gaya seaborn).
Input : data/Topik04_clean.csv
Output: output/figures/grafik_histogram_kde.png"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from common import CLEAN_CSV, FIGURES, METODE, ensure

ensure(FIGURES)
df = pd.read_csv(CLEAN_CSV)

# format panjang: satu baris = satu pengukuran (Run, Metode, Waktu)
long = df.melt(id_vars="Run", value_vars=list(METODE), var_name="kode", value_name="waktu_ms")
long["Metode"] = long["kode"].map(METODE)

sns.set_theme(style="whitegrid", context="notebook")
urutan = [METODE[c] for c in ("Hash_ms", "Binary_ms", "Linear_ms")]
warna = dict(zip(urutan, sns.color_palette("Dark2", 3)))

fig, axs = plt.subplots(1, 3, figsize=(13, 4.2))
for ax, nama in zip(axs, urutan):
    x = long.loc[long["Metode"] == nama, "waktu_ms"]
    sns.histplot(x, bins=10, kde=True, color=warna[nama], edgecolor="white", alpha=0.55, ax=ax)
    ax.axvline(x.mean(), color="k", ls="--", lw=1, label=f"Mean {x.mean():,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    ax.axvline(x.median(), color="gray", ls=":", lw=1.6, label=f"Median {x.median():,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    ax.set_title(nama)
    ax.set_xlabel("Waktu eksekusi 10.000 pencarian (ms)")
    ax.set_ylabel("Frekuensi")
    ax.legend(fontsize=8)
fig.suptitle(f"Histogram distribusi waktu eksekusi (n = {len(df)} per metode)", fontsize=14)
fig.tight_layout()
fig.savefig(FIGURES / "grafik_histogram_kde.png", dpi=200)
print("OK: output/figures/grafik_histogram_kde.png")
