st.title("Sahulat Dashboard")
st.write("Apna sara data yahan dekhen")
import streamlit as st
import pandas as pd

st.set_page_config(page_title="sahulat  Dashboard", layout="wide")

st.title("💇‍♀️ - Sahulat Dashboard")
st.write("Apne  sara data yahan dekhen")

# Files load karo
try:
    bookings = pd.read_csv("bookings_clean.csv")
    customers = pd.read_csv("customers_clean.csv")
    payments = pd.read_csv("payments_clean.csv")

    # Upar wale 3 boxes
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Bookings", len(bookings))
    col2.metric("Total Customers", len(customers))
    col3.metric("Total Income", payments['amount'].sum())

    st.divider()

    # Data dikhao
    st.subheader("📅 Bookings Data")
    st.dataframe(bookings)

    st.subheader("👩 Customers Data")
    st.dataframe(customers)

    st.subheader("💰 Payments Data")
    st.dataframe(payments)

except Exception as e:
    st.error("File nahi mili. Pehle clean wali files upload karo.")
    st.write(e)
