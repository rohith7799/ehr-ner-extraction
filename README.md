# Disease Named Entity Recognition (NER) Streamlit Application

## 📌 Business Problem

Healthcare systems generate vast amounts of unstructured clinical data
in the form of **Electronic Health Records (EHRs)**, doctor's notes,
prescriptions, and patient history. Extracting **disease and
drug-related entities** from this unstructured text is crucial for:

-   Enhancing **clinical decision support systems**\
-   Improving **medical research and drug discovery**\
-   Enabling **automated health analytics**\
-   Reducing manual work in processing **large-scale patient data**

However, identifying medical entities is challenging due to
domain-specific terminology, abbreviations, and spelling variations.
This project addresses this problem by building a **domain-specific NER
model powered by PubMedBERT** and deploying it via a **Streamlit web
application**.

------------------------------------------------------------------------

## 🏥 Domain

The project belongs to the domain of **Healthcare and Clinical Natural
Language Processing (NLP)**.\
It focuses on **Biomedical Text Mining** with applications in:

-   **Clinical Information Extraction**\
-   **Pharmacovigilance (Drug Safety Monitoring)**\
-   **Medical Research & Healthcare Analytics**

------------------------------------------------------------------------

## 🚀 Project Overview

This project provides a **Streamlit-based web application** for
performing **Disease Named Entity Recognition (NER)** using a fine-tuned
**PubMedBERT model**.

### ✨ Features

-   Upload or input **clinical text / EHR notes**
-   Extract **disease and drug entities** from unstructured text
-   View both **token-level outputs** and **full extracted entities**
-   Option to download processed results
-   Simple and interactive **Streamlit UI** for healthcare professionals
    & researchers

------------------------------------------------------------------------

## 🛠️ Tech Stack

-   **Python 3.9+**
-   **Streamlit** (for the web app UI)
-   **Hugging Face Transformers** (for PubMedBERT model)
-   **PyTorch** (for model inference)
-   **Pandas & NumPy** (for data handling)

------------------------------------------------------------------------

## 📂 Project Structure

    Disease-NER-Streamlit/
    │── app.py                     # Main Streamlit application
    │── requirements.txt           # Dependencies
    │── ner_screenshots/           # Screenshots of application UI
    │   ├── streamlit app ui.png
    │   ├── Streamlit app ui with EHR.png
    │   └── Output UI and result.png
    │── README.md                  # Documentation

------------------------------------------------------------------------

## 📸 Screenshots

### 1️⃣ Streamlit Application UI

![Streamlit App UI](ner_screenshots/streamlit app ui.png)

### 2️⃣ Application with EHR Input

![EHR Example](ner_screenshots/Streamlit app ui with EHR.png)

### 3️⃣ Extracted Entities Result

![Output Example](ner_screenshots/Output UI and result.png)

------------------------------------------------------------------------

## ⚙️ Installation & Setup

1.  **Clone the repository**

    ``` bash
    git clone https://github.com/rohith7799/ehr-ner-extraction.git
    cd Disease-NER-Streamlit
    ```

2.  **Create virtual environment & activate**

    ``` bash
    python -m venv nervenv
    source nervenv/bin/activate   # Linux/Mac
    nervenv\Scripts\activate    # Windows
    ```

3.  **Install dependencies**

    ``` bash
    pip install -r requirements.txt
    ```

4.  **Run the Streamlit app**

    ``` bash
    streamlit run app.py
    ```

5.  Open your browser at **http://localhost:8501**

------------------------------------------------------------------------

## 📊 Example Use Case

**Input:**

    The patient was diagnosed with asthma and allergic rhinitis. He was prescribed Zyrtec and Claritin.

**Output Entities:**\
- Diseases: `asthma, allergic rhinitis`\
- Drugs: `Zyrtec, Claritin`

------------------------------------------------------------------------

## 🎯 Future Enhancements

-   Extend to **multi-label clinical entity extraction** (symptoms,
    treatments, procedures)\
-   Add **explainable AI (XAI)** visualization for entity attention
    weights\
-   Deploy on **cloud platforms (AWS/GCP/Azure)** for scalability\
-   Integrate with **FHIR standards** for interoperability with EHR
    systems

------------------------------------------------------------------------

## 👨‍💻 Contributors

-   **Your Name** -- Project Lead & Developer

------------------------------------------------------------------------

## 📜 License

This project is licensed under the MIT License.\
Feel free to use and modify for research and development purposes.

------------------------------------------------------------------------
