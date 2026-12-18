import streamlit as st
import os
from utils.ai_evaluator import get_groq_api_key

# Setup page config (Must be the first Streamlit command)
st.set_page_config(
    page_title="AI English Evaluator",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');
:root{--paper:#fffaf1;--paper-deep:#f5eddf;--ink:#24233a;--muted:#716d7b;--line:#e8dece;--coral:#f06b55;--coral-dark:#cf4f3d;--blue:#5268d8;--blue-dark:#394db6;--lilac:#e8e1ff;--lime:#d9ef83;--mint:#d9f0e5;--white:#fff;--card-shadow:0 8px 24px rgba(48,39,63,.07)}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--ink)}
.stApp{background:var(--paper);color:var(--ink)}
[data-testid="stHeader"]{background:rgba(255,250,241,.92)}
.main .block-container{max-width:1240px;padding-top:2.2rem;padding-bottom:3rem}
[data-testid="stSidebar"]{background:var(--paper-deep)!important;border-right:1px solid var(--line)}
[data-testid="stSidebar"]>div:first-child{padding-top:1.2rem}
[data-testid="stSidebar"] *{color:var(--ink)}
[data-testid="stSidebarNav"] a,section[data-testid="stSidebar"] a{border-radius:12px!important;margin:3px 0;transition:background .18s ease,transform .18s ease}
[data-testid="stSidebarNav"] a:hover,section[data-testid="stSidebar"] a:hover{background:var(--lilac)!important;transform:translateX(2px)}
[data-testid="stSidebarNav"] a[aria-current="page"]{background:var(--blue)!important;color:#fff!important;font-weight:700}
[data-testid="stSidebarNav"] a[aria-current="page"] *{color:#fff!important}
h1,h2,h3,h4,h5,h6,[data-testid="stHeading"]{color:var(--ink)!important;font-family:'Space Grotesk','DM Sans',sans-serif;font-weight:700;letter-spacing:-.035em}
h1{letter-spacing:-.05em}
p,li,.stMarkdown,[data-testid="stCaptionContainer"]{color:var(--muted);line-height:1.65}
strong,b{color:var(--ink)}
.stButton>button,.stDownloadButton>button{border-radius:12px;border:1.5px solid var(--ink);background:#fff;color:var(--ink);font-family:'DM Sans',sans-serif;font-weight:700;padding:.58rem 1rem;box-shadow:0 3px 0 rgba(36,35,58,.12);transition:transform .16s ease,box-shadow .16s ease,background .16s ease}
.stButton>button:hover,.stDownloadButton>button:hover{border-color:var(--ink);background:var(--lime);color:var(--ink);transform:translateY(-2px);box-shadow:0 5px 0 rgba(36,35,58,.12)}
.stButton>button:active,.stDownloadButton>button:active{transform:translateY(1px);box-shadow:0 1px 0 rgba(36,35,58,.12)}
.stButton>button[kind="primary"]{background:var(--coral);color:#fff;border-color:var(--coral-dark);box-shadow:0 3px 0 var(--coral-dark)}
.stButton>button[kind="primary"]:hover{background:var(--coral-dark);color:#fff;border-color:var(--coral-dark)}
.stTextArea textarea,.stTextInput input,.stNumberInput input,.stSelectbox [data-baseweb="select"]>div,.stMultiSelect [data-baseweb="select"]>div{background:#fff!important;color:var(--ink)!important;border:1.5px solid var(--line)!important;border-radius:12px!important}
.stTextArea textarea:focus,.stTextInput input:focus{border-color:var(--blue)!important;box-shadow:0 0 0 3px rgba(82,104,216,.13)!important}
input,textarea{color:var(--ink)!important}
label,[data-testid="stWidgetLabel"]{color:var(--ink)!important;font-weight:600}
div[data-testid="stVerticalBlockBorderWrapper"]{background:#fff;border:1.5px solid var(--line);border-radius:18px;box-shadow:var(--card-shadow)}
div[data-testid="stVerticalBlockBorderWrapper"]:hover{border-color:#d8cbb7}
[data-testid="stMetric"]{background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:1rem 1.15rem;box-shadow:var(--card-shadow)}
[data-testid="stMetricValue"]{color:var(--blue)!important;font-family:'Space Grotesk',sans-serif;font-weight:700}
[data-testid="stMetricLabel"]{color:var(--muted)!important}
.stTabs [data-baseweb="tab-list"]{gap:7px;background:var(--paper-deep);padding:6px;border-radius:14px}
.stTabs [data-baseweb="tab"]{color:var(--muted);border-radius:10px;font-weight:700}
.stTabs [aria-selected="true"]{background:var(--blue)!important;color:#fff!important}
.stTabs [aria-selected="true"] *{color:#fff!important}
.stProgress>div>div>div>div{background:var(--coral)!important;border-radius:99px}
.stProgress>div>div>div{background:var(--paper-deep)!important;border-radius:99px}
.stAlert{background:var(--mint)!important;border:1px solid #b8dfca!important;border-radius:14px!important;color:var(--ink)!important}
[data-testid="stDataFrame"]{border:1px solid var(--line);border-radius:14px;overflow:hidden}
[data-testid="stExpander"],.streamlit-expanderHeader{background:#fff!important;border:1px solid var(--line)!important;border-radius:12px!important}
hr{border-color:var(--line)!important}
.hero{background:var(--lilac);border:1.5px solid #d6ccfa;border-radius:24px;padding:clamp(1.4rem,4vw,2.8rem);margin-bottom:1.7rem;box-shadow:0 8px 0 rgba(82,104,216,.08);position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;width:180px;height:180px;border-radius:50%;background:var(--lime);right:-65px;top:-75px;opacity:.72;pointer-events:none}
.hero h1{color:var(--ink)!important}.hero p{color:#57536b!important}
.sidebar-model-title{color:var(--muted);font-size:.72rem;font-weight:800;letter-spacing:.12em;margin:1.1rem 0 .55rem}
.sidebar-model-card,.sidebar-api-card{background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:14px;box-shadow:var(--card-shadow)}
.sidebar-model-heading{color:var(--blue);font-size:.95rem;font-weight:800;margin-bottom:12px}
.model-icon{font-size:1.1rem}.model-name{color:var(--ink);font-size:.9rem;font-weight:800;margin-bottom:5px}.model-desc{color:var(--muted);font-size:.8rem;line-height:1.5}.model-link{color:var(--blue-dark);text-decoration:underline;font-weight:700}.model-divider{height:1px;margin:14px 0;background:var(--line)}
.api-row{display:flex;justify-content:space-between;align-items:center;padding:7px 0;color:var(--ink);font-size:.85rem}.api-status{border-radius:99px;padding:2px 9px;font-size:.75rem;font-weight:800}.api-status.ok{color:#276b48;background:#e2f4e8;border:1px solid #a9d8b8}.api-status.off{color:#9b571d;background:#fff0d9;border:1px solid #f1d19e}
.sidebar-ready{display:flex;gap:10px;align-items:flex-start;margin-top:12px;padding:12px;border-radius:14px;border:1px solid #c8d0fa;background:#eeefff}.ready-icon{color:var(--blue);font-size:1.05rem;font-weight:800}.ready-title{color:var(--ink);font-weight:700;font-size:.82rem}.ready-desc{color:var(--muted);font-size:.74rem;margin-top:3px}.sidebar-warning{border-color:#f0cf9b;background:#fff3df}
::-webkit-scrollbar{width:9px;height:9px}::-webkit-scrollbar-track{background:var(--paper-deep)}::-webkit-scrollbar-thumb{background:#c9c0d9;border-radius:99px}::-webkit-scrollbar-thumb:hover{background:var(--blue)}
@media(max-width:700px){.main .block-container{padding-left:1rem;padding-right:1rem}.hero{border-radius:18px}}
</style>
""", unsafe_allow_html=True)

# Define Pages
home_page = st.Page("pages/home.py", title="Home", icon="🏠", default=True)
writing_page = st.Page("pages/writing.py", title="Writing Evaluation", icon="✍️")
speaking_page = st.Page("pages/speaking.py", title="Speaking Evaluation", icon="🎙️")
history_page = st.Page("pages/history.py", title="History", icon="🕒")
settings_page = st.Page("pages/settings.py", title="Settings", icon="⚙️")

# Navigation
pg = st.navigation(
    {
        "Main": [home_page],
        "Evaluations": [writing_page, speaking_page],
        "Dashboard": [history_page, settings_page],
    }
)



# ===== Sidebar AI / API Details =====
groq_ok = bool(get_groq_api_key())

st.sidebar.markdown("""
<div class="sidebar-model-title">AI MODEL YANG DIGUNAKAN</div>
<div class="sidebar-model-card">
    <div class="sidebar-model-heading">
        <span class="model-icon">🤖</span>
        <span>AI Model yang Digunakan</span>
    </div>
    <div class="model-item">
        <div class="model-name">🧠 &nbsp;LLM Evaluasi</div>
        <div class="model-desc">GPT-OSS 20B via <span class="model-link">Groq</span></div>
    </div>
    <div class="model-divider"></div>
    <div class="model-item">
        <div class="model-name">🎙️ &nbsp;Speech-to-Text</div>
        <div class="model-desc">Whisper Large v3 via <span class="model-link">Groq</span></div>
    </div>
</div>
<div class="sidebar-model-title api-title">STATUS API</div>
""", unsafe_allow_html=True)

api_status_html = f"""
<div class="sidebar-api-card">
    <div class="api-row">
        <span>Groq API</span>
        <span class="api-status {'ok' if groq_ok else 'off'}">{'✓' if groq_ok else '!'}</span>
    </div>
</div>
"""
st.sidebar.markdown(api_status_html, unsafe_allow_html=True)

if groq_ok:
    st.sidebar.markdown("""
    <div class="sidebar-ready">
        <div class="ready-icon">ⓘ</div>
        <div>
            <div class="ready-title">Pilih menu di atas untuk mulai evaluasi.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
else:
    st.sidebar.markdown("""
    <div class="sidebar-ready sidebar-warning">
        <div class="ready-icon">!</div>
        <div>
            <div class="ready-title">API belum lengkap</div>
            <div class="ready-desc">Periksa GROQ_API_KEY pada halaman Settings atau Streamlit Secrets.</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# Run navigation
pg.run()
