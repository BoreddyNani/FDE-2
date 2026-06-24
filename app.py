import streamlit as st
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta
st.set_page_config(page_title="Military Supply Chain Monitor", layout="wide", page_icon="🚨")
@st.cache_data
def load_data():
    df = pd.read_csv('data.csv', parse_dates=['Last Maintenance', 'Next Maintenance'])

    return df

df = load_data()
with st.sidebar:
    st.header("Filters")
    all_statuses = df['Status'].unique()
    all_bases = df['Base'].unique()
    all_type = df['Type'].unique()
    bases = st.multiselect("Base", all_bases, default=all_bases)
    statuses = st.multiselect("Status", all_statuses, default=all_statuses)
    anomaly_only = st.checkbox("Show anomalies only")
    type=st.multiselect("Type", all_type, default=all_type)

filtered = df[df["Base"].isin(all_bases) & df["Status"].isin(all_statuses) & df["Type"].isin(all_type)]
if anomaly_only:
    filtered = filtered[filtered["Anomaly"]] 

st.title("Defense Supply Chain Monitor")
st.caption(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} UTC")
c1, c2, c3 = st.columns(3)
c1.metric("Total Units", len(filtered))
c2.metric("Critical", len(filtered[filtered["Status"] == "Critical"]),
          delta=f"-{len(df[df['Status']=='Critical']) - len(filtered[filtered['Status']=='Critical'])} filtered")
c3.metric("Anomalies Flagged", filtered["Anomaly"].sum())

# --- Panel 1: Status by Base ---
st.subheader("Equipment Status by Base")
status_counts = filtered.groupby(["Base","Status"]).size().reset_index(name="Count")
fig = px.bar(status_counts, x="Base", y="Count", color="Status",
             color_discrete_map={"Operational":"#1D9E75","Maintenance":"#E8A840","Critical":"#E05C5C"},
             barmode="group")
st.plotly_chart(fig, use_container_width=True)

# --- Panel 2: Maintenance Schedule ---
st.subheader("Maintenance Schedule")
today = datetime.now().date()
maint_df = filtered.sort_values("Next Maintenance").copy()
maint_df["Days Until"] = (pd.to_datetime(maint_df["Next Maintenance"]).dt.date
                          .apply(lambda d: (d - today).days))
st.dataframe(maint_df[["unitId","Type","Base","Status","Next Maintenance","Days Until"]],
             use_container_width=True)

# --- Panel 3: Anomalies ---
st.subheader("Anomaly Flags")
anom = filtered[filtered["Anomaly"]]
if anom.empty:
    st.success("No anomalies in current filter set.")
else:
    st.dataframe(anom[["unitId","Type","Base","Status","Last Maintenance"]],
                 use_container_width=True)