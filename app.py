import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"

st.title("🏭 MES Dashboard")
st.markdown("### Simple MES Monitoring Dashboard")
st.caption("Track production, downtime and OEE in real-time")
# ===============================
# GET DATA
# ===============================
machines = requests.get(f"{API_URL}/machines/").json()
oee = requests.get(f"{API_URL}/oee/").json()

#
production_data = requests.get(f"{API_URL}/production/").json() if True else []

df = pd.DataFrame(production_data)

# ===============================
# SHOW MACHINES
# ===============================
st.header("Machines")
st.write(machines)

# ===============================
# OEE METRICS
# ===============================
st.header("OEE Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Availability", f"{oee.get('Availability', 0):.2f}")
col2.metric("Performance", f"{oee.get('Performance', 0):.2f}")
col3.metric("Quality", f"{oee.get('Quality', 0):.2f}")
col4.metric("OEE", f"{oee.get('OEE', 0):.2f}")

# ===============================
# CHARTS
# ===============================
if not df.empty:

    st.header("📊 Production Chart")
    prod_df = df[["good_count", "reject_count"]]
    st.bar_chart(prod_df)

    st.header("⏱ Runtime vs Downtime")
    time_df = df[["runtime", "downtime"]]
    st.line_chart(time_df)

    st.header("🎯 OEE Breakdown")
    oee_df = pd.DataFrame({
        "Metric": ["Availability", "Performance", "Quality"],
        "Value": [
            oee.get("Availability", 0),
            oee.get("Performance", 0),
            oee.get("Quality", 0)
        ]
    })
    st.bar_chart(oee_df.set_index("Metric"))

else:
    st.warning("No production data yet. Add some from API!")

# ===============================
# ADD DATA FORM
# ===============================
st.header("Simulate Data")

if st.button("Generate Sample Data"):
    import random

    for _ in range(5):
        requests.post(f"{API_URL}/production/", json={
            "machine_id": 1,
            "good_count": random.randint(50, 150),
            "reject_count": random.randint(0, 20),
            "runtime": random.uniform(40, 80),
            "downtime": random.uniform(5, 30)
        })

    st.success("Sample data generated! Refresh 🔄")
