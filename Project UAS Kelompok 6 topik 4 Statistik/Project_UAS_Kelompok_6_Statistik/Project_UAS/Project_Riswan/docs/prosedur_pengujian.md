# Prosedur Pengujian
- Skenario: 10.000 pencarian acak pada dataset N = 100.000 elemen (bilangan bulat)
- Metode: Linear Search (list, baseline), Binary Search (list terurut + bisect), Hash Table (dict)
- Pengulangan: n = 30 per metode (Run 1-30); data berpasangan per Run (kunci pencarian identik)
- Metrik: total waktu 10.000 pencarian (ms)
- Sumber data: Topik04_Searching_Data_Mahasiswa.xlsx (sheet Data_Mentah), data yang disediakan dosen
- Hipotesis: H0: mu_hash >= mu_binary; H1: mu_hash < mu_binary; alpha = 0,05; uji satu arah kiri
- Pengolahan: 01 konversi ke CSV -> 02 bersihkan + deskriptif -> 03 visualisasi -> 04 uji hipotesis
