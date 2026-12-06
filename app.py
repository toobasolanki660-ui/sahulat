import streamlit as st
import pandas as pd

st.set_page_config(page_title="Customer Data Cleaner", layout="wide")
st.title("Customer Data Cleaner")

page = st.sidebar.radio("Menu", ["Dashboard", "Upload & Clean Data"])

if page == "Dashboard":
    st.header("Dashboard")
    st.write("Total Bookings - Sample")
    data = pd.DataFrame({
        "City": ["Karachi", "Lahore", "Islamabad", "Karachi", "Lahore"],
        "Bookings": [10, 15, 7, 12, 9]
    })
    st.bar_chart(data, x="City", y="Bookings")
    st.line_chart(data["Bookings"])

else:
    st.header("Messy Data Daalo, Saaf + Chart Paao")
    file = st.file_uploader("CSV file upload karo", type=["csv"])

    if file is not None:
        df = pd.read_csv(file)
        # Column naam saaf karo
        df.columns = [str(c).lower().strip() for c in df.columns]

        st.subheader("1. Ganda Data")
        st.dataframe(df, use_container_width=True)
        st.write("Total Rows:", len(df))

        # ---- Cleaning ----
        df = df.drop_duplicates()
        for col in df.columns:
            if df[col].dtype == object:
                df[col] = df[col].astype(str).str.strip()

        if "name" in df.columns:
            df["name"] = df["name"].str.title()
        if "city" in df.columns:
            df["city"] = df["city"].str.title()
        if "email" in df.columns:
            df["email"] = df["email"].str.lower()
        if "phone" in df.columns:
            df["phone"] = df["phone"].astype(str).str.replace("-", "", regex=False).str.replace(" ", "", regex=False)
        if "amount" in df.columns:
            df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)

        df = df.replace("nan", "Unknown").fillna("Unknown")

        st.subheader("2. Saaf Data")
        st.dataframe(df, use_container_width=True)
        st.success("Ho gaya! Data saaf ho gaya.")
        st.write("Saaf Rows:", len(df))

        # ---- Chart - Saaf Data Ke Saath ----
        st.subheader("3. Chart - Saaf Data Ka")

        if "city" in df.columns:
            st.write("City Wise Customers")
            st.bar_chart(df["city"].value_counts())
        elif len(df.columns) > 0:
            st.write("Pehle Column Ka Chart")
            st.bar_chart(df[df.columns[0]].value_counts())

        if "amount" in df.columns:
            st.write("Amount Chart")
            st.bar_chart(df["amount"])

        st.download_button(
            "Saaf Data Download Karo",
            data=df.to_csv(index=False),
            file_name="cleaned_data.csv",
            mime="text/csv"
        )
    else:
        st.info("Pehle upar se CSV file upload karo, phir yahan Saaf Data + Chart aayega.")
