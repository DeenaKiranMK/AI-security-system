from flask import Flask

app = Flask(__name__)
import streamlit as st
import pandas as pd
from src.predict import predict_sample

st.set_page_config(page_title="AI Security Incident Detection", layout="wide")

st.title("🔐 AI-Powered Network Security Incident Detection System")

st.write("Upload a preprocessed CSV file (same structure as training data).")

uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    try:
        data = pd.read_csv(uploaded_file)

        st.subheader("Uploaded Data Preview")
        st.dataframe(data.head())

        if st.button("Run Detection"):

            with st.spinner("Running detection... Please wait."):

                results = []

                for i in range(len(data)):
                    sample = data.iloc[i].values.reshape(1, -1)
                    prediction = predict_sample(sample)
                    results.append(prediction)

                results_df = pd.DataFrame(results)

            st.subheader("Detection Results")
            st.dataframe(results_df)

            st.success("Analysis Completed Successfully!")

    except Exception as e:
        st.error(f"Error occurred: {e}")