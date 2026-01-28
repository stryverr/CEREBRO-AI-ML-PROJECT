import os
from dotenv import load_dotenv
import streamlit as st

# Load .env variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Streamlit server config is via CLI, but you can set port in run command:
# streamlit run app.py --server.port 3000 --server.address 0.0.0.0

st.title("CEREBRO AI App")
st.write("Your GEMINI_API_KEY is loaded safely.")
st.write(GEMINI_API_KEY)