"""Konfigurasi bersama untuk semua script (jalankan script dari folder Project_* masing-masing)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XLSX = ROOT / "data" / "raw" / "Topik04_Searching_Data_Mahasiswa.xlsx"
RAW_CSV = ROOT / "data" / "Topik04_raw.csv"
CLEAN_CSV = ROOT / "data" / "Topik04_clean.csv"
TABLES = ROOT / "output" / "tables"
FIGURES = ROOT / "output" / "figures"
DOCS = ROOT / "docs"

METODE = {"Linear_ms": "Linear Search", "Binary_ms": "Binary Search", "Hash_ms": "Hash Table"}
WARNA = {"Linear_ms": "#c0392b", "Binary_ms": "#2980b9", "Hash_ms": "#27ae60"}
LOOKUPS = 10_000   # jumlah pencarian per iterasi
ALPHA = 0.05


def ensure(*dirs):
    """Buat hanya folder yang dipakai oleh script yang sedang dijalankan."""
    for d in dirs:
        Path(d).mkdir(parents=True, exist_ok=True)


def md_table(df):
    """DataFrame -> tabel markdown (tanpa library tambahan)."""
    cols = list(df.columns)
    out = ["| " + " | ".join(str(c) for c in cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        out.append("| " + " | ".join(str(v) for v in r.tolist()) + " |")
    return "\n".join(out)
