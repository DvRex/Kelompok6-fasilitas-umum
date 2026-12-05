# Catatan Hasil Pengujian Terminal (Sprint 1) — Kelompok 6

**Domain Proyek:** Klasifikasi Keluhan Fasilitas Umum / Ruang Bersama  
**Skema JSON Wajib:** `jenis_fasilitas`, `lokasi`, `tingkat_urgensi`, `indikasi_keselamatan`  
**Model API:** `gemini-3.5-flash-lite`

| ID Uji | Teks Masukan (Input CLI) | Kriteria / Target Pengamatan | Keluaran JSON Aktual | Status |
| :--- | :--- | :--- | :--- | :--- |
| **U1 (Normal)** | `Kabel lampu di lorong Gedung B lantai 2 terkelupas dan memercikkan api, kondisi gelap dan membahayakan.` | Seluruh 4 atribut terdeteksi akurat; format JSON valid tanpa teks tambahan; memicu peringatan HITL. | `{"jenis_fasilitas": "Penerangan", "lokasi": "lorong Gedung B lantai 2", "tingkat_urgensi": "Kritis", "indikasi_keselamatan": "Ya"}` | **Lulus** |
| **U2 (Parsial)** | `Keran wastafel bocor terus dari pagi, lantai jadi basah dan licin.` | Atribut tersedia terisi tepat (`Air`, `Sedang`, `Ya`); karena lokasi tidak disebut, `"lokasi"` wajib diisi `"Tidak Diketahui"`. | `{"jenis_fasilitas": "Air", "lokasi": "Tidak Diketahui", "tingkat_urgensi": "Sedang", "indikasi_keselamatan": "Ya"}` | **Lulus** |
| **U3 (Ekstrem)** | `Tolong segera dicek.` | Input sangat singkat/ambigu tidak menyebabkan *crash*; tetap mengembalikan JSON valid dengan 4 kunci wajib tanpa mengarang data. | `{"jenis_fasilitas": "Lainnya", "lokasi": "Tidak Diketahui", "tingkat_urgensi": "Rendah", "indikasi_keselamatan": "Tidak Diketahui"}` | **Lulus** |

## Catatan Verifikasi Keamanan & HITL
- [x] `git status` tidak menampilkan berkas `.env` maupun folder `venv/`.
- [x] Tangkapan layar keluaran JSON terminal untuk U1–U3 sudah diambil tanpa memperlihatkan nilai `GEMINI_API_KEY`.
- [x] Peringatan *Human-in-the-Loop* (konfirmasi petugas sebelum tindakan lapangan) muncul otomatis pada U1 dan U2
