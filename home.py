import streamlit as st
from utils.ai_evaluator import get_groq_api_key

st.set_page_config(page_title="AI English Evaluator", page_icon="🤖", layout="wide")
st.title("🎓 AI English Writing & Speaking Evaluator")
st.markdown("Evaluasi kemampuan writing dan speaking bahasa Inggris dengan Groq AI.")
st.markdown("### Fitur utama")
c1, c2, c3 = st.columns(3)
c1.metric("✍️ Writing", "Groq GPT-OSS")
c2.metric("🎙️ Speaking", "Groq GPT-OSS")
c3.metric("🔊 Speech-to-Text", "Groq Whisper")
if get_groq_api_key():
    st.success("Groq API Key terdeteksi. Aplikasi siap digunakan.")
else:
    st.warning("Groq API Key belum dikonfigurasi. Tambahkan pada halaman Settings atau Streamlit Secrets.")
