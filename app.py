import streamlit as st
import pandas as pd

st.set_page_config(page_title="Upload Messy, Get Clean", layout="wide")
st.title("Upload Messy, Get Clean ✨")

st.write("Step 1: Upload Messy File | Step 2: Get Clean Data | Step 3: Create Chart of Your Choice")

# Agar file nahi hai to Sample Data se kaam chalao
use_sample = st.button("No File? Click Here - Use Sample Data")

file = st.file_uploader("Upload Messy CSV Here", type=["csv"])

df = None
if use_sample:
    df = pd.DataFrame({
        "name": ["  ali  ", "SARA", "ali", "  Ahmed "],
        "city": ["karachi", "LAHORE", "karachi", "islamabad"],
        "email": ["ALI@Gmail.com", "sara@gmail.com", "ALI@Gmail.com", "ahmed@gmail.com"],
        "method": ["Cash", "Card", "Cash", "Card"],
        "amount_pkr": [500, 1200, 500, 800]
    })
    st.info("Sample Data Loaded - Ab neeche Messy vs Clean dekho")
elif file is not None:
    df = pd.read_csv(file)

if df is not None:
    df.columns = [str(c).lower().strip() for c in df.columns]

    # Cleaning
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
    if "amount_pkr" in clean_df.columns:
        clean_df["amount_pkr"] = pd.to_numeric(clean_df["amount_pkr"], errors="coerce").fillna(0)
    clean_df = clean_df.replace("nan", "Unknown").fillna("Unknown")

    # Messy vs Clean
    st.subheader("Messy vs Clean - Side by Side")
    left, right = st.columns(2)
    with left:
        st.markdown("### 😡 Messy Data")
        st.dataframe(df, use_container_width=True)
    with right:
        st.markdown("### ✨ Clean Data")
        st.dataframe(clean_df, use_container_width=True)

    st.success(f"Done! {len(df)-len(clean_df)} duplicate rows removed.")
    st.download_button("Download Clean Data", data=clean_df.to_csv(index=False), file_name="cleaned_data.csv", mime="text/csv")

    st.divider()

    # Chart
    st.subheader("📊 Chart - Select Your Own")
    c1, c2 = st.columns(2)
    with c1:
        col_name = st.selectbox("1. Select Column for Chart", clean_df.columns)
    with c2:
        chart_type = st.selectbox("2. Select Chart Type", ["Bar Chart", "Line Chart", "Area Chart"])

    if pd.api.types.is_numeric_dtype(clean_df[col_name]):
        chart_data = clean_df[col_name].head(50)
    else:
        chart_data = clean_df[col_name].value_counts().head(20)

    if chart_type == "Bar Chart":
        st.bar_chart(chart_data)
    elif chart_type == "Line Chart":
        st.line_chart(chart_data)
    else:
        st.area_chart(chart_data)
else:
    st.info("Please upload a CSV file OR click 'Use Sample Data' button above.")
