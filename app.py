import html
from datetime import datetime
import streamlit as st
import streamlit.components.v1 as components
from core import AnalisisError, MAX_INPUT_CHARS, analisis_tiket, perlu_konfirmasi_petugas

st.set_page_config(
    page_title="Triase Fasilitas Umum — Kelompok 6",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Sembunyikan chrome bawaan Streamlit agar terasa seperti aplikasi mandiri */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
[data-testid="stDeployButton"] {display: none;}
header[data-testid="stHeader"] {
    background: transparent;
}

.stApp {
    background: radial-gradient(circle at 18% 0%, rgba(37, 99, 235, 0.08), transparent 42%), #0B0D12;
}

.block-container {
    max-width: 1240px;
    padding-top: 1.8rem;
    padding-bottom: 2.5rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* Top App Bar */
.topbar {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    background: #11141C;
    border: 1px solid #1E2433;
    border-radius: 12px;
    padding: 0.95rem 1.35rem;
    margin-bottom: 1.35rem;
}
.topbar-left {
    display: flex;
    align-items: center;
    gap: 0.9rem;
}
.brand-mark {
    width: 38px;
    height: 38px;
    border-radius: 9px;
    background: linear-gradient(135deg, #2563EB, #1D4ED8);
    color: #FFFFFF;
    font-weight: 700;
    font-size: 0.9rem;
    letter-spacing: -0.02em;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
}
.topbar-title {
    font-size: 1.05rem;
    font-weight: 700;
    color: #F8FAFC;
    letter-spacing: -0.015em;
    margin: 0;
    line-height: 1.25;
}
.topbar-sub {
    font-size: 0.8rem;
    color: #94A3B8;
    margin: 0.1rem 0 0 0;
}
.topbar-right {
    display: flex;
    align-items: center;
    gap: 0.6rem;
    flex-wrap: wrap;
}
.status-chip {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.76rem;
    font-weight: 500;
    color: #CBD5E1;
    background: #181C27;
    border: 1px solid #262D3F;
    padding: 0.32rem 0.7rem;
    border-radius: 999px;
}
.status-dot-live {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background: #10B981;
    box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.18);
}

/* Panel Container (Streamlit bordered container override) */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: #11141C;
    border: 1px solid #1E2433 !important;
    border-radius: 12px !important;
    padding: 1.25rem 1.35rem !important;
}

.panel-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 0.85rem;
}
.panel-title {
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    color: #94A3B8;
}
.panel-meta {
    font-size: 0.75rem;
    color: #64748B;
}

/* Grid 2x2 Kartu Metrik */
.metric-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.85rem;
    margin-bottom: 1rem;
}
@media (max-width: 720px) {
    .metric-grid {
        grid-template-columns: 1fr;
    }
}
.metric-card {
    background: #161A24;
    border: 1px solid #232A3B;
    border-radius: 10px;
    padding: 0.95rem 1.1rem;
}
.metric-head {
    display: flex;
    align-items: center;
    gap: 0.45rem;
    font-size: 0.74rem;
    font-weight: 500;
    color: #94A3B8;
    margin-bottom: 0.5rem;
}
.metric-head svg {
    width: 14px;
    height: 14px;
    stroke: #64748B;
    flex-shrink: 0;
}
.metric-value {
    font-size: 1.04rem;
    font-weight: 600;
    color: #F8FAFC;
    line-height: 1.35;
    word-break: break-word;
}
.metric-muted {
    color: #64748B;
    font-weight: 500;
    font-style: italic;
}

/* Badge Semantik */
.badge {
    display: inline-flex;
    align-items: center;
    gap: 0.42rem;
    padding: 0.24rem 0.68rem;
    border-radius: 999px;
    font-size: 0.82rem;
    font-weight: 600;
    line-height: 1.3;
}
.badge-dot {
    width: 7px;
    height: 7px;
    border-radius: 50%;
    display: inline-block;
}
.badge-critical { background: rgba(239, 68, 68, 0.14); color: #FCA5A5; border: 1px solid rgba(239, 68, 68, 0.35); }
.badge-critical .badge-dot { background: #EF4444; }
.badge-high { background: rgba(249, 115, 22, 0.14); color: #FDBA74; border: 1px solid rgba(249, 115, 22, 0.35); }
.badge-high .badge-dot { background: #F97316; }
.badge-medium { background: rgba(245, 158, 11, 0.14); color: #FCD34D; border: 1px solid rgba(245, 158, 11, 0.35); }
.badge-medium .badge-dot { background: #F59E0B; }
.badge-low { background: rgba(16, 185, 129, 0.14); color: #6EE7B7; border: 1px solid rgba(16, 185, 129, 0.35); }
.badge-low .badge-dot { background: #10B981; }
.badge-neutral { background: #232A3B; color: #CBD5E1; border: 1px solid #334155; }
.badge-neutral .badge-dot { background: #94A3B8; }

/* Banner HITL */
.hitl-box {
    border-radius: 10px;
    padding: 0.95rem 1.15rem;
    margin-bottom: 1rem;
    border: 1px solid;
    border-left-width: 4px;
}
.hitl-alert {
    background: rgba(239, 68, 68, 0.08);
    border-color: rgba(239, 68, 68, 0.25);
    border-left-color: #EF4444;
    color: #FECACA;
}
.hitl-safe {
    background: rgba(16, 185, 129, 0.06);
    border-color: rgba(16, 185, 129, 0.22);
    border-left-color: #10B981;
    color: #CBD5E1;
}
.hitl-title {
    font-size: 0.86rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-bottom: 0.22rem;
}
.hitl-desc {
    font-size: 0.84rem;
    line-height: 1.5;
    margin: 0;
}

/* Empty State 3 Langkah */
.empty-wrap {
    padding: 0.6rem 0.2rem 0.2rem 0.2rem;
}
.empty-lead {
    font-size: 0.95rem;
    font-weight: 600;
    color: #F8FAFC;
    margin-bottom: 0.35rem;
}
.empty-sub {
    font-size: 0.84rem;
    color: #94A3B8;
    line-height: 1.55;
    margin-bottom: 1.1rem;
}
.step-list {
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
}
.step-item {
    display: flex;
    align-items: flex-start;
    gap: 0.75rem;
    background: #161A24;
    border: 1px solid #232A3B;
    border-radius: 9px;
    padding: 0.75rem 0.9rem;
}
.step-num {
    font-size: 0.72rem;
    font-weight: 700;
    color: #60A5FA;
    background: rgba(37, 99, 235, 0.14);
    border: 1px solid rgba(59, 130, 246, 0.28);
    border-radius: 6px;
    padding: 0.18rem 0.45rem;
    flex-shrink: 0;
}
.step-title {
    font-size: 0.84rem;
    font-weight: 600;
    color: #E2E8F0;
    margin-bottom: 0.12rem;
}
.step-desc {
    font-size: 0.78rem;
    color: #94A3B8;
    line-height: 1.45;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0E1118;
    border-right: 1px solid #1E2433;
}
section[data-testid="stSidebar"] .stButton > button {
    text-align: left;
    justify-content: flex-start;
    font-size: 0.82rem;
    border-radius: 8px;
    background: #151924;
    border: 1px solid #232A3B;
}
section[data-testid="stSidebar"] .stButton > button:hover {
    border-color: #3B82F6;
    background: #1A2030;
}

/* Tombol & Text Area */
.stButton > button[kind="primary"] {
    background: #2563EB;
    border: 1px solid #3B82F6;
    color: #FFFFFF;
    border-radius: 8px;
    font-weight: 600;
    padding: 0.52rem 1.2rem;
}
.stButton > button[kind="primary"]:hover {
    background: #1D4ED8;
    border-color: #2563EB;
}
.stButton > button[kind="secondary"] {
    border-radius: 8px;
    background: #161A24;
    border: 1px solid #262D3F;
    color: #CBD5E1;
}
textarea {
    background: #0D1017 !important;
    border: 1px solid #262D3F !important;
    border-radius: 9px !important;
    font-size: 0.9rem !important;
    color: #F8FAFC !important;
}
textarea:focus {
    border-color: #3B82F6 !important;
    box-shadow: 0 0 0 1px #3B82F6 !important;
}
</style>
"""

CONTOH_KASUS = {
    "kritis": (
        "Kabel lampu di lorong Gedung B lantai 2 terkelupas dan memercikkan api, "
        "kondisi gelap dan membahayakan."
    ),
    "parsial": (
        "Keran wastafel bocor terus dari pagi, lantai jadi basah dan licin."
    ),
    "ambigu": "Tolong segera dicek.",
}

# Ikon SVG monokrom minimalis (tanpa emoji)
ICON_TAG = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/></svg>'
ICON_PIN = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>'
ICON_BOLT = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>'
ICON_SHIELD = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>'

if "riwayat_sesi" not in st.session_state:
    st.session_state["riwayat_sesi"] = []

if "sedang_memproses" not in st.session_state:
    st.session_state["sedang_memproses"] = False

if "pesan_status" not in st.session_state:
    st.session_state["pesan_status"] = None    

def pilih_contoh(kunci: str) -> None:
    st.session_state["input_keluhan"] = CONTOH_KASUS[kunci]


def buka_riwayat(indeks: int) -> None:
    item = st.session_state["riwayat_sesi"][indeks]
    st.session_state["input_keluhan"] = item["teks"]
    st.session_state["hasil_terakhir"] = item["hasil"]
    st.session_state["waktu_terakhir"] = item["waktu"]

def mulai_analisis() -> None:
    st.session_state["pesan_status"] = None
    st.session_state["sedang_memproses"] = True

def reset_form() -> None:
    st.session_state["input_keluhan"] = ""
    st.session_state.pop("hasil_terakhir", None)
    st.session_state.pop("waktu_terakhir", None)
    st.session_state["pesan_status"] = None

def badge_urgensi(nilai: str) -> str:
    teks = html.escape(nilai)
    kunci = nilai.strip().lower()
    if kunci == "kritis":
        cls = "badge-critical"
    elif kunci == "tinggi":
        cls = "badge-high"
    elif kunci == "sedang":
        cls = "badge-medium"
    elif kunci == "rendah":
        cls = "badge-low"
    else:
        cls = "badge-neutral"
    return f'<span class="badge {cls}"><span class="badge-dot"></span>{teks}</span>'


def badge_keselamatan(nilai: str) -> str:
    teks = html.escape(nilai)
    kunci = nilai.strip().lower()
    if kunci == "ya":
        cls = "badge-critical"
        label = "Ya — Berisiko"
    elif kunci == "tidak":
        cls = "badge-low"
        label = "Tidak"
    else:
        cls = "badge-neutral"
        label = teks
    return f'<span class="badge {cls}"><span class="badge-dot"></span>{label}</span>'


st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# Sidebar: Panduan & Preset Demo 1-Klik
with st.sidebar:
    st.markdown('<div class="panel-title">Panduan Operasional</div>', unsafe_allow_html=True)
    st.markdown(
        """
        - Masukkan **satu keluhan** per analisis.
        - Cantumkan lokasi spesifik bila tersedia.
        - Hindari data pribadi sensitif.
        - Kasus **Kritis / Berisiko** wajib dikonfirmasi petugas lapangan.
        """
    )
    st.divider()
    st.markdown('<div class="panel-title">Contoh Masukan Cepat</div>', unsafe_allow_html=True)
    st.button("U1 · Kabel Terkelupas (Kritis)", on_click=pilih_contoh, args=("kritis",), use_container_width=True)
    st.button("U2 · Keran Bocor (Parsial)", on_click=pilih_contoh, args=("parsial",), use_container_width=True)
    st.button("U3 · Pesan Singkat (Ambigu)", on_click=pilih_contoh, args=("ambigu",), use_container_width=True)
    st.divider()
    st.caption("Kelompok 6 · MK230 Kecerdasan Buatan Praktis")

# Top App Bar
jumlah_sesi = len(st.session_state["riwayat_sesi"])
st.markdown(
    f"""
    <div class="topbar">
        <div class="topbar-left">
            <div class="brand-mark">K6</div>
            <div>
                <div class="topbar-title">Konsol Triase Keluhan Fasilitas Umum</div>
                <div class="topbar-sub">Klasifikasi otomatis jenis fasilitas, lokasi, urgensi, dan indikasi keselamatan</div>
            </div>
        </div>
        <div class="topbar-right">
            <span class="status-chip"><span class="status-dot-live"></span>Core Logic Aktif</span>
            <span class="status-chip">{jumlah_sesi} Laporan Dianalisis</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Split-Pane Workspace: Kiri (Input & Riwayat) | Kanan (Hasil Triase)
kolom_kiri, kolom_kanan = st.columns([1.0, 1.15], gap="large")

with kolom_kiri:
    with st.container(border=True):
        st.markdown(
            """
            <div class="panel-header">
                <span class="panel-title">Masukan Laporan</span>
                <span class="panel-meta">Bahasa bebas · Non-TI</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        keluhan = st.text_area(
            "Teks Laporan Keluhan",
            height=175,
            label_visibility="collapsed",
            placeholder="Tulis laporan keluhan di sini, misalnya: Lampu tangga darurat Gedung A lantai 3 mati total sejak kemarin sore...",
            key="input_keluhan",
        )

        warna_counter = "#f87171" if len(keluhan) > MAX_INPUT_CHARS else "#94a3b8"
        st.markdown(
            f'<div id="counter-keluhan" style="font-size:0.82rem; color:{warna_counter}; margin-top:-6px; margin-bottom:10px;">'
            f"Panjang teks: {len(keluhan)} / {MAX_INPUT_CHARS} karakter</div>",
            unsafe_allow_html=True,
        )
        components.html(
            f"""
            <script>
            const doc = window.parent.document;
            if (!doc._k6CounterBound) {{
                doc._k6CounterBound = true;
                doc.addEventListener("input", function (e) {{
                    if (e.target && e.target.tagName === "TEXTAREA") {{
                        const el = doc.getElementById("counter-keluhan");
                        if (el) {{
                            const n = e.target.value.length;
                            el.textContent = "Panjang teks: " + n + " / {MAX_INPUT_CHARS} karakter";
                            el.style.color = n > {MAX_INPUT_CHARS} ? "#f87171" : "#94a3b8";
                        }}
                    }}
                }});
            }}
            </script>
            """,
            height=0,
        )

    b1, b2 = st.columns([1.6, 1.0])
    with b1:
        st.button(
            "Analisis Laporan",
            type="primary",
            on_click=mulai_analisis,
            disabled=st.session_state["sedang_memproses"],
            use_container_width=True,
        )
    with b2:
        st.button(
            "Bersihkan",
            type="secondary",
            on_click=reset_form,
            disabled=st.session_state["sedang_memproses"],
            use_container_width=True,
        )

    if st.session_state["sedang_memproses"]:
        if not keluhan.strip():
            st.session_state["pesan_status"] = (
                "warning",
                "Masukan tidak boleh kosong. Silakan isi teks terlebih dahulu.",
            )
            st.session_state["sedang_memproses"] = False
            st.rerun()
        elif len(keluhan) > MAX_INPUT_CHARS:
            st.session_state["pesan_status"] = (
                "warning",
                f"Teks terlalu panjang. Ringkas maksimal {MAX_INPUT_CHARS} karakter.",
            )
            st.session_state["sedang_memproses"] = False
            st.rerun()
        else:
            try:
                with st.spinner("Menganalisis laporan melalui modul inti..."):
                    hasil = analisis_tiket(keluhan)
                    waktu = datetime.now().strftime("%H:%M:%S")
                    st.session_state["hasil_terakhir"] = hasil
                    st.session_state["waktu_terakhir"] = waktu
                    st.session_state["riwayat_sesi"].insert(
                        0,
                        {
                            "waktu": waktu,
                            "teks": keluhan.strip(),
                            "hasil": hasil,
                        },
                    )
                    st.session_state["riwayat_sesi"] = st.session_state["riwayat_sesi"][:5]
            except AnalisisError as err:
                st.session_state["pesan_status"] = ("error", str(err))
            except Exception:
                st.session_state["pesan_status"] = (
                    "error",
                    "Terjadi kendala tak terduga pada sistem. Silakan coba beberapa saat lagi.",
                )
            finally:
                st.session_state["sedang_memproses"] = False
            st.rerun()

    if st.session_state["pesan_status"]:
        jenis_pesan, isi_pesan = st.session_state["pesan_status"]
        if jenis_pesan == "warning":
            st.warning(isi_pesan)
        else:
            st.error(isi_pesan)

    # Riwayat Analisis Sesi (tanpa memanggil API ulang)
    if st.session_state["riwayat_sesi"]:
        with st.container(border=True):
            st.markdown(
                """
                <div class="panel-header">
                    <span class="panel-title">Riwayat Sesi Ini</span>
                    <span class="panel-meta">Klik untuk tinjau ulang</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            for idx, item in enumerate(st.session_state["riwayat_sesi"]):
                ringkas = item["teks"][:48] + ("..." if len(item["teks"]) > 48 else "")
                urg = item["hasil"].get("tingkat_urgensi", "-")
                st.button(
                    f"[{item['waktu']}] {urg} · {ringkas}",
                    key=f"riwayat_{idx}",
                    on_click=buka_riwayat,
                    args=(idx,),
                    use_container_width=True,
                )

with kolom_kanan:
    with st.container(border=True):
        waktu_label = st.session_state.get("waktu_terakhir", "Menunggu masukan")
        st.markdown(
            f"""
            <div class="panel-header">
                <span class="panel-title">Hasil Klasifikasi & Keputusan HITL</span>
                <span class="panel-meta">{html.escape(waktu_label)}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if "hasil_terakhir" in st.session_state:
            hasil = st.session_state["hasil_terakhir"]
            jenis = hasil.get("jenis_fasilitas", "Tidak Diketahui")
            lokasi = hasil.get("lokasi", "Tidak Diketahui")
            urgensi = hasil.get("tingkat_urgensi", "Tidak Diketahui")
            keselamatan = hasil.get("indikasi_keselamatan", "Tidak Diketahui")

            lokasi_html = (
                f'<div class="metric-value metric-muted">{html.escape(lokasi)}</div>'
                if lokasi.strip().lower() == "tidak diketahui"
                else f'<div class="metric-value">{html.escape(lokasi)}</div>'
            )

            st.markdown(
                f"""
                <div class="metric-grid">
                    <div class="metric-card">
                        <div class="metric-head">{ICON_TAG}<span>Jenis Fasilitas</span></div>
                        <div class="metric-value">{html.escape(jenis)}</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-head">{ICON_PIN}<span>Lokasi Kejadian</span></div>
                        {lokasi_html}
                    </div>
                    <div class="metric-card">
                        <div class="metric-head">{ICON_BOLT}<span>Tingkat Urgensi</span></div>
                        <div>{badge_urgensi(urgensi)}</div>
                    </div>
                    <div class="metric-card">
                        <div class="metric-head">{ICON_SHIELD}<span>Indikasi Keselamatan</span></div>
                        <div>{badge_keselamatan(keselamatan)}</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if perlu_konfirmasi_petugas(hasil):
                st.markdown(
                    """
                    <div class="hitl-box hitl-alert">
                        <div class="hitl-title">Eskalasi Cepat Diperlukan (Human-in-the-Loop)</div>
                        <p class="hitl-desc">
                            Terdeteksi indikasi keselamatan atau tingkat urgensi tinggi/kritis.
                            Wajib segera dikonfirmasi oleh petugas lapangan sebelum tindakan dilakukan.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    """
                    <div class="hitl-box hitl-safe">
                        <div class="hitl-title">Verifikasi Rutin (Human-in-the-Loop)</div>
                        <p class="hitl-desc">
                            Tidak terdeteksi bahaya darurat. Laporan dapat dimasukkan ke antrean
                            pengecekan pemeliharaan rutin setelah verifikasi petugas.
                        </p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

            with st.expander("Audit Data Teknis (JSON)"):
                st.json(hasil)
        else:
            st.markdown(
                """
                <div class="empty-wrap">
                    <div class="empty-lead">Belum ada laporan yang dianalisis</div>
                    <div class="empty-sub">
                        Masukkan teks keluhan di panel kiri atau gunakan salah satu contoh cepat di sidebar
                        untuk menjalankan klasifikasi otomatis.
                    </div>
                    <div class="step-list">
                        <div class="step-item">
                            <span class="step-num">01</span>
                            <div>
                                <div class="step-title">Input Laporan Bebas</div>
                                <div class="step-desc">Tulis kondisi fasilitas umum apa adanya tanpa format khusus.</div>
                            </div>
                        </div>
                        <div class="step-item">
                            <span class="step-num">02</span>
                            <div>
                                <div class="step-title">Ekstraksi Terstruktur</div>
                                <div class="step-desc">Modul inti memetakan fasilitas, lokasi, urgensi, dan keselamatan.</div>
                            </div>
                        </div>
                        <div class="step-item">
                            <span class="step-num">03</span>
                            <div>
                                <div class="step-title">Konfirmasi Petugas (HITL)</div>
                                <div class="step-desc">Kasus berisiko otomatis ditandai agar segera dikonfirmasi petugas.</div>
                            </div>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )