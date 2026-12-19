"""Anggota 2 (Data Management & Descriptive Analyst): pembersihan data + statistik deskriptif."""
import numpy as np
import pandas as pd
from scipy import stats
from common import RAW_CSV, CLEAN_CSV, TABLES, DOCS, METODE, ensure, md_table

ensure(TABLES, DOCS, CLEAN_CSV.parent)
raw = pd.read_csv(RAW_CSV)
cols = list(METODE)
log = ["# Dokumentasi Pengolahan Data", "",
       f"Sumber: `{RAW_CSV.name}` | baris awal: {len(raw)} | kolom: {list(raw.columns)}", "",
       "## 1. Pemeriksaan kualitas data",
       f"- Nilai kosong per kolom: {raw.isna().sum().to_dict()}",
       f"- Duplikat `Run`: {int(raw['Run'].duplicated().sum())}",
       f"- Nilai <= 0: {int((raw[cols] <= 0).sum().sum())}"]

df = raw.drop_duplicates(subset="Run").dropna()
df = df[(df[cols] > 0).all(axis=1)].reset_index(drop=True)
log.append(f"- Baris dibuang: {len(raw) - len(df)} | **baris bersih (n) = {len(df)}** "
           f"(syarat n >= 30: {'TERPENUHI' if len(df) >= 30 else 'TIDAK TERPENUHI'})")

rows, outl = [], []
for c, nama in METODE.items():
    x = df[c].to_numpy()
    n, mean, sd = len(x), x.mean(), x.std(ddof=1)
    q1, med, q3 = np.percentile(x, [25, 50, 75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    m = (x < lo) | (x > hi)
    sem = sd / np.sqrt(n)
    tc = stats.t.ppf(0.975, n - 1)
    rows.append({"Metode": nama, "n": n, "Mean": mean, "Median": med, "SD": sd, "Varians": sd ** 2,
                 "CV_persen": sd / mean * 100, "Min": x.min(), "Q1": q1, "Q3": q3, "Maks": x.max(),
                 "IQR": iqr, "Skewness": stats.skew(x, bias=False), "Batas_bawah": lo, "Batas_atas": hi,
                 "Jumlah_outlier": int(m.sum()), "CI95_bawah": mean - tc * sem, "CI95_atas": mean + tc * sem})
    for r, v in zip(df["Run"][m], x[m]):
        outl.append({"Metode": nama, "Run": int(r), "Nilai_ms": v})
    df[c.replace("_ms", "_outlier")] = m

desk = pd.DataFrame(rows).round(4)
desk.to_csv(TABLES / "deskriptif_waktu.csv", index=False)
pd.DataFrame(outl, columns=["Metode", "Run", "Nilai_ms"]).to_csv(TABLES / "outlier_waktu.csv", index=False)
df.to_csv(CLEAN_CSV, index=False)

log += ["", "## 2. Statistik deskriptif (ms)", md_table(desk.set_index("Metode").T.reset_index().rename(columns={"index": "Statistik"})),
        "", "## 3. Outlier (aturan 1,5 x IQR)"]
log += [f"- {r['Metode']}: {r['Jumlah_outlier']} outlier (batas {r['Batas_bawah']:.3f} s.d. {r['Batas_atas']:.3f} ms)" for r in rows]
log += ["- Kebijakan: outlier hanya DITANDAI (kolom `*_outlier` di Topik04_clean.csv), tidak dihapus, karena tidak ada "
        "bukti teknis (GC pause / proses latar) yang membenarkan penghapusan. Uji nonparametrik dipakai bila normalitas gagal.",
        "", "## 4. Keluaran", "- `data/Topik04_clean.csv`, `output/tables/deskriptif_waktu.csv`, `output/tables/outlier_waktu.csv`"]
(DOCS / "dokumentasi_data.md").write_text("\n".join(log), encoding="utf-8")
print(desk.set_index("Metode").T.to_string())
print("\nOK: clean.csv, deskriptif_waktu.csv, outlier_waktu.csv, dokumentasi_data.md")
