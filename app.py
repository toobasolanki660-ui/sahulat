import streamlit as st
import pandas as pd

st.set_page_config(page_title="Customer Data Cleaner", layout="wide")
st.title("✨ Customer Data Cleaner")

page = st.sidebar.radio("Menu", ["Dashboard", "Upload & Clean Data"])

if page == "Dashboard":
    st.header("Dashboard")
    data = pd.DataFrame({
        "City": ["Karachi", "Lahore", "Islamabad", "Karachi", "Lahore"],
        "Bookings": [10, 15, 7, 12, 9]
    })
    chart_type = st.selectbox("Chart Type Chuno", ["Bar Chart", "Line Chart", "Area Chart"])
    if chart_type == "Bar Chart":
        st.bar_chart(data, x="City", y="Bookings")
    elif chart_type == "Line Chart":
        st.line_chart(data, x="City", y="Bookings")
    else:
        st.area_chart(data, x="City", y="Bookings")

else:
    st.header("Messy Data Daalo, Saaf + Chart Paao")
    file = st.file_uploader("CSV file upload karo", type=["csv"])

    if file is not None:
        df = pd.read_csv(file)
        df.columns = [str(c).lower().strip() for c in df.columns]
        original_len = len(df)

        # ---- Cleaning ----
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

        # ---- 3 Boxes Upar ----
        c1, c2, c3 = st.columns(3)
        c1.metric("Ganda Data Rows", original_len)
        c2.metric("Saaf Data Rows", len(clean_df))
        c3.metric("Delete Hue Rows", original_len - len(clean_df))

        # ---- Ganda or Saaf Data Alag Alag ----
        tab1, tab2, tab3 = st.tabs(["😡 Ganda Data", "✨ Saaf Data", "📊 Chart"])

        with tab1:
            st.subheader("Ganda Data - Pehle Wala")
            st.dataframe(df, use_container_width=True)

        with tab2:
            st.subheader("Saaf Data - Baad Wala")
            st.dataframe(clean_df, use_container_width=True)
            st.success("Ho gaya! Data saaf ho gaya.")
            st.download_button("Saaf Data Download Karo", data=clean_df.to_csv(index=False), file_name="cleaned_data.csv", mime="text/csv")

        with tab3:
            st.subheader("Chart - Apni Marzi Se Banao")
            col_to_chart = st.selectbox("Kis Column Ka Chart Chahiye?", clean_df.columns)
            chart_type = st.selectbox("Chart Type Chuno", ["Bar Chart", "Line Chart", "Area Chart"])

            chart_data = clean_df[col_to_chart].value_counts()

            if chart_type == "Bar Chart":
                st.bar_chart(chart_data)
            elif chart_type == "Line Chart":
                st.line_chart(chart_data)
            else:
                st.area_chart(chart_data)

            if "amount" in clean_df.columns:
                st.write("Amount Ka Chart")
                st.bar_chart(clean_df["amount"])
    else:
        st.info("Pehle upar se CSV file upload karo.")
