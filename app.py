"""Run: streamlit run app.py"""
from datetime import date

import streamlit as st

from agent import retain_feedback, retain_fix, synthesize
from config import ensure_bank
from data import DEMO_NEW_COMPLAINT

st.set_page_config(page_title="Feedback Memory Agent", layout="wide")
ensure_bank()

st.title("Feedback Memory Agent")
st.caption(
    "Connects feedback across channels and time, remembers which fixes shipped, and "
    "tells you when a fixed problem comes back."
)

BADGES = {
    "NEW_ISSUE": ("NEW ISSUE", "#1f6feb"),
    "RECURRING": ("RECURRING PATTERN", "#d97706"),
    "REGRESSION": ("REGRESSION: the fix did not hold", "#dc2626"),
}

with st.sidebar:
    use_memory = st.toggle("Hindsight memory ON", value=True)
    st.caption("Turn OFF to show the same feedback judged with no history.")
    st.divider()
    channel = st.selectbox(
        "Channel", ["support_ticket", "app_review", "sales_call_notes", "social_mention"]
    )
    product_area = st.text_input("Product area", value="reporting")
    sentiment = st.selectbox("Sentiment", ["frustrated", "negative", "mixed", "positive"])
    customer = st.text_input("Customer (optional)", value="")
    feedback_date = st.date_input("Feedback date", value=date.today())
    if st.button("Paste demo complaint"):
        st.session_state["feedback_box"] = DEMO_NEW_COMPLAINT

if "last" not in st.session_state:
    st.session_state.last = None

text = st.text_area("New customer feedback", height=130, key="feedback_box")

if st.button("Analyze", type="primary") and text.strip():
    try:
        with st.spinner("Recalling history..."):
            out = synthesize(text, feedback_date, use_memory=use_memory)
        st.session_state.last = {"text": text, "memory_on": use_memory, **out}
    except Exception as e:  # Hindsight or Groq unreachable: show a message, don't crash
        st.error(f"Could not analyze this feedback: {e}")

last = st.session_state.last
if last:
    res = last["result"]
    label, color = BADGES.get(res.get("verdict"), ("RESULT", "#6b7280"))
    left, right = st.columns([3, 2])

    with left:
        st.markdown(
            f"<div style='background:{color};color:white;padding:10px 16px;"
            f"border-radius:8px;font-weight:700;font-size:1.1rem'>{label}"
            f"{'' if last['memory_on'] else '  (memory OFF)'}</div>",
            unsafe_allow_html=True,
        )
        m1, m2, m3 = st.columns(3)
        m1.metric("Related past items", res.get("occurrences", 0))
        m2.metric("Channels", len(res.get("channels") or []))
        m3.metric("First seen", res.get("first_seen") or "n/a")
        st.markdown(res.get("summary", ""))
        if res.get("action"):
            st.markdown(f"**Recommended action:** {res['action']}")
        if res.get("cited_ids"):
            st.caption("Memories used: " + ", ".join(res["cited_ids"]))

        st.divider()
        if st.button("Retain this feedback"):
            try:
                retain_feedback(
                    last["text"], channel, product_area, sentiment,
                    feedback_date, customer or None,
                )
                st.success("Retained in Hindsight.")
            except Exception as e:
                st.error(f"Could not retain feedback: {e}")

        with st.expander("Log an engineering fix that shipped"):
            fix_text = st.text_input("What shipped?", key="fix_text")
            fix_date = st.date_input("Ship date", value=date.today(), key="fix_date")
            if st.button("Retain fix") and fix_text:
                try:
                    retain_fix(fix_text, product_area, fix_date)
                    st.success("Fix retained. Future complaints will be checked against it.")
                except Exception as e:
                    st.error(f"Could not retain fix: {e}")

    with right:
        st.subheader("Recalled from Hindsight")
        if not last["memory_on"]:
            st.info("Memory is off for this run.")
        elif not last["memories"]:
            st.warning("Nothing related recalled.")
        for m in last["memories"]:
            st.markdown(f"**{m['type']}**  \n{m['text']}")
            st.divider()
