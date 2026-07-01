"""Document chat — full-page DocIntelli chat experience."""

import streamlit as st

from dia_core import GEMINI_API_KEY, SCHEMAS, answer_question, init_gemini, init_session_state, warmup_chat_model
from dia_ui import MAIN_PAGE, _switch_nav, chat_allowed, inject_docintelli_theme, render_metrics, render_validation_checklist, render_working_sidebar

st.set_page_config(page_title="DocIntelli Chat", page_icon="💬", layout="wide", initial_sidebar_state="expanded")

init_gemini()
init_session_state()
warmup_chat_model()

with st.sidebar:
    render_working_sidebar(active_page="chat")

st.markdown(inject_docintelli_theme(), unsafe_allow_html=True)

st.markdown("""
<div class="hero-wrap" style="padding-bottom:16px">
  <h1 style="font-size:1.85rem">💬 Chat Assistant</h1>
  <p>Ask questions about your document. Answers come only from extracted JSON — the image is never re-sent.</p>
</div>
""", unsafe_allow_html=True)

record = st.session_state.get("record")

if not record:
    st.warning("No analyzed document found. Go to **Dashboard**, upload a file, and click **Analyze Document**.")
    if st.button("📄 Go Home", type="primary", key="chat_no_record_dash"):
        _switch_nav(MAIN_PAGE)
    st.stop()

if not chat_allowed(record):
    st.error(f"Chat is not available for this document. Status: **{record.get('status')}**")
    st.info("Upload a readable document with extracted fields, or open a different item from History.")
    if st.button("📄 Go Home", type="primary", key="chat_not_allowed_dash"):
        _switch_nav(MAIN_PAGE)
    st.stop()

st.markdown(render_metrics(record), unsafe_allow_html=True)

chat_col, side_col = st.columns([1.6, 1])

with chat_col:
    st.markdown('<div class="doc-card"><div class="doc-card-title"><span class="ico">💬</span> Conversation</div>', unsafe_allow_html=True)
    for role, msg in st.session_state.chat_history:
        with st.chat_message(role):
            st.write(msg)
    question = st.chat_input("e.g. What is the ID number? What's the total amount?", key="chat_input_full")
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
    st.markdown("</div>", unsafe_allow_html=True)

with side_col:
    st.markdown('<div class="doc-card-title"><span class="ico">✓</span> Document Summary</div>', unsafe_allow_html=True)
    st.markdown(render_validation_checklist(record, SCHEMAS), unsafe_allow_html=True)
    with st.expander("Raw extracted JSON", expanded=False):
        st.json(record["extracted_fields"])

if st.button("🗑 Clear chat history", use_container_width=True, key="btn_clear_chat"):
    st.session_state.chat_history = []
    st.rerun()

if not GEMINI_API_KEY:
    st.warning("GEMINI_API_KEY not set — chat answers will fail.")
