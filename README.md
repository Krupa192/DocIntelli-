# DocIntelli — Document Intelligence Agent

**Author:** [Krupa192](https://github.com/Krupa192)

A Zaptoz-style document intelligence pipeline built with **Streamlit** and **Google Gemini**. Upload a PDF or image (invoice, government ID, or certificate) and DocIntelli will classify it, extract structured JSON, validate the data, assign a review status, and let you chat about the document.

> **Live demo:** _Add your Streamlit Cloud URL here after deployment_  
> Example: `https://doc-intel-agent.streamlit.app`

---

## Features

| Feature | Description |
|--------|-------------|
| **Document upload** | PDF, PNG, JPG, JPEG (max 10 MB). Optional front + back for ID cards. |
| **Classification** | Invoice, ID card, certificate, or unknown — with confidence score. |
| **Structured extraction** | Rich per-type JSON schemas (vendor details, ID fields, certificate metadata). |
| **Validation** | Rule-based flags: missing fields, expired IDs, bad dates, line-item mismatches, unreadable images. |
| **Status decision** | `Approved` / `Needs Review` / `Rejected` with plain-language reasoning. |
| **Chat assistant** | Gemini-powered Q&A using extracted JSON + conversation history. Document is processed **once**; images are never re-sent during chat. |
| **Session history** | Browse and reload past analyses within the browser session. |
| **Dark UI** | DocIntelli dashboard with sidebar navigation (Dashboard, Upload, Analysis, Chat, History, Settings). |

---

## Supported document types & extracted fields

### Invoice
`vendor_name`, `vendor_address`, `vendor_phone`, `vendor_email`, `vendor_tax_id`, `bill_to`, `ship_to`, `invoice_number`, `invoice_date`, `due_date`, `payment_terms`, `currency`, `subtotal`, `tax_amount`, `discount`, `shipping`, `total_amount`, `payment_method`, `bank_details`, `line_items`, `notes`

### ID card
`full_name`, `id_number`, `document_type`, `date_of_birth`, `expiry_date`, `address`, `city`, `state`, `postal_code`, `country`, `issue_date`, `issuing_authority`, `place_of_birth`, `blood_group`

### Certificate
`certificate_title`, `student_name`, `university_name`, `university_location`, `institute_name`, `institute_address`, `course_name`, `department`, `grade`, `cgpa`, `certificate_number`, `issue_date`, `completion_date`, `signatory_names`, `issuing_authority`, `document_language`, `additional_notes`, and related aliases (`recipient_name`, `certificate_id`, `issuing_organization`, `signatory`)

---

## How it works

```
Upload (PDF/image)
   │
   ▼
[Validate file]  → size, type, corruption checks (Python)
   │
   ▼
[Classify + Extract]  → single Gemini vision call → structured JSON
   │
   ▼
[Validate + Score]  → deterministic rule-based flags (Python, no LLM)
   │
   ▼
[Status]  → Approved / Needs Review / Rejected
   │
   ▼
Stored in Streamlit session_state
   │
   ▼
[Chat]  → Gemini text call per message (JSON + history + question; no image re-send)
```

- **Extraction** uses Gemini vision **once** per upload.
- **Validation** is auditable Python logic — not an LLM guess.
- **Chat** sends only the stored JSON, conversation history, and the latest user question to Gemini.

---

## Project structure

```
doc-intel-agent/
├── app.py                  # Main entry point — run this
├── streamlit_app.py        # Backward-compatible wrapper
├── dia_core.py             # Pipeline: schemas, Gemini API, validation, chat
├── dia_ui.py               # Theme, sidebar, metrics, results UI
├── pages/
│   ├── 2_Document_Chat.py  # Full-screen chat
│   ├── 3_History.py        # Session history
│   └── 4_Settings.py       # Preferences
├── assets/
│   └── docintelli_logo.svg
├── requirements.txt
├── .env.example
├── .gitignore
├── NOTE.md                 # Scaling notes (1000 docs/day)
└── README.md
```

---

## Local setup

### 1. Get a Gemini API key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey).
2. Sign in with Google.
3. Click **Create API key** (free tier available).

### 2. Clone and install

```bash
git clone https://github.com/Krupa192/doc-intel-agent.git
cd doc-intel-agent
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

### 3. Configure secrets (choose one)

**Option A — Streamlit secrets (recommended locally)**

Create `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "your-gemini-api-key-here"
GEMINI_MODEL = "gemini-2.0-flash-lite"
GEMINI_CHAT_MODEL = "gemini-2.0-flash-lite"
GEMINI_FALLBACK_MODELS = "gemini-flash-lite-latest,gemini-2.5-flash,gemini-2.0-flash"
```

**Option B — Environment variable**

```bash
# Windows PowerShell
$env:GEMINI_API_KEY = "your-gemini-api-key-here"

# macOS / Linux
export GEMINI_API_KEY="your-gemini-api-key-here"
```

Copy `.env.example` to `.env` if you prefer a dotenv workflow (`.env` is gitignored).

### 4. Run the app

```bash
streamlit run app.py
```

Open the URL shown in the terminal (usually `http://localhost:8501`).

---

## Deploy to GitHub

### Step 1 — Create a new repository on GitHub

1. Sign in to [github.com/Krupa192](https://github.com/Krupa192).
2. Click **+** → **New repository**.
3. Name it `doc-intel-agent` (or your preferred name).
4. Set visibility to **Public** (required for free Streamlit Community Cloud unless you have a paid plan).
5. **Do not** initialize with a README (you already have one locally).
6. Click **Create repository**.

### Step 2 — Push your code from your PC

Open PowerShell in your project folder:

```powershell
cd "e:\zaptoz ai agent peoject\doc-intel-agent"

git init
git add app.py streamlit_app.py dia_core.py dia_ui.py requirements.txt README.md NOTE.md .env.example .gitignore
git add pages assets
git commit -m "Initial commit: DocIntelli document intelligence agent"

git branch -M main
git remote add origin https://github.com/Krupa192/doc-intel-agent.git
git push -u origin main
```

> **Important:** Never commit `.streamlit/secrets.toml`, `.env`, or `venv/`. They are listed in `.gitignore`.

If Git asks you to sign in, use a [Personal Access Token](https://github.com/settings/tokens) as your password (not your GitHub account password).

### Step 3 — Verify on GitHub

Visit `https://github.com/Krupa192/doc-intel-agent` and confirm these files are visible:

- `app.py`, `requirements.txt`, `README.md`, `pages/`, `assets/`

---

## Deploy to Streamlit Cloud

### Step 1 — Sign in

1. Go to [share.streamlit.io](https://share.streamlit.io).
2. Click **Sign in** with your GitHub account (`Krupa192`).
3. Authorize Streamlit to access your repositories.

### Step 2 — Create a new app

1. Click **New app**.
2. **Repository:** `Krupa192/doc-intel-agent`
3. **Branch:** `main`
4. **Main file path:** `app.py`
5. **App URL:** choose something like `doc-intel-agent` → `https://doc-intel-agent.streamlit.app`

### Step 3 — Add secrets

Before or after deploy, open **Advanced settings** → **Secrets** and paste:

```toml
GEMINI_API_KEY = "your-real-gemini-api-key-here"
GEMINI_MODEL = "gemini-2.0-flash-lite"
GEMINI_CHAT_MODEL = "gemini-2.0-flash-lite"
GEMINI_FALLBACK_MODELS = "gemini-flash-lite-latest,gemini-2.5-flash,gemini-2.0-flash"
```

Click **Save** → **Deploy**.

### Step 4 — Wait for build

Streamlit Cloud installs `requirements.txt` and starts `app.py`. First deploy takes 2–5 minutes.

### Step 5 — Update README with live link

After deploy succeeds, edit `README.md` and replace the placeholder live demo URL with your real Streamlit URL, then push:

```bash
git add README.md
git commit -m "Add live Streamlit Cloud demo link"
git push
```

---

## What to submit (assignment checklist)

- [ ] **GitHub repo URL:** `https://github.com/Krupa192/doc-intel-agent`
- [ ] **Live app URL:** your `*.streamlit.app` link
- [ ] **README.md** (this file) with demo link filled in
- [ ] **NOTE.md** included in the repo
- [ ] **3–5 min Loom/video** showing:
  - Upload → analyze → extracted JSON
  - Validation flags and final status
  - Chat Q&A (document + general questions)
  - One bad-input example (blurry file, wrong doc type, or oversized file)
- [ ] **No API keys** committed to GitHub

---

## Security

| Item | Implementation |
|------|----------------|
| API keys | Environment variables or Streamlit Secrets only — never in git |
| Upload limits | 10 MB max; PDF/PNG/JPG/JPEG only |
| Bad files | Corrupt images, password PDFs, empty files rejected gracefully |
| Chat | Text-only prompts; document image processed once at upload |
| Prompt injection | Suspicious patterns filtered; system prompt resists override attempts |
| Question length | Capped at 500 characters |

---

## Why Gemini?

This project needs a **free, vision-capable** model. [Google Gemini](https://aistudio.google.com/) provides a generous free tier with strong document/image understanding. The extraction and validation logic in `dia_core.py` is model-agnostic — swap the API client if you move to another provider later.

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `GEMINI_API_KEY not set` | Add key to `.streamlit/secrets.toml` locally or Streamlit Cloud Secrets |
| Analysis timeout | Try a smaller image; check API quota at AI Studio |
| `Could not find page: streamlit_app.py` | Run `streamlit run app.py` (not an old cached entry point) |
| Deploy fails on Cloud | Confirm `requirements.txt` exists at repo root and main file is `app.py` |
| Chat not available | Document must not be `Rejected` and must have extracted fields |

---

## Scaling notes

See [NOTE.md](./NOTE.md) for how this design would change at ~1000 documents/day.

---

## License

MIT — use freely for learning and portfolio projects.

---

## Contact

**GitHub:** [https://github.com/Krupa192](https://github.com/Krupa192)
