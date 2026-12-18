import streamlit as st
from utils.ai_evaluator import get_groq_api_key

# --- Hero ---
st.markdown("""<div class="hero">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:24px; flex-wrap:wrap;">
                <div style="flex:1; min-width:260px;">
                    <div style="display:inline-block; padding:6px 12px; border-radius:999px; background:#d9ef83; border:1px solid #c6df69; color:#343b20; font-size:0.78rem; font-weight:800; letter-spacing:.06em; margin-bottom:16px;">
                        ⚡ NEXT-GEN AI EVALUATION
                    </div>
                    <h1 style="font-size:clamp(2.1rem, 4.5vw, 3.35rem); line-height:1.02; margin:0 0 12px 0;">AI English Writing &amp; Speaking Evaluator</h1>
                    <p style="font-size:1.05rem; color:#57536b; margin:0 0 22px 0; max-width:720px;">
                        Evaluate grammar, vocabulary, fluency, and speaking performance with a futuristic AI dashboard designed for modern learners.
                    </p>
                    <div style="display:flex; gap:12px; flex-wrap:wrap;">
                        <div style="padding:10px 14px; border-radius:14px; background:#fffaf1; border:1.5px solid #d6ccfa; color:#24233a; font-weight:600;">🧠 Groq AI</div>
                        <div style="padding:10px 14px; border-radius:14px; background:#fffaf1; border:1.5px solid #d6ccfa; color:#24233a; font-weight:600;">🎤 Whisper STT</div>
                        <div style="padding:10px 14px; border-radius:14px; background:#fffaf1; border:1.5px solid #d6ccfa; color:#24233a; font-weight:600;">📊 Smart Analytics</div>
                    </div>
                </div>
                <div style="width:260px; min-width:220px;">
                    <div style="background:#fffaf1; border:1.5px solid #e8dece; border-radius:20px; padding:24px; text-align:center; box-shadow:0 7px 0 rgba(36,35,58,.08); position:relative; z-index:1;">
                        <div style="font-size:3rem; margin-bottom:10px;">🚀</div>
                        <div style="font-size:1.1rem; font-weight:700; color:#24233a;">Ready to Evaluate</div>
                        <div style="color:#716d7b; margin-top:6px;">Writing • Speaking • History</div>
                        <div style="margin-top:18px; padding:10px 12px; border-radius:14px; background:#d9f0e5; border:1px solid #b8dfca; color:#28553d; font-weight:700;">⚡ AI Powered</div>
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
