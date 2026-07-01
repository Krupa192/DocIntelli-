"""Document history — previously analyzed documents."""

import streamlit as st

from dia_core import init_gemini, init_session_state, load_history_record
from dia_ui import MAIN_PAGE, _switch_nav, chat_allowed, inject_docintelli_theme, render_working_sidebar

st.set_page_config(page_title="DocIntelli History", page_icon="📜", layout="wide", initial_sidebar_state="expanded")

init_gemini()
init_session_state()

with st.sidebar:
    render_working_sidebar(active_page="history")

st.markdown(inject_docintelli_theme(), unsafe_allow_html=True)

st.markdown(
    '<div class="hero-wrap" style="padding-bottom:16px">'
    "<h1 style=\"font-size:1.85rem\">📜 History</h1>"
    "<p>All documents you have analyzed in this session.</p></div>",
    unsafe_allow_html=True,
)

history = st.session_state.get("history") or []

if not history:
    st.markdown(
        '<div class="doc-card empty-state">'
        '<div class="empty-icon">📜</div>'
        '<div class="empty-title">No history yet</div>'
        '<div class="empty-hint">Analyze a document on the Dashboard or Upload page — it will appear here.</div></div>',
        unsafe_allow_html=True,
    )
    if st.button("📤 Upload Document", type="primary", key="history_go_upload"):
        _switch_nav(MAIN_PAGE, {"view": "upload"})
    st.stop()

st.markdown(
    f'<div class="doc-card"><div class="doc-card-title"><span class="ico">📜</span> '
    f'{len(history)} document{"s" if len(history) != 1 else ""} analyzed</div>',
    unsafe_allow_html=True,
)

for entry in history:
    case_id = entry.get("case_id", "")
    filename = entry.get("filename", "Unknown")
    doc_type = (entry.get("doc_type") or "unknown").replace("_", " ").title()
    status = entry.get("status", "—")
    analyzed_at = entry.get("analyzed_at", "—")
    status_color = {"Approved": "#10b981", "Needs Review": "#f59e0b", "Rejected": "#ef4444"}.get(status, "#a5b4fc")

    col_info, col_open, col_chat = st.columns([4, 1, 1])
    with col_info:
        st.markdown(
            f'<div class="history-row">'
            f'<div class="history-meta">'
            f'<div class="history-title">📄 {filename}</div>'
            f'<div class="history-sub">{doc_type} · <span style="color:{status_color}">{status}</span> · {analyzed_at}</div>'
            f"</div></div>",
            unsafe_allow_html=True,
        )
    with col_open:
        if st.button("Open", use_container_width=True, key=f"hist_open_{case_id}"):
            load_history_record(case_id)
            _switch_nav(MAIN_PAGE, {"view": "analysis"})
    with col_chat:
        if chat_allowed(entry):
            if st.button("Chat", use_container_width=True, key=f"hist_chat_{case_id}"):
                load_history_record(case_id)
                _switch_nav("pages/2_Document_Chat.py")

st.markdown("</div>", unsafe_allow_html=True)
