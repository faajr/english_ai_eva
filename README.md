# AI English Writing & Speaking Evaluator

A Streamlit application for practicing English writing and speaking. All AI features use **Groq**:

- Writing evaluation: Groq chat completions (`openai/gpt-oss-20b` by default)
- Speaking evaluation: Groq chat completions (`openai/gpt-oss-20b` by default)
- Speech-to-text: Groq Whisper (`whisper-large-v3` by default)
- Evaluation history and CSV export
- Sample writing texts and audio files

> Groq offers a Free plan with rate limits. Free availability, model access, and quotas can change. A free API key does not mean unlimited usage or guaranteed uptime.

## 1. Install

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

## 2. Configure Groq API Key

1. Create an account at [Groq Console](https://console.groq.com/).
2. Create an API key at [API Keys](https://console.groq.com/keys).
3. For local use, copy `.env.example` to `.env` and set `GROQ_API_KEY`.
4. For Streamlit Community Cloud, open **App → Settings → Secrets** and add:

```toml
GROQ_API_KEY = "gsk_your_actual_key"
```

You can also enter a key in the application's **Settings** page for the current app session. For persistent deployment configuration, use Streamlit Secrets or environment variables.

**Never commit real API keys to GitHub.** The `.gitignore` file excludes `.env` and Streamlit secrets.

## 3. Run

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit (usually `http://localhost:8501`).

## 4. Model configuration

Default models are configured in `utils/ai_evaluator.py`:

- `GROQ_CHAT_MODEL=openai/gpt-oss-20b`
- `GROQ_STT_MODEL=whisper-large-v3`

Optionally override them with environment variables. Confirm current model availability and your account's free-tier limits in the [Groq Models documentation](https://console.groq.com/docs/models) and [Rate Limits documentation](https://console.groq.com/docs/rate-limits).

## Troubleshooting

- **401 Unauthorized:** check that `GROQ_API_KEY` is valid, copied correctly, and has not been revoked.
- **429 Too Many Requests:** the account has reached a rate limit; wait for the reset shown in Groq Console.
- **Model not found / access denied:** verify the model ID and whether it is enabled for your Groq account.
- **Audio upload errors:** check supported formats and file-size limits in the [Groq Speech-to-Text documentation](https://console.groq.com/docs/speech-to-text).

## Project structure

```text
.
├── app.py
├── home.py
├── db.py
├── pages/
│   ├── home.py
│   ├── writing.py
│   ├── speaking.py
│   ├── history.py
│   └── settings.py
├── utils/
│   └── ai_evaluator.py
├── data/
├── .env.example
├── .gitignore
└── requirements.txt
```
