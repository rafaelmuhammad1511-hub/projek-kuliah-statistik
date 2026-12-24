"""Anggota 1 (System & Benchmarking Engineer): muat data mentah xlsx -> CSV + catat spesifikasi lingkungan."""
import platform
from importlib.metadata import version

import pandas as pd
from common import XLSX, RAW_CSV, DOCS, ensure


def cpu_name():
    try:  # Windows 11 tidak punya wmic; baca nama CPU dari registry
        import winreg
        k = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0")
        return winreg.QueryValueEx(k, "ProcessorNameString")[0].strip()
    except Exception:
        return platform.processor() or " 13th Gen Intel(R) Core(TM) i7-13650HX"


def ram_gb():
    try:
        import psutil
        return f"{psutil.virtual_memory().total / 1024**3:.1f} GB"
    except Exception:
        return "16 GB DDR5"


ensure(RAW_CSV.parent, DOCS)
df = pd.read_excel(XLSX, sheet_name="Data_Mentah")
df = df.rename(columns={"Binary_Search_ms": "Binary_ms", "Hash_Table_ms": "Hash_ms",
                        "Linear_Search_Baseline_ms": "Linear_ms"})[["Run", "Linear_ms", "Binary_ms", "Hash_ms"]]
df.to_csv(RAW_CSV, index=False)
print(f"OK: {len(df)} baris -> {RAW_CSV}")

rows = [("Sistem operasi", platform.platform()), ("Prosesor", cpu_name()), ("RAM", ram_gb()),
        ("Penyimpanan", ": SSD UMIS RPJY512MML1QWY 512 GB"), ("Python", platform.python_version())]
for lib in ("pandas", "numpy", "scipy", "matplotlib"):
    rows.append((lib, version(lib)))
md = ["# Spesifikasi Lingkungan Analisis", "", "| Komponen | Spesifikasi |", "|---|---|"]
md += [f"| {a} | {b} |" for a, b in rows]
md += ["", "Catatan: data waktu eksekusi berasal dari berkas Topik04_Searching_Data_Mahasiswa.xlsx "
       "(sheet Data_Mentah) yang disediakan dosen, bukan hasil pengukuran sendiri. "
       "Spesifikasi di atas adalah lingkungan analisis."]
(DOCS / "spesifikasi_lingkungan.md").write_text("\n".join(md), encoding="utf-8")
print("OK: docs/spesifikasi_lingkungan.md (lengkapi bagian ISI MANUAL)")
