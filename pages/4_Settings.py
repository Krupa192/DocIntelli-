"""App settings — user preferences."""

import streamlit as st

from dia_core import clear_history, init_gemini, init_session_state
from dia_ui import inject_docintelli_theme, render_working_sidebar

st.set_page_config(page_title="DocIntelli Settings", page_icon="⚙️", layout="wide", initial_sidebar_state="expanded")

init_gemini()
init_session_state()

with st.sidebar:
    render_working_sidebar(active_page="settings")

st.markdown(inject_docintelli_theme(), unsafe_allow_html=True)

st.markdown(
    '<div class="hero-wrap" style="padding-bottom:16px">'
    "<h1 style=\"font-size:1.85rem\">⚙️ Settings</h1>"
    "<p>Manage your app preferences.</p></div>",
    unsafe_allow_html=True,
)

st.markdown('<div class="doc-card">', unsafe_allow_html=True)
st.markdown('<div class="doc-card-title"><span class="ico">🎛️</span> Preferences</div>', unsafe_allow_html=True)

auto_save = st.toggle(
    "Save analyzed documents to History",
    value=st.session_state.settings.get("auto_save_history", True),
    key="setting_auto_history",
)
st.session_state.settings["auto_save_history"] = auto_save

show_conf = st.toggle(
    "Show confidence scores on Dashboard",
    value=st.session_state.settings.get("show_confidence", True),
    key="setting_show_conf",
)
st.session_state.settings["show_confidence"] = show_conf
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="doc-card">', unsafe_allow_html=True)
st.markdown('<div class="doc-card-title"><span class="ico">🗂️</span> Session Data</div>', unsafe_allow_html=True)

history_count = len(st.session_state.get("history") or [])
st.caption(f"History entries: **{history_count}**")
has_record = st.session_state.get("record") is not None
st.caption(f"Active document: **{'Yes' if has_record else 'None'}**")

col1, col2 = st.columns(2)
with col1:
    if st.button("🗑 Clear History", use_container_width=True, key="settings_clear_history"):
        clear_history()
        st.rerun()
with col2:
    if st.button("🔄 Clear Active Document", use_container_width=True, key="settings_clear_record"):
        st.session_state.record = None
        st.session_state.chat_history = []
        st.session_state.case_id = None
        st.rerun()
st.markdown("</div>", unsafe_allow_html=True)

st.markdown('<div class="doc-card">', unsafe_allow_html=True)
st.markdown('<div class="doc-card-title"><span class="ico">ℹ️</span> About</div>', unsafe_allow_html=True)
st.markdown(
    "**DocIntelli** classifies invoices, ID cards, and certificates, extracts structured fields, "
    "validates them, and lets you chat with the extracted JSON."
)
st.caption("Tap the **DocIntelli** logo at the top of the sidebar to return home from any page.")
st.markdown("</div>", unsafe_allow_html=True)
