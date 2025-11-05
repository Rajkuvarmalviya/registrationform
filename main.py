import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.title("📝 REGISTRATION FORM")

# Input fields
name = st.text_input("Enter your name")
fname = st.text_input("Enter your father's name")
contact_number = st.text_input("Enter your contact number")
email = st.text_input("Enter your email ID")
address = st.text_input("Enter your address")
year = st.selectbox("Select your year:", (1, 2, 3, 4))
semester = st.selectbox("Select your semester:", (1, 2, 3, 4, 5, 6, 7, 8))
branch = st.selectbox("Select your branch:", ('CS', 'IT', 'EC', 'ME', 'CE'))

# Submit button
if st.button("Submit"):
    # Basic validation
    if not name or not fname or not contact_number or not email or not address:
        st.error("Please fill in all the required fields.")
    else:
        st.success("✅ Registration Successful!")
        st.markdown(f"""
        ### 📋 Submitted Information:
        - **Name:** {name}  
        - **Father's Name:** {fname}  
        - **Contact Number:** {contact_number}  
        - **Email ID:** {email}  
        - **Address:** {address}  
        - **Year:** {year}  
        - **Semester:** {semester}  
        - **Branch:** {branch}
        """)

    

# Prepare data
data = {
    "Name": [name],
    "Father's Name": [fname],
    "Contact Number": [contact_number],
    "Email ID": [email],
    "Address": [address],
    "Year": [year],
    "Semester": [semester],
    "Branch": [branch],
    "Timestamp": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")]
}

df = pd.DataFrame(data)

# Save to Excel
file_path = "registration_data.xlsx"

try:
    if os.path.exists(file_path):
        existing_df = pd.read_excel(file_path)
        updated_df = pd.concat([existing_df, df], ignore_index=True)
    else:
        updated_df = df

    updated_df.to_excel(file_path, index=False)
    st.info("📁 Data saved to Excel file: registration_data.xlsx")
    st.write(df)  # Optional: show what was saved
except Exception as e:
    st.error(f"❌ Error saving to Excel: {e}")
