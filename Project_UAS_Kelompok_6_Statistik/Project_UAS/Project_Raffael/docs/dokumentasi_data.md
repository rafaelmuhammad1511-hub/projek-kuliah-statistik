# Dokumentasi Pengolahan Data

Sumber: `Topik04_raw.csv` | baris awal: 30 | kolom: ['Run', 'Linear_ms', 'Binary_ms', 'Hash_ms']

## 1. Pemeriksaan kualitas data
- Nilai kosong per kolom: {'Run': 0, 'Linear_ms': 0, 'Binary_ms': 0, 'Hash_ms': 0}
- Duplikat `Run`: 0
- Nilai <= 0: 0
- Baris dibuang: 0 | **baris bersih (n) = 30** (syarat n >= 30: TERPENUHI)

## 2. Statistik deskriptif (ms)
| Statistik | Linear Search | Binary Search | Hash Table |
|---|---|---|---|
| n | 30.0 | 30.0 | 30.0 |
| Mean | 11454.7733 | 13.6507 | 1.2617 |
| Median | 11501.45 | 12.525 | 1.15 |
| SD | 301.2219 | 3.0397 | 0.3788 |
| Varians | 90734.66 | 9.2398 | 0.1435 |
| CV_persen | 2.6297 | 22.2677 | 30.0275 |
| Min | 10802.6 | 11.02 | 0.73 |
| Q1 | 11271.25 | 11.7225 | 1.025 |
| Q3 | 11611.05 | 13.8775 | 1.4725 |
| Maks | 11996.6 | 21.74 | 2.38 |
| IQR | 339.8 | 2.155 | 0.4475 |
| Skewness | -0.2137 | 1.7915 | 1.1323 |
| Batas_bawah | 10761.55 | 8.49 | 0.3537 |
| Batas_atas | 12120.75 | 17.11 | 2.1438 |
| Jumlah_outlier | 0.0 | 4.0 | 1.0 |
| CI95_bawah | 11342.2952 | 12.5156 | 1.1202 |
| CI95_atas | 11567.2515 | 14.7857 | 1.4031 |

## 3. Outlier (aturan 1,5 x IQR)
- Linear Search: 0 outlier (batas 10761.550 s.d. 12120.750 ms)
- Binary Search: 4 outlier (batas 8.490 s.d. 17.110 ms)
- Hash Table: 1 outlier (batas 0.354 s.d. 2.144 ms)
- Kebijakan: outlier hanya DITANDAI (kolom `*_outlier` di Topik04_clean.csv), tidak dihapus, karena tidak ada bukti teknis (GC pause / proses latar) yang membenarkan penghapusan. Uji nonparametrik dipakai bila normalitas gagal.

## 4. Keluaran
- `data/Topik04_clean.csv`, `output/tables/deskriptif_waktu.csv`, `output/tables/outlier_waktu.csv`