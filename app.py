Replace my full app.py with a Customer Data Cleaning App using Streamlit and pandas.

Make 2 pages in sidebar:
1. Dashboard
2. Upload & Clean Data

In Upload & Clean Data page:
- Add file uploader for CSV only
- Show original messy data first
- Then automatically clean it:
    * Remove extra spaces
    * Remove duplicate rows
    * Name and City to Title Case
    * Email to lowercase
    * Phone: remove dashes and spaces
    * Fill empty values with "Unknown"
    * Fix date column to YYYY-MM-DD format
- Show cleaned data after cleaning
- Show message "Data saaf ho gaya"
- Add download button to download cleaned_data.csv

Keep code simple, no error, use pandas and streamlit only.
