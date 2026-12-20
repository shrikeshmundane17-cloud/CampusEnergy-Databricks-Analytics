import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

st.set_page_config(page_title="CampusEnergy Analytics", page_icon="⚡", layout="wide")

st.title("⚡ CampusEnergy Analytics Dashboard")
st.markdown("**Build Without Boundaries** | Powered by **Databricks (PySpark + Delta Lake Medallion Architecture)**")

@st.cache_data
def load_data():
    np.random.seed(42)
    buildings = ["CSE_Block", "Library", "Hostel_A", "Auditorium", "Canteen"]
    start_date = datetime(2026, 11, 1)
    rows = []
    for day in range(30):
        date = start_date + timedelta(days=day)
        is_weekend = date.weekday() >= 5
        for b in buildings:
            base_kwh = {"CSE_Block": 420, "Library": 260, "Hostel_A": 580, "Auditorium": 310, "Canteen": 220}[b]
            factor = 0.65 if is_weekend and b not in ["Hostel_A"] else 1.0
            temp = round(np.random.uniform(24, 34), 1)
            kwh = round(base_kwh * factor + (temp - 25) * 12 + np.random.normal(0, 25), 2)
            if (day in [7, 19] and b == "CSE_Block") or (day == 14 and b == "Auditorium"):
                kwh = round(kwh * 1.9, 2)
            rows.append({
                "date": date.strftime("%Y-%m-%d"),
                "building": b,
                "day_type": "Weekend" if is_weekend else "Weekday",
                "temperature_c": temp,
                "energy_kwh": max(50.0, kwh)
            })
    df = pd.DataFrame(rows)
    
    # Silver Layer logic (Z-score Anomaly Detection)
    stats = df.groupby("building")["energy_kwh"].agg(["mean", "std"]).reset_index()
    stats.columns = ["building", "avg_kwh", "std_kwh"]
    df = df.merge(stats, on="building")
    df["z_score"] = ((df["energy_kwh"] - df["avg_kwh"]) / df["std_kwh"]).round(2)
    df["status"] = np.where(df["z_score"] > 1.8, "High Waste / Anomaly", "Normal")
    df["est_cost_inr"] = (df["energy_kwh"] * 8.5).round(2)
    return df

df = load_data()

# Sidebar Filter
st.sidebar.header("Filter Data")
selected_buildings = st.sidebar.multiselect(
    "Select Buildings:",
    options=df["building"].unique(),
    default=df["building"].unique()
)
filtered_df = df[df["building"].isin(selected_buildings)]

# Gold Layer Summary KPIs
total_kwh = filtered_df["energy_kwh"].sum()
total_cost = filtered_df["est_cost_inr"].sum()
anomalies_df = filtered_df[filtered_df["status"] == "High Waste / Anomaly"]

col1, col2, col3 = st.columns(3)
col1.metric("Total Energy Consumed", f"{total_kwh:,.2f} kWh")
col2.metric("Estimated Electricity Cost", f"₹{total_cost:,.2f}")
col3.metric("High Waste / Anomaly Days", f"{len(anomalies_df)}")

st.divider()

# Gold Layer Chart
st.subheader("Building-wise Total Energy Usage (kWh)")
gold_df = (
    filtered_df.groupby("building")
    .agg(
        total_energy_kwh=("energy_kwh", "sum"),
        avg_daily_kwh=("energy_kwh", "mean"),
        total_cost_inr=("est_cost_inr", "sum"),
        anomaly_days=("status", lambda x: (x == "High Waste / Anomaly").sum())
    )
    .round(2)
    .sort_values(by="total_energy_kwh", ascending=False)
)
st.bar_chart(gold_df["total_energy_kwh"])

st.subheader("🚨 Detected Anomalies (Silver Layer)")
st.dataframe(anomalies_df[["date", "building", "day_type", "energy_kwh", "avg_kwh", "z_score", "est_cost_inr", "status"]], use_container_width=True)

st.subheader("📋 Gold Summary Table")
st.dataframe(gold_df, use_container_width=True)
