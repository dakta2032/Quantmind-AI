
from pathlib import Path
import sys

import streamlit as st

# Ensure the repository root is available for Python package imports.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROJECT_ROOT_STR = str(PROJECT_ROOT)

if PROJECT_ROOT_STR not in sys.path:
    sys.path.insert(0, PROJECT_ROOT_STR)

from app.services.health import get_system_health


st.set_page_config(
    page_title="QUANTMIND AI",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("QUANTMIND AI")
st.caption("Institutional Trading Research & Decision Copilot")

st.warning("PAPER TRADING ONLY — LIVE EXECUTION IS DISABLED.")

st.sidebar.title("QUANTMIND")
st.sidebar.caption("Foundation V1.0")
st.sidebar.info("Build status: Foundation scaffold")

health = get_system_health()

c1, c2, c3 = st.columns(3)

c1.metric("Application", health["application"])
c2.metric("Database", health["database"])
c3.metric("Execution", "Disabled")

st.subheader("System overview")

st.write(
    "This is the initial application shell. Market analysis, forecasting, "
    "backtesting and trade-decision engines will be added in later stages."
)

left, right = st.columns(2)

with left:
    st.markdown("### Development modules")
    st.markdown(
        "- Market data ingestion\n"
        "- Market context and price action\n"
        "- Liquidity and quantitative analysis\n"
        "- Research and backtesting"
    )

with right:
    st.markdown("### Safety controls")
    st.markdown(
        "- No broker order execution\n"
        "- No live trading credentials\n"
        "- No fabricated market prices or signals\n"
        "- All future decisions must be auditable"
    )

st.caption(
    "Foundation scaffold only. No live market data or trading signals "
    "are currently generated."
)
