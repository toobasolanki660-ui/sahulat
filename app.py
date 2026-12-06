import streamlit as st
import pandas as pd

st.title("Customer Data Cleaner")

page = st.sidebar.radio("Menu", ["Dashboard", "Upload & Clean Data"])

if page == "Dashboard":
    st.write("Yahan tumhara Dashboard aayega")

else:
    st.header("Messy Data Yahan Daalo, Saaf Paao")
    file = st.file_uploader("CSV file upload karo", type=["csv"])
    
    if file:
        df = pd.read_csv(file)
        st.subheader("Pehle - Ganda Data")
        st.dataframe(df)
        
        df = df.drop_duplicates()
        for col in df.columns:
            if df[col].dtype == object:
                df[col] = df[col].astype(str).str.strip()
        
        if 'name' in df.columns:
            df['name'] = df['name'].str.title()
        if 'city' in df.columns:
            df['city'] = df['city'].str.title()
        if 'email' in df.columns:
            df['email'] = df['email'].str.lower()
        if 'phone' in df.columns:
            df['phone'] = df['phone'].astype(str).str.replace("-", "").str.replace(" ", "")
        
        df = df.fillna("Unknown")
        
        st.subheader("Baad me - Saaf Data")
        st.dataframe(df)
        st.success("Ho gaya! Data saaf ho gaya.")
        st.download_button("Saaf Data Download Karo", df.to_csv(index=False), "cleaned_data.csv")
