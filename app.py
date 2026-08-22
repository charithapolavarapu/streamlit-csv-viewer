import streamlit as st
import pandas as pd
import numpy as np

st.title("CSV Data Viewer")

st.sidebar.header("Upload CSV File")

uploaded_file = st.sidebar.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    # Read CSV using Pandas
    data = pd.read_csv(uploaded_file)

    st.subheader("CSV Data")
    st.dataframe(data)

    # NumPy example
    if "Age" in data.columns:
        ages = np.array(data["Age"])

        average_age = np.mean(ages)

        st.subheader("NumPy Example")
        st.write("Average Age:", average_age)

else:
    st.write("Please upload a CSV file using the sidebar.")