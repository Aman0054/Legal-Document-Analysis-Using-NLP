📄 Legal Document Summarizer

An AI-powered web application that automatically summarizes long legal documents such as contracts, agreements, and policies into concise summaries. The application uses Natural Language Processing (NLP) and transformer-based models to extract key information from uploaded PDF files.

---

🚀 Features

* Upload legal documents in **PDF format**
* Automatically **extract text from PDF**
* Generate **AI-based summaries**
* Clean and interactive **Streamlit web interface**
* Download the generated summary
* Fast processing using transformer-based models

---

🧠 Technologies Used

* **Python**
* **Natural Language Processing (NLP)**
* **Machine Learning**
* **Streamlit** – Web interface
* **Transformers (Hugging Face)** – AI model loading
* **pdfplumber** – Extract text from PDFs
* **Torch** – Model execution

---

🤖 Model Used

The project uses the **facebook/bart-large-cnn** transformer model for text summarization.

BART (Bidirectional and Auto-Regressive Transformers) is an encoder–decoder architecture designed for tasks such as:

* Text summarization
* Text generation
* Question answering

It is pre-trained on the **CNN/DailyMail dataset** and performs abstractive summarization.

---

📂 Project Structure

```
IDL_SUMMARIZER/
│
├── app.py                # Streamlit application
├── test.py               # Token test script
├── requirements.txt      # Required dependencies
├── README.md             # Project documentation
├── .env                  # Hugging Face API token
│
├── utils/
│   └── pdf_utils.py      # PDF text extraction
│
└── env/                  # Virtual environment
```

---

⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/yourusername/legal-document-summarizer.git
cd legal-document-summarizer
```

---

### 2️⃣ Create a virtual environment

```bash
python -m venv env
```

Activate the environment:

**Windows**

```bash
env\Scripts\activate
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Add Hugging Face Token

Create a `.env` file and add your Hugging Face access token:

```
HF_TOKEN=your_huggingface_token
```

---

▶️ Run the Application

```bash
streamlit run app.py
```

The application will open in your browser at:

```
http://localhost:8501
```

---

📊 Workflow

1. User uploads a legal PDF document
2. The system extracts text from the document using **pdfplumber**
3. The **BART transformer model** processes the text
4. A summarized version of the document is generated
5. The summary is displayed in the Streamlit interface

---

📌 Example Use Cases

* Contract analysis
* Legal document review
* Policy summarization
* Terms & conditions summarization

---

🎯 Future Improvements

* Support for **multiple document formats**
* Improved **legal-specific summarization models**
* Keyword extraction
* Highlight important clauses
* Multi-language support

---



This project is created for **educational and research purposes**.
