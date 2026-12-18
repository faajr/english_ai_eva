import os
import streamlit as st

st.title("⚙️ Settings")
st.markdown("Konfigurasi satu API Key Groq untuk seluruh fitur AI Evaluator.")
st.markdown("---")


def current_groq_key():
    key = st.session_state.get("GROQ_API_KEY") or os.environ.get("GROQ_API_KEY", "")
    if not key:
        try:
            key = st.secrets.get("GROQ_API_KEY", "")
        except Exception:
            key = ""
    return str(key or "")


st.markdown("### 🔑 Groq API Key")
st.markdown(
    "Key ini digunakan untuk **Writing Evaluation**, **Speaking Evaluation**, dan "
    "**Speech-to-Text (Whisper)**.\n\n"
    "Buat API Key melalui [Groq Console](https://console.groq.com/keys)."
)

saved_key = current_groq_key()
new_key = st.text_input(
    "Groq API Key",
    value=saved_key,
    type="password",
    placeholder="gsk_...",
    help="API key disimpan pada sesi aplikasi ini. Untuk deployment permanen, gunakan Streamlit Secrets.",
)

col1, col2 = st.columns(2)
with col1:
    if st.button("💾 Simpan Groq API Key", type="primary", use_container_width=True):
        if new_key.strip():
            key = new_key.strip()
            st.session_state["GROQ_API_KEY"] = key
            os.environ["GROQ_API_KEY"] = key
            st.success("Groq API Key tersimpan untuk sesi aplikasi ini.")
        else:
            st.warning("Masukkan API Key terlebih dahulu.")
with col2:
    if st.button("🗑️ Hapus dari sesi", use_container_width=True):
        st.session_state.pop("GROQ_API_KEY", None)
        os.environ.pop("GROQ_API_KEY", None)
        st.info("Key dihapus dari sesi. Jika masih ada di Streamlit Secrets atau .env, sumber tersebut tetap aktif.")

st.markdown("---")
st.markdown("### 📊 Status konfigurasi")
if current_groq_key():
    st.success("Groq API Key terdeteksi. Semua fitur menggunakan Groq.")
else:
    st.warning("Groq API Key belum dikonfigurasi.")

with st.expander("ℹ️ Cara mendapatkan dan memasang API Key"):
    st.markdown(
        """
1. Buka [Groq Console – API Keys](https://console.groq.com/keys).
2. Login atau buat akun Groq.
3. Pilih **Create API Key**, beri nama, lalu salin key yang muncul.
4. Tempel key pada kolom di atas dan klik **Simpan Groq API Key**.

**Untuk Streamlit Community Cloud:** buka aplikasi di dashboard Streamlit → Settings → Secrets, lalu tambahkan:

```toml
GROQ_API_KEY = "gsk_xxxxxxxxxxxxxxxxx"
```

**Untuk penggunaan lokal:** buat file `.env` di folder proyek:

```env
GROQ_API_KEY=gsk_xxxxxxxxxxxxxxxxx
```

Jangan unggah `.env` atau `secrets.toml` yang berisi key ke GitHub.
        """
    )

st.caption("Model evaluasi default: openai/gpt-oss-20b · Model transkripsi: whisper-large-v3")
