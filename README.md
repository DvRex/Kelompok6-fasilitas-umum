# Klasifikasi Keluhan Fasilitas Umum / Ruang Bersama (Sprint 2)

Repositori purwarupa **Core Logic & Antarmuka Web (Sprint 1–2)** Mata Kuliah Kecerdasan Buatan Praktis (MK230) — **Kelompok 6 (Kelas ST503)**.

## Anggota Kelompok 6
1. **Muh. Akbar Saputra S. Dawing** (2024230026) — Ketua Tim
2. **Amaliyah Ramadhani** (2024230088) — Anggota
3. **Sry Yunianti Rahman** (2024230082) — Anggota

## Ringkasan Proyek
- **Masalah:** Laporan kerusakan atau kondisi fasilitas umum (kebersihan, penerangan, air, akses ruangan) dikirim pengguna dalam bahasa bebas yang tidak terstruktur dengan tingkat urgensi beragam.
- **Arsitektur Modul (*Separation of Concerns*):**
  - `core.py` — Modul otak sistem yang menyimpan `SYSTEM_PROMPT`, pemanggilan Gemini API, parsing & validasi JSON (`analisis_tiket(keluhan: str) -> dict`), serta guardrail HITL (`perlu_konfirmasi_petugas`). Tidak mengimpor pustaka UI.
  - `app.py` — Lapisan antarmuka web berbasis Streamlit untuk pengguna awam yang mengimpor langsung `analisis_tiket` dan `perlu_konfirmasi_petugas` dari `core.py` tanpa menyalin prompt atau logika HTTP API.
- **Skema JSON Keluaran:** `jenis_fasilitas`, `lokasi`, `tingkat_urgensi`, `indikasi_keselamatan`.
- **Guardrails & Human-in-the-Loop (HITL):**
  - Tidak mengarang lokasi (mengisi `"Tidak Diketahui"` bila lokasi tidak disebutkan).
  - Temuan dengan `indikasi_keselamatan: "Ya"` atau `tingkat_urgensi` Tinggi/Kritis menampilkan peringatan eskalasi cepat ke petugas lapangan.

## Struktur Repositori
```text
.
├── .streamlit/
│   └── config.toml    # Konfigurasi tema tampilan Streamlit
├── core.py            # Otak sistem: prompt, pemanggilan API, validasi JSON, aturan HITL
├── app.py             # Antarmuka web Streamlit (mengimpor fungsi dari core.py)
├── requirements.txt   # Dependensi proyek (requests, python-dotenv, streamlit)
├── .env.example       # Template variabel lingkungan (tanpa kunci API asli)
├── .gitignore         # Melindungi .env, venv/, __pycache__/ agar tidak ter-commit
├── catatan_uji.md     # Tabel pencatatan hasil 3 kasus uji terminal (U1–U3)
└── README.md          # Dokumentasi instalasi, uji terminal, dan antarmuka web
```

## Panduan Instalasi & Pengujian

### 1. Clone Repositori
```bash
git clone https://github.com/DvRex/Kelompok6-fasilitas-umum.git
cd Kelompok6-fasilitas-umum
```
Pastikan seluruh anggota tim menjalankan `git pull` untuk sinkronisasi.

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

### 3. Pasang Dependensi
```bash
pip install -r requirements.txt
```

### 4. Siapkan Kunci API (`.env`)
1. Dapatkan Gemini API Key dari [Google AI Studio](https://aistudio.google.com/apikey).
2. Salin berkas `.env.example` menjadi `.env`:
   - **Windows (PowerShell/CMD):** `copy .env.example .env`
   - **macOS / Linux:** `cp .env.example .env`
3. Buka berkas `.env` lalu ganti nilai `GEMINI_API_KEY` dengan kunci API asli Anda.
4. **Penting:** Jangan pernah meng-commit `.env` atau menuliskan kunci API di README, commit message, widget UI, maupun tangkapan layar.

### 5. Menjalankan Pengujian Terminal (Verifikasi Sprint 1)
```bash
python core.py
```

### 6. Menjalankan Antarmuka Web (Sprint 2)
Pastikan `venv` sudah aktif, lalu jalankan:
```bash
streamlit run app.py
```
Aplikasi akan terbuka di browser pada alamat `http://localhost:8501`.

### 7. Verifikasi Keamanan Sebelum Push
```bash
git status
```
Pastikan berkas `.env` **tidak muncul** pada daftar *Untracked files* maupun *Changes to be committed*.

## Alur Demo Mentoring Sprint 2 (5 Menit)
1. Uji singkat `python core.py` di terminal untuk memastikan DoD Sprint 1 tetap hijau.
2. Tunjukkan baris `from core import analisis_tiket, perlu_konfirmasi_petugas` di `app.py` (tanpa duplikasi `SYSTEM_PROMPT` atau stub).
3. Jalankan `streamlit run app.py` dan demonstrasikan: *empty state*, input kosong (`st.warning`), kasus normal dengan 4 metrik + peringatan HITL + expander JSON, serta simulasi gagal koneksi (`st.error`).
4. Jalankan `git status` untuk membuktikan `.env` aman, lalu tunjukkan `README.md`, Tabel Peer Review (10.5), dan Papan Kanban Sprint 2.