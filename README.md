# Klasifikasi Keluhan Fasilitas Umum / Ruang Bersama (Sprint 1)

Repositori purwarupa **Core Logic (Sprint 1)** Mata Kuliah Kecerdasan Buatan Praktis (MK230) — **Kelompok 6**.

## Anggota Kelompok 6
1. **Muh. Akbar Saputra S. Dawing** (2024230026) — Ketua Tim
2. **Amaliyah Ramadhani** (2024230088) — Anggota
3. **Sry Yunianti Rahman** (2024230082) — Anggota

## Ringkasan Proyek
- **Masalah:** Laporan kerusakan atau kondisi fasilitas umum (kebersihan, penerangan, air, akses ruangan) dikirim pengguna dalam pesan singkat yang tidak terstruktur dengan tingkat urgensi beragam.
- **Solusi Sprint 1:** Modul inti `core.py` dengan fungsi `analisis_tiket(keluhan: str) -> dict` yang mengirim teks keluhan ke Gemini API dengan `SYSTEM_PROMPT` ber-guardrail dan mengembalikan JSON tervalidasi.
- **Skema JSON Keluaran:** `jenis_fasilitas`, `lokasi`, `tingkat_urgensi`, `indikasi_keselamatan`.
- **Guardrails & Human-in-the-Loop:**
  - Tidak mengarang lokasi (mengisi `"Tidak Diketahui"` bila lokasi tidak disebut).
  - Temuan dengan `indikasi_keselamatan: "Ya"` atau `tingkat_urgensi` Tinggi/Kritis wajib dikonfirmasi petugas sebelum tindakan lapangan.

## Struktur Repositori
```text
.
├── core.py            # Otak sistem: prompt, pemanggilan API, parsing & validasi JSON
├── app.py             # Kosong/ditunda untuk antarmuka Streamlit pada Sprint 2
├── requirements.txt   # Dependensi inti (requests, python-dotenv)
├── .env.example       # Template variabel lingkungan (tanpa kunci API asli)
├── .gitignore         # Melindungi .env, venv/, __pycache__/ agar tidak ter-commit
├── catatan_uji.md     # Tabel pencatatan hasil 3 kasus uji terminal (U1–U3)
└── README.md          # Dokumentasi instalasi & pengujian
```

## Panduan Instalasi & Pengujian

### 1. Clone Repositori
```bash
git clone <https://github.com/DvRex/Kelompok6-fasilitas-umum>
cd <kelompok6-fasilitas-umum>
```
Pastikan seluruh anggota kelompok menjalankan `git pull` untuk sinkronisasi.

### 2. Buat dan Aktifkan Virtual Environment (`venv`)
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```
**Windows (Command Prompt / CMD):**
```cmd
python -m venv venv
venv\Scripts\activate.bat
```
**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Pasang Dependensi Inti
```bash
pip install -r requirements.txt
```

### 4. Siapkan Kunci API (`.env`)
1. Dapatkan Gemini API Key gratis dari [Google AI Studio](https://aistudio.google.com/apikey).
2. Salin berkas `.env.example` menjadi `.env`:
   - **Windows (PowerShell/CMD):** `copy .env.example .env`
   - **macOS / Linux:** `cp .env.example .env`
3. Buka berkas `.env` lalu ganti nilai `GEMINI_API_KEY` dengan kunci API asli Anda.
4. **Penting:** Jangan pernah meng-commit `.env` atau menempelkan kunci API di README, commit message, maupun tangkapan layar.

### 5. Jalankan Pengujian di Terminal
```bash
python core.py
```
Uji ketiga skenario yang tercatat pada `catatan_uji.md`:
- **U1 (Normal):** `Kabel lampu di lorong Gedung B lantai 2 terkelupas dan memercikkan api, kondisi gelap dan membahayakan.`
- **U2 (Parsial):** `Keran wastafel bocor terus dari pagi, lantai jadi basah dan licin.`
- **U3 (Ekstrem):** `Tolong segera dicek.`

### 6. Verifikasi Keamanan Sebelum Push & Demo Mentoring (3–5 Menit)
Jalankan perintah berikut untuk memastikan `.env` terabaikan oleh Git:
```bash
git status
```
Pastikan `.env` **tidak muncul** di daftar *Untracked files* maupun *Changes to be committed*.

## Alur Demo Mentoring Sprint 1
1. Buka terminal dengan `venv` aktif.
2. Jalankan `python core.py`, uji kasus **U1 (Normal)** dan **U3 (Ekstrem)** untuk memperlihatkan JSON valid tanpa error.
3. Jalankan `git status` untuk membuktikan `.env` aman dan tidak masuk riwayat Git.
4. Tunjukkan tabel `catatan_uji.md`, Lembar Tugas (Bagian C & DoD), serta papan Kanban tim.
