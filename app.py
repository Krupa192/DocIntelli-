"""
DocIntelli — main entry point.

Run with:
    streamlit run app.py
"""

import os

import streamlit as st

from dia_core import (
    GEMINI_API_KEY,
    analyze_document,
    build_decision_reasoning,
    decide_status,
    file_to_gemini_part,
    init_gemini,
    init_session_state,
    save_to_history,
    validate_and_score,
    validate_upload,
)
from dia_ui import (
    inject_docintelli_theme,
    preview_image_html,
    render_file_info,
    render_hero,
    render_results_section,
    render_working_sidebar,
)

st.set_page_config(
    page_title="DocIntelli — AI Document Agent",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

init_gemini()
init_session_state()

view = st.query_params.get("view", "")
active_page = {"upload": "upload", "analysis": "analysis"}.get(view, "dashboard")

with st.sidebar:
    render_working_sidebar(active_page=active_page)

st.markdown(inject_docintelli_theme(), unsafe_allow_html=True)

if active_page == "upload":
    st.markdown(
        '<div class="hero-wrap"><h1 style="font-size:1.85rem">📤 Upload Document</h1>'
        "<p>Choose a file to analyze — invoices, ID cards, or certificates.</p></div>",
        unsafe_allow_html=True,
    )
elif active_page == "analysis":
    st.markdown(
        '<div class="hero-wrap"><h1 style="font-size:1.85rem">🔍 Analysis</h1>'
        "<p>Review extracted fields, validation checks, and chat with your document.</p></div>",
        unsafe_allow_html=True,
    )
else:
    st.markdown(render_hero(), unsafe_allow_html=True)

if not GEMINI_API_KEY:
    st.warning("Add `GEMINI_API_KEY` to `.streamlit/secrets.toml` to enable analysis.")

if st.session_state.get("analyze_error"):
    st.error(st.session_state.analyze_error)

record = st.session_state.record
show_upload = active_page in ("dashboard", "upload")
show_results = active_page in ("dashboard", "analysis")

# ── Upload section ──────────────────────────────────────────────────────────
if show_upload:
    up_col, info_col = st.columns([1.4, 1])

    with up_col:
        st.markdown(
            '<div class="doc-card"><div class="doc-card-title"><span class="ico">📤</span> Upload Document</div>',
            unsafe_allow_html=True,
        )
        uploaded_file = st.file_uploader(
            "Drag & drop or browse — PDF, PNG, JPG, JPEG (max 10 MB)",
            type=["pdf", "png", "jpg", "jpeg"],
            label_visibility="collapsed",
            key="upload_front",
        )
        uploaded_back = st.file_uploader(
            "Back side (optional — ID cards)",
            type=["pdf", "png", "jpg", "jpeg"],
            key="upload_back",
        )
        st.markdown("</div>", unsafe_allow_html=True)

    if uploaded_file and record:
        current_name = uploaded_file.name + (f" + {uploaded_back.name}" if uploaded_back else "")
        if record.get("filename") != current_name:
            st.session_state.record = None
            st.session_state.chat_history = []
            st.session_state.analyze_error = None
            record = None

    with info_col:
        if uploaded_file:
            display_name = uploaded_file.name + (f" + {uploaded_back.name}" if uploaded_back else "")
            st.markdown(
                render_file_info(
                    display_name,
                    record.get("doc_type") if record else None,
                    processed=record is not None,
                ),
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<div class="doc-card"><div class="doc-card-title"><span class="ico">📎</span> File Details</div>'
                '<p class="empty-hint">No file uploaded yet. Choose a document to begin analysis.</p></div>',
                unsafe_allow_html=True,
            )

    has_upload = uploaded_file is not None

    if has_upload:
        prev_col, action_col = st.columns([1.5, 1])
        with prev_col:
            preview_cols = st.columns(2 if uploaded_back else 1)
            files_to_preview = [("Front", uploaded_file)]
            if uploaded_back:
                files_to_preview.append(("Back", uploaded_back))
            for i, (label, f) in enumerate(files_to_preview):
                with preview_cols[i if uploaded_back else 0]:
                    st.markdown(f'<div class="preview-label">{label}</div>', unsafe_allow_html=True)
                    if f.type == "application/pdf":
                        st.markdown(
                            f'<div class="preview-frame"><div class="preview-placeholder">'
                            f'📄 {f.name}<br><small>PDF — first page used for analysis</small></div></div>',
                            unsafe_allow_html=True,
                        )
                    else:
                        st.markdown(preview_image_html(f.getvalue()), unsafe_allow_html=True)

        with action_col:
            st.markdown("<br>", unsafe_allow_html=True)
            analyze_disabled = not GEMINI_API_KEY
            if st.button(
                "🚀 Analyze Document",
                type="primary",
                use_container_width=True,
                disabled=analyze_disabled,
                key="btn_analyze",
            ):
                st.session_state.analyze_error = None
                st.session_state.case_id = os.urandom(4).hex()
                multi_side = uploaded_back is not None
                try:
                    with st.spinner("Analyzing document — usually 10–30 seconds..."):
                        front_bytes, front_mime = validate_upload(uploaded_file, "Front file")
                        back_bytes, back_mime = (None, None)
                        if uploaded_back:
                            back_bytes, back_mime = validate_upload(uploaded_back, "Back file")

                        image_parts = []
                        part, _ = file_to_gemini_part(front_bytes, front_mime, skip_image_verify=True)
                        image_parts.append(part)
                        if back_bytes:
                            part, _ = file_to_gemini_part(back_bytes, back_mime, skip_image_verify=True)
                            image_parts.append(part)

                        result = analyze_document(image_parts, multi_side=multi_side)
                        classification = result["classification"]
                        doc_type = classification.get("doc_type", "unknown")
                        fields = result["extracted_fields"] if classification.get("is_readable", True) else {}
                        flags, critical = validate_and_score(doc_type, fields, classification)
                        status = decide_status(flags, critical)

                    filename = uploaded_file.name
                    if uploaded_back:
                        filename = f"{uploaded_file.name} + {uploaded_back.name}"

                    record_data = {
                        "filename": filename,
                        "case_id": st.session_state.case_id,
                        "classification": classification,
                        "doc_type": doc_type,
                        "extracted_fields": fields,
                        "flags": flags,
                        "status": status,
                        "sides_analyzed": ["front", "back"] if multi_side else ["single"],
                    }
                    record_data["reasoning"] = build_decision_reasoning(record_data)
                    st.session_state.record = record_data
                    st.session_state.chat_history = []
                    if st.session_state.settings.get("auto_save_history", True):
                        save_to_history(st.session_state.record)
                    st.success(f"Analysis complete — **{status}** ({doc_type.replace('_', ' ')})")
                    st.rerun()
                except ValueError as e:
                    st.session_state.analyze_error = str(e)
                    st.warning(str(e))
                except Exception as e:
                    st.session_state.analyze_error = str(e)
                    st.error(f"Analysis failed: {e}")
            if analyze_disabled:
                st.caption("Set API key in secrets.toml to enable analysis.")
    elif active_page == "upload":
        st.markdown(
            '<div class="doc-card empty-state">'
            '<div class="empty-icon">📤</div>'
            '<div class="empty-title">Select a document above</div>'
            '<div class="empty-hint">PDF, PNG, JPG supported</div></div>',
            unsafe_allow_html=True,
        )
    elif active_page == "dashboard" and not record:
        st.markdown(
            '<div class="doc-card empty-state">'
            '<div class="empty-icon">📄</div>'
            '<div class="empty-title">Upload a document to get started</div>'
            '<div class="empty-hint">Supports invoices, ID cards, and certificates</div></div>',
            unsafe_allow_html=True,
        )

record = st.session_state.record

# ── Results dashboard ───────────────────────────────────────────────────────
if show_results and record:
    from dia_core import SCHEMAS
    render_results_section(record, SCHEMAS, chat_key=active_page)
elif active_page == "analysis" and not record:
    st.markdown(
        '<div class="doc-card empty-state">'
        '<div class="empty-icon">🔍</div>'
        '<div class="empty-title">No analysis yet</div>'
        '<div class="empty-hint">Upload a document and click Analyze, or open one from History.</div></div>',
        unsafe_allow_html=True,
    )
    if st.button("📤 Go to Upload", type="primary", key="analysis_go_upload"):
        st.query_params["view"] = "upload"
        st.rerun()
