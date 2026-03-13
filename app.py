import os
import asyncio
import base64
import streamlit as st
import pdfplumber
from dotenv import load_dotenv
from transformers import pipeline

try:
    asyncio.get_running_loop()
except RuntimeError:
    asyncio.set_event_loop(asyncio.new_event_loop())

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")

@st.cache_resource
def load_summarizer():
    return pipeline(
        "summarization",
        model="facebook/bart-large-cnn",
        token=HF_TOKEN
    )


summarizer = load_summarizer()

def extract_text_from_pdf(uploaded_file):
    text = ""
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text if text.strip() else "[ERROR] No text found in PDF."

# ================= UI DESIGN (HTML + CSS) =================
st.markdown("""
<style>

/* App Background */
.stApp {
    background: linear-gradient(135deg, #e3f2fd, #fce4ec);
    font-family: 'Segoe UI', sans-serif;
}

/* Main white card */
.block-container {
    background-color: white;
    padding: 2rem;
    border-radius: 16px;
    box-shadow: 0 12px 30px rgba(0,0,0,0.15);
}

/* Title */
h1 {
    text-align: center;
    color: #1a237e;
    font-weight: 800;
    margin-bottom: 10px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    color: #555;
    font-size: 16px;
    margin-bottom: 30px;
}

/* File uploader */
[data-testid="stFileUploader"] {
    border: 2px dashed #5c6bc0;
    border-radius: 14px;
    padding: 20px;
    background-color: #f5f7ff;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #5e35b1, #3949ab);
    color: white;
    border-radius: 10px;
    padding: 10px 26px;
    font-size: 16px;
    font-weight: bold;
    border: none;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #3949ab, #1a237e);
}

/* Info boxes */
.stAlert {
    border-radius: 12px;
    font-size: 15px;
}

</style>
""", unsafe_allow_html=True)

# st.markdown("<h1>📄 Indian Legal Document Summarizer</h1>", unsafe_allow_html=True)
st.markdown("<h1>📄 AI Powered Indian Legal Document Summarizer</h1>", unsafe_allow_html=True)
st.write("Upload a legal PDF document to generate a concise summary.")


uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file:
    with st.spinner("Extracting text..."):
        text = extract_text_from_pdf(uploaded_file)

    if text.startswith("[ERROR]"):
        st.error(text)
    else:
        with st.spinner("Summarizing..."):
            summary = summarizer(
    text[:1024],
    max_length=350,
    min_length=150,
    do_sample=False
)[0]["summary_text"]


        st.subheader("Summary")
        st.info(summary)

        b64 = base64.b64encode(summary.encode()).decode()
        st.markdown(f'<a href="data:file/txt;base64,{b64}" download="summary.txt">Download Summary</a>', unsafe_allow_html=True)
