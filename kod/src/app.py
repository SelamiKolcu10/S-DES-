# ============================================================
#  app.py — S-DES Şifreleme Sistemi Arayüzü
#  ROL 2 — Arayüz ve Görselleştirme Geliştirici
#
#  GELİŞTİRME (mock): sdes_mock'tan import
#  ------------------------------------------
#  from sdes_mock import encrypt, decrypt, generate_keys, brute_force_attack
#  from sdes_mock import ecb_encrypt, cbc_encrypt, ecb_decrypt, cbc_decrypt
#
#  ENTEGRASYON (gerçek algoritma) — ŞU AN AKTİF:
# ============================================================

import streamlit as st
import pandas as pd
import time

# -- ENTEGRASYON: Gerçek modüller -----------------------------
from sdes_core import encrypt, decrypt, generate_keys
from sdes_modes import ecb_encrypt, cbc_encrypt, ecb_decrypt, cbc_decrypt
from sdes_attack import brute_force_attack, differential_analysis

# -- Sayfa ayarları --------------------------------------------
st.set_page_config(
    page_title="S-DES Şifreleme Sistemi",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -- Özel CSS -------------------------------------------------
st.markdown(
    """
<style>
/* Genel arka plan */
.stApp {
background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
color: #e8e8f0;
}

/* Sidebar */
section[data-testid="stSidebar"] {
background: linear-gradient(180deg, #1a1a3e 0%, #16213e 100%);
border-right: 1px solid #4a4a8a;
}

/* Başlık kutusu */
.hero-box {
background: linear-gradient(135deg, rgba(100,60,200,0.35), rgba(30,180,255,0.25));
border: 1px solid rgba(120,80,220,0.5);
border-radius: 16px;
padding: 28px 36px;
margin-bottom: 24px;
backdrop-filter: blur(10px);
}
.hero-box h1 {
font-size: 2.2rem;
font-weight: 800;
background: linear-gradient(90deg, #a78bfa, #38bdf8);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
margin: 0 0 6px 0;
}
.hero-box p {
color: #cbd5e1;
margin: 0;
font-size: 0.95rem;
}

/* Kart */
.card {
background: rgba(255,255,255,0.06);
border: 1px solid rgba(255,255,255,0.15);
border-radius: 12px;
padding: 20px;
margin-bottom: 16px;
box-shadow: 0 4px 10px rgba(0,0,0,0.15);
}

/* Sonuç kutusu */
.result-box {
background: linear-gradient(135deg, rgba(34,197,94,0.15), rgba(16,185,129,0.10));
border: 1px solid rgba(34,197,94,0.4);
border-radius: 12px;
padding: 18px 22px;
font-family: 'Courier New', monospace;
font-size: 1.1rem;
font-weight: 700;
color: #4ade80;
margin: 12px 0;
text-align: center;
letter-spacing: 0.15em;
}

/* Step badge */
.step-badge {
display: inline-block;
background: linear-gradient(90deg, #6366f1, #8b5cf6);
color: white;
padding: 2px 10px;
border-radius: 20px;
font-size: 0.75rem;
font-weight: 700;
margin-right: 8px;
}

/* Bit görselleştirme */
.bit-row {
display: flex;
gap: 6px;
flex-wrap: wrap;
margin: 6px 0;
}
.bit-box {
width: 32px;
height: 32px;
border-radius: 6px;
display: flex;
align-items: center;
justify-content: center;
font-weight: 800;
font-size: 1rem;
font-family: monospace;
}
.bit-1 {
background: linear-gradient(135deg, #6366f1, #8b5cf6);
color: white;
box-shadow: 0 2px 8px rgba(99,102,241,0.5);
}
.bit-0 {
background: rgba(255,255,255,0.08);
color: #cbd5e1;
border: 1px solid rgba(255,255,255,0.15);
}

/* Tab stili */
.stTabs [data-baseweb="tab-list"] {
gap: 8px;
background: rgba(255,255,255,0.03);
border-radius: 12px;
padding: 6px;
}
.stTabs [data-baseweb="tab"] {
border-radius: 8px;
color: #cbd5e1;
font-weight: 600;
}
.stTabs [aria-selected="true"] {
background: linear-gradient(135deg, #6366f1, #8b5cf6) !important;
color: white !important;
}

/* Metric */
div[data-testid="stMetric"] {
background: rgba(255,255,255,0.06);
border: 1px solid rgba(255,255,255,0.15);
border-radius: 10px;
padding: 14px;
}
div[data-testid="stMetricLabel"] {
color: #cbd5e1 !important;
}
div[data-testid="stMetricValue"] {
color: #e2e8f0 !important;
}

/* Expander */
.streamlit-expanderHeader {
background: rgba(99,102,241,0.1) !important;
border-radius: 8px !important;
border: 1px solid rgba(99,102,241,0.25) !important;
color: #e2e8f0 !important;
font-weight: 600 !important;
}

div[data-testid="stExpander"] div[role="button"] p {
color: #e2e8f0 !important;
}

/* DataFrame ve element içeriğindeki baz metinleri düzelt */
div[data-testid="stDataFrame"] {
color: #e2e8f0 !important;
}

/* Buton */
.stButton > button[kind="primary"] {
background: linear-gradient(135deg, #6366f1, #8b5cf6);
border: none;
border-radius: 10px;
font-weight: 700;
font-size: 1rem;
color: white !important;
transition: transform 0.15s, box-shadow 0.15s;
box-shadow: 0 4px 15px rgba(99,102,241,0.4);
}
.stButton > button[kind="primary"]:hover {
transform: translateY(-2px);
box-shadow: 0 8px 25px rgba(99,102,241,0.6);
color: white !important;
}

.stButton > button[kind="secondary"] {
background: rgba(255, 255, 255, 0.05);
border: 1px solid rgba(255, 255, 255, 0.2);
color: #e2e8f0 !important;
border-radius: 10px;
font-weight: 600;
transition: all 0.2s;
}
.stButton > button[kind="secondary"]:hover {
background: rgba(255, 255, 255, 0.15);
color: #ffffff !important;
border-color: rgba(255, 255, 255, 0.4);
}

/* Fixed white text issue in inputs */
.stTextInput input, .stTextArea textarea, .stNumberInput input {
color: #e2e8f0 !important;
background-color: rgba(15, 23, 42, 0.6) !important;
border: 1px solid #334155 !important;
}
.stTextInput input:focus, .stTextArea textarea:focus, .stNumberInput input:focus {
border-color: #6366f1 !important;
box-shadow: 0 0 0 1px #6366f1 !important;
}

/* Fix dark labels and unreadable option texts on the dark background */
label,
div[data-testid="stMarkdownContainer"] p,
.stRadio div[role="radiogroup"] label span,
.stSelectbox label, 
.stNumberInput label, 
.stTextInput label, 
.stTextArea label {
color: #cbd5e1 !important;
}

.stRadio div[role="radiogroup"] label {
color: #cbd5e1 !important;
}

/* Alert renkleri düzelt */
div[data-testid="stAlert"] {
border-radius: 10px;
}

/* Gizle Streamlit branding */
#MainMenu, footer {visibility: hidden;}
header[data-testid="stHeader"] {background: rgba(0,0,0,0);}
</style>
""",
    unsafe_allow_html=True,
)


# -- Yardımcı Fonksiyonlar -------------------------------------


def validate_binary(text: str, length: int, field_name: str) -> bool:
    """Binary girişi doğrula ve hata mesajı göster."""
    if len(text) > length:
        st.error(
            f"❌ **UYARI:** {field_name} {length} bitten fazla olamaz! (Şu an: {len(text)} bit girdiniz)"
        )
        return False
    if len(text) < length:
        st.error(
            f"❌ **UYARI:** {field_name} tam {length} bit olmalı! (Şu an: {len(text)} bit girdiniz)"
        )
        return False
    if not all(c in "01" for c in text):
        st.error(
            f"❌ **UYARI:** {field_name} sadece '0' ve '1' karakterlerini içerebilir! Lütfen diğer karakterleri temizleyin."
        )
        return False
    return True


def bits_to_str(bits: list) -> str:
    return "".join(map(str, bits))


def render_bits(bits: list, label: str = "", show_indices: bool = False):
    """Bit listesini renkli kutucuklarla gösterir. İstenirse kutuların üstünde indeks (1, 2..) yazar."""
    if label:
        st.markdown(
            f"<div style='color:#cbd5e1;font-size:0.85rem;margin-bottom:4px;'>{label}</div>", 
            unsafe_allow_html=True
        )
    html = '<div class="bit-row">'
    for i, b in enumerate(bits, 1):
        cls = "bit-1" if b == 1 else "bit-0"
        idx_html = f"<div style='font-size:0.65rem;color:#94a3b8;text-align:center;margin-bottom:2px;'>{i}</div>" if show_indices else ""
        html += f'<div style="display:flex;flex-direction:column;align-items:center;">{idx_html}<div class="bit-box {cls}">{b}</div></div>'
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def render_table(name: str, table: list):
    """Permutasyon tablosunu küçük mavi-mor kutucuklarla görselleştirir."""
    st.markdown(
        f"<div style='font-size:0.85rem;color:#a78bfa;margin:8px 0 6px 0;'>📋 <b>{name}</b> Permütasyon Tablosu (Nereden Hangi Bit Alınacak):</div>",
        unsafe_allow_html=True,
    )
    html = '<div style="display:flex;gap:4px;margin-bottom:16px;flex-wrap:wrap;">'
    for val in table:
        html += f'<div style="background:rgba(99,102,241,0.15);border:1px solid rgba(99,102,241,0.4);border-radius:6px;padding:4px 10px;font-family:monospace;font-weight:700;font-size:0.95rem;color:#c7d2fe;">{val}</div>'
    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


def render_step(step: dict, idx: int = None):
    """Tek bir adımı güzel görselleştir."""
    badge = f'<span class="step-badge">#{idx}</span>' if idx is not None else ""
    st.markdown(f"{badge}**{step['step_name']}**", unsafe_allow_html=True)

    has_table = "table" in step
    if has_table:
        render_table(step.get("table_name", "Tablo"), step["table"])

    if "data" in step:
        render_bits(step["data"], "Veri:", show_indices=has_table)

    if "input" in step and "output" in step:
        col_a, col_b = st.columns(2)
        with col_a:
            render_bits(step["input"], "📥 Giriş:", show_indices=has_table)
        with col_b:
            # Çıkış kısmında da kaçıncı bit olduğunu görmek yardımcı olabilir
            render_bits(step["output"], "📤 Çıkış:", show_indices=has_table)

    if "left" in step and "right" in step:
        col_a, col_b = st.columns(2)
        with col_a:
            render_bits(step["left"], "◀ Sol (L):")
        with col_b:
            render_bits(step["right"], "▶ Sağ (R):")

    if "combined" in step:
        render_bits(step["combined"], "🔗 Birleşik:")

    if "key" in step:
        render_bits(step["key"], "🔑 Alt Anahtar:")

    if "substeps" in step:
        for sub in step["substeps"]:
            with st.container():
                st.markdown(
                    f"<div style='margin-left:20px;padding:8px;border-left:3px solid #6366f1;'>"
                    f"↳ **{sub['step_name']}**</div>",
                    unsafe_allow_html=True,
                )
                if "input" in sub and "output" in sub:
                    sub_col_a, sub_col_b = st.columns(2)
                    with sub_col_a:
                        render_bits(sub["input"], "Giriş:")
                    with sub_col_b:
                        render_bits(sub["output"], "Çıkış:")
                if "key" in sub:
                    render_bits(sub["key"], "🔑 Key:")


# -- SIDEBAR --------------------------------------------------

with st.sidebar:
    st.markdown(
        """
<div style="text-align:center;padding:20px 0 16px 0;">
<div style="font-size:3rem;">🔐</div>
<div style="font-size:1.3rem;font-weight:800;background:linear-gradient(90deg,#a78bfa,#38bdf8);
-webkit-background-clip:text;-webkit-text-fill-color:transparent;
margin:8px 0 4px 0;">S-DES</div>
<div style="color:#64748b;font-size:0.78rem;">Simplified Data Encryption Standard</div>
</div>
    """,
        unsafe_allow_html=True,
    )
    st.divider()

    st.markdown(
        """
<div style="background:rgba(99,102,241,0.08);border:1px solid rgba(99,102,241,0.2);
border-radius:10px;padding:14px;margin-bottom:12px;">
<div style="color:#a78bfa;font-weight:700;font-size:0.85rem;margin-bottom:8px;"> Hızlı Gezinti</div>
<div style="color:#cbd5e1;font-size:0.8rem;line-height:2;">
 Şifreleme / Çözme<br>
📦 ECB &amp; CBC Modları<br>
⚔️ Brute-Force Saldırı<br>
🔬 Diferansiyel Analiz<br>
 Referans Tablolar ← <span style="color:#4ade80;">YENİ</span>
</div>
</div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
<div style="background:rgba(16,185,129,0.07);border:1px solid rgba(16,185,129,0.2);
border-radius:10px;padding:14px;margin-bottom:12px;">
<div style="color:#34d399;font-weight:700;font-size:0.85rem;margin-bottom:6px;">⚡ Anahtar Boyutu</div>
<div style="display:flex;align-items:center;gap:8px;">
<div style="flex:1;text-align:center;background:rgba(16,185,129,0.15);border-radius:8px;
padding:8px;font-family:monospace;color:#4ade80;font-weight:700;">10-bit</div>
<div style="color:#64748b;">-></div>
<div style="flex:1;text-align:center;background:rgba(99,102,241,0.15);border-radius:8px;
padding:8px;font-family:monospace;color:#a78bfa;font-weight:700;">1024</div>
</div>
<div style="color:#64748b;font-size:0.75rem;text-align:center;margin-top:6px;">olası anahtar (2¹⁰)</div>
</div>
    """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
<div style="background:rgba(249,115,22,0.07);border:1px solid rgba(249,115,22,0.2);
border-radius:10px;padding:14px;">
<div style="color:#fb923c;font-weight:700;font-size:0.85rem;margin-bottom:6px;">📖 Kaynak</div>
<div style="color:#cbd5e1;font-size:0.78rem;line-height:1.7;">
William Stallings<br>
<em>Cryptography &amp; Network Security</em><br>
<span style="color:#64748b;">🎓 BMI3245 Data Security</span>
</div>
</div>
    """,
        unsafe_allow_html=True,
    )


# -- ANA BAŞLIK ------------------------------------------------

st.markdown(
    """
<div class="hero-box">
<h1>🔐 S-DES Şifreleme Sistemi</h1>
<p>Simplified DES (S-DES) algoritması ile şifreleme, çözme, çalışma modları ve güvenlik analizi</p>
</div>
""",
    unsafe_allow_html=True,
)

# -- SEKMELER -------------------------------------------------

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        " Şifreleme / Çözme",
        "📦 Çalışma Modları",
        "⚔️ Brute-Force Saldırı",
        "🔬 Diferansiyel Analiz",
        " Referans Tablolar",
    ]
)


# ══════════════════════════════════════════════════════════════
# SEKME 1 — Şifreleme / Çözme
# ══════════════════════════════════════════════════════════════

with tab1:
    col1, col2 = st.columns([1, 1], gap="large")

    with col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📥 Giriş Parametreleri")

        key_format = st.selectbox(
            "🔑 Anahtar Giriş Formatı",
            ["Binary (10-bit)", "Decimal (0-1023)"],
            key="key_fmt_tab1",
        )

        key_input_raw = ""
        if key_format == "Binary (10-bit)":
            key_input_raw = st.text_input(
                "🔑 10-bit Anahtar (binary)",
                value="0111111101",
                help="Sadece 0 ve 1 karakterleri. Tam 10 karakter olmalı.",
                key="key_bin_tab1",
            )
            st.caption(f"Girilen: `{key_input_raw}` ({len(key_input_raw)}/10 karakter)")
        else:
            key_dec = st.number_input(
                "🔢 Anahtar (Decimal 0–1023)",
                min_value=0,
                max_value=1023,
                value=509,
                key="key_dec_tab1",
            )
            key_input_raw = format(int(key_dec), "010b")
            st.caption(f"Binary karşılığı: `{key_input_raw}`")

        input_format = st.selectbox(
            "📋 Giriş Formatı",
            ["Binary (8-bit)", "Decimal (0-255)", "ASCII Karakter"],
            key="fmt_tab1",
        )

        plain_input_raw = None
        plain_bits = None

        if input_format == "Binary (8-bit)":
            plain_input_raw = st.text_input(
                "📝 8-bit Metin (binary)", value="10101010", key="plain_bin"
            )
            st.caption(
                f"Girilen: `{plain_input_raw}` ({len(plain_input_raw)}/8 karakter)"
            )

        elif input_format == "Decimal (0-255)":
            dec_val = st.number_input(
                "🔢 Decimal Değer (0–255)",
                min_value=0,
                max_value=255,
                value=170,
                key="plain_dec",
            )
            plain_input_raw = format(int(dec_val), "08b")
            st.caption(f"Binary karşılığı: `{plain_input_raw}`")

        else:
            ascii_char = st.text_input(
                "🔤 ASCII Karakter", value="A", max_chars=1, key="plain_ascii"
            )
            if ascii_char:
                plain_input_raw = format(ord(ascii_char[0]), "08b")
                st.caption(
                    f"ASCII kodu: {ord(ascii_char[0])} -> Binary: `{plain_input_raw}`"
                )

        operation = st.radio(
            " İşlem Seçin",
            [" Şifrele", " Çöz"],
            horizontal=True,
            key="op_tab1",
        )

        run_btn = st.button(
            "▶️ Çalıştır", type="primary", use_container_width=True, key="run_tab1"
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader("📤 Sonuç")

        result = None

        if run_btn:
            ok_key = validate_binary(key_input_raw, 10, "Anahtar")
            ok_plain = plain_input_raw and validate_binary(plain_input_raw, 8, "Metin")

            if ok_key and ok_plain:
                key_bits = [int(b) for b in key_input_raw]
                plain_bits = [int(b) for b in plain_input_raw]

                with st.spinner("İşleniyor..."):
                    if "Şifrele" in operation:
                        result = encrypt(plain_bits, key_bits)
                        op_label = "Şifreleme"
                        icon = ""
                    else:
                        result = decrypt(plain_bits, key_bits)
                        op_label = "Şifre Çözme"
                        icon = ""

                cipher_str = bits_to_str(result["ciphertext"])
                dec_val_out = int(cipher_str, 2)

                st.success(f"[OK] {op_label} Tamamlandı!")

                st.markdown(
                    f"""
<div class="result-box">
{icon} {cipher_str}
</div>
                """,
                    unsafe_allow_html=True,
                )

                m1, m2, m3 = st.columns(3)
                with m1:
                    st.metric("Binary", cipher_str)
                with m2:
                    st.metric("Decimal", dec_val_out)
                with m3:
                    try:
                        ascii_out = (
                            chr(dec_val_out) if 32 <= dec_val_out <= 126 else "—"
                        )
                    except Exception:
                        ascii_out = "—"
                    st.metric("ASCII", ascii_out)

                st.divider()

                # Anahtar bilgisi
                keys_info = generate_keys(key_bits)
                k1_str = bits_to_str(keys_info["K1"])
                k2_str = bits_to_str(keys_info["K2"])
                kg_col1, kg_col2 = st.columns(2)
                with kg_col1:
                    st.markdown(f"**K1:** `{k1_str}`")
                with kg_col2:
                    st.markdown(f"**K2:** `{k2_str}`")

        else:
            st.markdown(
                """
<div style="text-align:center;color:#475569;padding:50px 20px;">
<div style="font-size:3rem;">🔐</div>
<p style="font-size:1rem;margin-top:12px;">
Sol taraftan parametreleri girin<br>ve <strong>Çalıştır</strong> butonuna basın.
</p>
</div>
            """,
                unsafe_allow_html=True,
            )

        st.markdown("</div>", unsafe_allow_html=True)

    # --- Adım Adım Görselleştirme ---------------------------
    if result:
        st.divider()
        st.subheader("📋 Adım Adım İşlem Detayları")

        c_left, c_right = st.columns(2)

        with c_left:
            with st.expander("🔑 Anahtar Üretimi (Key Scheduling)", expanded=False):
                for i, step in enumerate(result["key_steps"], 1):
                    with st.container():
                        render_step(step, i)
                        st.markdown("---")

        with c_right:
            step_title = " Şifreleme Adımları (Feistel)" if "Şifrele" in operation else " Şifre Çözme Adımları (Feistel)"
            with st.expander(step_title, expanded=False):
                for i, step in enumerate(result["steps"], 1):
                    with st.container():
                        render_step(step, i)
                        if i < len(result["steps"]):
                            st.markdown("---")

        # Akış diyagramı
        with st.expander("🗺️ S-DES Genel Akış Diyagramı", expanded=False):
            st.markdown("""
```text
Plaintext (8 bit)                 Key (10 bit)
       │                               │
       ▼                               ▼
   ┌-------┐                        ┌-----┐
   │  IP   │                        │ P10 │ ← [3,5,2,7,4,10,1,9,8,6]
   └---┬---┘                        └--┬--┘
       │                               │  ← (LS-1: Sola 1 Kaydırma)
  ┌----┴----┐                          │
  │ L0 │ R0 │                       ┌-----┐
  └----┬----┘                       │ P8  │ ← [6,3,7,4,8,5,10,9]
       │       ┌------------┐       └--┬--┘
       │       │  fK1 (K1)  │ ◄--------┘  K1 (8 bit)
       │       └------------┘
  L1 = L0 XOR fK1                        │  ← (LS-2: Sola 2 Kaydırma)
       │                               │
     [ SW ]  ← (Yarıları Takas Et)     ▼
       │                            ┌-----┐
  ┌----┴----┐                       │ P8  │ ← [6,3,7,4,8,5,10,9]
  │ L1 │ R1 │                       └--┬--┘
  └----┬----┘                          │
       │       ┌------------┐          │
       │       │  fK2 (K2)  │ ◄--------┘  K2 (8 bit)
       │       └------------┘
  L2 = L1 XOR fK2
       │
   ┌-------┐
   │ IP-1  │  ← Ters Permütasyon
   └-------┘
       │
       ▼
```
""")

# ══════════════════════════════════════════════════════════════
# SEKME 2 — Çalışma Modları (ECB / CBC)
# ══════════════════════════════════════════════════════════════

with tab2:
    st.subheader("📦 Çalışma Modları — ECB & CBC")

    left_col, right_col = st.columns([1, 1], gap="large")

    with left_col:
        st.markdown('<div class="card">', unsafe_allow_html=True)

        mode = st.selectbox(
            "🏷️ Mod Seçin",
            ["ECB — Electronic Code Book", "CBC — Cipher Block Chaining"],
            key="mode_sel",
        )

        key_format_2 = st.selectbox(
            "🔑 Anahtar Formatı",
            ["Binary (10-bit)", "Decimal (0-1023)"],
            key="key_fmt_tab2",
        )

        key_input_raw_2 = ""
        if key_format_2 == "Binary (10-bit)":
            key_input_raw_2 = st.text_input(
                "🔑 10-bit Anahtar",
                value="0111111101",
                key="key_bin_tab2",
            )
        else:
            key_dec_2 = st.number_input(
                "🔢 Anahtar (Decimal 0–1023)",
                min_value=0,
                max_value=1023,
                value=509,
                key="key_dec_tab2",
            )
            key_input_raw_2 = format(int(key_dec_2), "010b")
            st.caption(f"Binary karşılığı: `{key_input_raw_2}`")

        op_mode = st.radio(
            " İşlem", [" Şifrele", " Çöz"], horizontal=True, key="op_mode"
        )

        if "Şifrele" in op_mode:
            text_input = st.text_area(
                "📝 Şifrelenecek Metin (ASCII)",
                value="ABC",
                height=80,
                key="text_mode",
                help="Her karakter 8-bit blok olarak şifrelenir.",
            )
        else:
            st.info(
                " Çözme için aşağıya şifreli metin (hex) girin veya daha önce şifrelenmiş blokları kullanın."
            )
            text_input = st.text_area(
                "📝 Şifrelenecek Metin (ASCII)",
                value="ABC",
                height=80,
                key="text_mode_dec",
                help="Önce şifrele modunu deneyin, çözme için önce şifreli bloğu elde edin.",
            )

        iv_bits = None
        if "CBC" in mode:
            iv_input = st.text_input(
                "🔄 8-bit IV (Başlangıç Vektörü)",
                value="10101010",
                key="iv_input",
                help="CBC modunda her blok bir önceki şifreli blokla XOR'lanır. İlk blok için IV kullanılır.",
            )

        run_mode_btn = st.button(
            "▶️ Çalıştır", type="primary", use_container_width=True, key="run_mode"
        )
        st.markdown("</div>", unsafe_allow_html=True)

        # ECB ve CBC açıklaması
        if "ECB" in mode:
            st.markdown(
                """
<div class="card" style="border-color:rgba(99,102,241,0.3);">
<h4 style="color:#a78bfa;margin:0 0 8px 0;">📖 ECB Modu</h4>
<p style="color:#cbd5e1;font-size:0.88rem;margin:0;">
Her blok <strong>bağımsız</strong> olarak aynı anahtarla şifrelenir.
Aynı düz metin blokları her zaman aynı şifreli metin bloğunu üretir.
Basit ama örüntü güvenlik açığına sahiptir.
</p>
</div>
            """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                """
<div class="card" style="border-color:rgba(139,92,246,0.3);">
<h4 style="color:#a78bfa;margin:0 0 8px 0;">📖 CBC Modu</h4>
<p style="color:#cbd5e1;font-size:0.88rem;margin:0;">
Her blok şifreden önce <strong>önceki şifreli blokla XOR</strong>'lanır.
İlk blok IV ile XOR'lanır. Örüntü gizleme açısından ECB'den üstündür.
</p>
</div>
            """,
                unsafe_allow_html=True,
            )

    with right_col:
        if run_mode_btn:
            ok = validate_binary(key_input_raw_2, 10, "Anahtar")

            if "CBC" in mode:
                ok = ok and validate_binary(iv_input, 8, "IV")

            if not text_input:
                st.error("❌ Metin boş olamaz!")
                ok = False

            if ok:
                key_bits_2 = [int(b) for b in key_input_raw_2]

                with st.spinner("Bloklar işleniyor..."):
                    if "ECB" in mode:
                        if "Şifrele" in op_mode:
                            mode_result = ecb_encrypt(text_input, key_bits_2)
                        else:
                            # Önce şifrele, sonra çöz (demo amaçlı)
                            enc = ecb_encrypt(text_input, key_bits_2)
                            mode_result = ecb_decrypt(
                                enc["ciphertext_blocks"], key_bits_2
                            )
                    else:
                        iv_bits = [int(b) for b in iv_input]
                        if "Şifrele" in op_mode:
                            mode_result = cbc_encrypt(text_input, key_bits_2, iv_bits)
                        else:
                            enc = cbc_encrypt(text_input, key_bits_2, iv_bits)
                            mode_result = cbc_decrypt(
                                enc["ciphertext_blocks"], key_bits_2, iv_bits
                            )

                st.success("[OK] İşlem Tamamlandı!")

                # Genel özet
                blocks = mode_result["block_steps"]
                st.markdown(f"**{len(blocks)} blok** işlendi")

                # Blok tablosu
                table_data = []
                for blk in blocks:
                    row = {"Blok #": blk["block_index"] + 1}
                    if "plaintext_block" in blk:
                        row["Düz Metin"] = bits_to_str(blk["plaintext_block"])
                    if "ciphertext_block" in blk:
                        row["Şifreli"] = bits_to_str(blk["ciphertext_block"])
                    if "xor_input" in blk:
                        row["XOR Giriş"] = bits_to_str(blk["xor_input"])
                    if "prev_block" in blk:
                        row["Önceki Blok"] = bits_to_str(blk["prev_block"])
                    table_data.append(row)

                st.dataframe(
                    pd.DataFrame(table_data).set_index("Blok #"),
                    use_container_width=True,
                )

                # Blok detayları
                st.subheader(" Blok Detayları")
                for blk in blocks:
                    with st.expander(
                        f"📦 Blok {blk['block_index'] + 1}", expanded=False
                    ):
                        if "plaintext_block" in blk:
                            render_bits(blk["plaintext_block"], "Düz Metin:")
                        if "prev_block" in blk:
                            render_bits(blk["prev_block"], "Önceki Blok (IV/C_{i-1}):")
                        if "xor_input" in blk:
                            render_bits(blk["xor_input"], "XOR Sonrası:")
                        if "ciphertext_block" in blk:
                            render_bits(blk["ciphertext_block"], "Şifreli Blok:")
                        if "decrypted_raw" in blk:
                            render_bits(blk["decrypted_raw"], "Çözülmüş (Ham):")
        else:
            st.markdown(
                """
<div style="text-align:center;color:#475569;padding:60px 20px;">
<div style="font-size:3.5rem;">📦</div>
<p style="font-size:1rem;margin-top:12px;">
Sol taraftan modu seçin ve<br><strong>Çalıştır</strong> butonuna basın.
</p>
</div>
            """,
                unsafe_allow_html=True,
            )


# ══════════════════════════════════════════════════════════════
# SEKME 3 — Brute-Force Saldırı
# ══════════════════════════════════════════════════════════════

with tab3:
    st.subheader("⚔️ Kaba Kuvvet (Brute-Force) Saldırısı")

    st.markdown(
        """
<div class="card" style="border-color:rgba(239,68,68,0.3);background:rgba(239,68,68,0.05);">
<p style="color:#cbd5e1;margin:0;font-size:0.92rem;">
⚡ <strong>Yöntem:</strong> Bilinen bir düz metin + şifreli metin çifti kullanılarak
S-DES'in tüm <strong>1024 olası anahtarı</strong> (2¹⁰) denenir.
Şifrelenmiş metne karşılık gelen anahtar veya anahtarlar raporlanır.
</p>
</div>
    """,
        unsafe_allow_html=True,
    )

    bf_col1, bf_col2 = st.columns(2, gap="large")

    with bf_col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("#### 📥 Bilinen Çift")

        bf_plain = st.text_input(
            "Bilinen Düz Metin (8-bit binary)",
            value="10101010",
            key="bf_plain",
        )
        bf_cipher = st.text_input(
            "Bilinen Şifreli Metin (8-bit binary)",
            value="00010001",
            key="bf_cipher",
        )

        st.divider()
        st.markdown("#### 🎯 Hızlı Test")
        st.caption("Önce doğru şifreli metni üretelim:")

        helper_key = st.text_input(
            "Test anahtarı (10-bit)", value="0111111101", key="bf_helper_key"
        )

        if st.button("Şifreli metni üret", key="generate_cipher"):
            if validate_binary(helper_key, 10, "Anahtar") and validate_binary(
                bf_plain, 8, "Düz Metin"
            ):
                hk = [int(b) for b in helper_key]
                hp = [int(b) for b in bf_plain]
                hr = encrypt(hp, hk)
                cipher_generated = bits_to_str(hr["ciphertext"])
                st.success(f"Oluşturulan şifreli metin: **`{cipher_generated}`**")
                st.caption("Bu değeri 'Bilinen Şifreli Metin' alanına yapıştırın.")

        attack_btn = st.button(
            " Saldırıyı Başlat",
            type="primary",
            use_container_width=True,
            key="run_bf",
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with bf_col2:
        if attack_btn:
            ok_bf = validate_binary(bf_plain, 8, "Düz Metin") and validate_binary(
                bf_cipher, 8, "Şifreli Metin"
            )

            if ok_bf:
                plain_bits_bf = [int(b) for b in bf_plain]
                cipher_bits_bf = [int(b) for b in bf_cipher]

                progress_placeholder = st.empty()
                status_placeholder = st.empty()

                with status_placeholder:
                    with st.spinner("⚡ 1024 anahtar deneniyor..."):
                        progress_placeholder.progress(0, text="Başlatılıyor...")
                        start_t = time.time()
                        bf_result = brute_force_attack(plain_bits_bf, cipher_bits_bf)
                        elapsed = time.time() - start_t
                        progress_placeholder.progress(100, text="Tamamlandı!")

                status_placeholder.empty()

                if bf_result["found"] or bf_result.get("found_key"):
                    st.success("🎉 Anahtar(lar) Bulundu!")
                    found_key = bf_result.get("found_key")
                    if found_key:
                        st.markdown(
                            f"""
<div class="result-box">
🔑 {bits_to_str(found_key)}
</div>
                        """,
                            unsafe_allow_html=True,
                        )

                    m1, m2, m3 = st.columns(3)
                    with m1:
                        st.metric("Denenen Anahtar", bf_result.get("keys_tried", 1024))
                    with m2:
                        st.metric(
                            "Süre (sn)", f"{bf_result.get('time_seconds', elapsed):.4f}"
                        )
                    with m3:
                        matches = bf_result.get("all_matches", [])
                        st.metric("Eşleşme Sayısı", len(matches) if matches else 1)

                    if (
                        bf_result.get("all_matches")
                        and len(bf_result["all_matches"]) > 1
                    ):
                        st.warning(
                            f"⚠️ {len(bf_result['all_matches'])} farklı anahtar eşleşti!"
                        )
                        with st.expander("Tüm eşleşen anahtarlar"):
                            for m in bf_result["all_matches"]:
                                st.code(bits_to_str(m))

                    # Güvenlik notu
                    st.markdown(
                        """
<div class="card" style="border-color:rgba(234,179,8,0.3);background:rgba(234,179,8,0.05);margin-top:16px;">
<p style="color:#fbbf24;font-weight:700;margin:0 0 4px 0;">⚠️ Güvenlik Notu</p>
<p style="color:#cbd5e1;font-size:0.85rem;margin:0;">
S-DES yalnızca 10-bit (1024 olası) anahtara sahiptir.
Gerçek DES 56-bit (2⁵⁶ ≈ 72 katrilyon) anahtar kullanır.
AES-128 ise 2¹²⁸ olasılık sunar.
</p>
</div>
                    """,
                        unsafe_allow_html=True,
                    )

                else:
                    st.error(
                        "❌ Eşleşen anahtar bulunamadı! Düz metin / şifreli metin çiftini kontrol edin."
                    )
        else:
            st.markdown(
                """
<div style="text-align:center;color:#475569;padding:60px 20px;">
<div style="font-size:3.5rem;">⚔️</div>
<p style="font-size:1rem;margin-top:12px;">
Sol taraftan bilinen çifti girin<br>ve saldırıyı başlatın.
</p>
</div>
            """,
                unsafe_allow_html=True,
            )


# ══════════════════════════════════════════════════════════════
# SEKME 4 — Diferansiyel Analiz
# ══════════════════════════════════════════════════════════════

with tab4:
    st.subheader("🔬 Diferansiyel Kriptanaliz")

    st.markdown(
        """
<div class="card" style="border-color:rgba(16,185,129,0.3);background:rgba(16,185,129,0.05);">
<p style="color:#cbd5e1;margin:0;font-size:0.92rem;">
📐 <strong>Yöntem:</strong> Sabit bir giriş farkı (ΔP) seçilerek rastgele düz metin çiftleri üretilir.
Her çift aynı anahtarla şifrelenir ve çıkış farklarının (ΔC) dağılımı analiz edilir.
Bu dağılımdaki örüntüler şifre hakkında bilgi açığa çıkarabilir.
</p>
</div>
    """,
        unsafe_allow_html=True,
    )

    da_col1, da_col2 = st.columns([1, 1], gap="large")

    with da_col1:
        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.markdown("####  Analiz Parametreleri")

        da_key = st.text_input(
            "🔑 10-bit Anahtar",
            value="0111111101",
            key="da_key",
        )
        num_pairs = st.slider(
            " Çift Sayısı",
            min_value=10,
            max_value=500,
            value=100,
            step=10,
            key="da_pairs",
        )
        seed = st.number_input("🎲 Rastgele Tohum (Seed)", value=42, key="da_seed")

        da_btn = st.button(
            "🔬 Analizi Başlat", type="primary", use_container_width=True, key="run_da"
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with da_col2:
        if da_btn:
            ok_da = validate_binary(da_key, 10, "Anahtar")

            if ok_da:
                da_key_bits = [int(b) for b in da_key]

                with st.spinner("Diferansiyel analiz çalışıyor..."):
                    da_result = differential_analysis(
                        da_key_bits, num_pairs=num_pairs, seed=int(seed)
                    )

                st.success("[OK] Analiz Tamamlandı!")

                delta_p_str = bits_to_str(da_result["fixed_delta_p"])
                st.markdown(f"**Sabit Giriş Farkı (ΔP):** `{delta_p_str}`")

                m1, m2, m3 = st.columns(3)
                with m1:
                    st.metric("Toplam Çift", da_result["num_pairs"])
                with m2:
                    st.metric("En Yaygın ΔC", da_result["most_common_delta_c"])
                with m3:
                    ratio = (
                        da_result["most_common_count"] / da_result["num_pairs"] * 100
                    )
                    st.metric("Frekans", f"{ratio:.1f}%")

                # ΔC dağılım tablosu
                with st.expander(" ΔC Dağılım Tablosu", expanded=True):
                    dist_df = pd.DataFrame(
                        [
                            {
                                "ΔC (Çıkış Farkı)": k,
                                "Sayı": v,
                                "Oran (%)": f"{v/da_result['num_pairs']*100:.1f}",
                            }
                            for k, v in sorted(
                                da_result["delta_c_counts"].items(), key=lambda x: -x[1]
                            )
                        ]
                    )
                    st.dataframe(dist_df, use_container_width=True, hide_index=True)

                with st.expander(" İlk 10 Çift Detayı", expanded=False):
                    for i, pair in enumerate(da_result["pairs"][:10], 1):
                        st.markdown(f"**Çift #{i}**")
                        p1c, p2c, dcc = st.columns(3)
                        with p1c:
                            st.code(
                                f"P1: {bits_to_str(pair['P1'])}\nC1: {bits_to_str(pair['C1'])}",
                                language=None,
                            )
                        with p2c:
                            st.code(
                                f"P2: {bits_to_str(pair['P2'])}\nC2: {bits_to_str(pair['C2'])}",
                                language=None,
                            )
                        with dcc:
                            st.code(
                                f"ΔC: {bits_to_str(pair['delta_c'])}", language=None
                            )
        else:
            st.markdown(
                """
<div style="text-align:center;color:#475569;padding:60px 20px;">
<div style="font-size:3.5rem;">🔬</div>
<p style="font-size:1rem;margin-top:12px;">
Parametreleri ayarlayın ve<br><strong>Analizi Başlat</strong>'a basın.
</p>
</div>
            """,
                unsafe_allow_html=True,
            )


# ══════════════════════════════════════════════════════════════
# SEKME 5 — Referans Tablolar
# ══════════════════════════════════════════════════════════════

with tab5:
    st.markdown(
        """
<div style="margin-bottom:8px;">
<h3 style="color:#e2e8f0;margin:0 0 4px 0;"> S-DES Referans Tablolar</h3>
<p style="color:#64748b;font-size:0.9rem;margin:0;">
Şifreleme akış şeması, permutasyon tabloları ve S-box hesaplayıcı
</p>
</div>
    """,
        unsafe_allow_html=True,
    )

    ref_choice = st.radio(
        "",
        [
            "⚡ Şifreleme Şeması",
            " Şifre Çözme Şeması",
            "🔀 Permutasyon Tabloları",
            " S-Box Hesaplayıcı",
            "⚡ Canlı Şifreleme Demosu",
        ],
        horizontal=True,
        key="ref_radio",
        label_visibility="collapsed",
    )

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    # ----------------------------------------------------------
    # ALT SEKME A: Şifreleme Şeması
    # ----------------------------------------------------------
    if ref_choice == "⚡ Şifreleme Şeması":

        schema_col, desc_col = st.columns([1, 1.6], gap="large")

        with schema_col:
            st.markdown(
                """
<div style="background:#0d1117;border:1px solid #30363d;border-radius:14px;
padding:28px 24px;font-family:'Courier New',monospace;margin-bottom:14px;">
<div style="color:#f97316;font-weight:700;font-size:0.78rem;letter-spacing:0.12em;margin-bottom:20px;text-align:center;">
⚡ ETKİLEŞİMLİ ŞEMA (TIKLA)
</div>
<div style="color:#64748b;font-size:0.82rem;margin-bottom:14px;text-align:center;">[ 8-bit plaintext ]</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟦 IP (Initial Permut.)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(schema_step="IP"),
            )

            st.markdown(
                """
<div style="text-align:center;color:#64748b;margin:6px 0;font-size:0.85rem;">
↓ ↓
<span style="background:#1e3a5f;border:1px solid #3b82f6;border-radius:20px;
padding:2px 12px;color:#60a5fa;font-size:0.75rem;margin-left:6px;">← k₁</span>
</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟧 fk (Round 1)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(schema_step="fk1"),
            )

            st.markdown(
                """
<div style="text-align:center;color:#64748b;margin:6px 0;font-size:0.85rem;">
↓ ↓ switch
</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟩 SW (Switch)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(schema_step="SW"),
            )

            st.markdown(
                """
<div style="text-align:center;color:#64748b;margin:6px 0;font-size:0.85rem;">
↓ ↓
<span style="background:#1e3a5f;border:1px solid #3b82f6;border-radius:20px;
padding:2px 12px;color:#60a5fa;font-size:0.75rem;margin-left:6px;">← k₂</span>
</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟧 fk (Round 2)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(schema_step="fk2"),
            )

            st.markdown(
                """
<div style="text-align:center;color:#64748b;margin:6px 0;font-size:0.85rem;">↓ ↓</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟥 IP-1 (Inverse Perm.)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(schema_step="IP-1"),
            )

            st.markdown(
                """
<div style="color:#64748b;font-size:0.82rem;margin-top:14px;text-align:center;">[ 8-bit ciphertext ]</div>
</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                " Tüm Adımları Göster",
                use_container_width=True,
                on_click=lambda: st.session_state.update(schema_step="All"),
            )

            st.markdown("<hr style='margin:24px 0 16px 0; border-color:rgba(255,255,255,0.1);'>", unsafe_allow_html=True)
            st.markdown("<div style='color:#a78bfa;font-size:0.85rem;margin-bottom:12px;font-weight:bold;text-align:left;letter-spacing:1px;'>REFERANS TABLOLAR</div>", unsafe_allow_html=True)
            render_table("P10", [3, 5, 2, 7, 4, 10, 1, 9, 8, 6])
            render_table("P8", [6, 3, 7, 4, 8, 5, 10, 9])
            render_table("P4", [2, 4, 3, 1])
            render_table("E/P", [4, 1, 2, 3, 2, 3, 4, 1])

        with desc_col:
            step = st.session_state.get("schema_step", "All")

            if step == "All":
                st.markdown(
                    """
<div style="background:#0f172a;border:1px solid #1e293b;border-radius:12px;padding:24px;margin-bottom:16px;">
<div style="color:#e2e8f0;font-weight:700;font-size:1.1rem;margin-bottom:12px;">🌟 DETAYLI (DERİN) S-DES ALGORİTMA TAKİBİ</div>
<p style="color:#cbd5e1;font-size:0.9rem;margin:0 0 16px 0;">
Test etmek istediğiniz girdileri yazın. S-DES algoritmasının iç yapısındaki XOR işlemleri, S-Box matris sonuçları ve yönlendirmeler adım adım listelenecektir.
</p>
""",
                    unsafe_allow_html=True,
                )

                ac1, ac2 = st.columns(2)
                with ac1:
                    a_txt = st.text_input(
                        "8-bit Düz Metin:", value="10111111", key="all_p"
                    )
                with ac2:
                    a_key = st.text_input(
                        "10-bit Anahtar:", value="1010000010", key="all_k"
                    )

                is_ok = (
                    len(a_txt) == 8
                    and len(a_key) == 10
                    and all(c in "01" for c in a_txt)
                    and all(c in "01" for c in a_key)
                )

                if not is_ok:
                    st.warning("Eksik veya hatalı bit dizisi. Lütfen veri girin.")
                    st.markdown("</div>", unsafe_allow_html=True)
                else:
                    pb = [int(b) for b in a_txt]
                    kb = [int(b) for b in a_key]
                    enc_info = encrypt(pb, kb)
                    keys_info = generate_keys(kb)

                    k1 = bits_to_str(keys_info["K1"])
                    k2 = bits_to_str(keys_info["K2"])

                    def render_k_box(title, val, c1, c2):
                        return f"<div style='border-left:3px solid {c1};padding-left:12px;margin-bottom:10px;'><span style='color:#cbd5e1;font-size:0.85rem;'>{title}:</span> <span style='color:{c2};font-family:monospace;font-weight:bold;font-size:1rem;'>{val}</span></div>"

                    def bitf(bits):
                        return bits_to_str(bits)

                    # ANAHTAR
                    p10 = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "P10"
                            ),
                            [],
                        )
                    )
                    ls1l = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "LS-1 (Sol)"
                            ),
                            [],
                        )
                    )
                    ls1r = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "LS-1 (Sag)"
                            ),
                            [],
                        )
                    )
                    ls2l = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "LS-2 (Sol)"
                            ),
                            [],
                        )
                    )
                    ls2r = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "LS-2 (Sag)"
                            ),
                            [],
                        )
                    )

                    st.markdown(
                        "#### 1. Anahtar Üretimi (Subkey Generation)",
                        unsafe_allow_html=True,
                    )
                    st.markdown(
                        f"""
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:8px;padding:20px;margin-bottom:20px;">
{render_k_box("Başlangıç Anahtarı", a_key, "#3b82f6", "#38bdf8")}
{render_k_box("P10 Permutasyonu", p10, "#64748b", "#e2e8f0")}
<div style="display:flex;gap:20px;margin-bottom:6px;">
{render_k_box("LS-1 (Sol 5-bit)", ls1l, "#22c55e", "#4ade80")}
{render_k_box("LS-1 (Sağ 5-bit)", ls1r, "#22c55e", "#4ade80")}
</div>
{render_k_box("P8 Uygulandı -> K1 Alt Anahtarı", k1, "#10b981", "#10b981")}
<div style="display:flex;gap:20px;margin-bottom:6px;margin-top:10px;">
{render_k_box("LS-2 (Sol 5-bit)", ls2l, "#a855f7", "#c084fc")}
{render_k_box("LS-2 (Sağ 5-bit)", ls2r, "#a855f7", "#c084fc")}
</div>
{render_k_box("P8 Uygulandı -> K2 Alt Anahtarı", k2, "#8b5cf6", "#8b5cf6")}
</div>
""",
                        unsafe_allow_html=True,
                    )

                    ip_out = bitf(
                        next(
                            (
                                s["output"]
                                for s in enc_info["steps"]
                                if s["step_name"] == "IP"
                            ),
                            [],
                        )
                    )

                    st.markdown("#### 2. IP & Round 1 (fk1)", unsafe_allow_html=True)

                    fk1_step = next(
                        (
                            s
                            for s in enc_info["steps"]
                            if s["step_name"] == "fK1 (Tur 1)"
                        ),
                        {},
                    )
                    subs1 = fk1_step.get("substeps", [])
                    s_ep1 = bitf(
                        next((s["output"] for s in subs1 if "EP" in s["step_name"]), [])
                    )
                    s_xor1 = bitf(
                        next(
                            (s["output"] for s in subs1 if "XOR" in s["step_name"]), []
                        )
                    )
                    s_s0_1 = bitf(
                        next((s["output"] for s in subs1 if "S0" in s["step_name"]), [])
                    )
                    s_s1_1 = bitf(
                        next((s["output"] for s in subs1 if "S1" in s["step_name"]), [])
                    )
                    s_p4_1 = bitf(
                        next((s["output"] for s in subs1 if "P4" in s["step_name"]), [])
                    )

                    split_step = next(
                        (
                            s
                            for s in enc_info["steps"]
                            if s["step_name"] == "Bölme: L0 | R0"
                        ),
                        {},
                    )
                    l0 = bitf(split_step.get("left", []))
                    r0 = bitf(split_step.get("right", []))

                    fk1_xor_out = bitf(
                        next(
                            (
                                s["output"]
                                for s in enc_info["steps"]
                                if s["step_name"] == "XOR L0 XOR fK1"
                            ),
                            [],
                        )
                    )

                    st.markdown(
                        f"""
<div style="background:rgba(255,255,255,0.03);border:1px solid #3b82f644;border-radius:8px;padding:20px;margin-bottom:20px;">
{render_k_box("Düz Metin (Plaintext)", a_txt, "#94a3b8", "#f8fafc")}
{render_k_box("IP Çıkışı", ip_out, "#3b82f6", "#60a5fa")}
{render_k_box("İkiye Bölme (L0 | R0)", l0 + " | " + r0, "#f59e0b", "#fbbf24")}

<div style="background:rgba(0,0,0,0.2);padding:16px;border-radius:12px;margin-top:14px;border:1px solid rgba(255,255,255,0.06);">
<div style="color:#f97316;font-weight:800;font-size:1.05rem;margin-bottom:14px;"> fK Fonksiyonu İşlemleri</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#0ea5e9;">Adım 1</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Genişletme (EP):</b> R bloğu ({r0}) 8 bite çıkarıldı ➔ <strong style="color:#38bdf8;">{s_ep1}</strong></span>
</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#8b5cf6;">Adım 2</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Anahtar ile XOR:</b> Çıkan sonuç alt-anahtarla ({k1}) çırpıldı ➔ <strong style="color:#c084fc;">{s_xor1}</strong></span>
</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#10b981;">Adım 3</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>S-Box Dağılımı:</b> Sol 4 ({s_xor1[:4]}) S0'dan <strong style="color:#4ade80;">{s_s0_1}</strong> &nbsp; | &nbsp; Sağ 4 ({s_xor1[4:]}) S1'den <strong style="color:#4ade80;">{s_s1_1}</strong></span>
</div>

<div style="display:flex;align-items:center;">
<span class="step-badge" style="background:#f59e0b;">Adım 4</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Birleştirme & P4:</b> İki sonuç birleşti ({s_s0_1+s_s1_1}) ve karıştırıldı ➔ <strong style="color:#fbbf24;">{s_p4_1}</strong></span>
</div>
</div>

<div style="margin-top:16px;padding:12px;background:rgba(239,68,68,0.1);border-radius:8px;"><span style="color:#e2e8f0;font-size:0.95rem;"><b>Sonuç:</b> P4 Çıktısı XOR Sol Parça :  {s_p4_1} XOR {l0} = </span> <strong style="color:#ef4444;font-size:1.1rem;">{fk1_xor_out}</strong> <span style="color:#cbd5e1;font-size:0.85rem;">(Yeni Sol Blok)</span></div>
</div>
""",
                        unsafe_allow_html=True,
                    )

                    st.markdown(
                        "#### 3. SW (Switch) & Round 2 (fk2)", unsafe_allow_html=True
                    )

                    sw_step = next(
                        (
                            s
                            for s in enc_info["steps"]
                            if s["step_name"] == "SW (Takas)"
                        ),
                        {},
                    )
                    sw_new_l = bitf(sw_step.get("left", []))
                    sw_new_r = bitf(sw_step.get("right", []))

                    fk2_step = next(
                        (
                            s
                            for s in enc_info["steps"]
                            if s["step_name"] == "fK2 (Tur 2)"
                        ),
                        {},
                    )
                    subs2 = fk2_step.get("substeps", [])
                    s_ep2 = bitf(
                        next((s["output"] for s in subs2 if "EP" in s["step_name"]), [])
                    )
                    s_xor2 = bitf(
                        next(
                            (s["output"] for s in subs2 if "XOR" in s["step_name"]), []
                        )
                    )
                    s_s0_2 = bitf(
                        next((s["output"] for s in subs2 if "S0" in s["step_name"]), [])
                    )
                    s_s1_2 = bitf(
                        next((s["output"] for s in subs2 if "S1" in s["step_name"]), [])
                    )
                    s_p4_2 = bitf(
                        next((s["output"] for s in subs2 if "P4" in s["step_name"]), [])
                    )

                    fk2_xor_out = bitf(
                        next(
                            (
                                s["output"]
                                for s in enc_info["steps"]
                                if s["step_name"] == "XOR L1 XOR fK2"
                            ),
                            [],
                        )
                    )
                    cipher_str = bitf(enc_info["ciphertext"])

                    st.markdown(
                        f"""
<div style="background:rgba(255,255,255,0.03);border:1px solid #10b98144;border-radius:8px;padding:20px;margin-bottom:20px;">
{render_k_box("SW Sonrası (L1 | R1)", sw_new_l + " | " + sw_new_r, "#22c55e", "#4ade80")}

<div style="background:rgba(0,0,0,0.2);padding:16px;border-radius:12px;margin-top:14px;border:1px solid rgba(255,255,255,0.06);">
<div style="color:#f97316;font-weight:800;font-size:1.05rem;margin-bottom:14px;"> fK Fonksiyonu İşlemleri</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#0ea5e9;">Adım 1</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Genişletme (EP):</b> R bloğu ({sw_new_r}) 8 bite çıkarıldı ➔ <strong style="color:#38bdf8;">{s_ep2}</strong></span>
</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#8b5cf6;">Adım 2</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Anahtar ile XOR:</b> Çıkan sonuç alt-anahtarla ({k2}) çırpıldı ➔ <strong style="color:#c084fc;">{s_xor2}</strong></span>
</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#10b981;">Adım 3</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>S-Box Dağılımı:</b> Sol 4 ({s_xor2[:4]}) S0'dan <strong style="color:#4ade80;">{s_s0_2}</strong> &nbsp; | &nbsp; Sağ 4 ({s_xor2[4:]}) S1'den <strong style="color:#4ade80;">{s_s1_2}</strong></span>
</div>

<div style="display:flex;align-items:center;">
<span class="step-badge" style="background:#f59e0b;">Adım 4</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Birleştirme & P4:</b> İki sonuç birleşti ({s_s0_2+s_s1_2}) ve karıştırıldı ➔ <strong style="color:#fbbf24;">{s_p4_2}</strong></span>
</div>
</div>

<div style="margin-top:16px;margin-bottom:16px;padding:12px;background:rgba(239,68,68,0.1);border-radius:8px;"><span style="color:#e2e8f0;font-size:0.95rem;"><b>Sonuç:</b> P4 Çıktısı XOR Sol Parça :  {s_p4_2} XOR {sw_new_l} = </span> <strong style="color:#ef4444;font-size:1.1rem;">{fk2_xor_out}</strong></div>

{render_k_box("Birleştirme Öncesi (L2 | R2)", fk2_xor_out + sw_new_r, "#6366f1", "#818cf8")}
{render_k_box("Nihai IP-1 Çıktısı (Ciphertext)", cipher_str, "#a855f7", "#c084fc")}
</div>

<div style="margin-top:20px;text-align:center;">
<div style="color:#cbd5e1;font-size:0.85rem;margin-bottom:6px;">Final Şifreli Metin:</div>
<div style="background:rgba(59,130,246,0.1);border:1px solid #3b82f655;border-radius:8px;padding:14px 20px;font-family:monospace;font-size:1.6rem;color:#3b82f6;font-weight:bold;letter-spacing:4px;">
{cipher_str}
</div>
</div>
""",
                        unsafe_allow_html=True,
                    )

                    st.markdown("</div>", unsafe_allow_html=True)

            elif step == "IP":
                st.markdown(
                    """
<div style="background:rgba(59,130,246,0.10);border:1px solid #3b82f644;border-radius:12px;padding:24px;">
<h3 style="color:#3b82f6;margin-top:0;">🟦 IP — Initial Permutation</h3>
<p style="color:#cbd5e1;font-size:0.95rem;">Şifrelemenin en başında, 8-bit düz metnin bit sırasını karıştırılarak başlangıç karmaşası oluşturulur.</p>
<div style="background:rgba(0,0,0,0.3);border-radius:8px;padding:16px;margin:20px 0;font-family:monospace;overflow-x:auto;">
<span style="color:#e2e8f0;">Giriş:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#64748b;">[ 1, 2, 3, 4, 5, 6, 7, 8 ]</span></span><br><br>
<span style="color:#3b82f6;">IP Tablosu: [ &nbsp;2,&nbsp;&nbsp;6,&nbsp;&nbsp;3,&nbsp;&nbsp;1,&nbsp;&nbsp;4,&nbsp;&nbsp;8,&nbsp;&nbsp;5,&nbsp;&nbsp;7 ]</span><br><br>
<span style="color:#4ade80;">Çıkış:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#e2e8f0;">[ 2, 6, 3, 1, 4, 8, 5, 7 ]</span></span>
</div>
</div>
                """,
                    unsafe_allow_html=True,
                )

            elif step == "fk1" or step == "fk2":
                key_l = "k₁" if step == "fk1" else "k₂"
                st.markdown(
                    f"""

<div style="background:rgba(249,115,22,0.10);border:1px solid #f9731644;border-radius:12px;padding:24px;">
<h3 style="color:#f97316;margin-top:0;">🟧 fk — Feistel Fonksiyonu ({step})</h3>
<p style="color:#cbd5e1;font-size:0.95rem;">S-DES'in çekirdek matematiksel bölümüdür. Sağ yarıyı alır, alt-anahtarla (<b>{key_l}</b>) çırpar ve Sol yarı ile birleştirir.</p>
<div style="background:rgba(0,0,0,0.3);border-radius:8px;padding:16px;margin:20px 0;">
<ol style="color:#e2e8f0;font-size:0.9rem;line-height:2;">
<li><strong style="color:#a78bfa;">EP (Genişletme):</strong> Sağdaki 4-bit alınır, 8-bit'e genişletilir. <code>(4 1 2 3 2 3 4 1)</code></li>
<li><strong style="color:#38bdf8;">Anahtar XOR:</strong> Çıkan 8-bit, tur anahtarı <b>{key_l}</b> ile XOR'lanır.</li>
<li><strong style="color:#4ade80;">S-Box (S0&S1):</strong> 8-bitin sağı S1'e, solu S0'a girer. Bölünerek toplam 4-bit kalır.</li>
<li><strong style="color:#fbbf24;">P4 Permutasyon:</strong> S-Box'tan çıkan 4-bit kendi içinde karmalanır. <code>(2 4 3 1)</code></li>
<li><strong style="color:#f97316;">Final XOR:</strong> P4 çıktısı, <b>Sol Yarı</b> ile XOR'lanır ve <b>Yeni Sol Yarı</b> oluşur.</li>
</ol>
</div>
</div>

""",
                    unsafe_allow_html=True,
                )

            elif step == "SW":
                st.markdown(
                    """
<div style="background:rgba(34,197,94,0.10);border:1px solid #22c55e44;border-radius:12px;padding:24px;">
<h3 style="color:#22c55e;margin-top:0;">🟩 SW — Switch (Yer Değiştirme)</h3>
<p style="color:#cbd5e1;font-size:0.95rem;">Sol ve Sağ yarıların pozisyonunu tamamen değiştirir. (Round 1 ve Round 2 arasında uygulanır)</p>
<div style="background:rgba(0,0,0,0.3);border-radius:8px;padding:16px;margin:20px 0;font-family:monospace;text-align:center;">
<span style="color:#64748b;font-size:1.5rem;">[</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#fbbf24;font-size:1.2rem;font-weight:bold;">SOL_4</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#64748b;font-size:1.5rem;">|</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#38bdf8;font-size:1.2rem;font-weight:bold;">SAG_4</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#64748b;font-size:1.5rem;">]</span>
<br><br>
<span style="color:#e2e8f0;">↓↓ YER DEĞİŞTİR ↓↓</span>
<br><br>
<span style="color:#64748b;font-size:1.5rem;">[</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#38bdf8;font-size:1.2rem;font-weight:bold;">SAG_4</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#64748b;font-size:1.5rem;">|</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#fbbf24;font-size:1.2rem;font-weight:bold;">SOL_4</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#64748b;font-size:1.5rem;">]</span>
</div>
</div>
                """,
                    unsafe_allow_html=True,
                )

            elif step == "IP-1":
                st.markdown(
                    """
<div style="background:rgba(239,68,68,0.10);border:1px solid #ef444444;border-radius:12px;padding:24px;">
<h3 style="color:#ef4444;margin-top:0;">🟥 IP-1 — Ters Permutasyon</h3>
<p style="color:#cbd5e1;font-size:0.95rem;">Şifreleme sürecinin <b>son ve bitirici adımıdır</b>. Başlangıçtaki IP'nin tersini yapar.</p>
<div style="background:rgba(0,0,0,0.3);border-radius:8px;padding:16px;margin:20px 0;font-family:monospace;overflow-x:auto;">
<span style="color:#e2e8f0;">Giriş:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#64748b;">[ 1, 2, 3, 4, 5, 6, 7, 8 ]</span></span><br><br>
<span style="color:#ef4444;">IP-1 Tablo:&nbsp;[ &nbsp;4,&nbsp;&nbsp;1,&nbsp;&nbsp;3,&nbsp;&nbsp;5,&nbsp;&nbsp;7,&nbsp;&nbsp;2,&nbsp;&nbsp;8,&nbsp;&nbsp;6 ]</span><br><br>
<span style="color:#f9a8d4;">Çıkış:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#e2e8f0;">[ 4, 1, 3, 5, 7, 2, 8, 6 ]</span></span>
<div style="margin-top:16px;padding-top:16px;border-top:1px solid #475569;">
<em style="color:#f87171;font-family:sans-serif;">Bu sonuç artık çıkış verisidir: <b>Ciphertext</b> (Şifreli Metin) 🔐</em>
</div>
</div>
</div>
</div>
                """,
                    unsafe_allow_html=True,
                )

        st.markdown(
            """
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:12px;padding:16px;margin-top:16px;text-align:center;">
<p style="color:#60a5fa;font-family:monospace;font-size:1.1rem;margin-bottom:8px;font-weight:bold;">Şifreli metin = IP-1(fk₂(SW(fk₁(IP(düz metin)))))</p>
<p style="color:#4ade80;font-family:monospace;font-size:1.1rem;margin:0;font-weight:bold;">Düz metin = IP-1(fk₁(SW(fk₂(IP(şifreli metin)))))</p>
</div>
        """,
            unsafe_allow_html=True,
        )

    # ----------------------------------------------------------
    # ALT SEKME B: Permutasyon Tabloları
    # ----------------------------------------------------------
    elif ref_choice == " Şifre Çözme Şeması":

        schema_col, desc_col = st.columns([1, 1.6], gap="large")

        with schema_col:
            st.markdown(
                """
<div style="background:#0d1117;border:1px solid #30363d;border-radius:14px;
padding:28px 24px;font-family:'Courier New',monospace;margin-bottom:14px;">
<div style="color:#f97316;font-weight:700;font-size:0.78rem;letter-spacing:0.12em;margin-bottom:20px;text-align:center;">
⚡ ETKİLEŞİMLİ ŞEMA (TIKLA)
</div>
<div style="color:#64748b;font-size:0.82rem;margin-bottom:14px;text-align:center;">[ 8-bit ciphertext ]</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟦 IP (Initial Permut.)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(dec_schema_step="dec_IP"),
            )

            st.markdown(
                """
<div style="text-align:center;color:#64748b;margin:6px 0;font-size:0.85rem;">
↓ ↓
<span style="background:#1e3a5f;border:1px solid #3b82f6;border-radius:20px;
padding:2px 12px;color:#60a5fa;font-size:0.75rem;margin-left:6px;">← k₂</span>
</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟧 fk (Round 1)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(dec_schema_step="dec_fk1"),
            )

            st.markdown(
                """
<div style="text-align:center;color:#64748b;margin:6px 0;font-size:0.85rem;">
↓ ↓ switch
</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟩 SW (Switch)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(dec_schema_step="dec_SW"),
            )

            st.markdown(
                """
<div style="text-align:center;color:#64748b;margin:6px 0;font-size:0.85rem;">
↓ ↓
<span style="background:#1e3a5f;border:1px solid #3b82f6;border-radius:20px;
padding:2px 12px;color:#60a5fa;font-size:0.75rem;margin-left:6px;">← k₁</span>
</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟧 fk (Round 2)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(dec_schema_step="dec_fk2"),
            )

            st.markdown(
                """
<div style="text-align:center;color:#64748b;margin:6px 0;font-size:0.85rem;">↓ ↓</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                "🟥 IP-1 (Inverse Perm.)",
                use_container_width=True,
                on_click=lambda: st.session_state.update(dec_schema_step="dec_IP-1"),
            )

            st.markdown(
                """
<div style="color:#64748b;font-size:0.82rem;margin-top:14px;text-align:center;">[ 8-bit plaintext ]</div>
</div>
            """,
                unsafe_allow_html=True,
            )

            st.button(
                " Tüm Adımları Göster",
                use_container_width=True,
                on_click=lambda: st.session_state.update(dec_schema_step="dec_All"),
            )

            st.markdown("<hr style='margin:24px 0 16px 0; border-color:rgba(255,255,255,0.1);'>", unsafe_allow_html=True)
            st.markdown("<div style='color:#a78bfa;font-size:0.85rem;margin-bottom:12px;font-weight:bold;text-align:left;letter-spacing:1px;'>REFERANS TABLOLAR</div>", unsafe_allow_html=True)
            render_table("P10", [3, 5, 2, 7, 4, 10, 1, 9, 8, 6])
            render_table("P8", [6, 3, 7, 4, 8, 5, 10, 9])
            render_table("P4", [2, 4, 3, 1])
            render_table("E/P", [4, 1, 2, 3, 2, 3, 4, 1])

        with desc_col:
            step = st.session_state.get("dec_schema_step", "dec_All")

            if step == "dec_All":
                st.markdown(
                    """
<div style="background:#064e3b;border:1px solid #059669;border-radius:12px;padding:24px;margin-bottom:16px;">
<div style="color:#10b981;font-weight:700;font-size:1.1rem;margin-bottom:12px;"> ADIM ADIM ŞİFRE ÇÖZME (DECRYPTION) ANALİZİ</div>
<p style="color:#a7f3d0;font-size:0.9rem;margin:0 0 16px 0;">
Elinizdeki 8-bitlik şifreli veriyi (Ciphertext) ve 10-bitlik anahtarı girin. Sistemin matematiksel olarak şifreleme katmanlarını nasıl tek tek soyup orijinal düz metne ulaştığını izleyin.
</p>
""",
                    unsafe_allow_html=True,
                )

                ac1, ac2 = st.columns(2)
                with ac1:
                    a_txt = st.text_input(
                        "8-bit Şifreli Metin (Cipher):", value="10001010", key="all_p_dec"
                    )
                with ac2:
                    a_key = st.text_input(
                        "10-bit Anahtar:", value="1010000010", key="all_k_dec"
                    )

                is_ok = (
                    len(a_txt) == 8
                    and len(a_key) == 10
                    and all(c in "01" for c in a_txt)
                    and all(c in "01" for c in a_key)
                )

                if not is_ok:
                    st.warning("Eksik veya hatalı bit dizisi. Lütfen veri girin.")
                    st.markdown("</div>", unsafe_allow_html=True)
                else:
                    pb = [int(b) for b in a_txt]
                    kb = [int(b) for b in a_key]
                    enc_info = decrypt(pb, kb)
                    keys_info = generate_keys(kb)

                    k1 = bits_to_str(keys_info["K1"])
                    k2 = bits_to_str(keys_info["K2"])

                    def render_k_box(title, val, c1, c2):
                        return f"<div style='border-left:3px solid {c1};padding-left:12px;margin-bottom:10px;'><span style='color:#cbd5e1;font-size:0.85rem;'>{title}:</span> <span style='color:{c2};font-family:monospace;font-weight:bold;font-size:1rem;'>{val}</span></div>"

                    def bitf(bits):
                        return bits_to_str(bits)

                    # ANAHTAR
                    p10 = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "P10"
                            ),
                            [],
                        )
                    )
                    ls1l = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "LS-1 (Sol)"
                            ),
                            [],
                        )
                    )
                    ls1r = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "LS-1 (Sag)"
                            ),
                            [],
                        )
                    )
                    ls2l = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "LS-2 (Sol)"
                            ),
                            [],
                        )
                    )
                    ls2r = bitf(
                        next(
                            (
                                s["output"]
                                for s in keys_info["steps"]
                                if s["step_name"] == "LS-2 (Sag)"
                            ),
                            [],
                        )
                    )

                    st.markdown(
                        "#### 1. Anahtar Üretimi (Subkey Generation)",
                        unsafe_allow_html=True,
                    )
                    st.markdown(
                        f"""
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:8px;padding:20px;margin-bottom:20px;">
{render_k_box("Başlangıç Anahtarı", a_key, "#3b82f6", "#38bdf8")}
{render_k_box("P10 Permutasyonu", p10, "#64748b", "#e2e8f0")}
<div style="display:flex;gap:20px;margin-bottom:6px;">
{render_k_box("LS-1 (Sol 5-bit)", ls1l, "#22c55e", "#4ade80")}
{render_k_box("LS-1 (Sağ 5-bit)", ls1r, "#22c55e", "#4ade80")}
</div>
{render_k_box("P8 Uygulandı -> K1 Alt Anahtarı", k1, "#10b981", "#10b981")}
<div style="display:flex;gap:20px;margin-bottom:6px;margin-top:10px;">
{render_k_box("LS-2 (Sol 5-bit)", ls2l, "#a855f7", "#c084fc")}
{render_k_box("LS-2 (Sağ 5-bit)", ls2r, "#a855f7", "#c084fc")}
</div>
{render_k_box("P8 Uygulandı -> K2 Alt Anahtarı", k2, "#8b5cf6", "#8b5cf6")}
</div>
""",
                        unsafe_allow_html=True,
                    )

                    ip_out = bitf(
                        next(
                            (
                                s["output"]
                                for s in enc_info["steps"]
                                if s["step_name"] == "IP"
                            ),
                            [],
                        )
                    )

                    st.markdown("#### 2. IP & 1. Tur (K2 Anahtarı ile)", unsafe_allow_html=True)

                    fk1_step = next(
                        (
                            s
                            for s in enc_info["steps"]
                            if s["step_name"] == "fK (K2 ile - Tur 1)"
                        ),
                        {},
                    )
                    subs1 = fk1_step.get("substeps", [])
                    s_ep1 = bitf(
                        next((s["output"] for s in subs1 if "EP" in s["step_name"]), [])
                    )
                    s_xor1 = bitf(
                        next(
                            (s["output"] for s in subs1 if "XOR" in s["step_name"]), []
                        )
                    )
                    s_s0_1 = bitf(
                        next((s["output"] for s in subs1 if "S0" in s["step_name"]), [])
                    )
                    s_s1_1 = bitf(
                        next((s["output"] for s in subs1 if "S1" in s["step_name"]), [])
                    )
                    s_p4_1 = bitf(
                        next((s["output"] for s in subs1 if "P4" in s["step_name"]), [])
                    )

                    split_step = next(
                        (
                            s
                            for s in enc_info["steps"]
                            if s["step_name"] == "Bölme: L0 | R0"
                        ),
                        {},
                    )
                    l0 = bitf(split_step.get("left", []))
                    r0 = bitf(split_step.get("right", []))

                    fk1_xor_out = bitf(
                        next(
                            (
                                s["output"]
                                for s in enc_info["steps"]
                                if s["step_name"] == "XOR L0 XOR fK"
                            ),
                            [],
                        )
                    )

                    st.markdown(
                        f"""
<div style="background:rgba(255,255,255,0.03);border:1px solid #3b82f644;border-radius:8px;padding:20px;margin-bottom:20px;">
{render_k_box("Şifreli Metin (Ciphertext)", a_txt, "#94a3b8", "#f8fafc")}
{render_k_box("IP Çıkışı", ip_out, "#3b82f6", "#60a5fa")}
{render_k_box("İkiye Bölme (L0 | R0)", l0 + " | " + r0, "#f59e0b", "#fbbf24")}

<div style="background:rgba(0,0,0,0.2);padding:16px;border-radius:12px;margin-top:14px;border:1px solid rgba(255,255,255,0.06);">
<div style="color:#f97316;font-weight:800;font-size:1.05rem;margin-bottom:14px;"> 1. Tur İşlemleri (K2 Anahtarı)</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#0ea5e9;">Adım 1</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Genişletme (EP):</b> R bloğu ({r0}) 8 bite çıkarıldı ➔ <strong style="color:#38bdf8;">{s_ep1}</strong></span>
</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#8b5cf6;">Adım 2</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>K2 ile Kurtarma:</b> Çıkan sonuç Tur-1 anahtarı ({k2}) ile XOR'lanarak ilk kilit açıldı ➔ <strong style="color:#c084fc;">{s_xor1}</strong></span>
</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#10b981;">Adım 3</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>S-Box Analizi:</b> Sol 4 bit S0'dan <strong style="color:#4ade80;">{s_s0_1}</strong> &nbsp; | &nbsp; Sağ 4 bit S1'den <strong style="color:#4ade80;">{s_s1_1}</strong></span>
</div>

<div style="display:flex;align-items:center;">
<span class="step-badge" style="background:#f59e0b;">Adım 4</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Birleştirme & P4:</b> İki sonuç birleşti ({s_s0_1+s_s1_1}) ve karıştırıldı ➔ <strong style="color:#fbbf24;">{s_p4_1}</strong></span>
</div>
</div>

<div style="margin-top:16px;padding:12px;background:rgba(239,68,68,0.1);border-radius:8px;"><span style="color:#e2e8f0;font-size:0.95rem;"><b>Sonuç:</b> P4 Çıktısı XOR Sol Parça :  {s_p4_1} XOR {l0} = </span> <strong style="color:#ef4444;font-size:1.1rem;">{fk1_xor_out}</strong> <span style="color:#cbd5e1;font-size:0.85rem;">(Yeni Sol Blok)</span></div>
</div>
""",
                        unsafe_allow_html=True,
                    )

                    st.markdown(
                        "#### 3. SW (Switch) & Tur 2 (K1 Anahtarı ile)", unsafe_allow_html=True
                    )

                    sw_step = next(
                        (
                            s
                            for s in enc_info["steps"]
                            if s["step_name"] == "SW (Takas)"
                        ),
                        {},
                    )
                    sw_new_l = bitf(sw_step.get("left", []))
                    sw_new_r = bitf(sw_step.get("right", []))

                    fk2_step = next(
                        (
                            s
                            for s in enc_info["steps"]
                            if s["step_name"] == "fK (K1 ile - Tur 2)"
                        ),
                        {},
                    )
                    subs2 = fk2_step.get("substeps", [])
                    s_ep2 = bitf(
                        next((s["output"] for s in subs2 if "EP" in s["step_name"]), [])
                    )
                    s_xor2 = bitf(
                        next(
                            (s["output"] for s in subs2 if "XOR" in s["step_name"]), []
                        )
                    )
                    s_s0_2 = bitf(
                        next((s["output"] for s in subs2 if "S0" in s["step_name"]), [])
                    )
                    s_s1_2 = bitf(
                        next((s["output"] for s in subs2 if "S1" in s["step_name"]), [])
                    )
                    s_p4_2 = bitf(
                        next((s["output"] for s in subs2 if "P4" in s["step_name"]), [])
                    )

                    fk2_xor_out = bitf(
                        next(
                            (
                                s["output"]
                                for s in enc_info["steps"]
                                if s["step_name"] == "XOR L1 XOR fK"
                            ),
                            [],
                        )
                    )
                    plain_str = bitf(enc_info["ciphertext"])

                    st.markdown(
                        f"""
<div style="background:rgba(255,255,255,0.03);border:1px solid #10b98144;border-radius:8px;padding:20px;margin-bottom:20px;">
{render_k_box("SW Sonrası (L1 | R1)", sw_new_l + " | " + sw_new_r, "#22c55e", "#4ade80")}

<div style="background:rgba(0,0,0,0.2);padding:16px;border-radius:12px;margin-top:14px;border:1px solid rgba(255,255,255,0.06);">
<div style="color:#f97316;font-weight:800;font-size:1.05rem;margin-bottom:14px;"> 2. Tur İşlemleri (K1 Anahtarı)</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#0ea5e9;">Adım 1</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Genişletme (EP):</b> R bloğu ({sw_new_r}) 8 bite çıkarıldı ➔ <strong style="color:#38bdf8;">{s_ep2}</strong></span>
</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#8b5cf6;">Adım 2</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>K1 ile Çözüm:</b> Veri Tur-2 anahtarı ({k1}) ile XOR'lanarak son katman çözüldü ➔ <strong style="color:#c084fc;">{s_xor2}</strong></span>
</div>

<div style="display:flex;align-items:center;margin-bottom:8px;">
<span class="step-badge" style="background:#10b981;">Adım 3</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>S-Box Restorasyonu:</b> Sol 4 ({s_xor2[:4]}) S0'dan <strong style="color:#4ade80;">{s_s0_2}</strong> &nbsp; | &nbsp; Sağ 4 ({s_xor2[4:]}) S1'den <strong style="color:#4ade80;">{s_s1_2}</strong></span>
</div>

<div style="display:flex;align-items:center;">
<span class="step-badge" style="background:#f59e0b;">Adım 4</span>
<span style="color:#e2e8f0;font-size:0.95rem;"><b>Birleştirme & P4:</b> İki sonuç birleşti ({s_s0_2+s_s1_2}) ve karıştırıldı ➔ <strong style="color:#fbbf24;">{s_p4_2}</strong></span>
</div>
</div>

<div style="margin-top:16px;margin-bottom:16px;padding:12px;background:rgba(239,68,68,0.1);border-radius:8px;"><span style="color:#e2e8f0;font-size:0.95rem;"><b>Sonuç:</b> P4 Çıktısı XOR Sol Parça :  {s_p4_2} XOR {sw_new_l} = </span> <strong style="color:#ef4444;font-size:1.1rem;">{fk2_xor_out}</strong></div>

{render_k_box("Birleştirme & Orijinal Dizilim (L2 | R2)", fk2_xor_out + sw_new_r, "#6366f1", "#818cf8")}
{render_k_box("Nihai Temiz Metin (Plaintext)", plain_str, "#10b981", "#34d399")}
</div>
</div>

<div style="margin-top:20px;text-align:center;">
<div style="color:#cbd5e1;font-size:0.85rem;margin-bottom:6px;">Final Düz Metin:</div>
<div style="background:rgba(59,130,246,0.1);border:1px solid #3b82f655;border-radius:8px;padding:14px 20px;font-family:monospace;font-size:1.6rem;color:#3b82f6;font-weight:bold;letter-spacing:4px;">
{plain_str}
</div>
</div>
""",
                        unsafe_allow_html=True,
                    )

                    st.markdown("</div>", unsafe_allow_html=True)

            elif step == "dec_IP":
                st.markdown(
                    """
<div style="background:rgba(59,130,246,0.10);border:1px solid #3b82f644;border-radius:12px;padding:24px;">
<h3 style="color:#3b82f6;margin-top:0;">🟦 IP — Şifre Çözme Başlangıcı</h3>
<p style="color:#cbd5e1;font-size:0.95rem;">Şifre çözme işlemi, şifreli metnin (ciphertext) bit sırasını IP tablosuna göre karıştırarak başlar. Bu, şifreleme sırasında yapılan IP'nin aynısıdır çünkü algoritma simetriktir.</p>
<div style="background:rgba(0,0,0,0.3);border-radius:8px;padding:16px;margin:20px 0;font-family:monospace;overflow-x:auto;">
<span style="color:#e2e8f0;">Giriş:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#64748b;">[ 1, 2, 3, 4, 5, 6, 7, 8 ]</span></span><br><br>
<span style="color:#3b82f6;">IP Tablosu: [ &nbsp;2,&nbsp;&nbsp;6,&nbsp;&nbsp;3,&nbsp;&nbsp;1,&nbsp;&nbsp;4,&nbsp;&nbsp;8,&nbsp;&nbsp;5,&nbsp;&nbsp;7 ]</span><br><br>
<span style="color:#4ade80;">Çıkış:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#e2e8f0;">[ 2, 6, 3, 1, 4, 8, 5, 7 ]</span></span>
</div>
</div>
                """,
                    unsafe_allow_html=True,
                )

            elif step == "dec_fk1" or step == "dec_fk2":
                key_l = "k₂" if step == "dec_fk1" else "k₁"
                st.markdown(
                    f"""

<div style="background:rgba(249,115,22,0.10);border:1px solid #f9731644;border-radius:12px;padding:24px;">
<h3 style="color:#f97316;margin-top:0;">🟧 fk — Şifre Çözme Turu ({'1' if step=='dec_fk1' else '2'})</h3>
<p style="color:#cbd5e1;font-size:0.95rem;">Şifre çözmede anahtarlar <b>ters sırada</b> uygulanır. Bu turda <b>{key_l}</b> anahtarını kullanarak veriyi orijinal haline yaklaştırıyoruz.</p>
<div style="background:rgba(0,0,0,0.3);border-radius:8px;padding:16px;margin:20px 0;">
<ol style="color:#e2e8f0;font-size:0.9rem;line-height:2;">
<li><strong style="color:#a78bfa;">EP (Genişletme):</strong> Sağdaki 4-bit alınır, 8-bit'e genişletilir. <code>(4 1 2 3 2 3 4 1)</code></li>
<li><strong style="color:#38bdf8;">Anahtar XOR:</strong> Çıkan 8-bit, tur anahtarı <b>{key_l}</b> ile XOR'lanır.</li>
<li><strong style="color:#4ade80;">S-Box (S0&S1):</strong> 8-bitin sağı S1'e, solu S0'a girer. Bölünerek toplam 4-bit kalır.</li>
<li><strong style="color:#fbbf24;">P4 Permutasyon:</strong> S-Box'tan çıkan 4-bit kendi içinde karmalanır. <code>(2 4 3 1)</code></li>
<li><strong style="color:#f97316;">Final XOR:</strong> P4 çıktısı, <b>Sol Yarı</b> ile XOR'lanır ve <b>Yeni Sol Yarı</b> oluşur.</li>
</ol>
</div>
</div>

""",
                    unsafe_allow_html=True,
                )

            elif step == "dec_SW":
                st.markdown(
                    """
<div style="background:rgba(34,197,94,0.10);border:1px solid #22c55e44;border-radius:12px;padding:24px;">
<h3 style="color:#22c55e;margin-top:0;">🔄 SW — Switch (Parça Değişimi)</h3>
<p style="color:#cbd5e1;font-size:0.95rem;">Şifre çözmenin ilk turu bitti. Şimdi blokların yerini değiştiriyoruz ki, ikinci anahtar (K1) doğru bit parçalarına uygulanarak veriyi orijinal haline döndürebilsin.</p>
<div style="background:rgba(0,0,0,0.3);border-radius:8px;padding:16px;margin:20px 0;font-family:monospace;text-align:center;">
<span style="color:#64748b;font-size:1.5rem;">[</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#fbbf24;font-size:1.2rem;font-weight:bold;">SOL_4</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#64748b;font-size:1.5rem;">|</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#38bdf8;font-size:1.2rem;font-weight:bold;">SAG_4</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#64748b;font-size:1.5rem;">]</span>
<br><br>
<span style="color:#e2e8f0;">🔄 YER DEĞİŞTİRİLİYOR 🔄</span>
<br><br>
<span style="color:#64748b;font-size:1.5rem;">[</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#38bdf8;font-size:1.2rem;font-weight:bold;">SAG_4</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#64748b;font-size:1.5rem;">|</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#fbbf24;font-size:1.2rem;font-weight:bold;">SOL_4</span>
&nbsp;&nbsp;&nbsp;&nbsp;
<span style="color:#64748b;font-size:1.5rem;">]</span>
</div>
</div>
                """,
                    unsafe_allow_html=True,
                )

            elif step == "dec_IP-1":
                st.markdown(
                    """
<div style="background:rgba(16,185,129,0.1);border:1px solid #10b98144;border-radius:12px;padding:24px;">
<h3 style="color:#10b981;margin-top:0;">🏁 Orijinal Metne Dönüş (Plaintext)</h3>
<p style="color:#cbd5e1;font-size:0.95rem;">Şifreleme katmanları başarıyla soyuldu! IP-1 tablosuna göre yapılan bu son yer değişimi ile verimiz tekrar okunabilir hale geldi.</p>
<div style="background:rgba(0,0,0,0.3);border-radius:8px;padding:16px;margin:20px 0;font-family:monospace;overflow-x:auto;">
<span style="color:#e2e8f0;">Giriş:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span style="color:#64748b;">[ 1, 2, 3, 4, 5, 6, 7, 8 ]</span></span><br><br>
<span style="color:#10b981;">IP-1 (Geri Dönüş):&nbsp;[ &nbsp;4,&nbsp;&nbsp;1,&nbsp;&nbsp;3,&nbsp;&nbsp;5,&nbsp;&nbsp;7,&nbsp;&nbsp;2,&nbsp;&nbsp;8,&nbsp;&nbsp;6 ]</span><br><br>
<span style="color:#34d399;font-weight:bold;font-size:1.1rem;">Nihai Sonuç:&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[ 4, 1, 3, 5, 7, 2, 8, 6 ] </span>
</div>
</div>
</div>
                """,
                    unsafe_allow_html=True,
                )

        st.markdown(
            """
<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.1);border-radius:12px;padding:16px;margin-top:16px;text-align:center;">
<p style="color:#60a5fa;font-family:monospace;font-size:1.1rem;margin-bottom:8px;font-weight:bold;">Şifreli metin = IP-1(fk₂(SW(fk₁(IP(düz metin)))))</p>
<p style="color:#4ade80;font-family:monospace;font-size:1.1rem;margin:0;font-weight:bold;">Düz metin = IP-1(fk₁(SW(fk₂(IP(şifreli metin)))))</p>
</div>
        """,
            unsafe_allow_html=True,
        )

    # ----------------------------------------------------------
    # ALT SEKME B: Permutasyon Tabloları
    # ----------------------------------------------------------
    elif ref_choice == "🔀 Permutasyon Tabloları":

        st.markdown(
            """
<div style="background:rgba(251,191,36,0.07);border:1px solid rgba(251,191,36,0.25);
border-radius:12px;padding:20px 22px;margin-bottom:20px;">
<div style="color:#fbbf24;font-weight:700;font-size:0.95rem;margin-bottom:10px;">🔑 Core Concept</div>
<p style="color:#cbd5e1;font-size:0.88rem;margin:0 0 14px 0;">
S-DES is based on a shared <strong style="color:#e2e8f0;">10-bit key</strong>.
From this key, <strong style="color:#e2e8f0;">two 8-bit subkeys</strong> are generated: k₁ and k₂.
</p>
<div style="display:flex;gap:10px;flex-wrap:wrap;">
<span style="background:rgba(99,102,241,0.2);border:1px solid #6366f1;border-radius:20px;
padding:4px 16px;color:#a5b4fc;font-size:0.8rem;font-family:monospace;">
10-bit master key</span>
<span style="background:rgba(16,185,129,0.15);border:1px solid #10b981;border-radius:20px;
padding:4px 16px;color:#6ee7b7;font-size:0.8rem;font-family:monospace;">
k₁ = 8-bit subkey (round 1)</span>
<span style="background:rgba(249,115,22,0.15);border:1px solid #f97316;border-radius:20px;
padding:4px 16px;color:#fdba74;font-size:0.8rem;font-family:monospace;">
k₂ = 8-bit subkey (round 2)</span>
</div>
</div>
        """,
            unsafe_allow_html=True,
        )

        perms_data = [
            (
                "P10",
                [3, 5, 2, 7, 4, 10, 1, 9, 8, 6],
                "#f97316",
                "rgba(249,115,22,0.10)",
                "Rearranges the bit ordering of the 10-bit key.",
            ),
            (
                "P8",
                [6, 3, 7, 4, 8, 5, 10, 9],
                "#ef4444",
                "rgba(239,68,68,0.10)",
                "Selects and reorders 8 of the 10 bits -> subkey generation.",
            ),
            (
                "P4",
                [2, 4, 3, 1],
                "#22c55e",
                "rgba(34,197,94,0.08)",
                "Final permutation inside the fk Feistel function.",
            ),
            (
                "EP",
                [4, 1, 2, 3, 2, 3, 4, 1],
                "#a78bfa",
                "rgba(167,139,250,0.10)",
                "Expansion permutation: expands 4 bits to 8 bits.",
            ),
            (
                "IP",
                [2, 6, 3, 1, 4, 8, 5, 7],
                "#3b82f6",
                "rgba(59,130,246,0.10)",
                "Initial permutation applied to the 8-bit plaintext.",
            ),
            (
                "IP-1",
                [4, 1, 3, 5, 7, 2, 8, 6],
                "#ec4899",
                "rgba(236,72,153,0.10)",
                "Inverse initial permutation — final step of encryption.",
            ),
        ]

        for i in range(0, len(perms_data), 2):
            cols = st.columns(2, gap="large")
            for j, col in enumerate(cols):
                if i + j < len(perms_data):
                    name, vals, color, bg, desc = perms_data[i + j]
                    nums_cells = "".join(
                        f'<span style="display:inline-block;background:{color}22;border:1px solid {color}55;'
                        f"border-radius:7px;padding:9px 14px;font-family:monospace;font-weight:800;"
                        f'color:{color};font-size:1.05rem;min-width:36px;text-align:center;">'
                        f"{v}</span>"
                        for v in vals
                    )
                    with col:
                        st.markdown(
                            f"""
<div style="background:{bg};border:1px solid {color}44;border-radius:13px;
padding:20px;margin-bottom:16px;">
<div style="color:{color};font-weight:700;font-size:1.05rem;margin-bottom:6px;">
🔢 {name} Table
</div>
<p style="color:#cbd5e1;font-size:0.83rem;margin:0 0 14px 0;">{desc}</p>
<div style="display:flex;flex-wrap:wrap;gap:8px;justify-content:center;
background:rgba(0,0,0,0.2);border-radius:9px;padding:14px 10px;">
{nums_cells}
</div>
</div>
                        """,
                            unsafe_allow_html=True,
                        )

    # ----------------------------------------------------------
    # ALT SEKME C: S-Box Hesaplayıcı
    # ----------------------------------------------------------
    # ----------------------------------------------------------
    # ALT SEKME C: S-Box Hesaplayıcı
    # ----------------------------------------------------------
    elif ref_choice == " S-Box Hesaplayıcı":
        st.markdown(
            """
<div style="color:#f97316;font-weight:700;font-size:0.82rem;letter-spacing:0.12em;margin-bottom:16px;">
⚡ S-BOX HESAPLAYICI — SATIR / SÜTUN SEÇ (TABLOLARA TIKLA)
</div>
        """,
            unsafe_allow_html=True,
        )

        if "s0_sel_row" not in st.session_state:
            st.session_state.s0_sel_row = 0
            st.session_state.s0_sel_col = 0
            st.session_state.s1_sel_row = 0
            st.session_state.s1_sel_col = 0

        s0_data = [[1, 0, 3, 2], [3, 2, 1, 0], [0, 2, 1, 3], [3, 1, 3, 2]]
        s1_data = [[0, 1, 2, 3], [2, 0, 1, 3], [3, 0, 1, 0], [2, 1, 0, 3]]

        s0_r = st.session_state.s0_sel_row
        s0_c = st.session_state.s0_sel_col
        s1_r = st.session_state.s1_sel_row
        s1_c = st.session_state.s1_sel_col

        s0_val = s0_data[s0_r][s0_c]
        s1_val = s1_data[s1_r][s1_c]

        st.markdown(
            f"""
<div style="display:flex;gap:14px;margin-bottom:24px;">
<div style="flex:1;background:rgba(59,130,246,0.12);border:1px solid #3b82f6;
border-radius:10px;padding:14px;text-align:center;">
<div style="color:#cbd5e1;font-size:0.85rem;margin-bottom:4px;">S0 Sonucu (row {s0_r}, column {s0_c})</div>
<div style="color:#60a5fa;font-size:1.6rem;font-weight:800;font-family:monospace;">{s0_val} <span style="font-size:1rem;color:#3b82f6">({s0_val:02b})</span></div>
</div>
<div style="flex:1;background:rgba(34,197,94,0.10);border:1px solid #22c55e;
border-radius:10px;padding:14px;text-align:center;">
<div style="color:#cbd5e1;font-size:0.85rem;margin-bottom:4px;">S1 Sonucu (row {s1_r}, column {s1_c})</div>
<div style="color:#4ade80;font-size:1.6rem;font-weight:800;font-family:monospace;">{s1_val} <span style="font-size:1rem;color:#22c55e">({s1_val:02b})</span></div>
</div>
</div>
        """,
            unsafe_allow_html=True,
        )

        st.markdown(
            "<p style='color:#cbd5e1;margin-bottom:12px;'>Herhangi bir hücreye tıklayarak her bir tablo için o tablonun row ve column değerini GÜNCELLEYEBİLİRSİNİZ. İkisini de dilediğiniz gibi ayrı ayrı seçin!</p>",
            unsafe_allow_html=True,
        )

        col1, col2 = st.columns(2, gap="large")

        def render_interactive_sbox(data, name, parent_col, is_s1=False):
            with parent_col:
                st.markdown(f"#### 🔢 {name} Tablosu")

                header_cols = st.columns([1, 1, 1, 1, 1])
                header_cols[0].markdown("")
                for i in range(4):
                    header_cols[i + 1].markdown(
                        f"<div style='text-align:center;font-weight:bold;color:#cbd5e1;padding-top:10px;'>column {i}</div>",
                        unsafe_allow_html=True,
                    )

                for r in range(4):
                    row_cols = st.columns([1, 1, 1, 1, 1])
                    row_cols[0].markdown(
                        f"<div style='text-align:right;font-weight:bold;color:#cbd5e1;padding-top:10px;'>row {r}</div>",
                        unsafe_allow_html=True,
                    )
                    for c in range(4):
                        btn_key = f"sbox_btn_{name}_{r}_{c}"
                        sel_r = (
                            st.session_state.s1_sel_row
                            if is_s1
                            else st.session_state.s0_sel_row
                        )
                        sel_c = (
                            st.session_state.s1_sel_col
                            if is_s1
                            else st.session_state.s0_sel_col
                        )
                        is_sel = r == sel_r and c == sel_c
                        b_type = "primary" if is_sel else "secondary"

                        if row_cols[c + 1].button(
                            str(data[r][c]),
                            key=btn_key,
                            type=b_type,
                            use_container_width=True,
                        ):
                            if is_s1:
                                st.session_state.s1_sel_row = r
                                st.session_state.s1_sel_col = c
                            else:
                                st.session_state.s0_sel_row = r
                                st.session_state.s0_sel_col = c
                            st.rerun()

        render_interactive_sbox(s0_data, "S0", col1, is_s1=False)
        render_interactive_sbox(s1_data, "S1", col2, is_s1=True)

        st.markdown(
            """
<div style="margin-top:24px;background:rgba(99,102,241,0.07);
border:1px solid rgba(99,102,241,0.2);border-radius:10px;padding:14px 18px;">
<div style="color:#a78bfa;font-weight:700;font-size:0.85rem;margin-bottom:8px;">
📖 S-Box Nasıl Kullanılır?
</div>
<div style="color:#cbd5e1;font-size:0.83rem;line-height:1.8;">
1. XOR sonrası 4-bit bloğun <strong style="color:#e2e8f0;">ilk ve son biti -> row</strong> verir<br>
2. <strong style="color:#e2e8f0;">Orta 2 bit -> column</strong> verir<br>
3. Tablodaki değer <strong style="color:#e2e8f0;">2-bit çıktı</strong> olarak alınır
</div>
</div>
        """,
            unsafe_allow_html=True,
        )

    # ----------------------------------------------------------
    elif ref_choice == "⚡ Canlı Şifreleme Demosu":
        st.markdown(
            """
<div style="color:#e2e8f0;margin-bottom:16px;">
<h3 style="margin:0 0 4px 0;">⚡ S-DES Canlı Şifreleme ve Anahtar Hesaplayıcı</h3>
<p style="color:#cbd5e1;font-size:0.9rem;margin:0;">
10-bit anahtar ve 8-bit düz metni girdiğiniz anda tüm süreçler Canlı olarak hesaplanır.
</p>
</div>
        """,
            unsafe_allow_html=True,
        )

        st.markdown(
            "<div style='background:#111827;border:1px solid #374151;border-radius:12px;padding:24px;'>",
            unsafe_allow_html=True,
        )

        c1, c2 = st.columns(2)
        with c1:
            live_plain = st.text_input(
                "8-bit Düz Metin:", value="10111111", key="m_live_plain"
            )
        with c2:
            live_key_2 = st.text_input(
                "10-bit Anahtar:", value="1010000010", key="m_live_key_2"
            )

        is_p_ok = True
        is_k_ok = True

        if len(live_plain) > 8:
            st.error("❌ **UYARI:** Düz Metin 8 bitten fazla olamaz!")
            is_p_ok = False
        elif len(live_plain) < 8:
            st.warning("⚠️ Düz Metin tam 8 bit olmalı.")
            is_p_ok = False
        elif not all(c in "01" for c in live_plain):
            st.error("❌ Sadece '0' ve '1' karakterleri kullanın.")
            is_p_ok = False

        if len(live_key_2) > 10:
            st.error("❌ **UYARI:** Anahtar 10 bitten fazla olamaz!")
            is_k_ok = False
        elif len(live_key_2) < 10:
            st.warning("⚠️ Anahtar tam 10 bit olmalı.")
            is_k_ok = False
        elif not all(c in "01" for c in live_key_2):
            st.error("❌ Sadece '0' ve '1' karakterleri kullanın.")
            is_k_ok = False

        if is_p_ok and is_k_ok:
            pb = [int(b) for b in live_plain]
            kb = [int(b) for b in live_key_2]
            enc_info = encrypt(pb, kb)
            keys_info = generate_keys(kb)

            k1_str = bits_to_str(keys_info["K1"])
            k2_str = bits_to_str(keys_info["K2"])

            ip_out_str = bits_to_str(
                next(
                    (s["output"] for s in enc_info["steps"] if s["step_name"] == "IP"),
                    [],
                )
            )

            fk1_step = next(
                (s for s in enc_info["steps"] if s["step_name"] == "fK1 (Tur 1)"), {}
            )
            fk1_xor_str = bits_to_str(
                next(
                    (
                        s["output"]
                        for s in enc_info["steps"]
                        if s["step_name"] == "XOR L0 XOR fK1"
                    ),
                    [],
                )
            )

            sw_step = next(
                (s for s in enc_info["steps"] if s["step_name"] == "SW (Takas)"), {}
            )
            sw_str = bits_to_str(sw_step.get("left", [])) + bits_to_str(
                sw_step.get("right", [])
            )

            fk2_xor_str = bits_to_str(
                next(
                    (
                        s["output"]
                        for s in enc_info["steps"]
                        if s["step_name"] == "XOR L1 XOR fK2"
                    ),
                    [],
                )
            )
            cipher_str = bits_to_str(enc_info["ciphertext"])

            # Anahtar adimlari
            p10 = next(
                (s["output"] for s in keys_info["steps"] if s["step_name"] == "P10"), []
            )
            ls1_sol = next(
                (
                    s["output"]
                    for s in keys_info["steps"]
                    if s["step_name"] == "LS-1 (Sol)"
                ),
                [],
            )
            ls1_sag = next(
                (
                    s["output"]
                    for s in keys_info["steps"]
                    if s["step_name"] == "LS-1 (Sag)"
                ),
                [],
            )
            ls2_sol = next(
                (
                    s["output"]
                    for s in keys_info["steps"]
                    if s["step_name"] == "LS-2 (Sol)"
                ),
                [],
            )
            ls2_sag = next(
                (
                    s["output"]
                    for s in keys_info["steps"]
                    if s["step_name"] == "LS-2 (Sag)"
                ),
                [],
            )

            def render_live_bits(
                label, bits, color="#3b82f6", bg="rgba(59,130,246,0.1)"
            ):
                bits_html = "".join(
                    [
                        f'<div style="background:{bg};border:1px solid {color}55;border-radius:6px;width:28px;height:28px;display:inline-flex;align-items:center;justify-content:center;color:{color};font-family:monospace;font-weight:bold;font-size:0.9rem;margin-right:4px;">{b}</div>'
                        for b in bits
                    ]
                )
                return f'<div style="display:flex;align-items:center;margin-bottom:8px;"><div style="width:80px;color:#cbd5e1;font-family:monospace;font-size:0.85rem;">{label}</div><div>{bits_html}</div></div>'

            st.markdown("#### 🔑 Anahtar Üretim Süreci", unsafe_allow_html=True)
            k_html = ""
            k_html += render_live_bits(
                "Anahtar", kb, "#3b82f6", "rgba(59,130,246,0.15)"
            )
            k_html += render_live_bits("P10", p10, "#e2e8f0", "rgba(255,255,255,0.05)")
            k_html += render_live_bits(
                "LS-1 (L)", ls1_sol, "#22c55e", "rgba(34,197,94,0.1)"
            )
            k_html += render_live_bits(
                "k₁", keys_info["K1"], "#10b981", "rgba(16,185,129,0.15)"
            )
            k_html += render_live_bits(
                "LS-2 (L)", ls2_sol, "#a855f7", "rgba(168,85,247,0.1)"
            )
            k_html += render_live_bits(
                "k₂", keys_info["K2"], "#8b5cf6", "rgba(139,92,246,0.15)"
            )

            st.markdown(
                f"<div style='background:rgba(0,0,0,0.2);padding:16px;border-radius:12px;margin-bottom:20px;'>{k_html}</div>",
                unsafe_allow_html=True,
            )

            st.markdown("####  Şifreleme Süreci", unsafe_allow_html=True)
            st.markdown(
                f"""

<div style="background:rgba(255,255,255,0.03);border:1px solid rgba(255,255,255,0.05);border-radius:8px;padding:20px;font-family:monospace;font-size:0.95rem;line-height:1.8;">
<div><span style="color:#cbd5e1;">Düz metin:</span> <span style="color:#f8fafc;">{live_plain}</span></div>
<div><span style="color:#cbd5e1;">IP sonrası:</span> <span style="color:#3b82f6;">{ip_out_str}</span></div>
<div><span style="color:#cbd5e1;">fk₁ sonrası:</span> <span style="color:#f97316;">{fk1_xor_str + bits_to_str(sw_step.get("left", []))}</span></div>
<div><span style="color:#cbd5e1;">SW sonrası:</span> <span style="color:#f8fafc;">{sw_str}</span></div>
<div><span style="color:#cbd5e1;">fk₂ sonrası:</span> <span style="color:#f97316;">{fk2_xor_str + bits_to_str(sw_step.get("right", []))}</span></div>
</div>

<div style="margin-top:20px;">
<div style="color:#cbd5e1;font-size:0.85rem;margin-bottom:6px;">Nihai Şifreli Metin (Ciphertext):</div>
<div style="background:rgba(59,130,246,0.1);border:1px solid #3b82f655;border-radius:8px;padding:14px 20px;font-family:monospace;font-size:1.4rem;color:#3b82f6;font-weight:bold;">
{cipher_str}
</div>
</div>

""",
                unsafe_allow_html=True,
            )

        st.markdown("</div>", unsafe_allow_html=True)
