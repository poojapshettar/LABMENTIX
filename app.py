import os
import streamlit as st
import pandas as pd

st.set_page_config(layout="wide", page_title="Strava Fitness Dashboard")

st.title("Strava Fitness — Interactive Dashboard (Template)")

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
OUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")
if not os.path.exists(OUT_DIR):
    os.makedirs(OUT_DIR, exist_ok=True)

st.sidebar.header("Data")
csv_files = [f for f in os.listdir(DATA_DIR) if f.lower().endswith('.csv')]
if not csv_files:
    st.warning("No CSV files found in data/. Add your CSVs and refresh.")
else:
    sel = st.sidebar.selectbox("Choose file to view", csv_files)
    df = pd.read_csv(os.path.join(DATA_DIR, sel), low_memory=False)
    st.write(f"**{sel}** — shape: {df.shape}")
    if st.checkbox("Show raw data"):
        st.dataframe(df.head(200))
    st.markdown("### Column types")
    dtypes = pd.DataFrame({"column": df.columns, "dtype": [str(df[c].dtype) for c in df.columns]})
    st.table(dtypes)
    numeric = df.select_dtypes(include='number')
    if not numeric.empty:
        st.markdown("### Basic numeric summary")
        st.write(numeric.describe())
        col = st.selectbox("Pick a numeric column for histogram", list(numeric.columns))
        st.write("Histogram")
        st.bar_chart(numeric[col].dropna().value_counts().head(50))

st.sidebar.markdown("---")
st.sidebar.header("Model")
if os.path.exists(os.path.join(OUT_DIR, "clusters.csv")):
    clusters = pd.read_csv(os.path.join(OUT_DIR, "clusters.csv"))
    st.sidebar.write("Found clusters.csv from modeling script.")
    if st.sidebar.checkbox("Show clusters table"):
        st.dataframe(clusters.head(200))