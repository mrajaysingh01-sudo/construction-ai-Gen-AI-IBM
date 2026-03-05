import streamlit as st
import pandas as pd
import math

from utils.calculator import calculate_plan
from utils.ai_suggestions import generate_ai_suggestion

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Construction Planner",
    layout="wide"
)

st.title("🏗️ AI Construction Planning System")
st.caption("Hackathon Project | Second Year Level")

# ---------------- INPUT SECTION ----------------
st.header("📌 Enter Project Details")

col1, col2, col3 = st.columns(3)

with col1:
    area = st.number_input("Built-up Area (sq yards)", min_value=100.0, step=50.0)

with col2:
    floors = st.number_input("Number of Floors", min_value=1, step=1)

with col3:
    days = st.number_input("Project Timeline (Days)", min_value=30, step=10)

# ---------------- GENERATE PLAN ----------------
if st.button("🚀 Generate Construction Plan"):

    # Calculate construction plan using your utility function
    result = calculate_plan(area, floors)

    st.success("✅ Plan Generated Successfully!")

    # -------- WORKERS --------
    st.subheader("👷 Worker Requirement")
    st.write(f"Masons: {result['masons']}")
    st.write(f"Helpers: {result['helpers']}")
    st.write(f"Carpenters: {result['carpenters']}")
    st.write(f"Steel Workers: {result['steel_workers']}")

    # -------- MATERIALS --------
    st.subheader("🧱 Material Estimation")
    st.write(f"Cement Bags: {result['cement']}")
    st.write(f"Steel (Tons): {result['steel']}")
    st.write(f"Sand (Tons): {result['sand']}")

    # -------- COST --------
    st.subheader("💰 Cost Estimation")
    st.write(f"Labour Cost: ₹{result['labour_cost']}")
    st.write(f"Material Cost: ₹{result['material_cost']}")
    st.write(f"Total Cost: ₹{result['total_cost']}")

    # -------- GRAPH --------
    st.subheader("📊 Workforce Distribution")
    chart_data = pd.DataFrame({
        "Workers": ["Masons", "Helpers", "Carpenters", "Steel Workers"],
        "Count": [
            result["masons"],
            result["helpers"],
            result["carpenters"],
            result["steel_workers"]
        ]
    })
    st.bar_chart(chart_data.set_index("Workers"))

    # -------- WEEKLY SCHEDULE --------
    st.subheader("📅 Weekly Schedule")
    weeks = math.ceil(days / 7)
    for week in range(1, weeks + 1):
        st.write(f"Week {week}: Construction Activities Ongoing")

    # -------- AI SUGGESTION --------
    st.subheader("🤖 AI Suggestion")
    suggestion = generate_ai_suggestion(area, floors)
    st.info(suggestion)