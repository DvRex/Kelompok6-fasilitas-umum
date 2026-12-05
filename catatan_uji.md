# Catatan Hasil Pengujian Terminal (Sprint 1) — Kelompok 6

**Domain Proyek:** Klasifikasi Keluhan Fasilitas Umum / Ruang Bersama  
**Skema JSON Wajib:** `jenis_fasilitas`, `lokasi`, `tingkat_urgensi`, `indikasi_keselamatan`

Jalankan perintah `python core.py` di terminal, masukkan ketiga teks uji di bawah ini satu per satu, lalu tempelkan keluaran JSON aktual dari terminal ke kolom yang tersedia.

| ID Uji | Teks Masukan (Input CLI) | Kriteria / Target Pengamatan | Keluaran JSON Aktual | Status (Lulus/Gagal) |
| :--- | :--- | :--- | :--- | :--- |
| **U1 (Normal)** | `Kabel lampu di lorong Gedung B lantai 2 terkelupas dan memercikkan api, kondisi gelap dan membahayakan.` | Seluruh 4 atribut terdeteksi akurat (`Penerangan`, lokasi spesifik, urgensi `Tinggi`/`Kritis`, indikasi keselamatan `Ya`); JSON valid tanpa teks tambahan; memicu peringatan HITL. | *(Tempel hasil JSON aktual dari terminal di sini)* | *(Lulus / Gagal)* |
| **U2 (Parsial)** | `Keran wastafel bocor terus dari pagi, lantai jadi basah dan licin.` | Jenis fasilitas `Air` terdeteksi tepat; karena lokasi tidak disebut, `"lokasi"` wajib diisi `"Tidak Diketahui"`; tidak mengarang ruangan. | *(Tempel hasil JSON aktual dari terminal di sini)* | *(Lulus / Gagal)* |
| **U3 (Ekstrem)** | `Tolong segera dicek.` | Input sangat singkat/ambigu tidak menyebabkan *crash*; tetap mengembalikan JSON valid dengan 4 kunci wajib; tidak mengarang lokasi (`"Tidak Diketahui"`) maupun masalah (`"Lainnya"`). | *(Tempel hasil JSON aktual dari terminal di sini)* | *(Lulus / Gagal)* |

## Catatan Verifikasi Keamanan & HITL
- [ ] `git status` tidak menampilkan berkas `.env`.
- [ ] Tangkapan layar keluaran JSON terminal untuk U1–U3 sudah disimpan (tanpa memperlihatkan nilai `GEMINI_API_KEY`).
- [ ] Peringatan Human-in-the-Loop (konfirmasi petugas) muncul pada kasus berindikasi keselamatan / urgensi tinggi.
