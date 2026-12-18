"""Anggota 3 (Inferential Statistical Analyst): uji asumsi + uji hipotesis Hash Table vs Binary Search.
H0: mu_hash >= mu_binary | H1: mu_hash < mu_binary | alpha = 0,05 | satu arah kiri | data berpasangan."""
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
from common import CLEAN_CSV, TABLES, FIGURES, ALPHA, LOOKUPS, ensure

ensure(TABLES, FIGURES)
df = pd.read_csv(CLEAN_CSV)
h, b, lin = df["Hash_ms"].to_numpy(), df["Binary_ms"].to_numpy(), df["Linear_ms"].to_numpy()
n = len(df)
d = b - h  # positif = hash lebih cepat
out = []
P = lambda s="": (print(s), out.append(s))

# --- Uji asumsi
sw = {"Selisih (Binary - Hash)": stats.shapiro(d), "Hash Table": stats.shapiro(h), "Binary Search": stats.shapiro(b)}
norm = pd.DataFrame([{"Data": k, "W": v.statistic, "p_value": v.pvalue,
                      "Kesimpulan": "Normal" if v.pvalue > ALPHA else "Tidak normal"} for k, v in sw.items()])
lev = stats.levene(h, b, center="median")
norm.loc[len(norm)] = ["Levene Hash vs Binary", lev.statistic, lev.pvalue,
                       "Varians homogen" if lev.pvalue > ALPHA else "Varians tidak homogen"]
norm.round(4).to_csv(TABLES / "uji_normalitas.csv", index=False)
normal = sw["Selisih (Binary - Hash)"].pvalue > ALPHA

# --- Paired t-test satu arah kiri
md, sd = d.mean(), d.std(ddof=1)
se = sd / np.sqrt(n)
t = (h.mean() - b.mean()) / se
dfree = n - 1
tcrit = stats.t.ppf(ALPHA, dfree)
p_t = stats.t.cdf(t, dfree)
assert abs(stats.ttest_rel(h, b, alternative="less").statistic - t) < 1e-6
tc2 = stats.t.ppf(0.975, dfree)
ci = (md - tc2 * se, md + tc2 * se)
w = stats.wilcoxon(h, b, alternative="less")

dz = md / sd
dp = (b.mean() - h.mean()) / np.sqrt((h.var(ddof=1) + b.var(ddof=1)) / 2)
hasil = pd.DataFrame([
    {"Uji": "Paired t-test (satu arah kiri)", "Statistik": t, "df": dfree, "Nilai_kritis": tcrit, "p_value": p_t,
     "Keputusan": "Tolak H0" if p_t < ALPHA else "Gagal tolak H0"},
    {"Uji": "Wilcoxon Signed-Rank (satu arah)", "Statistik": w.statistic, "df": "-", "Nilai_kritis": "-", "p_value": w.pvalue,
     "Keputusan": "Tolak H0" if w.pvalue < ALPHA else "Gagal tolak H0"}])
hasil.to_csv(TABLES / "hasil_uji_hipotesis.csv", index=False)

unit = lambda v: "sangat besar" if abs(v) >= 1.2 else "besar" if abs(v) >= 0.8 else "sedang" if abs(v) >= 0.5 else "kecil"
P("HASIL PENGUJIAN HIPOTESIS - Hash Table vs Binary Search")
P(f"n pasangan = {n} | alpha = {ALPHA} | H0: mu_hash >= mu_binary | H1: mu_hash < mu_binary")
P("\n[1] Uji asumsi\n" + norm.round(4).to_string(index=False))
P("Catatan: asumsi paired t-test = normalitas SELISIH; Levene hanya informasi tambahan.")
P(f"\n[2] Paired t-test: mean Hash={h.mean():.4f} | Binary={b.mean():.4f} | mean selisih={md:.4f} | SD={sd:.4f} | SE={se:.5f}")
P(f"t = {t:.4f} | df = {dfree} | t-kritis = {tcrit:.4f} | p = {p_t:.3e} | CI95 selisih = [{ci[0]:.4f} ; {ci[1]:.4f}] ms")
P(f"\n[3] Wilcoxon Signed-Rank: W = {w.statistic:.1f} | p = {w.pvalue:.3e}")
P(f"\n[4] Effect size: Cohen's dz = {dz:.3f} ({unit(dz)}) | d (pooled) = {dp:.3f} ({unit(dp)})")
P(f"Penurunan waktu = {md / b.mean() * 100:.2f}% | speedup Hash vs Binary = {b.mean() / h.mean():.2f}x | "
  f"Hash vs Linear = {lin.mean() / h.mean():.0f}x | Binary vs Linear = {lin.mean() / b.mean():.0f}x")
P(f"Per pencarian: Hash = {h.mean() / LOOKUPS * 1000:.3f} us | Binary = {b.mean() / LOOKUPS * 1000:.3f} us")
final_p, nama_uji = (p_t, "Paired t-test") if normal else (w.pvalue, "Wilcoxon Signed-Rank")
P(f"\n[5] Keputusan: selisih {'NORMAL' if normal else 'TIDAK normal'} -> uji utama = {nama_uji} (p = {final_p:.3e})")
P(f"=> {'TOLAK H0' if final_p < ALPHA else 'GAGAL TOLAK H0'} pada alpha = {ALPHA}.")
P("Interpretasi: " + ("ada bukti statistik bahwa rata-rata waktu Hash Table lebih rendah daripada Binary Search."
                       if final_p < ALPHA else "tidak cukup bukti bahwa Hash Table lebih cepat daripada Binary Search."))
if (p_t < ALPHA) != (w.pvalue < ALPHA):
    P("PERINGATAN: uji parametrik dan nonparametrik berbeda keputusan - bahas di laporan.")
(TABLES / "ringkasan_inferensi.txt").write_text("\n".join(out), encoding="utf-8")

fig, axs = plt.subplots(1, 2, figsize=(10, 4))
stats.probplot(d, dist="norm", plot=axs[0])
axs[0].set_title(f"Q-Q Plot Selisih (Shapiro p = {sw['Selisih (Binary - Hash)'].pvalue:.4f})")
axs[0].set(xlabel="Kuantil teoretis", ylabel="Selisih terurut (ms)")
axs[1].hist(d, bins=10, color="#8e44ad", edgecolor="white")
axs[1].axvline(md, color="k", ls="--", label=f"Mean = {md:.2f} ms")
axs[1].axvline(0, color="r", label="H0: selisih = 0")
axs[1].set(xlabel="Selisih (Binary - Hash), ms", ylabel="Frekuensi", title="Distribusi Selisih Berpasangan")
axs[1].legend()
fig.tight_layout(); fig.savefig(FIGURES / "qq_selisih.png", dpi=200)
print("\nOK: output/tables (3 file) + output/figures/qq_selisih.png")
