import streamlit as st
import pandas as pd

st.set_page_config(page_title="Messy Dalo Saaf Pao", layout="wide")
st.title("Messy Dalo, Saaf Pao ✨")

st.write("Step 1: Messy File Dalo | Step 2: Saaf Data Paao | Step 3: Chart Apni Marzi Se Banao")

file = st.file_uploader("Messy CSV Yahan Dalo", type=["csv"])

if file is not None:
    df = pd.read_csv(file)
    df.columns = [str(c).lower().strip() for c in df.columns]

    # --- Cleaning ---
    clean_df = df.copy()
    clean_df = clean_df.drop_duplicates()
    for col in clean_df.columns:
        if clean_df[col].dtype == object:
            clean_df[col] = clean_df[col].astype(str).str.strip()
    if "name" in clean_df.columns:
        clean_df["name"] = clean_df["name"].str.title()
    if "city" in clean_df.columns:
        clean_df["city"] = clean_df["city"].str.title()
    if "email" in clean_df.columns:
        clean_df["email"] = clean_df["email"].str.lower()
    if "phone" in clean_df.columns:
        clean_df["phone"] = clean_df["phone"].astype(str).str.replace("-", "", regex=False).str.replace(" ", "", regex=False)
    if "amount" in clean_df.columns:
        clean_df["amount"] = pd.to_numeric(clean_df["amount"], errors="coerce").fillna(0)
    clean_df = clean_df.replace("nan", "Unknown").fillna("Unknown")

    # --- 1. Messy or Saaf Ek Saath ---
    st.subheader("Messy vs Saaf - Ek Saath")
    left, right = st.columns(2)
    with left:
        st.markdown("### 😡 Messy Data")
        st.dataframe(df, use_container_width=True)
    with right:
        st.markdown("### ✨ Saaf Data")
        st.dataframe(clean_df, use_container_width=True)

    st.success(f"Ho gaya! {len(df)-len(clean_df)} gande rows delete ho gaye.")
    st.download_button("Saaf Data Download Karo", data=clean_df.to_csv(index=False), file_name="cleaned_data.csv", mime="text/csv")

    st.divider()

    # --- 2. Chart Apni Marzi Se ---
    st.subheader("📊 Chart - Apni Marzi Se Select Karo")
    c1, c2 = st.columns(2)
    with c1:
        col_name = st.selectbox("1. Kis Column Ka Chart?", clean_df.columns)
    with c2:
        chart_type = st.selectbox("2. Konsa Chart?", ["Bar Chart", "Line Chart", "Area Chart"])

    chart_data = clean_df[col_name].value_counts()

    if chart_type == "Bar Chart":
        st.bar_chart(chart_data)
    elif chart_type == "Line Chart":
        st.line_chart(chart_data)
    else:
        st.area_chart(chart_data)

else:
    st.info("Pehle upar se Messy CSV upload karo, phir Saaf Data + Chart khud aa jayega.")
