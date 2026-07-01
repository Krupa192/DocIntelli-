"""DocIntelli — shared UI theme and HTML helpers for Streamlit pages."""

import html
import json

import streamlit as st


def inject_docintelli_theme():
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

:root {
    --bg: #05050c;
    --bg-2: #0a0a14;
    --card: rgba(13, 13, 26, 0.92);
    --card-border: rgba(99, 102, 241, 0.18);
    --purple: #6366f1;
    --purple-2: #7c3aed;
    --purple-glow: rgba(99, 102, 241, 0.35);
    --green: #10b981;
    --amber: #f59e0b;
    --red: #ef4444;
    --text: #f8fafc;
    --muted: #94a3b8;
    --radius: 16px;
}

html, body, [class*="css"] { font-family: 'Inter', sans-serif !important; color: var(--text); }
.stApp {
    background:
        radial-gradient(ellipse 80% 50% at 50% -10%, rgba(99,102,241,0.22) 0%, transparent 55%),
        radial-gradient(ellipse 60% 40% at 100% 0%, rgba(124,58,237,0.12) 0%, transparent 50%),
        var(--bg) !important;
}
.block-container { padding: 1.5rem 2rem 3rem; max-width: 1320px; }
#MainMenu, footer { visibility: hidden; height: 0; }
[data-testid="stSidebarNav"] { display: none !important; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #080812 0%, #0d0d1a 100%) !important;
    border-right: 1px solid var(--card-border) !important;
    min-width: 260px !important;
}
[data-testid="stSidebar"] .block-container { padding-top: 1.5rem; }
[data-testid="stSidebar"] .stButton > button {
    background: transparent !important;
    border: 1px solid transparent !important;
    color: var(--muted) !important;
    text-align: left !important;
    justify-content: flex-start !important;
    padding: 11px 14px !important;
    font-weight: 500 !important;
    box-shadow: none !important;
    font-size: 0.9rem !important;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(99,102,241,0.12) !important;
    color: var(--text) !important;
    border-color: rgba(99,102,241,0.2) !important;
}
[data-testid="stSidebar"] .stButton > button[kind="primary"] {
    background: linear-gradient(135deg, rgba(79,70,229,0.45), rgba(124,58,237,0.35)) !important;
    color: var(--text) !important;
    border: 1px solid rgba(99,102,241,0.35) !important;
    border-left: 3px solid var(--purple) !important;
}
[data-testid="stSidebar"] .brand-link {
    display: block;
    text-decoration: none;
    color: inherit;
    margin-bottom: 16px;
    padding-bottom: 16px;
    border-bottom: 1px solid var(--card-border);
    cursor: pointer;
}
[data-testid="stSidebar"] .brand-link:hover .sidebar-brand {
    background: rgba(99,102,241,0.1);
    border-radius: 12px;
}
.brand-hit-area {
    display: none;
}
.sidebar-brand {
    display: flex; align-items: center; gap: 12px;
    padding: 8px 6px;
    transition: background 0.2s ease;
}
.sidebar-brand .logo {
    width: 40px; height: 40px; border-radius: 12px;
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    display: flex; align-items: center; justify-content: center;
    flex-shrink: 0;
    box-shadow: 0 8px 24px var(--purple-glow);
    overflow: hidden;
}
.sidebar-brand .logo svg { width: 32px; height: 32px; display: block; }
.sidebar-brand .name { font-weight: 700; font-size: 1.05rem; line-height: 1.25; color: var(--text); }
.sidebar-brand .sub { font-size: 0.72rem; color: var(--muted); line-height: 1.2; margin-top: 1px; }
.nav-item {
    display: flex; align-items: center; gap: 10px; padding: 11px 14px;
    border-radius: 12px; color: var(--muted); font-size: 0.9rem; margin-bottom: 4px;
    border-left: 3px solid transparent;
}
.nav-item.active {
    background: linear-gradient(135deg, rgba(79,70,229,0.45), rgba(124,58,237,0.35));
    color: var(--text); border: 1px solid rgba(99,102,241,0.35);
    border-left: 3px solid var(--purple);
}
.history-row {
    display: flex; align-items: center; gap: 12px; padding: 14px 16px;
    border-bottom: 1px solid rgba(255,255,255,0.05); font-size: 0.88rem;
}
.history-row:last-child { border-bottom: none; }
.history-meta { flex: 1; }
.history-title { font-weight: 600; color: var(--text); }
.history-sub { color: var(--muted); font-size: 0.8rem; margin-top: 2px; }
.fields-grid { margin: 8px 0 14px; }
.field-row {
    display: flex; justify-content: space-between; gap: 12px;
    padding: 8px 0; border-bottom: 1px solid rgba(255,255,255,0.05);
    font-size: 0.86rem;
}
.field-row:last-child { border-bottom: none; }
.field-label { color: var(--muted); flex: 1; }
.field-value { color: var(--text); font-weight: 500; text-align: right; max-width: 55%; word-break: break-word; }
.reasoning-box {
    margin-top: 12px; padding: 12px 14px; border-radius: 10px;
    background: rgba(99,102,241,0.08); border: 1px solid rgba(99,102,241,0.2);
    font-size: 0.84rem; color: #c7d2fe; line-height: 1.5;
}
.reasoning-box li { margin: 4px 0; }
.sidebar-shield {
    margin-top: 2rem; padding: 14px; border-radius: 12px;
    background: rgba(59,130,246,0.08); border: 1px solid rgba(59,130,246,0.2);
    font-size: 0.78rem; color: var(--muted); line-height: 1.45;
}
.sidebar-shield strong { color: #60a5fa; display: block; margin-bottom: 4px; }

/* Hero */
.hero-wrap {
    position: relative; padding: 28px 0 32px; margin-bottom: 8px;
}
.hero-wrap h1 {
    font-size: 2.35rem; font-weight: 700; margin: 0 0 8px;
    background: linear-gradient(135deg, #fff 0%, #c7d2fe 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero-wrap p { color: var(--muted); font-size: 1rem; max-width: 620px; margin: 0; line-height: 1.55; }
.hero-glow {
    position: absolute; top: -40px; right: 0; width: 280px; height: 140px;
    background: radial-gradient(circle, rgba(99,102,241,0.25) 0%, transparent 70%);
    pointer-events: none;
}

/* Cards */
.doc-card {
    background: var(--card); border: 1px solid var(--card-border);
    border-radius: var(--radius); padding: 20px 22px; margin-bottom: 16px;
    backdrop-filter: blur(12px); box-shadow: 0 4px 24px rgba(0,0,0,0.25);
}
.doc-card-title {
    font-size: 0.95rem; font-weight: 600; color: var(--text);
    margin-bottom: 14px; display: flex; align-items: center; gap: 8px;
}
.doc-card-title .ico { opacity: 0.7; }
.empty-state { text-align: center; padding: 48px 24px; }
.empty-icon { font-size: 2.5rem; margin-bottom: 12px; }
.empty-title { font-weight: 600; font-size: 1.1rem; color: var(--text); }
.empty-hint { color: var(--muted); margin-top: 8px; font-size: 0.9rem; }

/* Upload zone */
[data-testid="stFileUploader"] section[data-testid="stFileUploaderDropzone"] {
    background: rgba(99,102,241,0.06) !important;
    border: 2px dashed rgba(99,102,241,0.35) !important;
    border-radius: var(--radius) !important; min-height: 160px !important;
}
[data-testid="stFileUploader"] section:hover {
    border-color: var(--purple) !important; background: rgba(99,102,241,0.1) !important;
}
[data-testid="stFileUploader"] label p,
[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] span { color: var(--muted) !important; }

/* Buttons */
.stButton > button[kind="primary"], .stButton > button {
    border-radius: 12px !important; font-weight: 600 !important; font-family: 'Inter', sans-serif !important;
    transition: all 0.2s ease !important;
}
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    border: none !important; color: white !important;
    box-shadow: 0 8px 24px var(--purple-glow) !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-1px); box-shadow: 0 12px 32px var(--purple-glow) !important;
}
.stDownloadButton > button {
    background: rgba(99,102,241,0.12) !important; border: 1px solid var(--card-border) !important;
    color: var(--text) !important; border-radius: 10px !important;
}

/* Captions & labels */
[data-testid="stCaptionContainer"], .stCaption, label p, .stMarkdown p small {
    color: var(--muted) !important;
}

/* Metrics */
.metrics-row { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; margin: 20px 0; }
.metric-card {
    background: var(--card); border: 1px solid var(--card-border); border-radius: var(--radius);
    padding: 18px 20px; backdrop-filter: blur(8px);
}
.metric-card .label { font-size: 0.78rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.06em; }
.metric-card .value { font-size: 1.45rem; font-weight: 700; margin-top: 6px; color: var(--text); }
.metric-card .badge {
    display: inline-block; margin-top: 8px; padding: 4px 10px; border-radius: 20px;
    font-size: 0.72rem; font-weight: 600;
}
.badge-green { background: rgba(16,185,129,0.15); color: var(--green); }
.badge-amber { background: rgba(245,158,11,0.15); color: var(--amber); }
.badge-red { background: rgba(239,68,68,0.15); color: var(--red); }
.badge-purple { background: rgba(99,102,241,0.15); color: #a5b4fc; }

/* File preview */
.preview-frame {
    background: #1e1e2e; border-radius: 12px; overflow: hidden;
    border: 1px solid var(--card-border); min-height: 140px;
    display: flex; align-items: center; justify-content: center; position: relative;
}
.preview-frame img { width: 100%; max-height: 220px; object-fit: contain; }
.preview-placeholder { color: var(--muted); text-align: center; padding: 24px; }
.preview-label { font-size: 0.75rem; color: var(--muted); margin-bottom: 6px; font-weight: 500; }
.status-pill {
    display: inline-flex; align-items: center; gap: 6px; padding: 5px 12px;
    border-radius: 20px; font-size: 0.75rem; font-weight: 600;
    background: rgba(16,185,129,0.15); color: var(--green);
}
.file-meta { font-size: 0.82rem; color: var(--muted); line-height: 1.7; margin-top: 10px; }
.file-meta strong { color: var(--text); }

/* Validation checklist */
.check-row {
    display: flex; align-items: center; gap: 10px; padding: 10px 0;
    border-bottom: 1px solid rgba(255,255,255,0.05); font-size: 0.88rem;
}
.check-row:last-child { border-bottom: none; }
.check-label { flex: 1; color: var(--text); }
.check-ok { color: var(--green); font-weight: 600; }
.check-warn { color: var(--amber); font-weight: 600; }
.check-fail { color: var(--red); font-weight: 600; }
.check-pill {
    padding: 3px 10px; border-radius: 20px; font-size: 0.72rem; font-weight: 600;
    margin-left: auto;
}
.check-pill.valid { background: rgba(16,185,129,0.15); color: var(--green); }
.check-pill.missing { background: rgba(245,158,11,0.15); color: var(--amber); }
.check-pill.present { background: rgba(99,102,241,0.12); color: #a5b4fc; }
.alert-box {
    margin-top: 14px; padding: 12px 14px; border-radius: 10px;
    background: rgba(245,158,11,0.08); border: 1px solid rgba(245,158,11,0.3);
    font-size: 0.85rem; color: #fcd34d;
}

/* JSON panel */
[data-testid="stJson"] {
    background: #0f0f1a !important; border: 1px solid var(--card-border) !important;
    border-radius: 12px !important; font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.82rem !important;
}
.json-panel {
    background: #0f0f1a; border: 1px solid var(--card-border); border-radius: 12px;
    padding: 14px 16px; font-family: 'JetBrains Mono', monospace; font-size: 0.82rem;
    line-height: 1.55; overflow-x: auto; max-height: 420px; overflow-y: auto;
}
.json-key { color: #c084fc; }
.json-str { color: #34d399; }
.json-num { color: #60a5fa; }
.json-bool { color: #f472b6; }
.json-null { color: #64748b; }

/* Chat */
[data-testid="stChatMessage"] {
    background: transparent !important; border: none !important; padding: 6px 0 !important;
}
[data-testid="stChatMessage"][data-testid*="user"] [data-testid="stMarkdownContainer"],
.stChatMessage[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
    background: transparent !important;
}
[data-testid="stChatMessage"] [data-testid="stChatMessageContent"] {
    border-radius: 14px !important; padding: 10px 14px !important;
}
/* User bubble — purple right-aligned feel */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) [data-testid="stChatMessageContent"] {
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    color: white !important; border: none !important;
}
/* Assistant bubble — dark gray */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) [data-testid="stChatMessageContent"] {
    background: rgba(30, 30, 46, 0.95) !important;
    border: 1px solid var(--card-border) !important; color: var(--text) !important;
}
[data-testid="stChatInput"] textarea {
    background: rgba(13,13,26,0.95) !important; border: 1px solid var(--card-border) !important;
    border-radius: 14px !important; color: var(--text) !important;
}
[data-testid="stChatInput"] textarea::placeholder { color: #64748b !important; opacity: 1 !important; }
.chat-panel {
    display: flex; flex-direction: column; min-height: 280px;
    border: 1px solid var(--card-border); border-radius: var(--radius);
    background: rgba(8,8,18,0.6); padding: 16px;
}
.chat-card { min-height: 400px; }
.chat-hint { font-size: 0.85rem; color: var(--muted); text-align: center; padding: 40px 12px; }
.chat-hint strong { color: var(--text); }

/* Stamp / verdict */
.verdict-stamp {
    text-align: center; padding: 16px; margin: 12px 0;
    font-size: 1.35rem; font-weight: 700; letter-spacing: 0.04em;
    border-radius: 12px; border: 2px solid;
}
.verdict-Approved { color: var(--green); border-color: rgba(16,185,129,0.4); background: rgba(16,185,129,0.08); }
.verdict-NeedsReview { color: var(--amber); border-color: rgba(245,158,11,0.4); background: rgba(245,158,11,0.08); }
.verdict-Rejected { color: var(--red); border-color: rgba(239,68,68,0.4); background: rgba(239,68,68,0.08); }

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 12px !important; border: 1px solid var(--card-border) !important;
}
hr { border-color: var(--card-border) !important; margin: 1.5rem 0 !important; }

@media (max-width: 900px) {
    .metrics-row { grid-template-columns: 1fr; }
}
</style>
"""


MAIN_PAGE = "app.py"
HOME_PAGES = ("app.py", "streamlit_app.py")

NAV_ITEMS = [
    ("dashboard", "📊", "Dashboard", MAIN_PAGE, None),
    ("upload", "📤", "Upload Document", MAIN_PAGE, {"view": "upload"}),
    ("analysis", "🔍", "Analysis", MAIN_PAGE, {"view": "analysis"}),
    ("chat", "💬", "Chat Assistant", "pages/2_Document_Chat.py", None),
    ("history", "📜", "History", "pages/3_History.py", None),
    ("settings", "⚙️", "Settings", "pages/4_Settings.py", None),
]


def _switch_nav(page, query_params=None):
    """Navigate to a page relative to the Streamlit entry script."""
    targets = [page]
    if page in HOME_PAGES:
        targets = list(HOME_PAGES)

    last_error = None
    for target in targets:
        try:
            if query_params:
                st.switch_page(target, query_params=query_params)
            else:
                st.switch_page(target)
            return
        except Exception as e:
            last_error = e
            continue

    if last_error:
        raise last_error


DOCINTELLI_LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" fill="none" width="32" height="32">
  <path d="M10 7h8l3 3v13a1.5 1.5 0 0 1-1.5 1.5H10A1.5 1.5 0 0 1 8.5 23V8.5A1.5 1.5 0 0 1 10 7z" stroke="#fff" stroke-width="1.4" stroke-linejoin="round"/>
  <path d="M18 7v3h3" stroke="#fff" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="11" y1="13" x2="19" y2="13" stroke="#C7D2FE" stroke-width="1" stroke-linecap="round" opacity="0.7"/>
  <line x1="11" y1="16" x2="16" y2="16" stroke="#C7D2FE" stroke-width="1" stroke-linecap="round" opacity="0.5"/>
  <circle cx="13" cy="19.5" r="1.1" fill="#E0E7FF"/>
  <circle cx="16.5" cy="21" r="1.1" fill="#E0E7FF"/>
  <circle cx="13" cy="22.5" r="1.1" fill="#E0E7FF"/>
  <line x1="13" y1="19.5" x2="16.5" y2="21" stroke="#A5B4FC" stroke-width="0.9"/>
  <line x1="16.5" y1="21" x2="13" y2="22.5" stroke="#A5B4FC" stroke-width="0.9"/>
  <line x1="13" y1="19.5" x2="13" y2="22.5" stroke="#A5B4FC" stroke-width="0.9"/>
</svg>"""


def render_sidebar_brand():
    return f"""
<a class="brand-link" href="/" target="_self">
  <div class="sidebar-brand">
    <div class="logo">{DOCINTELLI_LOGO_SVG}</div>
    <div>
      <div class="name">DocIntelli</div>
      <div class="sub">AI Agent</div>
    </div>
  </div>
</a>
"""


def render_working_sidebar(active_page="dashboard"):
    """Fully clickable sidebar — brand logo home + every nav item."""
    st.markdown(render_sidebar_brand(), unsafe_allow_html=True)

    for key, icon, label, page, params in NAV_ITEMS:
        is_active = key == active_page
        if st.button(
            f"{icon}  {label}",
            use_container_width=True,
            key=f"nav_{key}_{active_page}",
            type="primary" if is_active else "secondary",
        ):
            _switch_nav(page, params)

    record = st.session_state.get("record")
    if record and active_page == "dashboard":
        st.divider()
        if st.button("🔄 Start New Analysis", use_container_width=True, key=f"sb_reset_{active_page}"):
            st.session_state.record = None
            st.session_state.chat_history = []
            st.session_state.case_id = None
            st.rerun()

    st.markdown(
        '<div class="sidebar-shield"><strong>🛡️ Secure. Private. Intelligent.</strong>'
        "Documents are analyzed in-session. Q&A uses extracted JSON only.</div>",
        unsafe_allow_html=True,
    )


def render_hero():
    return """
<div class="hero-wrap">
  <div class="hero-glow"></div>
  <h1>AI Document Intelligence Agent</h1>
  <p>Upload a document and let AI extract, validate, and provide insights.</p>
</div>
"""


def _esc(s):
    if s is None:
        return "—"
    if isinstance(s, (dict, list)):
        return html.escape(json.dumps(s, ensure_ascii=False)[:200])
    return html.escape(str(s))


def safe_filename(name):
    return "".join(c if c.isalnum() or c in "._- " else "_" for c in str(name))[:80]


def chat_allowed(record) -> bool:
    """Chat uses stored JSON only — allowed when extraction produced usable fields."""
    from dia_core import is_missing_value

    if not record:
        return False
    if record.get("status") == "Rejected":
        return False
    fields = record.get("extracted_fields") or {}
    return any(not is_missing_value(v) for v in fields.values())


def render_metrics(record):
    from dia_core import is_missing_value

    doc_type = record.get("doc_type", "unknown")
    fields = record.get("extracted_fields") or {}
    classification = record.get("classification") or {}
    conf = classification.get("confidence")
    show_conf = st.session_state.get("settings", {}).get("show_confidence", True)
    conf_pct = f"{int(float(conf) * 100)}% Confidence" if conf is not None and show_conf else "—"
    status = record.get("status", "—")
    flags = record.get("flags") or []
    issue_count = len(flags)

    if doc_type == "invoice":
        highlight = fields.get("total_amount")
        highlight_label = "Total Amount"
        highlight_fmt = f"₹ {_esc(highlight)}" if highlight else "—"
    elif doc_type == "id_card":
        highlight = fields.get("id_number")
        highlight_label = "ID Number"
        highlight_fmt = _esc(highlight)
    elif doc_type == "certificate":
        highlight = fields.get("student_name") or fields.get("recipient_name")
        highlight_label = "Student"
        highlight_fmt = _esc(highlight)
    else:
        highlight_label = "Key Field"
        highlight_fmt = "—"

    status_color = {"Approved": "#10b981", "Needs Review": "#f59e0b", "Rejected": "#ef4444"}.get(status, "#a5b4fc")
    status_cls = {"Approved": "badge-green", "Needs Review": "badge-amber", "Rejected": "badge-red"}.get(status, "badge-purple")
    doc_display = doc_type.replace("_", " ").title()
    issue_text = f"{issue_count} issue{'s' if issue_count != 1 else ''} found" if issue_count else "All checks passed"

    return f"""
<div class="metrics-row">
  <div class="metric-card">
    <div class="label">Document Type</div>
    <div class="value">{_esc(doc_display)}</div>
    <span class="badge badge-green">{_esc(conf_pct)}</span>
  </div>
  <div class="metric-card">
    <div class="label">Overall Status</div>
    <div class="value" style="color:{status_color}">{_esc(status)}</div>
    <span class="badge {status_cls}">{_esc(issue_text)}</span>
  </div>
  <div class="metric-card">
    <div class="label">{_esc(highlight_label)}</div>
    <div class="value" style="font-size:1.2rem">{highlight_fmt}</div>
  </div>
</div>
"""


def render_extracted_fields_list(record, schemas):
    from dia_core import is_missing_value

    fields = record.get("extracted_fields") or {}
    doc_type = record.get("doc_type")
    schema = schemas.get(doc_type, {})
    all_fields = schema.get("fields") or list(fields.keys())

    rows = ""
    for field in all_fields:
        val = fields.get(field)
        label = field.replace("_", " ").title()
        if is_missing_value(val):
            display = '<span style="color:#f59e0b">—</span>'
        elif field == "line_items" and isinstance(val, list):
            display = _esc(f"{len(val)} item(s)")
        else:
            display = _esc(val)
        rows += (
            f'<div class="field-row"><span class="field-label">{_esc(label)}</span>'
            f'<span class="field-value">{display}</span></div>'
        )
    return f'<div class="fields-grid">{rows}</div>'


def render_decision_reasoning(record):
    from dia_core import build_decision_reasoning

    reasons = record.get("reasoning") or build_decision_reasoning(record)
    if not reasons:
        return ""
    items = "".join(f"<li>{_esc(r)}</li>" for r in reasons)
    return f'<div class="reasoning-box"><strong>Decision reasoning</strong><ul>{items}</ul></div>'


def render_validation_checklist(record, schemas):
    doc_type = record.get("doc_type")
    fields = record.get("extracted_fields") or {}
    flags = record.get("flags") or []
    schema = schemas.get(doc_type, {})
    required = schema.get("required", [])
    all_fields = schema.get("fields", [])

    rows = ""

    for field in all_fields:
        val = fields.get(field)
        missing = val is None or (isinstance(val, str) and not val.strip())
        label = field.replace("_", " ").title()
        if field in required:
            if missing:
                rows += (
                    f'<div class="check-row"><span class="check-warn">⚠</span>'
                    f'<span class="check-label">{_esc(label)}</span>'
                    f'<span class="check-pill missing">Missing</span></div>'
                )
            else:
                rows += (
                    f'<div class="check-row"><span class="check-ok">✓</span>'
                    f'<span class="check-label">{_esc(label)}</span>'
                    f'<span class="check-pill valid">Valid</span></div>'
                )
        elif not missing:
            rows += (
                f'<div class="check-row"><span class="check-ok">✓</span>'
                f'<span class="check-label">{_esc(label)}</span>'
                f'<span class="check-pill present">Present</span></div>'
            )

    alert = ""
    if flags:
        issues = "<br>".join(_esc(f) for f in flags)
        alert = f'<div class="alert-box"><strong>{len(flags)} issue(s) detected</strong><br>{issues}</div>'

    status_class = record.get("status", "").replace(" ", "")
    stamp = f'<div class="verdict-stamp verdict-{status_class}">{_esc(record.get("status"))}</div>'
    reasoning = render_decision_reasoning(record)

    return f"{rows}{alert}{reasoning}{stamp}"


def preview_image_html(file_bytes: bytes) -> str:
    """Small compressed preview — avoids freezing the browser on large uploads."""
    from dia_core import _compress_image_bytes

    try:
        compressed, mime = _compress_image_bytes(file_bytes)
        import base64
        b64 = base64.b64encode(compressed).decode()
        return f'<div class="preview-frame"><img src="data:{mime};base64,{b64}"/></div>'
    except Exception:
        return '<div class="preview-frame"><div class="preview-placeholder">📄 Preview unavailable</div></div>'


def render_file_info(filename, doc_type=None, processed=False):
    status = (
        '<span class="status-pill">● Processed</span>'
        if processed
        else '<span class="status-pill" style="background:rgba(99,102,241,0.15);color:#a5b4fc">● Ready to analyze</span>'
    )
    dtype = f'<br><strong>Type:</strong> {_esc(doc_type.replace("_", " ").title())}' if doc_type else ""
    return f"""
<div class="doc-card">
  <div class="doc-card-title"><span class="ico">📎</span> File Details</div>
  {status}
  <div class="file-meta">
    <strong>File:</strong> {_esc(filename)}{dtype}
  </div>
</div>
"""


def render_results_section(record, schemas, chat_key="dashboard"):
    """Three-column analysis panel: fields + JSON, validation, inline chat."""
    import json
    from dia_core import answer_question

    st.markdown(render_metrics(record), unsafe_allow_html=True)

    col_json, col_val, col_chat = st.columns(3)

    with col_json:
        st.markdown(
            '<div class="doc-card"><div class="doc-card-title"><span class="ico">📋</span> Extracted Information</div>',
            unsafe_allow_html=True,
        )
        st.markdown(render_extracted_fields_list(record, schemas), unsafe_allow_html=True)
        with st.expander("View raw JSON", expanded=False):
            st.json({
                "classification": record["classification"],
                "extracted_fields": record["extracted_fields"],
            })
        st.download_button(
            "⬇ Download JSON",
            data=json.dumps(record, indent=2),
            file_name=f"{safe_filename(record['filename'])}_result.json",
            mime="application/json",
            use_container_width=True,
            key=f"btn_download_json_{chat_key}",
        )
        st.markdown("</div>", unsafe_allow_html=True)

    with col_val:
        st.markdown(
            '<div class="doc-card"><div class="doc-card-title"><span class="ico">✓</span> Validation & Checks</div>',
            unsafe_allow_html=True,
        )
        st.markdown(render_validation_checklist(record, schemas), unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_chat:
        st.markdown(
            '<div class="doc-card chat-card"><div class="doc-card-title"><span class="ico">💬</span> Chat Assistant</div>',
            unsafe_allow_html=True,
        )
        if chat_allowed(record):
            st.caption("Answers use extracted JSON only — the document image is never re-sent.")
            for role, msg in st.session_state.chat_history:
                with st.chat_message(role):
                    st.write(msg)
            question = st.chat_input(
                "Ask anything about this document...",
                key=f"chat_input_{chat_key}",
            )
            if question:
                with st.chat_message("assistant"):
                    try:
                        answer = answer_question(record, question, st.session_state.chat_history)
                        st.write(answer)
                    except Exception:
                        from dia_core import _chat_api_error_message
                        answer = _chat_api_error_message()
                        st.write(answer)
                st.session_state.chat_history.append(("user", question))
                st.session_state.chat_history.append(("assistant", answer or ""))
                st.rerun()
            if st.button("Open full-screen chat", use_container_width=True, key=f"btn_open_chat_{chat_key}"):
                _switch_nav("pages/2_Document_Chat.py")
        else:
            st.markdown(
                f'<div class="chat-panel"><div class="chat-hint">Chat is available after successful extraction.<br>'
                f'Current status: <strong>{record["status"]}</strong></div></div>',
                unsafe_allow_html=True,
            )
        st.markdown("</div>", unsafe_allow_html=True)
