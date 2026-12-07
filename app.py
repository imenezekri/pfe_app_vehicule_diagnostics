import streamlit as st
import pandas as pd

# Page configuration
st.set_page_config(
    page_title="CSV Viewer",
    layout="wide"
)

# Title
st.title("CSV Viewer")
st.write("Upload a CSV file to display its contents.")

# Upload CSV
uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"]
)

# Read and display
if uploaded_file is not None:

    try:
        df = pd.read_csv(uploaded_file)

        st.success("File uploaded successfully!")

        # Dataset information
        col1, col2 = st.columns(2)

        col1.metric("Number of Rows", df.shape[0])
        col2.metric("Number of Columns", df.shape[1])

        # Display dataset
        st.subheader("Dataset")
        st.dataframe(df, use_container_width=True)

    except Exception as e:
        st.error(f"Error reading CSV file: {e}")

else:
    st.info("Please upload a CSV file.")