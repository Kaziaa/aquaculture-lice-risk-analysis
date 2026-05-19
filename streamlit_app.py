
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Norwegian Aquaculture Lice Risk Dashboard")

df = pd.read_csv("data/processed/final_lice_risk_dataset.csv")
df["date"] = pd.to_datetime(df["date"])

st.header("Dataset Overview")
st.write("Rows:", df.shape[0])
st.write("Sites:", df["site_id"].nunique())

st.header("Outbreak Probability by Alert Level")
alert_summary = df.groupby("combined_alert")["is_outbreak"].agg(["count", "mean"])
st.dataframe(alert_summary)

st.bar_chart(alert_summary["mean"])

st.header("Weekly Lice and Sea Temperature Trend")
weekly = df.groupby("date").agg({
    "adult_female_lice": "mean",
    "sea_temperature": "mean"
}).reset_index()

st.line_chart(
    weekly.set_index("date")[["adult_female_lice", "sea_temperature"]]
)

st.header("Key Conclusion")
st.write(
    "High-risk observations show much higher outbreak probability than low-risk observations. "
    "This suggests that combining sea temperature risk and current lice level can support early-warning monitoring."
)
