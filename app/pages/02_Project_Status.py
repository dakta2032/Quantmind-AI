import streamlit as st

st.title("Project Status")
st.warning("Paper trading only. Live execution is disabled.")
st.subheader("Implementation status")
rows = [
    ("01", "Market Context", "Planned"),
    ("02", "Chart & Price Action", "Planned"),
    ("03", "Liquidity & Microstructure", "Planned"),
    ("04", "Quantitative Analysis", "Planned"),
    ("05", "Fundamental Analysis", "Planned"),
    ("06", "Sentiment Analysis", "Planned"),
    ("07", "Market Regime", "Planned"),
    ("08", "Neural Forecasting", "Planned"),
    ("09", "Knowledge Base", "Planned"),
    ("10", "Expert Decision Learning", "Planned"),
    ("11", "Multi-Hypothesis Reasoning", "Planned"),
    ("12", "Trading Decision", "Planned"),
    ("13", "Trade Management", "Planned"),
    ("14", "Execution Guardian", "Planned"),
    ("15", "Audit & Continuous Learning", "Planned"),
]
st.table([{"No.": n, "Module": name, "Status": status} for n, name, status in rows])
st.caption("A module is not marked implemented until its code and tests are complete.")
