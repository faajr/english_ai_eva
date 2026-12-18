import streamlit as st
from utils.ai_evaluator import get_groq_api_key

# --- Hero ---
st.markdown("""<div class="hero">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:24px; flex-wrap:wrap;">
                <div style="flex:1; min-width:260px;">
                    <div style="display:inline-block; padding:6px 12px; border-radius:999px; background:rgba(96,165,250,0.18); border:1px solid rgba(96,165,250,0.35); color:#bfdbfe; font-size:0.85rem; font-weight:700; margin-bottom:16px;">
                        ⚡ NEXT-GEN AI EVALUATION
                    </div>
                    <h1 style="font-size:3rem; line-height:1.05; margin:0 0 12px 0;">AI English Writing &amp; Speaking Evaluator</h1>
                    <p style="font-size:1.05rem; color:#cbd5e1; margin:0 0 22px 0; max-width:720px;">
                        Evaluate grammar, vocabulary, fluency, and speaking performance with a futuristic AI dashboard designed for modern learners.
                    </p>
                    <div style="display:flex; gap:12px; flex-wrap:wrap;">
                        <div style="padding:10px 14px; border-radius:14px; background:rgba(15,23,42,0.55); border:1px solid rgba(255,255,255,0.08); color:#e2e8f0; font-weight:600;">🧠 Groq AI</div>
                        <div style="padding:10px 14px; border-radius:14px; background:rgba(15,23,42,0.55); border:1px solid rgba(255,255,255,0.08); color:#e2e8f0; font-weight:600;">🎤 Whisper STT</div>
                        <div style="padding:10px 14px; border-radius:14px; background:rgba(15,23,42,0.55); border:1px solid rgba(255,255,255,0.08); color:#e2e8f0; font-weight:600;">📊 Smart Analytics</div>
                    </div>
                </div>
                <div style="width:260px; min-width:220px;">
                    <div style="background:rgba(15,23,42,0.55); border:1px solid rgba(255,255,255,0.10); border-radius:24px; padding:24px; text-align:center; box-shadow:0 0 30px rgba(96,165,250,0.18);">
                        <div style="font-size:3rem; margin-bottom:10px;">🚀</div>
                        <div style="font-size:1.1rem; font-weight:700; color:#f8fafc;">Ready to Evaluate</div>
                        <div style="color:#94a3b8; margin-top:6px;">Writing • Speaking • History</div>
                        <div style="margin-top:18px; padding:10px 12px; border-radius:14px; background:linear-gradient(135deg, rgba(37,99,235,0.25), rgba(139,92,246,0.25)); border:1px solid rgba(255,255,255,0.10); color:#dbeafe; font-weight:700;">⚡ AI Powered</div>
                    </div>
                </div>
            </div>
            <p></p>
        </div>""", unsafe_allow_html=True)

# --- Feature cards ---
st.markdown("#### ✨ Fitur Utama")
col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.container(border=True):
        st.markdown("### ✍️")
        st.markdown("**Writing Evaluation**")
        st.caption("Feedback instan Grammar, Vocabulary & Coherence.")

with col2:
    with st.container(border=True):
        st.markdown("### 🎙️")
        st.markdown("**Speaking Evaluation**")
        st.caption("Rekam / upload audio → dinilai Fluency, Grammar & Vocabulary.")

with col3:
    with st.container(border=True):
        st.markdown("### 💡")
        st.markdown("**Sample Latihan**")
        st.caption("5 sample teks & 5 sample audio siap pakai.")

with col4:
    with st.container(border=True):
        st.markdown("### 🕒")
        st.markdown("**History & Export**")
        st.caption("Riwayat evaluasi tersimpan otomatis, export ke CSV.")

st.markdown("<br>", unsafe_allow_html=True)

# --- AI model and API status ---
with st.container(border=True):
    st.markdown("#### 🤖 AI Model yang Digunakan")
    left, right = st.columns(2)
    with left:
        st.markdown("**🧠 Evaluasi Writing & Speaking**")
        st.caption("GPT-OSS 20B via [Groq](https://console.groq.com)")
    with right:
        st.markdown("**🎙️ Speech-to-Text**")
        st.caption("Whisper Large v3 via [Groq](https://console.groq.com)")

if get_groq_api_key():
    st.success("✅ Groq API Key terdeteksi. Aplikasi siap digunakan.")
else:
    st.warning("⚠️ Groq API Key belum dikonfigurasi. Buka menu Settings untuk memasukkan API Key.")
