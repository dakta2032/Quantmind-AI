import streamlit as st
from app.services.health import get_system_health

st.title("System Health")
st.warning("Paper trading only. Live execution is disabled.")
health = get_system_health()
st.json(health)
st.write("This page reports the initial application and SQLite status.")
